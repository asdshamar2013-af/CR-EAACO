# Verified numbers (re-derived from results/, this session)

Command: `python manuscript/evidence/rederive.py` (repository root). All derived values: `derived.json`.

| ID | Claim | Claimed | Re-derived | Verdict |
| --- | --- | --- | --- | --- |
| B1 | 75 network-K cells | 75 | 75 | confirmed |
| B2 | 30 blind seeds | 30 | 30 | confirmed |
| B3 | 29,250 CR-model runs | 29250 | 29250 | confirmed |
| B4 | 20,250 published-method runs | 20250 | 20250 | confirmed |
| B5 | 375 ILP references | 375 | 375 | confirmed |
| B6 | 308 ILP optimal | 308 | 308 | confirmed |
| B7 | 33 ILP time limit | 33 | 33 | confirmed |
| B8 | 34 ILP infeasible | 34 | 34 | confirmed |
| T1 | CR2 vs LA-EAACO(pub) hypervolume +3.56% | 3.56 | 3.56 | confirmed |
| T2 | CR2 vs LA-EAACO(pub) unserved +11.77% | 11.77 | 11.77 | confirmed |
| T3 | CR2 vs LA-EAACO(pub) latency -2.62% | -2.62 | -2.62 | confirmed |
| T4 | CR2 vs LA-EAACO(pub) load imbalance +7.62% | 7.62 | 7.62 | confirmed |
| T5 | CR2 vs NSGA-II latency +2.69% | 2.69 | 2.69 | confirmed |
| T6 | CR2 vs SMS-EMOA latency +2.69% | 2.69 | 2.69 | confirmed |
| T7 | CR2 vs SA-RF latency +1.24% | 1.24 | 1.24 | confirmed |
| T8 | CR2 vs LA-EAACO(CR) latency +2.04% | 2.04 | 2.04 | confirmed |
| T9 | CR2 vs MOEA/D latency +1.38% | 1.38 | 1.38 | confirmed |
| T10 | CR2 vs MOEA/D unserved -2.01% | -2.01 | -2.01 | confirmed |
| T11 | CR2 vs MOEA/D load imbalance -1.31% | -1.31 | -1.31 | confirmed |
| T12 | CR2 vs NSGA-II hypervolume -0.61% (n.s.) | -0.61 | -0.61 | confirmed |
| T13 | CR2 vs SA-RF hypervolume -0.54% (n.s.) | -0.54 | -0.54 | confirmed |
| P1 | both-feasible share 78% | 0.78 | 0.779 | confirmed |
| P2 | published infeasible while CR2 feasible 11% | 0.11 | 0.111 | confirmed |
| P3 | latency 5.0% lower when both feasible | 5.0 | 5.02 | confirmed |
| D1 | protection survival CR2 0.595 | 0.595 | 0.5953 | confirmed |
| D2 | protection survival LA-EAACO(pub) 0.491 | 0.491 | 0.4913 | confirmed |
| D3 | all CR-model methods rank above all published (Friedman) | 1 | 1 | confirmed |
| D4 | ILP gap median CR2 0.99% | 0.99 | 0.99 | confirmed |
| D5 | ILP gap median SA-RF 1.76% | 1.76 | 1.76 | confirmed |
| D6 | ILP gap median MOEA/D 2.11% | 2.11 | 2.11 | confirmed |
| D7 | ILP gap median NSGA-II 2.62% | 2.62 | 2.62 | confirmed |
| D8 | ILP gap median SMS-EMOA 3.09% | 3.09 | 3.09 | confirmed |
| D9 | 250 evals CR2 latency 5.60 ms | 5.6 | 5.6 | confirmed |
| D10 | plain decoder hypervolume 0.646 | 0.646 | 0.646 | confirmed |
| D11 | CR2 hypervolume 0.677 | 0.677 | 0.677 | confirmed |
| D12 | no-fswap hypervolume 0.6777 | 0.6777 | 0.6777 | confirmed |
| D13 | published feasibility 0.77-0.79 (min) | 0.77 | 0.77 | confirmed |
| N1 | ns-3 600 simulations | 600 | 600 | confirmed |
| N2 | ns-3 normal CW delay CR-EAACO 4.12 ms | 4.12 | 4.12 | confirmed |
| N3 | ns-3 normal CW delay LA-EAACO(pub) 4.51 ms | 4.51 | 4.51 | confirmed |
| N4 | ns-3 failure CW delay CR-EAACO 50.7 ms | 50.7 | 50.7 | confirmed |
| N5 | ns-3 failure CW delay LA-EAACO(pub) 77.7 ms | 77.7 | 77.7 | confirmed |
| N6 | ns-3 failure loss CR-EAACO 2.6% | 2.6 | 2.5 | corrected |
| N7 | ns-3 failure loss LA-EAACO(pub) 3.8% | 3.8 | 3.8 | confirmed |
| N8 | ns-3 normal protection deadline CR 0.852 vs pub 0.678 | 0.852 | 0.8524 | confirmed |

