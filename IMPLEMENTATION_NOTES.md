# Implementation notes and evidence boundary

## Provenance

This package is the audited implementation used for every result in the manuscript. The proposed method was developed under the label `EAACO+++` and is reported as `LA-EAACO`.

Before the final analysis, the code was audited against the equations of the manuscript. All 2,880 blind runs (seeds 30-49) in `results/blind_runs_seeds30-49.csv` were produced by this implementation. Results from earlier development versions are not used anywhere in the manuscript.

## Capacity repair

`capacity_repair` is the reference loop implementation of the repair in Section 4.4 (Eqs. (8), (21)-(22)). `capacity_repair_fast` is a vectorized version that selects exactly the same moves, with the same lexicographic tie-breaking; `tests/test_repair_equivalence.py` checks this. The optimizer uses the fast version. Some blind runs were executed with the loop version and some with the fast version; quality results are identical either way.

## Runtime

The blind runs were executed as concurrent processes, so their `runtime_s` values are not used. Runtime in the manuscript comes from `results/timing_runs_seeds30-32.csv`, produced by one sequential process on an otherwise idle 2-core machine.

## Synthetic model limitation

Electrical branch reactance is used only as a positive, topology-preserving synthetic link-cost proxy and is scaled to a readable latency range. It is not a physical communication-delay measurement. The traffic profiles are generated, not measured. Results support comparative conclusions inside this experiment, not field-deployment guarantees.

## Randomness

All stochastic choices use NumPy's `default_rng`. The traffic seed of a topology-K-seed block is `42 + 100*K + seed` and is shared by all algorithms; each algorithm's search seed adds `100000 * (position in the canonical algorithm order + 1)`. Hypervolume uses a common Monte Carlo seed within each block.
