from __future__ import annotations

import time

import numpy as np

from .archive import ParetoArchive, nondominated_mask
from .config import LAEAACOConfig
from .models import Evaluation, OptimizationResult
from .objectives import evaluate_placement
from .topology import Topology


class LAEAACO:
    """Paper-faithful fixed-K LA-EAACO implementation (Algorithm 1)."""

    name = "LA-EAACO"

    def __init__(self, config: LAEAACOConfig | None = None) -> None:
        self.config = config or LAEAACOConfig()

    def _heuristic(self, topology: Topology) -> np.ndarray:
        candidate_mean = topology.distances[:, topology.candidates].mean(axis=0)
        inverse = 1.0 / (candidate_mean + self.config.epsilon)
        return inverse / inverse.sum()

    def _centrality_seed(self, topology: Topology, heuristic: np.ndarray, k: int) -> np.ndarray:
        candidates = topology.candidates
        chosen = [int(np.argmax(heuristic))]
        while len(chosen) < k:
            nearest = topology.distances[:, candidates[chosen]].min(axis=1)
            gains = np.full(len(candidates), -np.inf)
            for index, candidate in enumerate(candidates):
                if index not in chosen:
                    gains[index] = np.maximum(0.0, nearest - topology.distances[:, candidate]).sum()
            chosen.append(int(np.argmax(gains)))
        return np.sort(candidates[chosen])

    def _farthest_seed(self, topology: Topology, heuristic: np.ndarray, k: int) -> np.ndarray:
        candidates = topology.candidates
        chosen = [int(np.argmax(heuristic))]
        while len(chosen) < k:
            separation = topology.distances[candidates][:, candidates[chosen]].min(axis=1)
            separation[chosen] = -np.inf
            chosen.append(int(np.argmax(separation)))
        return np.sort(candidates[chosen])

    def _sample_candidate(
        self,
        rng: np.random.Generator,
        pheromone: np.ndarray,
        heuristic: np.ndarray,
        unavailable: set[int],
    ) -> int:
        probability = pheromone * np.power(heuristic, self.config.heuristic_beta)
        if unavailable:
            probability[list(unavailable)] = 0.0
        total = float(probability.sum())
        if total <= 0:
            available = np.array([i for i in range(len(probability)) if i not in unavailable])
            return int(rng.choice(available))
        return int(rng.choice(len(probability), p=probability / total))

    def _construct(
        self,
        topology: Topology,
        rng: np.random.Generator,
        trail: np.ndarray,
        heuristic: np.ndarray,
        k: int,
    ) -> np.ndarray:
        selected: set[int] = set()
        while len(selected) < k:
            selected.add(self._sample_candidate(rng, trail, heuristic, selected))
        return np.sort(topology.candidates[list(selected)])

    def _local_neighbor(
        self,
        topology: Topology,
        center: Evaluation,
        rng: np.random.Generator,
        trail: np.ndarray,
        heuristic: np.ndarray,
    ) -> np.ndarray:
        candidates = topology.candidates
        candidate_position = {int(node): i for i, node in enumerate(candidates)}
        positions = [candidate_position[int(node)] for node in center.placement]
        outgoing_position = int(rng.integers(len(positions)))
        unavailable = set(positions)
        incoming = self._sample_candidate(rng, trail, heuristic, unavailable)
        positions[outgoing_position] = incoming
        return np.sort(candidates[positions])

    def optimize(
        self,
        topology: Topology,
        k: int,
        traffic: np.ndarray,
        seed: int,
        evaluations: int = 500,
    ) -> OptimizationResult:
        if evaluations < 2:
            raise ValueError("LA-EAACO requires at least two evaluations")
        if not 1 <= k <= len(topology.candidates):
            raise ValueError("Invalid controller count")
        rng = np.random.default_rng(seed)
        heuristic = self._heuristic(topology)
        pheromone = np.ones((3, len(topology.candidates)), dtype=float)
        archive = ParetoArchive()
        recent: list[Evaluation] = []
        best_score = np.inf
        best_evaluation = 0
        last_improvement = 0
        started = time.perf_counter()

        def register(placement: np.ndarray, evaluation_index: int) -> Evaluation:
            nonlocal best_score, best_evaluation, last_improvement
            result = evaluate_placement(topology, placement, traffic, k, self.config, repair=True)
            archive.add(result)
            recent.append(result)
            if result.guidance_score + self.config.epsilon < best_score:
                best_score = result.guidance_score
                best_evaluation = evaluation_index
                last_improvement = evaluation_index
            return result

        register(self._centrality_seed(topology, heuristic, k), 1)
        register(self._farthest_seed(topology, heuristic, k), 2)

        for evaluation_index in range(3, evaluations + 1):
            active = (evaluation_index - 1) % 3
            if evaluation_index % self.config.local_search_interval == 0:
                placement = self._local_neighbor(
                    topology, archive.best_guidance(), rng, pheromone[active], heuristic
                )
            else:
                placement = self._construct(topology, rng, pheromone[active], heuristic, k)
            result = register(placement, evaluation_index)

            ideal_load = float(traffic.mean(axis=0).sum()) / k
            normalized = np.array(
                [
                    result.mean_latency / (topology.latency_target_ms + self.config.epsilon),
                    result.load_imbalance / (ideal_load + self.config.epsilon),
                    result.backup_latency / (topology.latency_target_ms + self.config.epsilon),
                ]
            )
            evaporation = 0.05 + 0.35 * min(1.0, float(normalized[1]))
            pheromone *= 1.0 - evaporation
            selected_positions = np.flatnonzero(np.isin(topology.candidates, result.placement))
            deposit = 1.0 / (k * (float(normalized[active]) + self.config.epsilon))
            pheromone[active, selected_positions] += deposit
            np.clip(
                pheromone,
                self.config.pheromone_min,
                self.config.pheromone_max,
                out=pheromone,
            )

            if evaluation_index % self.config.archive_reinforcement_interval == 0:
                block = recent[-self.config.archive_reinforcement_interval :]
                objectives = np.stack([item.objectives for item in block])
                nondominated = [item for item, keep in zip(block, nondominated_mask(objectives)) if keep]
                divisor = k * max(1, len(nondominated))
                increment = self.config.archive_reinforcement_strength / divisor
                for item in nondominated:
                    positions = np.flatnonzero(np.isin(topology.candidates, item.placement))
                    pheromone[:, positions] += increment
                np.clip(
                    pheromone,
                    self.config.pheromone_min,
                    self.config.pheromone_max,
                    out=pheromone,
                )

            if evaluation_index - last_improvement >= self.config.stagnation_threshold:
                pheromone.fill(1.0)
                last_improvement = evaluation_index

        selected = archive.select_compromise(
            np.asarray(self.config.compromise_weights), self.config.epsilon
        )
        runtime = time.perf_counter() - started
        return OptimizationResult(
            algorithm=self.name,
            placement=selected.placement.copy(),
            selected_bus_ids=topology.bus_ids[selected.placement].copy(),
            evaluation=selected,
            archive=archive.items,
            evaluations=evaluations,
            convergence_evaluation=best_evaluation,
            runtime_seconds=runtime,
        )

