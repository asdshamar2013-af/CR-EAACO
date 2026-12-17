from __future__ import annotations

import numpy as np

from .config import EvaluationConfig, LAEAACOConfig
from .models import Evaluation
from .topology import Topology


def nearest_assignment(topology: Topology, placement: np.ndarray) -> np.ndarray:
    """Nearest controller with deterministic selected-controller index tie breaking."""
    return np.argmin(topology.distances[:, placement], axis=1)


def capacity_repair(
    topology: Topology,
    placement: np.ndarray,
    traffic: np.ndarray,
    assignment: np.ndarray,
    capacity_factor: float,
    epsilon: float = 1e-12,
) -> np.ndarray:
    """Manuscript Eqs. (8), (21)-(22): latency-first, one-move-per-node repair."""
    distances = topology.distances[:, placement]
    demand = traffic.mean(axis=0)
    repaired = assignment.copy()
    loads = np.bincount(repaired, weights=demand, minlength=len(placement)).astype(float)
    ceiling = capacity_factor * float(demand.sum()) / len(placement)
    moved: set[int] = set()

    while True:
        overloaded = np.flatnonzero(loads > ceiling + epsilon)
        if not overloaded.size:
            break
        best: tuple[tuple[float, float, int, int], int, int, int] | None = None
        for source in overloaded:
            for node in np.flatnonzero(repaired == source):
                if int(node) in moved:
                    continue
                for destination in range(len(placement)):
                    if destination == source:
                        continue
                    if loads[destination] + demand[node] > ceiling + epsilon:
                        continue
                    delta = float(distances[node, destination] - distances[node, source])
                    ratio = delta / (float(demand[node]) + epsilon)
                    key = (ratio, delta, int(node), int(placement[destination]))
                    if best is None or key < best[0]:
                        best = (key, int(node), int(source), int(destination))
        if best is None:
            break
        _, node, source, destination = best
        repaired[node] = destination
        loads[source] -= demand[node]
        loads[destination] += demand[node]
        moved.add(node)
    return repaired


def capacity_repair_fast(
    topology: Topology,
    placement: np.ndarray,
    traffic: np.ndarray,
    assignment: np.ndarray,
    capacity_factor: float,
    epsilon: float = 1e-12,
) -> np.ndarray:
    """Vectorized manuscript Eqs. (8), (21)-(22); selects exactly the same moves as capacity_repair.

    Ties are broken lexicographically by (ratio, delta, node index, destination bus),
    identical to the reference loop implementation.
    """
    distances = topology.distances[:, placement]
    demand = traffic.mean(axis=0)
    repaired = assignment.copy()
    k = len(placement)
    loads = np.bincount(repaired, weights=demand, minlength=k).astype(float)
    ceiling = capacity_factor * float(demand.sum()) / k
    movable = np.ones(len(demand), dtype=bool)
    nodes_all = np.arange(len(demand))
    dest_bus = np.asarray(placement)
    while True:
        overloaded = loads > ceiling + epsilon
        if not overloaded.any():
            break
        nodes = nodes_all[movable & overloaded[repaired]]
        if not nodes.size:
            break
        src = repaired[nodes]
        delta = distances[nodes, :] - distances[nodes, src][:, None]
        feasible = (loads[None, :] + demand[nodes][:, None] <= ceiling + epsilon)
        feasible[np.arange(len(nodes)), src] = False
        if not feasible.any():
            break
        ratio = delta / (demand[nodes][:, None] + epsilon)
        rows, cols = np.nonzero(feasible)
        order = np.lexsort((dest_bus[cols], nodes[rows], delta[rows, cols], ratio[rows, cols]))
        r, c = rows[order[0]], cols[order[0]]
        node = int(nodes[r]); source = int(src[r]); destination = int(c)
        repaired[node] = destination
        loads[source] -= demand[node]
        loads[destination] += demand[node]
        movable[node] = False
    return repaired


