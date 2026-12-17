# CR-EAACO

CR-EAACO (Criticality- and Resilience-aware Enhanced Adaptive Ant Colony Optimisation):
implementation and reproducibility materials for criticality- and failure-aware SDN
controller placement in smart grids.

Article: A. A. Hadi, M. E. Rusli, S. Yussof, submitted to *Computer Networks* (Elsevier).

## Contents

| Path | What it is |
|---|---|
| `src/la_eaaco/` | Python package. `cr_model.py` (model and decoder), `cr_topology.py` (networks, traffic), `cr_search.py` (CR2, baselines, NSGA-II / MOEA/D / SMS-EMOA, SA-RF), `cr_ilp.py` and `cr_ilp_run.py` (exact ILP references), `cr_blind.py` (frozen blind study), `cr_posthoc.py` (post hoc experiments), `cr_emulation.py` (ns-3 packet-level check), `cr_analysis*.py` (statistics). The earlier LA-EAACO study code is kept unchanged (see `README_LA-EAACO.md`). |
| `tests/` | Unit tests (`pytest -q`). |
| `data/` | Topologies (Topology Zoo GML, SNDlib GEANT) and IEEE 14/39/118/300-bus cases, with SHA-256 checksums. |
| `config.yaml` | Default configuration. |
| `PROTOCOL.md` | Frozen blind-study protocol and its addenda. Read this first. |
| `results/blind/`, `results/blind_analysis/` | Run-level results and tests of the blind study (seeds 1000-1029), used for the Section 5 tables. |
| `results/posthoc/`, `results/emulation/` | Post hoc experiments and ns-3 packet-level results. |
| `results/dev/` | Development pilots (seeds 0-9), not used for claims. |
| `results/published_la_eaaco/` | Results of the earlier LA-EAACO study. |
| `evidence/` | Scripts that re-derive every number in the paper from `results/` (`rederive*.py`, `trace_numbers.py`) and the derived tables in `evidence/sec5_tables/`. |
| `figscripts/` | Scripts that draw the paper's figures. |
| `paper/`, `submission/`, `lit/` | Manuscript source (LaTeX, Elsevier CAS), submission files and literature notes. |
| `supplementary/` | Supplementary Material (PDF and LaTeX, Tables S1-S14) and its build script. |

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-blind.txt
pip install -e . --no-deps
pytest -q                                              # unit tests
python -m la_eaaco.cr_blind --out-dir /tmp/smoke --smoke   # quick smoke run
```

The full blind study (`python -m la_eaaco.cr_blind`) ran on 2 x 32-vCPU CPU machines for
about 1.5 h per shard; its outputs are already in `results/blind/`. The paper's tables are
re-derived from those files with the scripts in `evidence/`, and the figures with the
scripts in `figscripts/`.

## Licence and third-party data

See `THIRD_PARTY_NOTICE.md` for the sources and terms of the topology and power-system data.

## Citation

See `CITATION.cff`.
