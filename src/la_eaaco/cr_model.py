"""Criticality- and failure-aware controller placement model (CR model).

The placement S (K candidate sites) is decoded deterministically into a primary
assignment a(i) and a pre-planned backup assignment b(i) != a(i). The decoder is
shared by every search algorithm, so algorithm comparisons isolate the search.

Service classes (fixed a priori, before any algorithm was run):
    0 protection   weight 4   deadline 0.50 * L_target
    1 DER control  weight 2   deadline 0.80 * L_target
    2 monitoring   weight 1   deadline 1.20 * L_target
Path costs are reactance-derived surrogates, so deadlines are relative to L_target
and are not IEC 61850 delivery times.

Objectives (all minimised):
    f1  criticality-weighted mean primary path cost            (ms)
    f2  load-imbalance index (mean over 24 intervals of std of controller loads)
    f3  expected criticality-weighted demand fraction left unserved after a single
        controller failure, when the failed controller's nodes move to their
        pre-planned backups under deadline and emergency-capacity limits.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .topology import Topology

CLASS_WEIGHTS = np.array([4.0, 2.0, 1.0])
CLASS_DEADLINES = np.array([0.50, 0.80, 1.20])
CLASS_QUANTILES = np.array([0.15, 0.30, 0.50])   # v2: deadlines as quantiles of pairwise path cost
CAPACITY_FACTOR = 1.03          # normal-operation load ceiling, as in LA-EAACO
EMERGENCY_FACTOR = 1.25         # post-failure ceiling over K-1 survivors, as in LA-EAACO
EPS = 1e-12


def service_classes(topology: Topology) -> np.ndarray:
    phase = topology.service_phases
    return np.where(np.isclose(phase, 0.0), 0, np.where(np.isclose(phase, np.pi / 3.0), 1, 2))


@dataclass
class CRInstance:
    topology: Topology
    traffic: np.ndarray            # (24, n)
    k: int
    version: int = 1               # 1 = first pilot; 2 = quantile deadlines, LP decoder, overload as constraint
    demand: np.ndarray = field(init=False)
    cls: np.ndarray = field(init=False)
    weight: np.ndarray = field(init=False)
    deadline: np.ndarray = field(init=False)
    wl: np.ndarray = field(init=False)   # w_i * lambda_i
    W: float = field(init=False)

    def __post_init__(self) -> None:
        self.demand = self.traffic.mean(axis=0)
        self.cls = service_classes(self.topology)
        self.weight = CLASS_WEIGHTS[self.cls]
        if self.version >= 2:
            d = self.topology.distances
            off = d[~np.eye(len(d), dtype=bool)]
            self.deadline = np.quantile(off, CLASS_QUANTILES)[self.cls]
        else:
            self.deadline = CLASS_DEADLINES[self.cls] * self.topology.latency_target_ms
        self.wl = self.weight * self.demand
        self.W = float(self.wl.sum())

    @property
    def ideal_load(self) -> float:
        return float(self.demand.sum()) / self.k


@dataclass
class CREvaluation:
    placement: np.ndarray
    primary: np.ndarray
    backup: np.ndarray             # -1 where no deadline- and capacity-feasible backup exists
    objectives: np.ndarray         # f1, f2, f3
    mean_latency: float
    p95_latency: float
    cw_latency: float
    load_imbalance: float
    expected_unserved: float
    worst_unserved: float
    normal_deadline_ok: float      # criticality-weighted share meeting deadline in normal operation
    protection_n1_ok: float        # share of protection demand served after every single failure
    cv: float = 0.0                # overload above the normal ceiling, as a fraction of total demand
    guidance_score: float = 0.0


def decode(inst: CRInstance, placement: np.ndarray, criticality_aware: bool = True) -> tuple[np.ndarray, np.ndarray]:
    """Primary (latency-first, criticality-aware repair) and backup (deadline+capacity) assignment.

    criticality_aware=False gives the plain decoder used in the ablation: nearest
    primary with LA-EAACO repair and nearest-other backup under capacity only.
    """
    placement = np.asarray(placement, dtype=int)
    d = inst.topology.distances[:, placement]
    n, k = d.shape
    lam = inst.demand
    w = inst.weight if criticality_aware else np.ones(n)
    D = inst.deadline if criticality_aware else np.full(n, np.inf)

    ceiling = CAPACITY_FACTOR * float(lam.sum()) / k
    if inst.version >= 2 and criticality_aware:
        a = _lp_primary(inst, d, ceiling)
    else:
        a = _greedy_primary(d, lam, w, D, ceiling)
    return a, _backup(inst, d, a, lam, w, D)


def _lp_primary(inst: CRInstance, d: np.ndarray, ceiling: float) -> np.ndarray:
    """Capacitated criticality-weighted assignment: LP relaxation (transportation
    problem, HiGHS), rounding to the largest fraction, overload repair by least cost
    increase per unit of moved demand, then improving single-node shifts."""
    from scipy.optimize import linprog
    from scipy.sparse import identity, kron
    n, k = d.shape
    lam = inst.demand
    cost = inst.wl[:, None] * d / inst.W
    A_eq = kron(identity(n), np.ones((1, k)), format="csr")
    A_ub = kron(np.ones((1, n)), identity(k), format="csr").multiply(np.repeat(lam, k)[None, :]).tocsr()
    res = linprog(cost.ravel(), A_ub=A_ub, b_ub=np.full(k, ceiling), A_eq=A_eq, b_eq=np.ones(n),
                  bounds=(0, 1), method="highs")
    a = np.argmax(res.x.reshape(n, k), axis=1) if res.x is not None else np.argmin(d, axis=1)
    loads = np.bincount(a, weights=lam, minlength=k).astype(float)
    for _ in range(4 * n):
        over = loads > ceiling + EPS
        if not over.any():
            break
        nodes = np.flatnonzero(over[a])
        delta = (cost[nodes, :] - cost[nodes, a[nodes]][:, None]) / (lam[nodes][:, None] + EPS)
        feas = loads[None, :] + lam[nodes][:, None] <= ceiling + EPS
        feas[np.arange(len(nodes)), a[nodes]] = False
        if not feas.any():
            break
        delta = np.where(feas, delta, np.inf)
        r, c = np.unravel_index(int(np.argmin(delta)), delta.shape)
        i = int(nodes[r])
        loads[a[i]] -= lam[i]; loads[c] += lam[i]; a[i] = c
    if (loads > ceiling + EPS).any():
        packed = _ffd_pack(cost, lam, ceiling)
        if packed is not None:
            a = packed
            loads = np.bincount(a, weights=lam, minlength=k).astype(float)
    a, loads = _improve(cost, lam, ceiling, a, loads)
    return a


def _ffd_pack(cost, lam, ceiling):
    """First-fit decreasing by demand; each node goes to the cheapest controller with room."""
    n, k = cost.shape
    a = np.empty(n, dtype=int)
    loads = np.zeros(k)
    for i in np.argsort(-lam, kind="stable"):
        room = np.flatnonzero(loads + lam[i] <= ceiling + EPS)
        if not room.size:
            return None
        j = int(room[np.argmin(cost[i, room])])
        a[i] = j; loads[j] += lam[i]
    return a


def _improve(cost, lam, ceiling, a, loads, max_passes: int = 50):
    """Improving single-node shifts, then pairwise swaps, under the ceiling."""
    n, k = cost.shape
    for _ in range(max_passes):
        moved = False
        while True:
            gain = cost[np.arange(n), a][:, None] - cost
            room = loads[None, :] + lam[:, None] <= ceiling + EPS
            gain = np.where(room, gain, 0.0)
            gain[np.arange(n), a] = 0.0
            i, j = np.unravel_index(int(np.argmax(gain)), gain.shape)
            if gain[i, j] <= 1e-15:
                break
            loads[a[i]] -= lam[i]; loads[j] += lam[i]; a[i] = j; moved = True
        # swaps: node i (at p) <-> node m (at q)
        cur = cost[np.arange(n), a]
        # swap_gain[i, m] = cur_i + cur_m - cost[i, a_m] - cost[m, a_i]
        swap_gain = cur[:, None] + cur[None, :] - cost[:, a] - cost[:, a].T
        dl = lam[:, None] - lam[None, :]            # load change at a_i's controller: -lam_i + lam_m
        ok_p = loads[a][:, None] - dl <= ceiling + EPS
        ok_q = loads[a][None, :] + dl <= ceiling + EPS
        valid = ok_p & ok_q & (a[:, None] != a[None, :])
        swap_gain = np.where(valid, swap_gain, 0.0)
        i, m = np.unravel_index(int(np.argmax(swap_gain)), swap_gain.shape)
        if swap_gain[i, m] > 1e-15:
            p_, q_ = a[i], a[m]
            loads[p_] += lam[m] - lam[i]; loads[q_] += lam[i] - lam[m]
            a[i], a[m] = q_, p_
            moved = True
        if not moved:
            break
    return a, loads


def _greedy_primary(d, lam, w, D, ceiling):
    n, k = d.shape
    # ---- primary: nearest, then repair overloads -----------------------------------
    a = np.argmin(d, axis=1)
    loads = np.bincount(a, weights=lam, minlength=k).astype(float)
    movable = np.ones(n, dtype=bool)
    idx = np.arange(n)
    while True:
        over = loads > ceiling + EPS
        if not over.any():
            break
        nodes = idx[movable & over[a]]
        if not nodes.size:
            break
        src = a[nodes]
        feas = loads[None, :] + lam[nodes][:, None] <= ceiling + EPS
        feas[np.arange(len(nodes)), src] = False
        if not feas.any():
            break
        delta = d[nodes, :] - d[nodes, src][:, None]
        # moves that newly break a deadline are taken only when nothing else is feasible
        newly_late = ((d[nodes, :] > D[nodes][:, None]) & (d[nodes, src] <= D[nodes])[:, None]).astype(float)
        ratio = w[nodes][:, None] * delta / (lam[nodes][:, None] + EPS)
        r, c = np.nonzero(feas)
        order = np.lexsort((c, nodes[r], delta[r, c], ratio[r, c], newly_late[r, c]))
        rr, cc = r[order[0]], c[order[0]]
        node = int(nodes[rr])
        loads[a[node]] -= lam[node]
        loads[cc] += lam[node]
        a[node] = cc
        movable[node] = False
    return a


def _backup(inst, d, a, lam, w, D):
    n, k = d.shape
    idx = np.arange(n)
    loads = np.bincount(a, weights=lam, minlength=k).astype(float)
    # ---- backup: per failure scenario, emergency capacity over survivors ----------
    b = np.full(n, -1, dtype=int)
    if k >= 2:
        emergency = EMERGENCY_FACTOR * float(lam.sum()) / (k - 1)
        extra = np.zeros((k, k))           # extra[c, j]: load moved to j when c fails
        order_nodes = np.lexsort((idx, -lam, -w))
        rank = np.argsort(d, axis=1, kind="stable")
        for i in order_nodes:
            c = a[i]
            for j in rank[i]:
                if j == c:
                    continue
                if d[i, j] > D[i]:
                    break                    # sorted by distance: nothing later is on time
                if loads[j] + extra[c, j] + lam[i] <= emergency + EPS:
                    b[i] = j
                    extra[c, j] += lam[i]
                    break
    return b


def evaluate(inst: CRInstance, placement: np.ndarray, criticality_aware: bool = True) -> CREvaluation:
    placement = np.sort(np.asarray(placement, dtype=int))
    a, b = decode(inst, placement, criticality_aware)
    d = inst.topology.distances[:, placement]
    n, k = d.shape
    prim = d[np.arange(n), a]
    loads_t = np.stack([inst.traffic[:, a == j].sum(axis=1) for j in range(k)], axis=1)
    lii = float(np.std(loads_t, axis=1).mean())
    ceiling = CAPACITY_FACTOR * float(inst.demand.sum()) / k
    mean_loads = np.bincount(a, weights=inst.demand, minlength=k)
    cv = float(np.maximum(0.0, mean_loads - ceiling).sum() / inst.demand.sum())
    cw = float((inst.wl * prim).sum() / inst.W)
    # unserved after failure: evaluated with the *true* criticality weights and deadlines,
    # whatever decoder produced the assignment
    on_time_backup = (b >= 0)
    if k >= 2:
        bd = np.where(on_time_backup, d[np.arange(n), np.maximum(b, 0)], np.inf)
        ok = on_time_backup & (bd <= inst.deadline + EPS)
    else:
        ok = np.zeros(n, dtype=bool)
    per_fail = np.array([inst.wl[(a == c) & ~ok].sum() for c in range(k)]) / inst.W
    exp_un = float(per_fail.mean())
    worst = float(per_fail.max())
    on_time = prim <= inst.deadline + EPS
    prot = inst.cls == 0
    prot_ok = float(inst.demand[prot & ok].sum() / max(inst.demand[prot].sum(), EPS))
    return CREvaluation(
        placement=placement, primary=a, backup=b,
        objectives=np.array([cw, lii, exp_un]),
        mean_latency=float(prim.mean()), p95_latency=float(np.percentile(prim, 95)),
        cw_latency=cw, load_imbalance=lii, expected_unserved=exp_un, worst_unserved=worst,
        normal_deadline_ok=float(inst.wl[on_time].sum() / inst.W), protection_n1_ok=prot_ok,
        cv=cv if inst.version >= 2 else 0.0,
    )


def hv_scale(inst: CRInstance) -> np.ndarray:
    """Fixed per-block normalisation shared by all methods; reference point is (1,1,1)."""
    return np.array([1.8 * inst.topology.latency_target_ms, 0.5 * float(inst.demand.sum()), 1.0])


class CRProblem:
    """Budgeted evaluator shared by every search method; records every evaluation."""

    def __init__(self, inst: CRInstance, budget: int, criticality_aware: bool = True,
                 guidance_weights=(0.40, 0.20, 0.30, 0.10)) -> None:
        self.inst = inst
        self.budget = budget
        self.criticality_aware = criticality_aware
        self.gw = np.asarray(guidance_weights, dtype=float)
        self.used = 0
        self.history: list[CREvaluation] = []
        self._cache: dict[tuple, CREvaluation] = {}

    @property
    def exhausted(self) -> bool:
        return self.used >= self.budget

    def guidance(self, ev: CREvaluation) -> float:
        lt = self.inst.topology.latency_target_ms
        z = np.array([ev.cw_latency / lt, ev.load_imbalance / (self.inst.ideal_load + EPS),
                      ev.expected_unserved * 4.0, ev.p95_latency / lt])
        return float(self.gw @ z) + 10.0 * ev.cv

    def __call__(self, placement) -> CREvaluation:
        if self.exhausted:
            raise RuntimeError("evaluation budget exhausted")
        key = tuple(sorted(int(x) for x in placement))
        if len(set(key)) != self.inst.k:
            raise ValueError("placement must contain K distinct sites")
        self.used += 1                     # every request is charged, cached or not
        ev = self._cache.get(key)
        if ev is None:
            ev = evaluate(self.inst, np.array(key), self.criticality_aware)
            ev.guidance_score = self.guidance(ev)
            self._cache[key] = ev
        self.history.append(ev)
        return ev