def evaluate_placement(
    topology: Topology,
    placement: np.ndarray,
    traffic: np.ndarray,
    k: int,
    config: LAEAACOConfig,
    repair: bool = True,
) -> Evaluation:
    placement = np.sort(np.asarray(placement, dtype=int))
    distances = topology.distances[:, placement]
    assignment = nearest_assignment(topology, placement)
    if repair:
        assignment = capacity_repair_fast(
            topology, placement, traffic, assignment, config.capacity_factor, config.epsilon
        )
    primary = distances[np.arange(len(assignment)), assignment]
    loads = np.stack(
        [traffic[:, assignment == controller].sum(axis=1) for controller in range(k)], axis=1
    )
    load_imbalance = float(np.std(loads, axis=1, ddof=0).mean())
    backup = np.partition(distances, 1, axis=1)[:, 1] if k > 1 else distances[:, 0]
    mean_latency = float(primary.mean())
    p95_latency = float(np.percentile(primary, 95))
    backup_latency = float(backup.mean())
    objectives = np.array([mean_latency, load_imbalance, backup_latency], dtype=float)
    ideal_load = float(traffic.mean(axis=0).sum()) / k
    z = np.array(
        [
            mean_latency / (topology.latency_target_ms + config.epsilon),
            load_imbalance / (ideal_load + config.epsilon),
            backup_latency / (topology.latency_target_ms + config.epsilon),
            p95_latency / (topology.latency_target_ms + config.epsilon),
        ]
    )
    guidance = float(np.asarray(config.guidance_weights) @ z)
    return Evaluation(
        placement=placement,
        assignment=assignment,
        objectives=objectives,
        mean_latency=mean_latency,
        p95_latency=p95_latency,
        load_imbalance=load_imbalance,
        backup_latency=backup_latency,
        guidance_score=guidance,
    )


def strict_n_minus_one_resilience(
    topology: Topology,
    placement: np.ndarray,
    traffic: np.ndarray,
    config: EvaluationConfig,
) -> float:
    """Manuscript Eqs. (10)-(13): capacity- and deadline-constrained recovery."""
    k = len(placement)
    if k < 2:
        return 0.0
    demand = traffic.mean(axis=0)
    total = float(demand.sum())
    deadline = config.recovery_deadline_fraction * topology.latency_target_ms
    scores: list[float] = []
    for failed in range(k):
        surviving = np.delete(placement, failed)
        capacity = config.emergency_capacity_factor * total / len(surviving)
        remaining = np.full(len(surviving), capacity, dtype=float)
        served = 0.0
        for node in np.argsort(-demand, kind="stable"):
            order = sorted(
                range(len(surviving)),
                key=lambda j: (topology.distances[node, surviving[j]], int(surviving[j])),
            )
            for controller in order:
                distance = topology.distances[node, surviving[controller]]
                if distance <= deadline and remaining[controller] + 1e-12 >= demand[node]:
                    remaining[controller] -= demand[node]
                    served += float(demand[node])
                    break
        scores.append(served / total)
    return float(np.mean(scores))


def _farthest_point_reduce(points: np.ndarray, limit: int) -> np.ndarray:
    if len(points) <= limit:
        return np.arange(len(points))
    selected = sorted(set(int(np.argmin(points[:, axis])) for axis in range(points.shape[1])) |
                      set(int(np.argmax(points[:, axis])) for axis in range(points.shape[1])))
    while len(selected) < limit:
        remaining = [i for i in range(len(points)) if i not in selected]
        nearest = np.array([min(np.linalg.norm(points[i] - points[j]) for j in selected) for i in remaining])
        best_distance = nearest.max()
        candidates = [remaining[i] for i, value in enumerate(nearest) if np.isclose(value, best_distance)]
        selected.append(min(candidates, key=lambda i: tuple(points[i])))
    return np.asarray(selected[:limit], dtype=int)


def hypervolume_monte_carlo(
    archive_objectives: np.ndarray,
    topology: Topology,
    base_demand: np.ndarray,
    seed: int,
    config: EvaluationConfig,
    shared_samples: np.ndarray | None = None,
) -> float:
    if not len(archive_objectives):
        return 0.0
    scale = np.array(
        [1.8 * topology.latency_target_ms, 0.5 * float(base_demand.sum()), 2.5 * topology.latency_target_ms]
    )
    points = np.asarray(archive_objectives, dtype=float) / scale
    points = points[np.all(points < 1.0, axis=1)]
    if not len(points):
        return 0.0
    indices = _farthest_point_reduce(points, config.hypervolume_archive_limit)
    points = points[indices]
    if shared_samples is None:
        shared_samples = np.random.default_rng(seed).random((config.hypervolume_samples, 3))
    dominated = np.zeros(len(shared_samples), dtype=bool)
    for point in points:
        dominated |= np.all(shared_samples >= point, axis=1)
    return float(dominated.mean())

