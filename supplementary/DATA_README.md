# Supplementary data — CR-EAACO

Run-level and aggregated results of the article *Protecting critical smart-grid traffic under
controller failure: joint primary–backup assignment in multi-objective SDN controller placement*.
The frozen study protocol is in `PROTOCOL.md`; the Supplementary Material (PDF) describes every
table built from these files.

## Method labels

| Label in the files | Label in the article |
|---|---|
| `CR2-no-fswap` | CR-EAACO (the presented method) |
| `CR2` | CR-EAACO+FS (pre-registered primary configuration) |
| `CR2-no-prescreen`, `CR2-no-heur`, `CR2-no-seeds`, `CR2-plain-decoder` | CR-EAACO+FS without pre-screening / criticality heuristic / coverage seeds / failure-planned decoder |
| `CR-EAACO` | CR-EAACO (v1), first search configuration |
| `LA-EAACO` | LA-EAACO search applied to the proposed model, "LA-EAACO (CR model)" |
| `<name> (original objectives)` | method run under its original objectives and re-scored in the proposed model |
| `FF-W`, `FF-U` | failure-foresight formulations of the post hoc study (Sec. 5.6) |

## Files

| File | Rows | Content |
|---|---|---|
| `blind_cr_runs.csv` | 87,750 | 13 methods on the proposed model; 75 network–K cells × 30 seeds × 3 budgets (250/500/1,000 evaluations) |
| `blind_original_objective_runs.csv` | 20,250 | 9 methods under their original objectives, selected solution re-scored in the proposed model |
| `ilp_references.csv` | 375 | integer-programming references, seeds 1000–1004 |
| `posthoc_runs.csv` | 5,760 | post hoc study: `kind=ff` (FF-W, FF-U) and `kind=sens` (seven model settings) |
| `posthoc_la_eaaco_rescored.csv` | 1,440 | LA-EAACO (original objectives) placements from the blind study re-scored in each sensitivity setting |
| `ns3_runs.csv` | 600 | ns-3 simulations: 4 networks, K = 5, seeds 1000–1004, 5 methods, normal operation and each single controller failure |
| `aggregated/*.csv` | — | the aggregated tables from which the article and the Supplementary Material were produced |

## Columns of the run files

| Column | Meaning |
|---|---|
| `network`, `K`, `seed`, `budget` | instance, number of controllers, evaluation seed, evaluation budget |
| `controllers` | selected controller sites (bus or node indices, `;`-separated) |
| `feasible`, `cv` | selected solution satisfies all constraints; total constraint violation |
| `cw_latency_ms` | f1, criticality-weighted primary latency (ms) |
| `mean_latency_ms`, `p95_latency_ms` | unweighted mean and 95th-percentile primary latency (ms) |
| `load_imbalance` | f2, load-imbalance index |
| `expected_unserved` | f3, expected criticality-weighted demand not served within its deadline after one controller failure |
| `worst_unserved` | the same quantity for the worst single failure |
| `normal_deadline_ok` | share of criticality-weighted demand within its deadline in normal operation |
| `protection_n1_ok` | share of protection demand served within its deadline after a single failure, averaged over failures |
| `hypervolume` | hypervolume of the feasible archive (normalised objectives, reference point (1,1,1)); 0 if the selected solution is infeasible |
| `archive_size`, `best_cw_latency_ms` | size of the final archive; lowest feasible f1 in the archive |
| `runtime_s` | wall-clock time of the run (s) |
| `f1_opt`, `f1_status`, `f1_seconds` | ILP-1 f1 optimum, solver status (0 optimal, 1 time limit, 2 infeasible), solve time |
| `f3_lb`, `f3_status` | ILP-2 double-coverage bound on f3 and its status |
| `scenario` (ns-3) | `normal` or `failK` (failure of the K-th selected controller) |
| `cw_delay_ms`, `p95_delay_ms`, `loss_rate` (ns-3) | criticality-weighted mean and P95 control-message delay, message loss rate |
| `cw_deadline_met`, `protection_deadline_met` (ns-3) | share of weighted demand / protection demand delivered within its deadline |
| `max_ctrl_share` (ns-3) | load of the most loaded controller relative to the even share |
