from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path


@dataclass(frozen=True)
class Topology:
    name: str
    bus_ids: np.ndarray
    bus_types: np.ndarray
    active_demand: np.ndarray
    base_demand: np.ndarray
    candidates: np.ndarray
    distances: np.ndarray
    service_phases: np.ndarray
    latency_target_ms: float


def parse_matpower_matrix(text: str, name: str) -> np.ndarray:
    match = re.search(rf"mpc\.{re.escape(name)}\s*=\s*\[(.*?)\n\s*\];", text, re.S)
    if not match:
        raise ValueError(f"MATPOWER matrix {name!r} not found")
    rows: list[list[float]] = []
    for raw in match.group(1).splitlines():
        line = raw.split("%", 1)[0].strip().rstrip(";")
        if line:
            rows.append([float(value) for value in line.split()])
    return np.asarray(rows, dtype=float)


def load_matpower_topology(path: str | Path, name: str, latency_target_ms: float) -> Topology:
    text = Path(path).read_text(encoding="utf-8")
    bus = parse_matpower_matrix(text, "bus")
    branch = parse_matpower_matrix(text, "branch")
    bus_ids = bus[:, 0].astype(int)
    index = {bus_id: i for i, bus_id in enumerate(bus_ids)}
    n = len(bus_ids)
    adjacency = np.full((n, n), np.inf)
    np.fill_diagonal(adjacency, 0.0)
    degree = np.zeros(n, dtype=int)
    for row in branch:
        if int(row[10]) != 1:
            continue
        i, j = index[int(row[0])], index[int(row[1])]
        cost = max(abs(float(row[3])), 1e-4)
        if cost < adjacency[i, j]:
            adjacency[i, j] = adjacency[j, i] = cost
        degree[i] += 1
        degree[j] += 1
    distances = shortest_path(csr_matrix(adjacency), directed=False)
    finite = distances[np.isfinite(distances) & (distances > 0)]
    if not finite.size:
        raise ValueError(f"Topology {name} has no connected bus pairs")
    distances = distances * (latency_target_ms / float(finite.mean()))

    bus_types = bus[:, 1].astype(int)
    candidates = np.flatnonzero(np.isin(bus_types, (2, 3)))
    active_demand = np.maximum(bus[:, 2], 0.0)
    positive = active_demand[active_demand > 0]
    demand_mean = float(positive.mean()) if positive.size else 1.0
    base_demand = 0.5 + active_demand / max(demand_mean, 1e-12)

    # Frozen deterministic service classes used by the reported experiments.
    # PQ buses: routine monitoring; PV buses: DER coordination; reference bus:
    # protection. The highest-degree fifth of PV buses is also protection class.
    service_phases = np.full(n, 5.0 * np.pi / 4.0)
    service_phases[bus_types == 2] = np.pi / 3.0
    service_phases[bus_types == 3] = 0.0
    pv = np.flatnonzero(bus_types == 2)
    if pv.size:
        critical = pv[np.argsort(degree[pv])[-max(1, pv.size // 5):]]
        service_phases[critical] = 0.0

    return Topology(
        name=name,
        bus_ids=bus_ids,
        bus_types=bus_types,
        active_demand=active_demand,
        base_demand=base_demand,
        candidates=candidates,
        distances=distances,
        service_phases=service_phases,
        latency_target_ms=float(latency_target_ms),
    )

