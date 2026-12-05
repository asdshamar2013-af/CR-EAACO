# Consensus log (2026-11-02)

Connector: Consensus (live). Queries derived from the claim ledger (L2, L4, L7, L8).

## Q1 — core claim (mechanism: joint primary + backup assignment)
"Does joint primary and backup controller assignment with capacity and latency constraints improve SDN control-plane resilience to controller failure?"

| Hit | Decision | Reason |
| --- | --- | --- |
| Pióro et al. 2023, Networks, 10.1002/net.22201 | keep | joint primary/backup placement under delay bounds; no criticality classes, ILP on two topologies |
| Mycek et al. 2021, CNSM | reject | conference precursor of Pióro 2023 |
| Pióro et al. 2022, RNDM | reject | precursor of Pióro 2023 |
| Rasool et al. 2026, Future Internet, 10.3390/fi18060311 | keep | recent joint placement+assignment under single failure (cloud-edge); recency |
| Papasani et al. 2024, IJCS, 10.1002/dac.5979 | keep | FRC/SRC capacity constraint correction — closest model to our backup ceiling |
| Hu et al. 2019, FGCS, 10.1016/j.future.2019.01.010 | keep | controller chain failure caused by unplanned backup capacity — motivates emergency ceiling |
| Killi et al. 2019, Comput. Netw., 10.1016/j.comnet.2018.11.027 | keep | backup capacity minimisation; same venue |
| Tanha et al. 2018, TNSM | keep (=S10) | capacity- and delay-guaranteed resilient placement |
| Santos et al. 2021, OSN | reject | availability link upgrade, outside scope |
| Singh et al. 2024, AEJ | keep (=S21) | capacitated PSO, n-1 reliability |
| Killi & Tripathi 2017, TNSM, 10.1109/tnsm.2017.2720699 | keep | capacitated next controller placement — plans ahead for failures |
| Alowa et al. 2021, Comput. Commun. | reject | degree/IDS heuristic, weakly related |
| Aravind et al. 2021, JKSU-CIS | reject | SA heuristic of the same model as Killi 2017; one citation of that line suffices |
| He et al. 2021, TNSM, 10.1109/tnsm.2021.3064646 | keep | main/secondary assignment with priority policy against multiple failures |
| Gholamrezaei et al. 2023, ETT, 10.1002/ett.4742 | keep | multi-constraint resilient placement incl. backup-mode capacity |
| Rasol et al. 2021, SDS | reject | link-failure evaluation only |
| Fan et al. 2020, Comput. Commun. | keep (=S23) | primary + backup path latency, multi-objective |
| Açan et al. 2019, APNOMS | reject | reactive assignment, conference |
| Fan et al. 2019, HPCC | reject | precursor of Fan 2020 |
| Vizarreta et al. 2016, RNDM, 10.1109/rndm.2016.7608295 | keep | canonical resilient placement (disjoint paths / controller replicas) |

## Q2 — mechanism in the application (criticality / priority in smart-grid placement)
"Criticality-aware or priority-weighted controller placement for smart grid communication with protection traffic deadlines"

| Hit | Decision | Reason |
| --- | --- | --- |
| Keramati et al. 2025, IJCS, 10.1002/dac.6095 | keep (=D18) | QoS-aware dynamic controller load balancing for SDN-SG; time-critical services |
| Keramati et al. 2024, Comput. Commun., 10.1016/j.comcom.2024.107984 | keep (=D12) | QoS-aware dynamic placement (HMLB); no planned backups |
| Yusuf et al. 2023, PeerJ CS, 10.7717/peerj-cs.1698 | keep | critical-switch-aware partitioning (CPCSA); criticality from switch role, no deadlines/backups |
| Keramati et al. 2024, AISP | keep (=R3) | RL controller placement for SDN-SG with reliability |
| Raussi et al. 2023 | reject | 5G slicing for protection traffic, not placement |
| Goyel et al. 2020, NPSC | reject | single centralised controller |
| Huang 2013; Khan 2020; Aalamifar 2017; Al-Anbagi 2014; León 2019 | reject | traffic scheduling / MAC, not placement |
| Xu et al. 2019, TSG | reject | criticality-weighted routing — analogous idea, different problem; not needed |
| Jia et al. 2021 | reject | protection-system link placement |
| de Almeida et al. 2020, IEEE Access | reject (optional) | teleprotection review; IEC timing context covered by Quincozes |
| Quincozes et al. 2020, IJNM, 10.1002/nem.2112 | keep | SDN controllers for teleprotection under IEC 61850 timing |
| Samir et al. 2018 IEMCON; 2019 GCIoT | keep 2019 (10.1109/gciot47977.2019.9058403) | grid-aware CPP metrics; 2018 is precursor |

## Q3 — counter-claim
"Is it necessary to plan backup controller capacity in advance, or does reactive reassignment to the nearest surviving SDN controller suffice after controller failure?"
No hit supports the counter-claim; the planning-ahead line reports lower post-failure latency and fewer disconnections.

| Hit | Decision | Reason |
| --- | --- | --- |
| Killi et al. 2016, IEEE Commun. Lett., 10.1109/lcomm.2016.2550026 | keep | origin of failure-foresight capacitated placement |
| Mojez et al. 2022, J. Supercomput., 10.1007/s11227-022-04360-3 | keep | star capacity-aware next controller placement |
| He et al. 2023, TPDS, 10.1109/tpds.2023.3285898 | reject | priority setting against multiple failures — He 2021 covers the line |
| Mohanty & Sahoo 2024, CCPE, 10.1002/cpe.8254 | keep (=R55) | metaheuristics for failure-resilient capacitated placement |
| Wang et al. 2024 TON (K-backup); Capone 2014; Semong 2023; Guo 2022 TON | reject | data-plane path recovery, not controller assignment |
| Wang et al. 2018 JNSM; Mao 2020 | reject | regional failure backup; weakly related |

## Q4 — recency sweep (2024+)
"controller placement in software-defined smart grid communication networks resilience latency load balancing" (year_min 2024)

| Hit | Decision | Reason |
| --- | --- | --- |
| Afzali et al. 2024, IJCS, 10.1002/dac.6059 | keep | PSO placement with load balance and failure resilience on Chinanet and ION |
| Adekoya et al. 2024, JNCA, 10.1016/j.jnca.2024.103869 | keep | learning-based CPP vs NSGA-II/ANSGA-III/MOPSO |
| Darwish et al. 2025, Telecommun. Syst., 10.1007/s11235-024-01252-0 | keep | recent CPP review |
| Chentouf et al. 2026, ICCSC | keep (optional) | review of capacitated CPP 2020-2025; names reproducible benchmarking as open problem |
| P. V. et al. 2026; Hiremath 2025; Prasanthi 2026; V. et al. 2025 | reject | emulation case studies with weak methodology / venue |
| Sharma 2024; Tyagi 2024; Kazemiesfeh 2025; Kang 2025 | reject | dynamic load balancing / migration, not placement |
| Abdulghani et al. 2025, Electronics | reject | D34 lists a different 2025 GMM-MARL paper; one of them may be kept after resolution |
| Thalapala 2024; Fellah 2024; Zobary 2024 | reject | single-objective latency or reliability heuristics |

## Survey
Ammar A. Hadi et al., "Metaheuristic Optimization of the SDN Controller Placement Problem: A Systematic
Literature Review Addressing Smart Grid Requirements" (manuscript, 2026, prepared for submission). Taxonomy
and research agenda harvested (lit-map.md). Citation status depends on its publication status at submission
(open question for the authors).
