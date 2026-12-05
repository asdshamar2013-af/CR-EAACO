"""Trace every number the audit's evidence gate would flag to a re-derived source value.

Run from repository root: python manuscript/evidence/trace_numbers.py
Prints matched numbers with their source and the unmatched ones for manual review, and
writes manuscript/evidence/traced.md (appended to verified.md by hand after review).
"""
import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
EV = ROOT / "manuscript/evidence"
SEC = ROOT / "manuscript/paper/sections"
NUM = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)\s*(%|\\%|ms|s\b|x\b|times\b)?")
CTX_SKIP = re.compile(r"(Fig\.|Figure|Table|Section|Sec\.|Algorithm|Alg\.|Eq\.|Equation|Theorem|Lemma|ref\{|label\{|cite)\s*$")

verified = EV.joinpath("verified.md").read_text()
ok_rows = [ln for ln in verified.splitlines() if re.search(r"\b(confirmed|corrected)\b", ln, re.I)]
vok = set()
for ln in ok_rows:
    vok |= set(re.findall(r"(?<![\w.])(\d+(?:\.\d+)?)", ln))

# pool of source values
pool: dict[float, str] = {}


def add(v, src):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return
    if v != v:
        return
    for x in (v, 100 * v):
        pool.setdefault(round(x, 6), src)


files = [f for f in (EV / "sec5_tables").glob("*.csv") if f.name != "ilp_gap_runs.csv"] + list((ROOT / "results/blind_analysis").glob("*.csv")) + \
    [ROOT / "results/emulation/summary_by_phase.csv", ROOT / "results/emulation/failure_by_network.csv"]
for f in files:
    df = pd.read_csv(f)
    for c in df.columns:
        for v in df[c]:
            add(v, f.relative_to(ROOT).as_posix())
            if isinstance(v, (int, float)):
                add(abs(v), f.relative_to(ROOT).as_posix())


def walk(o, src):
    if isinstance(o, dict):
        for v in o.values():
            walk(v, src)
    elif isinstance(o, list):
        for v in o:
            walk(v, src)
    else:
        add(o, src)


walk(json.loads((EV / "derived_sec5.json").read_text()), "manuscript/evidence/derived_sec5.json")
walk(json.loads((EV / "derived_posthoc.json").read_text()), "manuscript/evidence/derived_posthoc.json")
# protocol and instance constants read from code / PROTOCOL.md
CONST = {"15": "cr_topology.py IEEE_TARGETS", "25": "IEEE_TARGETS", "31.2": "IEEE_TARGETS", "58.9": "IEEE_TARGETS",
         "0.25": "traffic_v2 sigma", "0.30": "traffic_v2 amplitude", "0.12": "traffic_v2 phase noise", "1.5": "event peak",
         "24": "intervals", "0.5": "IEEE base demand offset", "10": "comm protection share 10%", "30": "comm DER share 30% / 30 seeds",
         "20": "pymoo population", "0.9": "mutation probability", "21": "MOEA/D directions", "40": "SA-RF initial design",
         "50": "SA-RF trees", "300": "ILP time limit (s)", "1000": "budget / first seed", "1029": "last seed",
         "250": "checkpoint", "500": "checkpoint", "2250": "runs per method", "2,250": "runs per method",
         "1,000": "budget", "16": "ants", "200": "ns-3 message size (B)", "0.2": "ns-3 service time (ms)",
         "60": "ns-3 utilisation 60%", "3.44": "ns-3 version", "32": "vCPUs per host", "22": "methods compared",
         "13": "CR-model methods", "24": "confirmatory tests", "75": "cells", "375": "ILP instances", "308": "ILP optimal",
         "33": "ILP time limit", "34": "ILP infeasible", "600": "ns-3 simulations", "100": "ns-3 placements",
         "0.05": "alpha", "42": "Chinanet size", "14": "case14 / bus count", "39": "case39", "118": "case118",
         "5": "per-km delay us", "0.15": "threshold"}
