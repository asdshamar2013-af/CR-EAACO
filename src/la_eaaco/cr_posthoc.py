"""Post hoc experiments (PROTOCOL.md, addendum A, fixed 2026-11-02 before any run).

ff    Failure-foresight-type formulations searched with the CR-EAACO search (CR2-no-fswap)
      and re-scored in the true CR model:
        FF-W  all switch weights 1, per-class deadlines kept   (weight-blind planned backup)
        FF-U  all switch weights 1, one deadline (0.30 quantile) for every switch (class-blind)
      All 75 cells, blind seeds 1000-1029, budget 1000.
sens  One-at-a-time model settings; CR-EAACO searched and scored in the varied model.
      Networks case118, case300, GEANT, Deltacom, Ion, Chinanet; K = 3, 5, 7; seeds 1000-1009.

The frozen code paths are not modified: model constants are set per job on the cr_model
module (each job starts by setting every constant), and instance weights/deadlines are
overridden after construction.

python -m la_eaaco.cr_posthoc --out-dir results/posthoc [--kinds ff,sens] [--shard i/N] [--smoke]
"""
from __future__ import annotations

import argparse
import csv
import os
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

SEEDS = list(range(1000, 1030))
SENS_SEEDS = list(range(1000, 1010))
SENS_NETS = ["case118", "case300", "GEANT", "Deltacom", "Ion", "Chinanet"]
SENS_K = [3, 5, 7]
BASE = {"weights": (4.0, 2.0, 1.0), "quantiles": (0.15, 0.30, 0.50), "rho_n": 1.03, "rho_e": 1.25}
SETTINGS = {
    "W-low": {"weights": (2.0, 1.5, 1.0)},
    "W-high": {"weights": (8.0, 4.0, 1.0)},
    "Q-tight": {"quantiles": (0.10, 0.20, 0.40)},
    "Q-loose": {"quantiles": (0.20, 0.40, 0.60)},
    "Rn-1.10": {"rho_n": 1.10},
    "Re-1.10": {"rho_e": 1.10},
    "Re-1.50": {"rho_e": 1.50},
}
FF = {"FF-W": "weight-blind", "FF-U": "class-blind"}
BUDGET = 1000
FIELDS = ["kind", "setting", "network", "K", "seed", "controllers", "feasible", "cv", "cw_latency_ms",
          "load_imbalance", "expected_unserved", "worst_unserved", "protection_n1_ok", "normal_deadline_ok",
          "hypervolume", "best_cw_latency_ms", "runtime_s"]


def configure(setting: dict):
    """Set model constants for this job and return the full parameter set."""
    from . import cr_model
    p = dict(BASE, **setting)
    cr_model.CAPACITY_FACTOR = p["rho_n"]
    cr_model.EMERGENCY_FACTOR = p["rho_e"]
    return p


def make_instance(net, k, seed, p, ff=None):
    from .cr_pilot2 import instance
    inst = instance("data", net, k, seed)
    off = inst.topology.distances[~np.eye(len(inst.topology.distances), dtype=bool)]
    if ff is None:
        inst.weight = np.asarray(p["weights"])[inst.cls]
        inst.deadline = np.quantile(off, p["quantiles"])[inst.cls]
    elif ff == "FF-W":
        inst.weight = np.ones(len(inst.cls))
        inst.deadline = np.quantile(off, p["quantiles"])[inst.cls]
    elif ff == "FF-U":
        inst.weight = np.ones(len(inst.cls))
        inst.deadline = np.full(len(inst.cls), np.quantile(off, p["quantiles"][1]))
    inst.wl = inst.weight * inst.demand
    inst.W = float(inst.wl.sum())
    return inst


