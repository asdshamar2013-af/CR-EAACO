from __future__ import annotations

import time
from dataclasses import dataclass

import numpy as np

from .archive import ParetoArchive
from .config import LAEAACOConfig
from .models import OptimizationResult
from .objectives import evaluate_placement
from .topology import Topology


@dataclass(frozen=True)
class BaselineProfile:
    weights: tuple[float, float, float]
    beta: float
    load_penalty: float
    adaptive_evaporation: bool
    multi_trail: bool
    local_search: bool
    capacity_repair: bool
    compromise_weights: tuple[float, float, float]


PROFILES: dict[str, BaselineProfile] = {
    "Standard-ACO": BaselineProfile((0.60, 0.25, 0.15), 1.8, 0.0, False, False, False, False, (1, 1, 1)),
    "ACO-CP": BaselineProfile((1.00, 0.00, 0.00), 3.0, 0.0, False, False, False, False, (1, 0, 0)),
    "HACA": BaselineProfile((0.50, 0.10, 0.40), 2.4, 0.0, False, False, False, False, (2, .5, 1.5)),
    "IACO-LB": BaselineProfile((0.40, 0.55, 0.05), 2.4, 0.65, False, False, False, False, (1, 2, .5)),
    "EAACO": BaselineProfile((1/3, 1/3, 1/3), 2.4, 0.65, True, False, False, False, (1, 1, 1)),
    "EAACO+": BaselineProfile((0.45, 0.30, 0.25), 2.4, 0.42, True, True, True, False, (2, 1, .7)),
    "EAACO++": BaselineProfile((0.58, 0.27, 0.15), 2.4, 1.30, True, True, True, False, (2.4, 1, .6)),
}


def _load_aware_assignment(
    topology: Topology, placement: np.ndarray, traffic: np.ndarray, strength: float
) -> np.ndarray:
    distance = topology.distances[:, placement]
    if strength <= 0:
        return np.argmin(distance, axis=1)
    demand = traffic.mean(axis=0)
    assignment = np.empty(len(demand), dtype=int)
    loads = np.zeros(len(placement))
    scale = max(float(np.median(distance[distance > 0])), 1e-12)
    ideal = float(demand.sum()) / len(placement)
    for node in np.argsort(-demand, kind="stable"):
        projected = (loads + demand[node]) / max(ideal, 1e-12)
        cost = distance[node] / scale + strength * projected**2
        assignment[node] = int(np.argmin(cost))
        loads[assignment[node]] += demand[node]
    return assignment


def _evaluate_baseline(
    topology: Topology,
    placement: np.ndarray,
    traffic: np.ndarray,
    k: int,
    profile: BaselineProfile,
    common: LAEAACOConfig,
):
    result = evaluate_placement(topology, placement, traffic, k, common, repair=profile.capacity_repair)
    if profile.load_penalty > 0 and not profile.capacity_repair:
        result.assignment = _load_aware_assignment(topology, result.placement, traffic, profile.load_penalty)
        distance = topology.distances[:, result.placement]
        primary = distance[np.arange(len(result.assignment)), result.assignment]
        loads = np.stack(
            [traffic[:, result.assignment == j].sum(axis=1) for j in range(k)], axis=1
        )
        result.mean_latency = float(primary.mean())
        result.p95_latency = float(np.percentile(primary, 95))
        result.load_imbalance = float(np.std(loads, axis=1, ddof=0).mean())
        result.objectives = np.array(
            [result.mean_latency, result.load_imbalance, result.backup_latency]
        )
    ideal = float(traffic.mean(axis=0).sum()) / k
    scaled = np.array(
        [
            result.mean_latency / topology.latency_target_ms,
            result.load_imbalance / max(ideal, 1e-12),
            result.backup_latency / topology.latency_target_ms,
        ]
    )
    result.guidance_score = float(np.asarray(profile.weights) @ scaled)
    return result


