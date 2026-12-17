"""v2 benchmark networks and traffic for the CR model.

Communication networks (Topology Zoo GML, SNDlib native): link cost = great-circle
length x 0.005 ms/km (propagation in fibre, 2e5 km/s). Nodes without coordinates are
placed at the mean position of their located neighbours (iterated). Every node is a
candidate site. Service classes by a fixed degree rule: the highest-degree 10% of nodes
are protection, the next 30% DER control, the rest monitoring (ties by node index).

IEEE cases keep the reactance-derived graph and service classes of the published study.

Traffic v2: per-seed lognormal demand level (sigma 0.25) per node, the published
24-interval sinusoid with phase noise, plus one 2-interval event peak (x1.5) per
protection and DER node at a seed-dependent interval.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

from .topology import Topology, load_matpower_topology

MS_PER_KM = 0.005
IEEE_TARGETS = {"case14": 15.0, "case39": 25.0, "case57": 20.0, "case118": 31.2, "case300": 58.9}
ZOO = {"Abilene": "Abilene.gml", "HiberniaGlobal": "HiberniaGlobal.gml", "Deltacom": "Deltacom.gml",
       "Ion": "Ion.gml", "Chinanet": "Chinanet.gml"}
SNDLIB = {"GEANT": "sndlib_geant.txt"}


def _haversine(a, b):
    lon1, lat1, lon2, lat2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


def _read_zoo(path: Path) -> tuple[nx.Graph, dict]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    if "multigraph" not in txt[:600]:
        txt = txt.replace("graph [", "graph [\n  multigraph 1", 1)
    g = nx.Graph(nx.parse_gml(txt, label="id"))
    g.remove_edges_from(nx.selfloop_edges(g))
    pos = {v: (float(d["Longitude"]), float(d["Latitude"])) for v, d in g.nodes(data=True)
           if "Longitude" in d and "Latitude" in d}
    return g, pos


def _read_sndlib(path: Path) -> tuple[nx.Graph, dict]:
    t = path.read_text()
    nodes = re.search(r"NODES \((.*?)\n\)", t, re.S).group(1)
    links = re.search(r"LINKS \((.*?)\n\)", t, re.S).group(1)
    g, pos = nx.Graph(), {}
    for line in nodes.strip().splitlines():
        m = re.match(r"\s*(\S+)\s*\(\s*(\S+)\s+(\S+)\s*\)", line)
        if m:
            g.add_node(m.group(1)); pos[m.group(1)] = (float(m.group(2)), float(m.group(3)))
    for line in links.strip().splitlines():
        m = re.match(r"\s*\S+\s*\(\s*(\S+)\s+(\S+)\s*\)", line)
        if m:
            g.add_edge(m.group(1), m.group(2))
    return g, pos


def _impute(g: nx.Graph, pos: dict) -> dict:
    pos = dict(pos)
    for _ in range(len(g)):
        missing = [v for v in g if v not in pos]
        if not missing:
            break
        for v in missing:
            known = [pos[u] for u in g[v] if u in pos]
            if known:
                pos[v] = (float(np.mean([p[0] for p in known])), float(np.mean([p[1] for p in known])))
    for v in g:          # isolated from every located node: use the global mean
        pos.setdefault(v, (float(np.mean([p[0] for p in pos.values()])), float(np.mean([p[1] for p in pos.values()]))))
    return pos


def load_comm_network(data_dir: str | Path, name: str) -> Topology:
    data_dir = Path(data_dir)
    if name in ZOO:
        g, pos = _read_zoo(data_dir / ZOO[name])
    else:
        g, pos = _read_sndlib(data_dir / SNDLIB[name])
    g = g.subgraph(max(nx.connected_components(g), key=len)).copy()
    pos = _impute(g, pos)
    nodes = sorted(g.nodes, key=str)
    index = {v: i for i, v in enumerate(nodes)}
    n = len(nodes)
    rows, cols, vals = [], [], []
    for u, v in g.edges:
        c = max(_haversine(pos[u], pos[v]) * MS_PER_KM, 0.01)    # 10 us floor for co-located nodes
        rows += [index[u], index[v]]; cols += [index[v], index[u]]; vals += [c, c]
    dist = shortest_path(csr_matrix((vals, (rows, cols)), shape=(n, n)), directed=False)
    degree = np.array([g.degree[v] for v in nodes])
    order = np.lexsort((np.arange(n), -degree))
    phases = np.full(n, 5.0 * np.pi / 4.0)
    n_prot, n_der = max(1, round(0.10 * n)), round(0.30 * n)
    phases[order[:n_prot]] = 0.0
    phases[order[n_prot:n_prot + n_der]] = np.pi / 3.0
    off = dist[~np.eye(n, dtype=bool)]
    return Topology(name=name, bus_ids=np.arange(n), bus_types=np.ones(n, int), active_demand=np.ones(n),
                    base_demand=np.ones(n), candidates=np.arange(n), distances=dist, service_phases=phases,
                    latency_target_ms=float(off.mean()))


def load_network(data_dir, name: str) -> Topology:
    if name in IEEE_TARGETS:
        return load_matpower_topology(Path(data_dir) / f"{name}.m", name, IEEE_TARGETS[name])
    return load_comm_network(data_dir, name)


def traffic_v2(topology: Topology, seed: int, intervals: int = 24) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = len(topology.bus_ids)
    level = topology.base_demand * rng.lognormal(0.0, 0.25, n)
    phase = topology.service_phases + rng.normal(0.0, 0.12, n)
    t = np.arange(intervals, dtype=float)[:, None]
    profile = 1.0 + 0.30 * np.sin(2.0 * np.pi * t / intervals + phase)
    lam = level[None, :] * profile
    eventful = np.flatnonzero(~np.isclose(topology.service_phases, 5.0 * np.pi / 4.0))
    starts = rng.integers(0, intervals, len(eventful))
    for i, s in zip(eventful, starts):
        lam[[s, (s + 1) % intervals], i] *= 1.5
    return lam