## Model parameters (design constants, read from code; not results)

| ID | Parameter | Claimed | Source | Verdict |
| --- | --- | --- | --- | --- |
| M1 | class weights 4 / 2 / 1 | 4, 2, 1 | src/la_eaaco/cr_model.py:29 | confirmed |
| M2 | deadline quantiles 0.15 / 0.30 / 0.50 (15%, 30%, 50%) | 0.15, 0.30, 0.50 | cr_model.py:31 | confirmed |
| M3 | normal ceiling factor 1.03 | 1.03 | cr_model.py:32 | confirmed |
| M4 | emergency ceiling factor 1.25 | 1.25 | cr_model.py:33 | confirmed |
| M5 | planning intervals T = 24 | 24 | cr_topology.py:117 | confirmed |
| M6 | ants per iteration (prescreen) 16 | 16 | cr_search.py:484 (CR2 prescreen=16) | confirmed |
| M7 | heuristic exponent beta 2.4; pheromone bounds 0.05 / 5 | 2.4, 0.05, 5 | cr_search.py:59-61 | confirmed |
| M8 | local search every 5; reinforcement every 100, strength 0.10; reset after 60 | 5, 100, 0.10, 60 | cr_search.py:62-65 | confirmed |
| M9 | evaporation 0.05 + 0.35 min(1, z2); deposit offset 0.05 | 0.05, 0.35 | cr_search.py:246-250 | confirmed |
| M10 | guidance weights 0.40 / 0.20 / 0.30 / 0.10, violation weight 10 | 0.40, 0.20, 0.30, 0.10, 10 | cr_model.py:302,319 | confirmed |
| M11 | compromise weights 3 / 1 / 2; scales 1.8 and 0.5 | 3, 1, 2, 1.8, 0.5 | cr_search.py:11; cr_model.py:295 | confirmed |
| M12 | at most 4n repair moves, 50 improvement passes; 95th percentile | 4, 50, 95 | cr_model.py:127,164; cr_model.py:286 | confirmed |
| M13 | development seeds 0-9; blind seeds 1000-1029 | 0, 9, 1000, 1029 | PROTOCOL.md | confirmed |

## Section 1-5 numbers traced to re-derived sources (trace_numbers.py)

