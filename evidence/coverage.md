# Evidence coverage

| Class | Present? | What exists | Consequence for the paper |
| --- | --- | --- | --- |
| Baselines (>=2, implemented) | yes | NSGA-II, MOEA/D, SMS-EMOA, SA-RF, random, LA-EAACO search (CR model); 9 published methods with original objectives | full comparison; no cited-only baselines |
| Main result across swept parameters | yes | 10 networks (11-300 nodes) x K = 2-9 x 30 seeds; budgets 250/500/1000 | per-network and per-K results, anytime curves |
| Ablation | yes | plain decoder, no pre-screening, no swap, no criticality heuristic, no coverage seeds | component claims limited to decoder and pre-screening |
| Parameter sensitivity | partial | evaluation budget only | criticality weights, deadline quantiles and ceilings fixed a priori; sensitivity named as a limitation |
| Scalability | yes (descriptive) | runtime_s per run across 11-300 nodes and K = 2-9 | runtime table; no asymptotic claim beyond the analysis |
| Complexity (analytical) | to write | decoder and search steps | derive in Method section |
| Robustness / adverse conditions | partial | every single controller failure (N-1), seed-dependent demand and event peaks | no correlated or multiple failures claimed |
| Real testbed / hardware | no | ns-3 packet-level simulation (Mininet impossible on RunPod) | "packet-level simulation", never "emulation" or "testbed" |
| Multi-seed with dispersion | yes | 30 blind seeds | mean, per-seed blocks, cell wins |
| Statistical significance | yes | pre-registered Wilcoxon + Holm (24 tests); Friedman ranks | confirmatory vs secondary clearly labelled |
