# CR-EAACO blind study — frozen protocol

Frozen on 2026-11-02, before any blind seed was run. Nothing below may change after the
blind run starts; any later analysis that departs from it is reported as exploratory.

## Model (version 2, `cr_model.py`, `cr_topology.py`)
- Service classes: protection (weight 4), DER control (2), monitoring (1). IEEE cases: classes of
  the published study (reference bus and highest-degree fifth of PV buses = protection, other PV =
  DER, PQ = monitoring). Communication networks: highest-degree 10% = protection, next 30% = DER.
- Deadlines: 0.15 / 0.30 / 0.50 quantiles of the network's pairwise path costs (fixed 2026-11-01).
- Traffic v2: per-seed lognormal node level (sigma 0.25), 24-interval sinusoid (amplitude 0.30,
  phase noise 0.12), one 2-interval x1.5 event peak per protection and DER node.
- Normal ceiling 1.03 x mean load; emergency ceiling 1.25 x total / (K-1).
- Decoder: LP relaxation (HiGHS) -> rounding -> overload repair -> first-fit-decreasing fallback ->
  shift/swap improvement; backups by criticality order under deadline and emergency capacity.
- Objectives: f1 criticality-weighted latency, f2 load-imbalance index, f3 expected
  criticality-weighted unserved demand after one controller failure. Overload = constraint violation.

## Networks
IEEE case14, case39, case118, case300 (MATPOWER, reactance-derived, as published);
Topology Zoo Abilene, HiberniaGlobal, Deltacom, Ion, Chinanet (great-circle x 0.005 ms/km);
SNDlib GEANT (22 nodes, 36 links). Chinanet replaces "NetworkCo" of draft 1.7, which matches no
public dataset; it is the Zoo network closest to 42 nodes / 71 links (|dV| + |dE| = 5).
Checksums: `data/SHA256SUMS_v2`.

## Design
- K = 2..9 (only K < number of candidate sites): 75 network-K cells.
- Blind seeds 1000-1029 (30), never used before. Development used seeds 0-9 only.
- Budget 1,000 true evaluations; anytime results at 250 / 500 / 1,000.
- CR-model methods (13): CR2 (proposed), CR-EAACO (v1 search), LA-EAACO search, NSGA-II, MOEA/D,
  SMS-EMOA, SA-RF, Random, CR2-plain-decoder, CR2-no-prescreen, CR2-no-fswap, CR2-no-heur,
  CR2-no-seeds.
- Published methods with their original objectives (9), re-scored in the CR model: Standard-ACO,
  ACO-CP, HACA, IACO-LB, PSO-CPP, EAACO, EAACO+, EAACO++, LA-EAACO.
- Exact references on seeds 1000-1004: ILP-1 (f1 optimum, 300 s limit), ILP-2 (f3 double-coverage bound).

## Confirmatory analysis (fixed in advance)
- Primary comparisons: CR2 vs each of NSGA-II, MOEA/D, SMS-EMOA, SA-RF, LA-EAACO search, and vs
  LA-EAACO with its published objectives; measures hypervolume (feasible archive, reference (1,1,1)),
  expected unserved f3, criticality-weighted latency f1, load imbalance f2; at 1,000 evaluations.
  = 6 x 4 = 24 tests.
- Unit of inference: seed. Per seed, the relative difference is averaged over the 75 cells
  (positive favours CR2); two-sided Wilcoxon signed-rank over the 30 seeds; Holm correction over
  the 24 tests; alpha 0.05. Effect size: rank-biserial correlation; cell wins reported.
- Secondary (descriptive): 250/500 budgets, ablations, protection survival, feasibility rate,
  per-network results, Friedman ranks across all methods, optimality gaps to ILP-1, runtime.
- A run whose selected solution is infeasible has hypervolume 0 and is reported in the feasibility rate.

## Execution
Two RunPod CPU pods (cpu3c-32-64, secure cloud, USD 0.96/h), shards 0/2 and 1/2, hard stop 8 h each
(cap USD 16). Results are force-pushed every 10 minutes to branches `r/blind-s0` and `r/blind-s1`.

## Deviations during the blind run
1. 2026-11-02 ~13:10 UTC. SA-RF never terminated on the three case14 cells (K = 2, 3, 4), where the
   number of distinct placements (5-10) is below its 40-point initial design; the 90 affected jobs
   blocked workers and slowed both pods. Fix: the initial design is capped at C(m, K), and once
   every placement has been evaluated the remaining budget is spent without refitting the forest.
   No completed run is affected (the 90 jobs had produced no rows). Both pods were replaced by
   new pods running the fixed code; they resume from the pushed results.

## Addendum A — post hoc experiments (fixed 2026-11-02, before any run; exploratory, not confirmatory)
Motivation: pre-submission review. These analyses are labelled post hoc in the paper.
A1. Failure-foresight-type formulations (`cr_posthoc.py --kinds ff`). Search: CR-EAACO (CR2-no-fswap),
    budget 1,000, all 75 cells, seeds 1000-1029. FF-W: all switch weights 1, per-class deadlines kept.
    FF-U: all weights 1, one deadline (0.30 quantile of pairwise path cost) for every switch.
    Each selects its compromise by its own objectives; selection and archive are re-scored in the
    true CR model. Comparison: CR-EAACO (blind-study runs) vs FF-W and FF-U on f3, protection
    survival, hypervolume, f1, f2; Wilcoxon over 30 seed blocks, Holm over these 10 tests.
A2. Model sensitivity (`--kinds sens`), one setting changed at a time from (weights 4/2/1, quantiles
    0.15/0.30/0.50, rho_n 1.03, rho_e 1.25): W-low 2/1.5/1, W-high 8/4/1, Q-tight 0.10/0.20/0.40,
    Q-loose 0.20/0.40/0.60, Rn-1.10, Re-1.10, Re-1.50. Networks case118, case300, GEANT, Deltacom, Ion,
    Chinanet; K = 3, 5, 7; seeds 1000-1009. CR-EAACO searched and scored in the varied model; LA-EAACO
    (original objectives) placements from the blind study re-scored in the same model. Measure: mean
    relative f3 difference and protection survival per setting; Wilcoxon over 10 seed blocks (descriptive).
Compute: one RunPod CPU pod cpu3c-32-64 (USD 0.96/h), hard stop 1.5 h.
