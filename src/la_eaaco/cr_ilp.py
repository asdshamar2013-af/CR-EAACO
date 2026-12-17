"""Exact reference optima for the CR model (HiGHS through scipy.optimize.milp).

ILP-1 (f1 optimum): capacitated, criticality-weighted K-median
    min  sum_ij w_i lam_i d_ij y_ij / W
    s.t. sum_j y_ij = 1,  y_ij <= x_j,  sum_j x_j = K,  sum_i lam_i y_ij <= C x_j
This is a lower bound on f1 for every (placement, assignment) pair that respects the
normal-operation ceiling C, so the gap of each method's best archived f1 measures how
far the search plus decoder is from the true optimum.

ILP-2 (f3 bound): maximise criticality-weighted demand covered by >= 2 opened sites
within its deadline, ignoring capacity. A node with fewer than two on-time sites
cannot have both an on-time primary and an on-time backup, so (1 - covered/W)/K is a
lower bound on f3 over all placements in which every node keeps an on-time primary
whenever one exists (the regime the decoder enforces; checked empirically).
"""
from __future__ import annotations

import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, csr_matrix, hstack, vstack, identity

from .cr_model import CAPACITY_FACTOR, CRInstance


def ilp_f1(inst: CRInstance, time_limit: float = 300.0):
    cand = inst.topology.candidates
    d = inst.topology.distances[:, cand]
    n, m = d.shape
    lam = inst.demand
    C = CAPACITY_FACTOR * float(lam.sum()) / inst.k
    nx, ny = m, n * m
    cost = np.concatenate([np.zeros(nx), (inst.wl[:, None] * d / inst.W).ravel()])
    rows = []
    # sum_j y_ij = 1
    A1 = hstack([csr_matrix((n, nx)), csr_matrix(np.kron(np.eye(n), np.ones((1, m))))])
    rows.append(LinearConstraint(A1, 1, 1))
    # y_ij - x_j <= 0
    Ix = csr_matrix(np.tile(np.eye(m), (n, 1)))
    A2 = hstack([-Ix, identity(ny, format="csr")])
    rows.append(LinearConstraint(A2, -np.inf, 0))
    # sum x = K
    rows.append(LinearConstraint(np.concatenate([np.ones(nx), np.zeros(ny)])[None, :], inst.k, inst.k))
    # sum_i lam_i y_ij - C x_j <= 0
    Y = coo_matrix((np.repeat(lam, m), (np.tile(np.arange(m), n), np.arange(ny))), shape=(m, ny))
    A4 = hstack([-C * identity(m, format="csr"), Y.tocsr()])
    rows.append(LinearConstraint(A4, -np.inf, 0))
    t0 = time.perf_counter()
    res = milp(cost, constraints=rows, integrality=np.ones(nx + ny), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "mip_rel_gap": 1e-6, "disp": False})
    return {"status": res.status, "message": res.message, "objective": float(res.fun) if res.x is not None else np.nan,
            "bound": float(getattr(res, "mip_dual_bound", np.nan) or np.nan),
            "seconds": time.perf_counter() - t0,
            "sites": inst.topology.bus_ids[cand[np.flatnonzero(res.x[:nx] > 0.5)]].tolist() if res.x is not None else []}


def ilp_f3_bound(inst: CRInstance, time_limit: float = 120.0):
    cand = inst.topology.candidates
    cover = (inst.topology.distances[:, cand] <= inst.deadline[:, None]).astype(float)
    n, m = cover.shape
    # vars x_j (m), z_i (n) in {0,1}: z_i <= 0.5 * sum_j cover_ij x_j  (z_i=1 needs >= 2 sites)
    cost = np.concatenate([np.zeros(m), -inst.wl / inst.W])
    A = hstack([-0.5 * csr_matrix(cover), identity(n, format="csr")])
    cons = [LinearConstraint(A, -np.inf, 0),
            LinearConstraint(np.concatenate([np.ones(m), np.zeros(n)])[None, :], inst.k, inst.k)]
    t0 = time.perf_counter()
    res = milp(cost, constraints=cons, integrality=np.ones(m + n), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "disp": False})
    covered = -float(res.fun)
    # under any single failure only the failed controller's nodes move; the bound on the
    # expected unserved fraction is (uncovered weighted demand) / K
    return {"status": res.status, "f3_lower_bound": (1.0 - covered) / inst.k, "seconds": time.perf_counter() - t0}
