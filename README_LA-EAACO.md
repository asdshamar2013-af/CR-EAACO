# LA-EAACO complete Python implementation

This package implements the full computational workflow described in the paper:

> **LA-EAACO: Latency-First, Load-Constrained Multi-Objective Ant Colony Optimization for Controller Placement in Software-Defined Smart Grids**

It contains the proposed LA-EAACO optimizer, the eight comparison algorithms, MATPOWER case118 and case300 loaders, the synthetic 24-interval traffic model, all reported objectives and evaluation measures, the complete blind-test experiment matrix, seed-blocked statistical analysis, and figure generation.

## Contents

- `src/la_eaaco/algorithm.py`: LA-EAACO Algorithm 1, including three pheromone trails, two deterministic seeds, capacity repair, local search, adaptive evaporation, bounded pheromones, periodic Pareto reinforcement, stagnation recovery, and final weighted compromise selection.
- `src/la_eaaco/baselines.py`: common-budget reconstructions of Standard-ACO, ACO-CP, HACA, IACO-LB, PSO-CPP, EAACO, EAACO+, and EAACO++.
- `src/la_eaaco/topology.py`: MATPOWER parsing, PV/reference candidate selection, reactance-derived synthetic communication graph, and all-pairs shortest paths.
- `src/la_eaaco/traffic.py`: deterministic service classes and seed-dependent 24-interval traffic generation.
- `src/la_eaaco/objectives.py`: mean and P95 latency, load imbalance, backup latency, latency-first repair, strict N-1 resilience, and Monte Carlo hypervolume.
- `src/la_eaaco/analysis.py`: integrity checks, means, standard deviations, 95% t intervals, seed-blocked Wilcoxon tests, rank-biserial effects, and Holm correction over 48 comparisons.
- `src/la_eaaco/plotting.py`: publication-resolution objective plots.
- `config.yaml`: the frozen paper parameters and experiment design.
- `data/`: the MATPOWER case118 and case300 files plus checksums.
- `results/blind_runs_seeds30-49.csv`: the 2,880 blind runs reported in the manuscript (seeds 30-49).
- `results/timing_runs_seeds30-32.csv`: the single-process timing run used for the runtime results.
- `results/analysis/`: per-cell summaries, seed-blocked Wilcoxon/Holm tests, and the integrity report.
- `results/figures/`: the manuscript figures.
- `tests/`: automated tests for topology loading, Pareto logic, repair, objective evaluation, and optimizer execution.

## Installation

Python 3.10 or newer is required.

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Linux or macOS:

```bash
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Fast verification

Run the tests:

```bash
pytest -q
```

Run one short LA-EAACO smoke experiment:

```bash
la-eaaco --config config.yaml run \
  --data-dir data \
  --output results/smoke.csv \
  --topologies case118 \
  --k 2 \
  --seeds 30 \
  --algorithms LA-EAACO \
  --evaluations 30
```

## Full blind experiment

The paper design contains nine algorithms, two topologies, eight fixed controller counts, twenty blind seeds (30-49), and 500 placement evaluations per run, for 2,880 runs:

```bash
la-eaaco --config config.yaml run \
  --data-dir data \
  --output results/blind_runs.csv \
  --resume
```

The command writes every completed run immediately. Traffic seeds depend only on K and the blind seed, and search seeds on a fixed algorithm order, so running a subset of topologies, seeds, or algorithms reproduces exactly the corresponding rows of the full matrix (runtime excepted). `--resume` safely skips existing topology-algorithm-K-seed keys after an interruption.

## Analysis and figures

```bash
la-eaaco --config config.yaml analyze \
  --input results/blind_runs.csv \
  --output-dir results/analysis

la-eaaco --config config.yaml plot \
  --input results/blind_runs.csv \
  --output-dir results/figures
```

The confirmatory analysis first averages the 16 topology-K relative differences within each seed, producing ten independent seed-block summaries per baseline-metric comparison. It then applies a two-sided Wilcoxon signed-rank test and Holm correction across the single family of 48 quality comparisons. Runtime remains descriptive.

## Reproducibility rules

1. Do not use seeds 30-39 for parameter tuning.
2. Keep traffic identical for every algorithm within a topology-K-seed block.
3. Keep 500 placement evaluations for every method; deterministic seeds and local-search neighbors consume the same budget.
4. Use the same Monte Carlo hypervolume sample set within a topology-K-seed block.
5. Do not interpret the reactance-derived path costs as measured field latency.
6. The eight baselines are transparent independent reconstructions in a common framework, not the unavailable original authors' programs.

## Mapping from paper equations to code

| Paper component | Code |
|---|---|
| Candidate selection and shortest paths | `topology.py` |
| Traffic Equations (44)-(46) | `traffic.py` |
| Association and repair Equations (27)-(30) | `objectives.py` |
| Objectives Equations (31)-(33) | `objectives.py` |
| Pheromone Equations (34)-(36) | `algorithm.py` |
| One-swap and restart Equations (37)-(38) | `algorithm.py` |
| Final compromise Equations (39)-(40) | `archive.py` and `algorithm.py` |
| Strict N-1 Equations (49)-(52) | `objectives.py` |
| Hypervolume Equations (53)-(54) | `objectives.py` |
| Statistical Equations (55)-(58) | `analysis.py` |

See `IMPLEMENTATION_NOTES.md` for provenance and interpretation boundaries.