| ID | Value | Source | Verdict |
| --- | --- | --- | --- |
| X1 | 0.001 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X2 | 0.022 | per_network.csv HV Abilene NSGA-II 0.2085 - CR-EAACO 0.1862 | confirmed |
| X3 | 0.031 | per_network.csv HV GEANT NSGA-II 0.6633 - CR-EAACO 0.6326 | confirmed |
| X4 | 0.0873 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X5 | 0.0874 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X6 | 0.0875 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X7 | 0.0877 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X8 | 0.0878 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X9 | 0.0880 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X10 | 0.0881 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X11 | 0.0885 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X12 | 0.0886 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X13 | 0.0893 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X14 | 0.0928 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X15 | 0.0938 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X16 | 0.0942 | manuscript/evidence/sec5_tables/budget.csv | confirmed |
| X17 | 0.1004 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X18 | 0.1025 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X19 | 0.1032 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X20 | 0.1049 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X21 | 0.1081 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X22 | 0.1201 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X23 | 0.161 | per_network.csv case39 LA-EAACO(orig) f3 0.1605 | confirmed |
| X24 | 0.166 | per_network.csv case39 CR-EAACO f3 0.1655 | confirmed |
| X25 | 0.2 | constant: ns-3 service time (ms) | confirmed |
| X26 | 0.31 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X27 | 0.354 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X28 | 0.42 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X29 | 0.429 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X30 | 0.44 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X31 | 0.45 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X32 | 0.451 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X33 | 0.46 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X34 | 0.477 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X35 | 0.49 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X36 | 0.492 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X37 | 0.515 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X38 | 0.519 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X39 | 0.53 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X40 | 0.534 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X41 | 0.549 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X42 | 0.550 | per_network.csv Ion CR-EAACO protection 0.5495 | confirmed |
| X43 | 0.553 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X44 | 0.577 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X45 | 0.580 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X46 | 0.581 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X47 | 0.583 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X48 | 0.587 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X49 | 0.591 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X50 | 0.592 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X51 | 0.593 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X52 | 0.596 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X53 | 0.6260 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X54 | 0.6344 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X55 | 0.6345 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X56 | 0.6390 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X57 | 0.640 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X58 | 0.6445 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X59 | 0.6457 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X60 | 0.6459 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X61 | 0.6506 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X62 | 0.6517 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X63 | 0.6697 | manuscript/evidence/sec5_tables/budget.csv | confirmed |
| X64 | 0.6714 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X65 | 0.6719 | manuscript/evidence/sec5_tables/budget.csv | confirmed |
| X66 | 0.6749 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X67 | 0.6750 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X68 | 0.6762 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X69 | 0.6764 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X70 | 0.6769 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X71 | 0.6771 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X72 | 0.6773 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X73 | 0.6801 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X74 | 0.6806 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X75 | 0.6811 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X76 | 0.748 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X77 | 0.769 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X78 | 0.774 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X79 | 0.776 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X80 | 0.777 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X81 | 0.780 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X82 | 0.781 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X83 | 0.786 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X84 | 0.81 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X85 | 0.82 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X86 | 0.837 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X87 | 0.85 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X88 | 0.857 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X89 | 0.862 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X90 | 0.87 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X91 | 0.886 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X92 | 0.889 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X93 | 0.890 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X94 | 0.891 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X95 | 0.892 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X96 | 0.893 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X97 | 0.895 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X98 | 0.896 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X99 | 0.897 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X100 | 0.898 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X101 | 0.90 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X102 | 0.91 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X103 | 0.92 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X104 | 0.94 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X105 | 0.95 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X106 | 0.98 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X107 | 1.02 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X108 | 1.04 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X109 | 1.07 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X110 | 1.09 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X111 | 1.10 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X112 | 1.13 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X113 | 1.14 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X114 | 1.16 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X115 | 1.19 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X116 | 1.2 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X117 | 1.20 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X118 | 1.21 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X119 | 1.23 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X120 | 1.27 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X121 | 1.28 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X122 | 1.291 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X123 | 1.295 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X124 | 1.301 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X125 | 1.303 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X126 | 1.305 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X127 | 1.308 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X128 | 1.310 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X129 | 1.315 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X130 | 1.317 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X131 | 1.325 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X132 | 1.33 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X133 | 1.34 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X134 | 1.350 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X135 | 1.35 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X136 | 1.37 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X137 | 1.40 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X138 | 1.41 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X139 | 1.429 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X140 | 1.43 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X141 | 1.438 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X142 | 1.45 | ilp_gap.csv budget 250 CR2-no-fswap median 1.451 | confirmed |
| X143 | 1.454 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X144 | 1.47 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X145 | 1.474 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X146 | 1.477 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X147 | 1.486 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X148 | 1.52 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X149 | 1.53 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X150 | 1.55 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X151 | 1.56 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X152 | 1.565 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X153 | 1.57 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X154 | 1.606 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X155 | 1.607 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X156 | 1.62 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X157 | 1.67 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X158 | 1.69 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X159 | 1.70 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X160 | 1.75 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X161 | 1.77 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X162 | 1.782 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X163 | 1.83 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X164 | 1.85 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X165 | 1.87 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X166 | 1.92 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X167 | 1.93 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X168 | 1.97 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X169 | 2.06 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X170 | 2.13 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X171 | 2.15 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X172 | 2.17 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X173 | 2.25 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X174 | 2.34 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X175 | 2.35 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X176 | 2.36 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X177 | 2.42 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X178 | 2.49 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X179 | 2.51 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X180 | 2.55 | ns3_summary.csv failure CR-EAACO loss 0.0255 | confirmed |
| X181 | 2.60 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X182 | 2.63 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X183 | 2.66 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X184 | 2.7 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X185 | 2.94 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X186 | 2.95 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X187 | 3.08 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X188 | 3.15 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X189 | 3.16 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X190 | 3.2 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X191 | 3.24 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X192 | 3.47 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X193 | 3.6 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X194 | 3.60 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X195 | 3.78 | ilp_gap.csv budget 250 CR2-no-prescreen median 3.781 | confirmed |
| X196 | 3.83 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X197 | 3.84 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X198 | 4.13 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X199 | 4.14 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X200 | 4.16 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X201 | 4.2 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X202 | 4.22 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X203 | 4.29 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X204 | 4.46 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X205 | 4.5 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X206 | 4.59 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X207 | 4.80 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X208 | 4.88 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X209 | 5.2 | derived_sec5.json ilp_opt_seconds_median 5.219 | confirmed |
| X210 | 5.24 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X211 | 5.30 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X212 | 5.32 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X213 | 5.38 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X214 | 5.41 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X215 | 5.42 | derived_sec5.json latency_rel_both 5.42 | confirmed |
| X216 | 5.59 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X217 | 5.590 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X218 | 5.591 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X219 | 5.651 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X220 | 5.653 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X221 | 5.654 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X222 | 5.656 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X223 | 5.676 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X224 | 5.69 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X225 | 5.692 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X226 | 5.697 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X227 | 5.698 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X228 | 5.77 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X229 | 5.81 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X230 | 5.83 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X231 | 5.88 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X232 | 5.90 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X233 | 5.935 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X234 | 5.938 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X235 | 5.94 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X236 | 5.98 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X237 | 5.99 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X238 | 6.14 | results/blind_analysis/friedman_hv.csv | confirmed |
| X239 | 6.17 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X240 | 6.19 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X241 | 6.2 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X242 | 6.227 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X243 | 6.229 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X244 | 6.28 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X245 | 6.294 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X246 | 6.37 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X247 | 6.472 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X248 | 6.674 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X249 | 6.746 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X250 | 6.88 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X251 | 6.884 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X252 | 7.001 | manuscript/evidence/sec5_tables/pooled_original_1000.csv | confirmed |
| X253 | 7.31 | ilp_gap.csv budget 250 NSGA-II median 7.314 | confirmed |
| X254 | 7.61 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X255 | 8.00 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X256 | 8.06 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X257 | 8.14 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X258 | 8.24 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X259 | 8.28 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X260 | 8.30 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X261 | 8.36 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X262 | 8.51 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X263 | 8.56 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X264 | 8.58 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X265 | 8.60 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X266 | 8.76 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X267 | 8.80 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X268 | 8.81 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X269 | 8.96 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X270 | 9.1 | derived_sec5.json ilp_infeasible_share 0.0907 | confirmed |
| X271 | 9.10 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X272 | 9.81 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X273 | 10.2 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X274 | 10.4 | ns3_summary.csv normal LA-EAACO p95 10.36 | confirmed |
| X275 | 10.56 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X276 | 10.8 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X277 | 11.0 | derived_sec5.json only_proposed_feasible_share 0.1102 | confirmed |
| X278 | 11.5 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X279 | 11.8 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X280 | 12 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X281 | 12.39 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X282 | 12.4 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X283 | 12.5 | ns3_summary.csv normal CR-EAACO p95 12.55 | confirmed |
| X284 | 13 | constant: CR-model methods | confirmed |
| X285 | 14 | constant: case14 / bus count | confirmed |
| X286 | 15.0 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X287 | 17.05 | derived_sec5.json unserved_rel_both 17.05 | confirmed |
| X288 | 17.1 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X289 | 17.11 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X290 | 17.43 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X291 | 18.5 | runtime_by_network.csv Abilene SA-RF 46.13 / CR-EAACO 2.49 | confirmed |
| X292 | 20.38 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X293 | 20.4 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X294 | 21 | constant: MOEA/D directions | confirmed |
| X295 | 21.43 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X296 | 21.47 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X297 | 22 | constant: methods compared | confirmed |
| X298 | 25 | constant: IEEE_TARGETS | confirmed |
| X299 | 25.0 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X300 | 31.2 | constant: IEEE_TARGETS | confirmed |
| X301 | 32.5 | failure_by_network.csv GEANT CR2-no-fswap 32.45 | confirmed |
| X302 | 33.40 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X303 | 36 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X304 | 37.75 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X305 | 38 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X306 | 39 | constant: case39 | confirmed |
| X307 | 41.70 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X308 | 42 | constant: Chinanet size | confirmed |
| X309 | 43 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X310 | 44 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X311 | 44.09 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X312 | 46 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X313 | 46.13 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X314 | 46.59 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X315 | 51.6 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X316 | 53.3 | manuscript/evidence/sec5_tables/ns3_summary.csv | confirmed |
| X317 | 53.32 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X318 | 54 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X319 | 55 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X320 | 55.13 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X321 | 57.84 | manuscript/evidence/sec5_tables/runtime_by_network.csv | confirmed |
| X322 | 58 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X323 | 58.9 | constant: IEEE_TARGETS | confirmed |
| X324 | 63 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X325 | 64 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X326 | 66 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X327 | 68 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X328 | 69 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X329 | 72 | manuscript/evidence/sec5_tables/per_network.csv | confirmed |
| X330 | 77.9 | derived_sec5.json both_feasible_share 0.7787 | confirmed |
| X331 | 81 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X332 | 95.5 | failure_by_network.csv GEANT LA-EAACO(orig) 95.54 | confirmed |
| X333 | 113 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X334 | 118 | constant: case118 | confirmed |
| X335 | 125 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X336 | 146 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X337 | 161 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X338 | 179 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X339 | 200 | constant: ns-3 message size (B) | confirmed |
| X340 | 231 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X341 | 300 | constant: ILP time limit (s) | confirmed |
| X342 | 409 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X343 | 500 | constant: checkpoint | confirmed |
| X344 | 1004 | PROTOCOL.md ILP seeds 1000-1004 | confirmed |

