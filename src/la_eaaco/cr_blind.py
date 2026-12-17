"""Frozen blind study for the CR model (see PROTOCOL.md). Do not change after freezing.

Job kinds
  cr   one search method on the CR model; rows at 250 / 500 / 1000 evaluations
  pub  one published method with its ORIGINAL objectives (1000 evaluations); its selected
       placement and its whole archive are re-scored in the CR model
  ilp  exact references on the first five blind seeds (ILP-1 f1 optimum, ILP-2 f3 bound)

Usage: python -m la_eaaco.cr_blind --out-dir results/blind [--kinds cr,pub,ilp] [--smoke]
Resumable: rows already present in the output CSVs are skipped.
"""
from __future__ import annotations

import argparse, csv, os, random, time, traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

NETWORKS = ["case14", "case39", "case118", "case300",
            "Abilene", "GEANT", "Chinanet", "HiberniaGlobal", "Deltacom", "Ion"]
K_VALUES = [2, 3, 4, 5, 6, 7, 8, 9]
BLIND_SEEDS = list(range(1000, 1030))
ILP_SEEDS = BLIND_SEEDS[:5]
CR_METHODS = ["CR2", "CR-EAACO", "LA-EAACO", "NSGA-II", "MOEA/D", "SMS-EMOA", "SA-RF", "Random",
              "CR2-plain-decoder", "CR2-no-prescreen", "CR2-no-fswap", "CR2-no-heur", "CR2-no-seeds"]
PUB_METHODS = ["Standard-ACO", "ACO-CP", "HACA", "IACO-LB", "PSO-CPP", "EAACO", "EAACO+", "EAACO++", "LA-EAACO"]
BUDGET = 1000
PUB_FIELDS = ["network", "algorithm", "K", "seed", "controllers", "feasible", "cv", "cw_latency_ms",
              "mean_latency_ms", "p95_latency_ms", "load_imbalance", "expected_unserved", "worst_unserved",
              "normal_deadline_ok", "protection_n1_ok", "hypervolume", "archive_size", "runtime_s"]
ILP_FIELDS = ["network", "K", "seed", "f1_opt", "f1_status", "f1_seconds", "f3_lb", "f3_status"]


def valid_k(net: str, k: int) -> bool:
    from .cr_topology import load_network
    return k < len(load_network("data", net).candidates)


def cr_job(a):
    from .cr_pilot2 import run_one
    net, k, seed, alg, budget = a
    return "cr", run_one(("data", net, k, seed, alg, budget))


def pub_job(a):
    from .config import load_config
    from .experiment import CANONICAL_ORDER, _algorithm
    from .cr_model import evaluate, hv_scale
    from .cr_pilot2 import hypervolume, instance
    from .cr_search import nondominated
    net, k, seed, alg, budget = a
    cfg = load_config("config.yaml")
    inst = instance("data", net, k, seed)
    sseed = 42 + 100 * k + seed + 100_000 * (CANONICAL_ORDER.index(alg) + 1)
    t0 = time.perf_counter()
    r = _algorithm(alg, cfg).optimize(inst.topology, k, inst.traffic, sseed, budget)
    rt = time.perf_counter() - t0
    sel = evaluate(inst, r.placement, True)
    evs = [evaluate(inst, e.placement, True) for e in r.archive]
    F = np.stack([e.objectives for e in evs if e.cv <= 1e-12]) if any(e.cv <= 1e-12 for e in evs) else np.zeros((0, 3))
    if len(F):
        F = F[nondominated(F)]
    return "pub", [{
        "network": net, "algorithm": alg, "K": k, "seed": seed,
        "controllers": ";".join(map(str, inst.topology.bus_ids[sel.placement])),
        "feasible": int(sel.cv <= 1e-12), "cv": sel.cv, "cw_latency_ms": sel.cw_latency,
        "mean_latency_ms": sel.mean_latency, "p95_latency_ms": sel.p95_latency,
        "load_imbalance": sel.load_imbalance, "expected_unserved": sel.expected_unserved,
        "worst_unserved": sel.worst_unserved, "normal_deadline_ok": sel.normal_deadline_ok,
        "protection_n1_ok": sel.protection_n1_ok,
        "hypervolume": hypervolume(F / hv_scale(inst)) if len(F) else 0.0,
        "archive_size": len(evs), "runtime_s": rt}]


