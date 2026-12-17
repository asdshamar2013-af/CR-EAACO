"""v2 pilot runner: quantile deadlines, LP decoder, overload as constraint, traffic v2,
communication + IEEE networks, anytime metrics at several evaluation budgets."""
from __future__ import annotations

import argparse, csv, os, time, zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from .cr_model import CRInstance, CRProblem, evaluate, hv_scale
from .cr_search import archive_of, make, select_compromise
from .cr_topology import load_network, traffic_v2

CHECKPOINTS = (250, 500, 1000)
FIELDS = ["network", "algorithm", "K", "seed", "budget", "controllers", "feasible", "cv", "cw_latency_ms",
          "mean_latency_ms", "p95_latency_ms", "load_imbalance", "expected_unserved", "worst_unserved",
          "normal_deadline_ok", "protection_n1_ok", "hypervolume", "archive_size", "best_cw_latency_ms",
          "runtime_s"]


def instance(data_dir, net, k, seed):
    T = load_network(data_dir, net)
    return CRInstance(T, traffic_v2(T, 42 + 100 * k + seed + zlib.crc32(net.encode()) % 997), k, version=2)


def hypervolume(F):
    from pymoo.indicators.hv import HV
    F = np.asarray(F); F = F[np.all(F < 1.0, axis=1)]
    return float(HV(ref_point=np.ones(3))(F)) if len(F) else 0.0


def run_one(args):
    data_dir, net, k, seed, alg, budget = args
    inst = instance(data_dir, net, k, seed)
    plain = alg in ("CR-plain-decoder", "CR2-plain-decoder")
    P = CRProblem(inst, budget, criticality_aware=not plain)
    method = make({"CR-plain-decoder": "CR-EAACO"}.get(alg, alg))
    sseed = 42 + 100 * k + seed + 100_000 * (zlib.crc32(alg.encode()) % 1000 + 1)
    t0 = time.perf_counter()
    method.optimize(P, sseed)
    rt = time.perf_counter() - t0
    rows = []
    for cp in ([c for c in CHECKPOINTS if c <= budget] or [budget]):
        arch = archive_of(P, cp)
        if plain:
            arch = [evaluate(inst, e.placement, True) for e in arch]
            feas = [e for e in arch if e.cv <= 1e-12]
            arch = feas or arch
        sel = select_compromise(P, arch)
        feasible = sel.cv <= 1e-12
        F = np.stack([e.objectives for e in arch if e.cv <= 1e-12]) if feasible else np.zeros((0, 3))
        rows.append({
            "network": net, "algorithm": alg, "K": k, "seed": seed, "budget": cp,
            "controllers": ";".join(map(str, inst.topology.bus_ids[sel.placement])),
            "feasible": int(feasible), "cv": sel.cv, "cw_latency_ms": sel.cw_latency,
            "mean_latency_ms": sel.mean_latency, "p95_latency_ms": sel.p95_latency,
            "load_imbalance": sel.load_imbalance, "expected_unserved": sel.expected_unserved,
            "worst_unserved": sel.worst_unserved, "normal_deadline_ok": sel.normal_deadline_ok,
            "protection_n1_ok": sel.protection_n1_ok,
            "hypervolume": hypervolume(F / hv_scale(inst)) if len(F) else 0.0, "archive_size": len(arch),
            "best_cw_latency_ms": float(F[:, 0].min()) if len(F) else float("nan"),
            "runtime_s": rt * cp / budget,
        })
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default="data")
    ap.add_argument("--output", required=True)
    ap.add_argument("--networks", default="GEANT,HiberniaGlobal,Deltacom,case118,case300")
    ap.add_argument("--k", default="3,5,7")
    ap.add_argument("--seeds", default=",".join(map(str, range(10))))
    ap.add_argument("--algorithms", required=True)
    ap.add_argument("--budget", type=int, default=1000)
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    a = ap.parse_args()
    out = Path(a.output)
    done = set()
    if out.exists():
        with out.open() as f:
            done = {(r["network"], r["algorithm"], int(r["K"]), int(r["seed"])) for r in csv.DictReader(f)}
    jobs = [(a.data_dir, n, int(k), int(s), al, a.budget)
            for n in a.networks.split(",") for k in a.k.split(",") for s in a.seeds.split(",")
            for al in a.algorithms.split(",") if (n, al, int(k), int(s)) not in done]
    new = not out.exists()
    with out.open("a", newline="") as f, ProcessPoolExecutor(a.workers) as ex:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        t0 = time.time()
        for i, rows in enumerate(ex.map(run_one, jobs), 1):
            w.writerows(rows); f.flush()
            if i % 10 == 0:
                print(f"{i}/{len(jobs)} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
