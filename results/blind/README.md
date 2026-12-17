Blind study (PROTOCOL.md), seeds 1000-1029, run 2026-11-02 on RunPod cpu3c-32-64 (2 + 2 pods after
deviation 1). Merged from branches r/blind-s0 and r/blind-s1 (per-shard progress files in s0/, s1/).
- cr_runs.csv          29,250 runs x 3 budgets (250/500/1000) — 13 methods on the CR model
- published_runs.csv   20,250 runs — 9 published methods with original objectives, re-scored in CR
- ilp.csv              375 ILP references (seeds 1000-1004): 308 optimal, 33 time limit, 34 infeasible
Compute: 6.59 pod-hours x USD 0.96 = about USD 7.50 (cap USD 16).
Confirmatory analysis: results/blind_analysis/ (python -m la_eaaco.cr_confirm ...)
