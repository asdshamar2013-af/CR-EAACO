"""Pilot runner for the CR model (development seeds only)."""
from __future__ import annotations

import argparse, csv, os, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from .config import TrafficConfig
from .cr_model import CRInstance, CRProblem, hv_scale, CAPACITY_FACTOR
from .cr_search import archive_of, make, select_compromise
from .topology import load_matpower_topology
from .traffic import generate_traffic

LATENCY_TARGETS = {"case14": 15.0, "case39": 25.0, "case118": 31.2, "case300": 58.9}
ORDER = ["CR-EAACO", "LA-EAACO", "NSGA-II", "MOEA/D", "SMS-EMOA", "Random",
         "CR-no-heur", "CR-no-seeds", "CR-no-fswap", "CR-plain-decoder", "SA-RF"]
FIELDS = ["topology", "algorithm", "K", "seed", "controllers", "cw_latency_ms", "mean_latency_ms",
          "p95_latency_ms", "load_imbalance", "expected_unserved", "worst_unserved",
          "normal_deadline_ok", "protection_n1_ok", "hypervolume", "archive_size",
          "best_cw_latency_ms", "runtime_s", "evaluations"]


def instance(data_dir, topo, k, seed):
    T = load_matpower_topology(Path(data_dir) / f"{topo}.m", topo, LATENCY_TARGETS[topo])
    traffic = generate_traffic(T, 42 + 100 * k + seed, TrafficConfig(intervals=24, amplitude=0.30, phase_noise_sd=0.12))
    return CRInstance(T, traffic, k)


def hypervolume(F):
    from pymoo.indicators.hv import HV
    F = np.asarray(F)
    F = F[np.all(F < 1.0, axis=1)]
    return float(HV(ref_point=np.ones(3))(F)) if len(F) else 0.0


def run_one(args):
    data_dir, topo, k, seed, alg, budget = args
    inst = instance(data_dir, topo, k, seed)
    plain = alg == "CR-plain-decoder"
    P = CRProblem(inst, budget, criticality_aware=not plain)
    method = make("CR-EAACO" if plain else alg)
    sseed = 42 + 100 * k + seed + 100_000 * (ORDER.index(alg) + 1)
    rt, _ = method.optimize(P, sseed)
    arch = archive_of(P)
    sel = select_compromise(P, arch)
    if plain:   # report the plain-decoder solution under the true CR evaluation
        from .cr_model import evaluate
        sel = evaluate(inst, sel.placement, True)
        from .cr_model import evaluate as ev
        F = np.stack([ev(inst, e.placement, True).objectives for e in arch])
    else:
        F = np.stack([e.objectives for e in arch])
    hv = hypervolume(F / hv_scale(inst))
    return {
        "topology": topo, "algorithm": alg, "K": k, "seed": seed,
        "controllers": ";".join(map(str, inst.topology.bus_ids[sel.placement])),
        "cw_latency_ms": sel.cw_latency, "mean_latency_ms": sel.mean_latency,
        "p95_latency_ms": sel.p95_latency, "load_imbalance": sel.load_imbalance,
        "expected_unserved": sel.expected_unserved, "worst_unserved": sel.worst_unserved,
        "normal_deadline_ok": sel.normal_deadline_ok, "protection_n1_ok": sel.protection_n1_ok,
        "hypervolume": hv, "archive_size": len(arch),
        "best_cw_latency_ms": float(F[:, 0].min()), "runtime_s": rt, "evaluations": P.used,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default="data")
    ap.add_argument("--output", required=True)
    ap.add_argument("--topologies", default="case39,case118,case300")
    ap.add_argument("--k", default="3,5,7")
    ap.add_argument("--seeds", default="0,1,2,3,4,5,6,7,8,9")
    ap.add_argument("--algorithms", default=",".join(ORDER))
    ap.add_argument("--budget", type=int, default=500)
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    a = ap.parse_args()
    out = Path(a.output)
    done = set()
    if out.exists():
        with out.open() as f:
            done = {(r["topology"], r["algorithm"], int(r["K"]), int(r["seed"])) for r in csv.DictReader(f)}
    jobs = [(a.data_dir, t, int(k), int(s), al, a.budget)
            for t in a.topologies.split(",") for k in a.k.split(",") for s in a.seeds.split(",")
            for al in a.algorithms.split(",") if (t, al, int(k), int(s)) not in done]
    new = not out.exists()
    with out.open("a", newline="") as f, ProcessPoolExecutor(a.workers) as ex:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        t0 = time.time()
        for i, row in enumerate(ex.map(run_one, jobs, chunksize=2), 1):
            w.writerow(row); f.flush()
            if i % 25 == 0:
                print(f"{i}/{len(jobs)} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