def job(args):
    kind, setting, net, k, seed, budget = args
    from .cr_model import CRProblem, evaluate, hv_scale
    from .cr_pilot2 import hypervolume
    from .cr_search import archive_of, make, select_compromise
    p = configure(SETTINGS.get(setting, {}))
    true = make_instance(net, k, seed, p)                     # model in which results are scored
    search_inst = make_instance(net, k, seed, p, ff=setting if kind == "ff" else None)
    P = CRProblem(search_inst, budget)
    sseed = 42 + 100 * k + seed + 100_000 * (zlib.crc32(f"{kind}:{setting}".encode()) % 1000 + 1)
    t0 = time.perf_counter()
    make("CR2-no-fswap").optimize(P, sseed)
    rt = time.perf_counter() - t0
    arch = archive_of(P)
    sel = select_compromise(P, arch)                           # each formulation selects by its own objectives
    sel_t = evaluate(true, sel.placement, True)
    arch_t = [evaluate(true, e.placement, True) for e in arch]
    feas = [e for e in arch_t if e.cv <= 1e-12]
    F = np.stack([e.objectives for e in feas]) if (feas and sel_t.cv <= 1e-12) else np.zeros((0, 3))
    return {"kind": kind, "setting": setting, "network": net, "K": k, "seed": seed,
            "controllers": ";".join(map(str, true.topology.bus_ids[sel_t.placement])),
            "feasible": int(sel_t.cv <= 1e-12), "cv": sel_t.cv, "cw_latency_ms": sel_t.cw_latency,
            "load_imbalance": sel_t.load_imbalance, "expected_unserved": sel_t.expected_unserved,
            "worst_unserved": sel_t.worst_unserved, "protection_n1_ok": sel_t.protection_n1_ok,
            "normal_deadline_ok": sel_t.normal_deadline_ok,
            "hypervolume": hypervolume(F / hv_scale(true)) if len(F) else 0.0,
            "best_cw_latency_ms": float(F[:, 0].min()) if len(F) else float("nan"), "runtime_s": rt}


def rescore(placements_csv, out_csv):
    """Re-score LA-EAACO (original objectives) placements of the blind study in every sensitivity setting."""
    import pandas as pd
    from .cr_model import evaluate
    pub = pd.read_csv(placements_csv)
    pub = pub[(pub.algorithm == "LA-EAACO") & pub.network.isin(SENS_NETS) & pub.K.isin(SENS_K) & pub.seed.isin(SENS_SEEDS)]
    rows = []
    for setting in ["base"] + list(SETTINGS):
        p = configure(SETTINGS.get(setting, {}))
        for r in pub.itertuples():
            inst = make_instance(r.network, r.K, r.seed, p)
            idx = {int(b): i for i, b in enumerate(inst.topology.bus_ids)}
            ev = evaluate(inst, np.array([idx[int(x)] for x in str(r.controllers).split(";")]), True)
            rows.append({"setting": setting, "network": r.network, "K": r.K, "seed": r.seed,
                         "feasible": int(ev.cv <= 1e-12), "cw_latency_ms": ev.cw_latency,
                         "load_imbalance": ev.load_imbalance, "expected_unserved": ev.expected_unserved,
                         "protection_n1_ok": ev.protection_n1_ok})
    configure({})
    pd.DataFrame(rows).to_csv(out_csv, index=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="results/posthoc")
    ap.add_argument("--kinds", default="ff,sens")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    from .cr_topology import load_network
    jobs = []
    kinds = a.kinds.split(",")
    nets = ["case14", "case39", "case118", "case300", "Abilene", "GEANT", "HiberniaGlobal", "Deltacom", "Ion", "Chinanet"]
    budget = 60 if a.smoke else BUDGET
    if "ff" in kinds:
        for net in nets:
            m = len(load_network("data", net).candidates)
            for k in range(2, 10):
                if k >= m:
                    continue
                for s in (SEEDS[:1] if a.smoke else SEEDS):
                    for ff in FF:
                        jobs.append(("ff", ff, net, k, s, budget))
    if "sens" in kinds:
        for setting in SETTINGS:
            for net in SENS_NETS:
                for k in SENS_K:
                    for s in (SENS_SEEDS[:1] if a.smoke else SENS_SEEDS):
                        jobs.append(("sens", setting, net, k, s, budget))
    if a.smoke:
        jobs = jobs[::25]
    i, n = map(int, a.shard.split("/"))
    jobs = jobs[i::n]
    path = out / "posthoc_runs.csv"
    done = set()
    if path.exists():
        import pandas as pd
        d = pd.read_csv(path)
        done = {(r.kind, r.setting, r.network, int(r.K), int(r.seed)) for r in d.itertuples()}
    todo = [j for j in jobs if j[:5] not in done]
    new = not path.exists()
    with open(path, "a", newline="") as fh, ProcessPoolExecutor(a.workers) as ex:
        w = csv.DictWriter(fh, FIELDS)
        if new:
            w.writeheader()
        futs = [ex.submit(job, j) for j in todo]
        for c, f in enumerate(as_completed(futs), 1):
            w.writerow(f.result()); fh.flush()
            if c % 50 == 0 or c == len(futs):
                (out / "progress.txt").write_text(f"{len(done) + c}/{len(jobs)}\n")
    print(f"done {len(jobs)} jobs")


if __name__ == "__main__":
    main()