## Numbers traced to re-derived sources (trace_numbers.py, incl. post hoc addendum A)

| ID | Value | Source | Verdict |
| --- | --- | --- | --- |
| X1 | 0.0401 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X2 | 0.0494 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X3 | 0.0531 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X4 | 0.0549 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X5 | 0.0559 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X6 | 0.0564 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X7 | 0.0568 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X8 | 0.0669 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X9 | 0.0672 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X10 | 0.0689 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X11 | 0.0719 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X12 | 0.0735 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X13 | 0.0756 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X14 | 0.0829 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X15 | 0.0863 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X16 | 0.0879 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X17 | 0.0922 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X18 | 0.1175 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X19 | 0.293 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X20 | 0.521 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X21 | 0.527 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X22 | 0.540 | posthoc_ff_pooled.csv FF-W protection 0.5405 | confirmed |
| X23 | 0.60 | manuscript/evidence/sec5_tables/pooled_cr_1000.csv | confirmed |
| X24 | 0.612 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X25 | 0.614 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X26 | 0.619 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X27 | 0.622 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X28 | 0.6481 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X29 | 0.6514 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X30 | 0.706 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X31 | 0.716 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X32 | 0.744 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X33 | 0.750 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X34 | 0.756 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X35 | 0.758 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X36 | 0.807 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X37 | 0.860 | posthoc_ff_pooled.csv FF-U feasible 0.8600 | confirmed |
| X38 | 1.366 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X39 | 1.5 | constant: event peak | confirmed |
| X40 | 1.64 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X41 | 1.86 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X42 | 1.99 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X43 | 2.12 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X44 | 2.37 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X45 | 3.19 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X46 | 3.63 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X47 | 4.07 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X48 | 5.751 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X49 | 5.792 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X50 | 8.2 | posthoc_ff_tests.csv FF-U expected_unserved 8.22 | confirmed |
| X51 | 8.22 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X52 | 13.5 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X53 | 14.5 | manuscript/evidence/sec5_tables/ilp_gap_by_K.csv | confirmed |
| X54 | 15.5 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X55 | 17 | manuscript/evidence/sec5_tables/tests_with_sd.csv | confirmed |
| X56 | 18 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X57 | 18.0 | manuscript/evidence/sec5_tables/posthoc_ff_tests.csv | confirmed |
| X58 | 18.1 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X59 | 20.0 | manuscript/evidence/sec5_tables/networks.csv | confirmed |
| X60 | 20.1 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
| X61 | 24.1 | manuscript/evidence/sec5_tables/posthoc_sens.csv | confirmed |
