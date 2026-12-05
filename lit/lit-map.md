# Literature map

## Taxonomy (inherited from the authors' SLR)
1. **Metaheuristic placement** — GA/NSGA-II/NSGA-III (Jalili 2019; Adekoya & Aneiba NSGA-III), PSO and hybrids
   (Radam 2022 HSA-PSO; Singh 2024 capacitated PSO; Ibrahim reliability MOPSO; Afzali 2024), ACO
   (Frdiesa; Li; Kazemian antlion), multi-objective ACO design (López-Ibáñez & Stützle 2012).
2. **Placement objectives** — latency (Heller 2012), capacity (Yao 2014), load balance (Yang 2019),
   resilience (Vizarreta 2016; Tanha 2018; Hock 2013; Fan 2020; Gholamrezaei 2023), multi-objective co-optimisation.
3. **Failure-foresight / backup assignment** (sub-strand of resilience, the closest line) — Killi 2016, 2017, 2019;
   Mojez 2022; Papasani 2024; Mohanty 2024; Hu 2019 (chain failure); He 2021; Pióro 2023; Rasool 2026.
4. **Learning-based placement** — MuZero (Benoudifa), AP-DQN (Farahi), MOOO-RDQN (Chen), RL + metaheuristics
   (Sirjani 2025), surrogate/ensemble learning (Adekoya 2024 JNCA).
5. **SDN for smart grids** — resilience and recovery (Ren 2017; Dong 2015; Tong 2023; Aydeger; Agnew; Jakaria),
   service guarantees (Dorsch 2018, Comput. Netw.), teleprotection (Quincozes 2020), SG placement
   (Samir 2019; Keramati 2024 HMLB, 2024 AISP, 2025, 2026 backup assignment), reviews (Velasquez 2024).
6. **Evaluation practice** — Topology Zoo (Knight 2011), SNDlib (Orlowski 2010), MATPOWER (Zimmerman 2011),
   hypervolume reference points (Ishibuchi 2018), Wilcoxon/Holm/Friedman, ns-3.

## Close set

| Work | What it does | What it assumes | What it does not do |
| --- | --- | --- | --- |
| Killi & Tripathi 2017 (TNSM); Killi 2016 | plans a second reference controller with capacity for every switch (MILP, SA) | all switches equal; single objective (worst-case/average latency) | no service classes or per-class deadlines; no load-balance/unserved trade-off |
| Papasani et al. 2024 (IJCS) | corrects SRC definition; reserves capacity only for actual backups | same as Killi | no criticality; single objective; ILP on three topologies |
| Hu et al. 2019 (FGCS) | shows chain failure from unplanned slave capacity; plans slave assignment | dynamic, reactive at failure time | placement fixed; no criticality |
| Pióro et al. 2023 (Networks) | joint primary + backup placement against node-targeted attacks | delay bounds, ILP | no traffic classes or load imbalance; two topologies |
| Keramati et al. 2024 (Comput. Commun.), 2025 (IJCS), 2026 (Telecommun. Syst.) | QoS-aware dynamic placement / backup assignment for SDN-SG | multi-agent / neural prediction | backup capacity not planned jointly with placement; no blind benchmark against standard MOEAs |
| Yusuf et al. 2023 (CPCSA, PeerJ CS) | criticality-aware partitioning from switch roles | Topology Zoo backbones | no deadlines, no failure planning |
| LA-EAACO / EAACO (authors' prior work) | ACO placement with load repair for SG, N-1 measured after search | nearest-controller reassignment after failure | failure not optimised; criticality not weighted |

## Comparison table skeleton (columns are discriminating)

| Study | Planned backup assignment | Per-failure emergency capacity | Criticality weights / per-class deadlines | Multi-objective (latency, load, unserved) | Smart-grid-derived networks | Pre-registered blind evaluation | Packet-level check |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Killi & Tripathi 2017 | yes | yes (aggregate) | no | no | no | no | no |
| Papasani 2024 | yes | yes | no | no | no | no | no |
| Pióro 2023 | yes | no | no | no | no | no | no |
| Hu 2019 | yes (at failure) | yes | no | yes | no | no | no |
| Keramati 2024/2025 | partial (2026: backup) | no | QoS classes | partial | SG model | no | no |
| Mohanty 2024 | yes | yes | no | no | no | no | no |
| LA-EAACO (prior) | no | no | no | yes | yes (IEEE) | yes (held-out seeds) | no |
| **This work** | yes | yes (per failed controller) | yes | yes | yes (IEEE 14-300) + backbones | yes (30 seeds, 24 tests) | yes (ns-3) |

## Gap statement (three sentences)
Failure-foresight placement plans a capacity-feasible backup controller for every switch, but it treats all
switches as equal and optimises a single latency objective on backbone topologies. Smart-grid placement work
weights time-critical services, but it does not plan backup capacity jointly with placement or test its methods
against standard multi-objective baselines under a common protocol. This paper plans criticality-weighted,
deadline-constrained backups inside the multi-objective placement search and measures, under a pre-registered
blind protocol and in packet-level simulation, how much critical demand this protects relative to formulations
that measure resilience only after placement.