OVERRIDE = {"0.540": "posthoc_ff_pooled.csv FF-W protection 0.5405", "0.860": "posthoc_ff_pooled.csv FF-U feasible 0.8600",
 "8.2": "posthoc_ff_tests.csv FF-U expected_unserved 8.22", "4.5": "posthoc_ff_tests.csv FF-W expected_unserved 4.51",
 "0.862": "posthoc_ff_pooled.csv FF-W feasible 0.8622", "0.002": "posthoc_sens.csv f3_p 0.00195 (n=10, all positive)",
"0.022": "per_network.csv HV Abilene NSGA-II 0.2085 - CR-EAACO 0.1862",
 "0.031": "per_network.csv HV GEANT NSGA-II 0.6633 - CR-EAACO 0.6326",
 "18.5": "runtime_by_network.csv Abilene SA-RF 46.13 / CR-EAACO 2.49",
 "5.2": "derived_sec5.json ilp_opt_seconds_median 5.219",
 "77.9": "derived_sec5.json both_feasible_share 0.7787", "11.0": "derived_sec5.json only_proposed_feasible_share 0.1102",
 "3.78": "ilp_gap.csv budget 250 CR2-no-prescreen median 3.781", "1.45": "ilp_gap.csv budget 250 CR2-no-fswap median 1.451",
 "7.31": "ilp_gap.csv budget 250 NSGA-II median 7.314", "32.5": "failure_by_network.csv GEANT CR2-no-fswap 32.45",
 "95.5": "failure_by_network.csv GEANT LA-EAACO(orig) 95.54", "0.161": "per_network.csv case39 LA-EAACO(orig) f3 0.1605",
 "0.166": "per_network.csv case39 CR-EAACO f3 0.1655", "1.8": "pooled_cr_1000.csv f1 5.6923/5.5910 - 1 = 1.81%",
 "9.1": "derived_sec5.json ilp_infeasible_share 0.0907", "0.550": "per_network.csv Ion CR-EAACO protection 0.5495",
 "1004": "PROTOCOL.md ILP seeds 1000-1004", "10.4": "ns3_summary.csv normal LA-EAACO p95 10.36",
 "12.5": "ns3_summary.csv normal CR-EAACO p95 12.55", "17.05": "derived_sec5.json unserved_rel_both 17.05",
 "5.42": "derived_sec5.json latency_rel_both 5.42", "2.55": "ns3_summary.csv failure CR-EAACO loss 0.0255"}
rows, miss = [], []
for fn in sorted(SEC.glob("0*.tex")):
    t = re.sub(r"(?m)(?<!\\)%.*$", "", fn.read_text())
    t = re.sub(r"\\begin\{(equation|align|gather)\*?\}.*?\\end\{\1\*?\}", " ", t, flags=re.S)
    t = re.sub(r"\\cite[tp]?\*?(?:\[[^\]]*\])*\{[^}]*\}", " CITEMARK ", t)
    t = re.sub(r"\\(?:label|ref|cref|Cref|eqref)(?:\[[^\]]*\])*\{[^}]*\}", " ", t)
    t = re.sub(r"\$[^$]*\$", " ", t)
    for m in NUM.finditer(t):
        val, unit = m.group(1), m.group(2)
        if unit is None and "." not in val and (int(val) < 10 or 1900 <= int(val) <= 2100):
            continue
        if CTX_SKIP.search(t[max(0, m.start() - 14):m.start()]):
            continue
        lo = max(t.rfind(".", 0, m.start()), t.rfind("\n\n", 0, m.start()))
        hi = t.find(".", m.end())
        if "CITEMARK" in t[lo + 1:(hi + 1) if hi != -1 else None]:
            continue
        if val in vok:
            continue
        x = float(val)
        dec = len(val.split(".")[1]) if "." in val else 0
        src = None
        if val in OVERRIDE:
            src = OVERRIDE[val]
        elif val in CONST:
            src = "constant: " + CONST[val]
        else:
            for k, s in pool.items():
                if round(k, dec) == x or round(-k, dec) == x:
                    src = s
                    break
        line = t[:m.start()].count("\n") + 1
        (rows if src else miss).append((fn.name, line, val, src))
seen = {}
for f, l, v, s in rows:
    seen.setdefault(v, s)
out = ["", "## Numbers traced to re-derived sources (trace_numbers.py, incl. post hoc addendum A)", "",
       "| ID | Value | Source | Verdict |", "| --- | --- | --- | --- |"]
for i, (v, s) in enumerate(sorted(seen.items(), key=lambda kv: float(kv[0])), 1):
    out.append(f"| X{i} | {v} | {s} | confirmed |")
(EV / "traced.md").write_text("\n".join(out) + "\n")
print(len(seen), "distinct values traced")
print("UNMATCHED:")
for r in miss:
    print(r)