def ilp_job(a):
    from .cr_ilp import ilp_f1, ilp_f3_bound
    from .cr_pilot2 import instance
    net, k, seed, limit = a
    inst = instance("data", net, k, seed)
    r1 = ilp_f1(inst, limit)
    r3 = ilp_f3_bound(inst, 120)
    return "ilp", [{"network": net, "K": k, "seed": seed, "f1_opt": r1["objective"], "f1_status": r1["status"],
                    "f1_seconds": r1["seconds"], "f3_lb": r3["f3_lower_bound"], "f3_status": r3["status"]}]


def _done(path: Path, key_fields):
    if not path.exists():
        return set()
    with path.open() as f:
        return {tuple(r[x] for x in key_fields) for r in csv.DictReader(f)}


def main():
    from .cr_pilot2 import FIELDS as CR_FIELDS
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="results/blind")
    ap.add_argument("--kinds", default="cr,pub,ilp")
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    ap.add_argument("--ilp-limit", type=float, default=300.0)
    ap.add_argument("--smoke", action="store_true", help="2 networks, K=3, 1 seed, 60 evaluations")
    ap.add_argument("--shard", default="0/1", help="i/N: run every N-th job of the shuffled full list")
    a = ap.parse_args()
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    nets, ks, seeds, budget, ilp_seeds = NETWORKS, K_VALUES, BLIND_SEEDS, BUDGET, ILP_SEEDS
    if a.smoke:
        nets, ks, seeds, budget, ilp_seeds = ["GEANT", "Chinanet"], [3], [BLIND_SEEDS[0]], 60, [BLIND_SEEDS[0]]
    cells = [(n, k) for n in nets for k in ks if valid_k(n, k)]
    files = {"cr": (out / "cr_runs.csv", CR_FIELDS, ["network", "algorithm", "K", "seed"]),
             "pub": (out / "published_runs.csv", PUB_FIELDS, ["network", "algorithm", "K", "seed"]),
             "ilp": (out / "ilp.csv", ILP_FIELDS, ["network", "K", "seed"])}
    done = {kind: _done(p, keys) for kind, (p, _, keys) in files.items()}
    kinds = a.kinds.split(",")
    full = []
    if "ilp" in kinds:
        full += [(ilp_job, (n, k, s, a.ilp_limit)) for n, k in cells for s in ilp_seeds]
    if "cr" in kinds:
        full += [(cr_job, (n, k, s, m, budget)) for n, k in cells for s in seeds for m in CR_METHODS]
    if "pub" in kinds:
        full += [(pub_job, (n, k, s, m, budget)) for n, k in cells for s in seeds for m in PUB_METHODS]
    random.Random(20261102).shuffle(full)        # spread slow jobs; order does not affect results
    si, sn = map(int, a.shard.split("/"))
    full = full[si::sn]                           # partition fixed before skipping finished jobs

    def pending(fn, arg):
        if fn is ilp_job:
            return (arg[0], str(arg[1]), str(arg[2])) not in done["ilp"]
        key = (arg[0], arg[3], str(arg[1]), str(arg[2]))
        return key not in done["cr" if fn is cr_job else "pub"]

    jobs = [(fn, arg) for fn, arg in full if pending(fn, arg)]
    print(f"{len(cells)} cells, shard {a.shard}: {len(full)} jobs, {len(jobs)} still to run", flush=True)
    handles, writers = {}, {}
    for kind, (p, fields, _) in files.items():
        new = not p.exists()
        handles[kind] = p.open("a", newline="")
        writers[kind] = csv.DictWriter(handles[kind], fields)
        if new:
            writers[kind].writeheader()
    errors = out / "errors.log"
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as ex:
        futs = {ex.submit(fn, arg): arg for fn, arg in jobs}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                kind, rows = fut.result()
                writers[kind].writerows(rows); handles[kind].flush()
            except Exception:
                with errors.open("a") as f:
                    f.write(f"{futs[fut]}\n{traceback.format_exc()}\n")
            if i % 200 == 0 or i == len(jobs):
                el = time.time() - t0
                print(f"{i}/{len(jobs)} {el/3600:.2f} h, ETA {(len(jobs)-i)*el/i/3600:.2f} h", flush=True)
                (out / "progress.txt").write_text(f"{i}/{len(jobs)} elapsed_h={el/3600:.3f}\n")
    for h in handles.values():
        h.close()


if __name__ == "__main__":
    main()
