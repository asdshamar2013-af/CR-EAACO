"""Run published-formulation methods (old objectives) and score their selected placement in the CR model."""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from .config import load_config
from .experiment import _algorithm, CANONICAL_ORDER
from .cr_pilot2 import instance
from .cr_model import evaluate

CFG = load_config("config.yaml")

def job(a):
    t, k, s, alg = a
    inst = instance("data", t, k, s)
    seed = 42 + 100 * k + s + 100_000 * (CANONICAL_ORDER.index(alg) + 1)
    r = _algorithm(alg, CFG).optimize(inst.topology, k, inst.traffic, seed, 1000)
    ev = evaluate(inst, r.placement, True)
    feas = ev.cv <= 1e-12
    return {"network": t, "K": k, "seed": s, "algorithm": alg + " (orig. objectives)",
            "cw_latency_ms": ev.cw_latency, "load_imbalance": ev.load_imbalance,
            "expected_unserved": ev.expected_unserved, "feasible": int(feas), "worst_unserved": ev.worst_unserved,
            "protection_n1_ok": ev.protection_n1_ok, "normal_deadline_ok": ev.normal_deadline_ok,
            "mean_latency_ms": ev.mean_latency, "p95_latency_ms": ev.p95_latency}

if __name__ == "__main__":
    jobs = [(t, k, s, a) for t in ["GEANT", "HiberniaGlobal", "Deltacom", "case118", "case300"] for k in [3, 5, 7] for s in range(5, 10)
            for a in ["LA-EAACO", "EAACO++", "HACA"]]
    with ProcessPoolExecutor(2) as ex:
        rows = list(ex.map(job, jobs, chunksize=4))
    with open(sys.argv[1], "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