class ReconstructedACO:
    """Common-budget independent reconstructions of the seven ACO baselines."""

    def __init__(self, name: str, common: LAEAACOConfig | None = None) -> None:
        if name not in PROFILES:
            raise ValueError(f"Unknown ACO baseline {name}")
        self.name = name
        self.profile = PROFILES[name]
        self.common = common or LAEAACOConfig()

    def optimize(self, topology: Topology, k: int, traffic: np.ndarray, seed: int, evaluations: int = 500):
        rng = np.random.default_rng(seed)
        candidates = topology.candidates
        closeness = 1.0 / (topology.distances[:, candidates].mean(axis=0) + 1e-12)
        closeness /= closeness.sum()
        trail = np.ones((3 if self.profile.multi_trail else 1, len(candidates)))
        archive = ParetoArchive()
        best = None
        best_score = np.inf
        convergence = 0
        started = time.perf_counter()
        for index in range(1, evaluations + 1):
            active = (index - 1) % trail.shape[0]
            if index == 1 and self.name in {"HACA", "EAACO", "EAACO+", "EAACO++"}:
                selected = [int(np.argmax(closeness))]
                while len(selected) < k:
                    nearest = topology.distances[:, candidates[selected]].min(axis=1)
                    gain = np.array([
                        np.maximum(0, nearest - topology.distances[:, candidate]).sum()
                        for candidate in candidates
                    ])
                    gain[selected] = -np.inf
                    selected.append(int(np.argmax(gain)))
                positions = np.asarray(selected)
            elif self.profile.local_search and best is not None and index % 5 == 0:
                positions = np.flatnonzero(np.isin(candidates, best.placement))
                positions[int(rng.integers(k))] = int(rng.choice(np.setdiff1d(np.arange(len(candidates)), positions)))
            else:
                probability = trail[active] * closeness**self.profile.beta
                probability /= probability.sum()
                positions = rng.choice(len(candidates), size=k, replace=False, p=probability)
            result = _evaluate_baseline(topology, np.sort(candidates[positions]), traffic, k, self.profile, self.common)
            archive.add(result)
            if result.guidance_score < best_score:
                best_score, best, convergence = result.guidance_score, result, index
            ideal = float(traffic.mean(axis=0).sum()) / k
            normalized = np.array([
                result.mean_latency / topology.latency_target_ms,
                result.load_imbalance / max(ideal, 1e-12),
                result.backup_latency / topology.latency_target_ms,
            ])
            rho = 0.10
            if self.profile.adaptive_evaporation:
                rho = 0.05 + 0.35 * min(1.0, float(normalized[1]))
            trail *= 1.0 - rho
            deposit = 1.0 / (k * (float(normalized[active if trail.shape[0] > 1 else 0]) + 1e-12))
            trail[active, positions] += deposit
            np.clip(trail, 0.05, 5.0, out=trail)
        selected = archive.select_compromise(np.asarray(self.profile.compromise_weights))
        return OptimizationResult(
            algorithm=self.name,
            placement=selected.placement.copy(),
            selected_bus_ids=topology.bus_ids[selected.placement].copy(),
            evaluation=selected,
            archive=archive.items,
            evaluations=evaluations,
            convergence_evaluation=convergence,
            runtime_seconds=time.perf_counter() - started,
        )


class DiscretePSO:
    name = "PSO-CPP"

    def __init__(self, common: LAEAACOConfig | None = None, particles: int = 20) -> None:
        self.common = common or LAEAACOConfig()
        self.particles = particles

    def optimize(self, topology: Topology, k: int, traffic: np.ndarray, seed: int, evaluations: int = 500):
        rng = np.random.default_rng(seed)
        candidates = topology.candidates
        profile = BaselineProfile((.55, .25, .20), 2.0, .25, False, False, False, False, (1.8, .8, .7))
        archive = ParetoArchive()
        swarm = [np.sort(rng.choice(candidates, k, replace=False)) for _ in range(min(self.particles, evaluations))]
        personal = list(swarm)
        personal_score = np.full(len(swarm), np.inf)
        global_best = None
        global_score = np.inf
        convergence = 0
        count = 0
        started = time.perf_counter()
        while count < evaluations:
            for p in range(len(swarm)):
                if count >= evaluations:
                    break
                result = _evaluate_baseline(topology, swarm[p], traffic, k, profile, self.common)
                count += 1
                archive.add(result)
                if result.guidance_score < personal_score[p]:
                    personal_score[p] = result.guidance_score
                    personal[p] = swarm[p].copy()
                if result.guidance_score < global_score:
                    global_score = result.guidance_score
                    global_best = swarm[p].copy()
                    convergence = count
                target = personal[p] if rng.random() < 0.5 else global_best
                proposal = swarm[p].copy()
                if target is not None and rng.random() < 0.7:
                    differing = np.setdiff1d(target, proposal)
                    if differing.size:
                        proposal[int(rng.integers(k))] = int(rng.choice(differing))
                else:
                    proposal[int(rng.integers(k))] = int(rng.choice(np.setdiff1d(candidates, proposal)))
                swarm[p] = np.unique(proposal)
                while len(swarm[p]) < k:
                    swarm[p] = np.append(swarm[p], rng.choice(np.setdiff1d(candidates, swarm[p])))
                swarm[p] = np.sort(swarm[p])
        selected = archive.select_compromise(np.asarray(profile.compromise_weights))
        return OptimizationResult(
            algorithm=self.name,
            placement=selected.placement.copy(),
            selected_bus_ids=topology.bus_ids[selected.placement].copy(),
            evaluation=selected,
            archive=archive.items,
            evaluations=evaluations,
            convergence_evaluation=convergence,
            runtime_seconds=time.perf_counter() - started,
        )


def make_algorithm(name: str, config: LAEAACOConfig | None = None):
    if name == "PSO-CPP":
        return DiscretePSO(config)
    if name in PROFILES:
        return ReconstructedACO(name, config)
    raise ValueError(f"Unknown baseline {name}")

