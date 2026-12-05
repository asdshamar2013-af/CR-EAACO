# Claim ledger

Source of claims: technical report "EAACO Article 1 — Pilot Report" (Claude Doc, sections *Blind study
results* and *Packet-level check in ns-3*), `PROTOCOL.md`, and conversation decisions. Development-pilot
numbers (seeds 0-9) are protocol history, not paper evidence; they are listed once (L-dev) and not used.
Numbers: `verified.md` (rows B, T, P, D, N) and `derived.json` (all keys). Command: `python manuscript/evidence/rederive.py`.

| ID | Claim | Type | Evidence path | Verdict |
| --- | --- | --- | --- | --- |
| L1 | Blind design: 10 networks, 75 cells, 30 seeds, 29,250 + 20,250 runs, 375 ILPs | quantitative | results/blind/*.csv | confirmed (B1-B8) |
| L2 | CR formulation beats LA-EAACO under published objectives on HV (+3.56%), unserved (+11.77%), load imbalance (+7.62%), Holm-significant | comparative | blind cr_runs + published_runs | confirmed (T1, T2, T4) |
| L3 | Latency vs published LA-EAACO: pre-registered test favours the baseline (-2.62%); +5.0% when both feasible (post hoc) | comparative | blind | confirmed (T3, P1-P3) |
| L4 | CR-EAACO+FS lowest CW latency vs NSGA-II, SMS-EMOA, SA-RF, LA-EAACO (CR model), MOEA/D (+1.24% to +2.69%) | comparative | blind | confirmed (T5-T9) |
| L5 | Hypervolume: no significant difference vs CR-model baselines | comparative | blind | confirmed (T12, T13, derived.json) |
| L6 | MOEA/D better on unserved (-2.01%) and load imbalance (-1.31%) than CR-EAACO+FS | comparative | blind | confirmed (T10, T11) |
| L7 | Presented CR-EAACO (no swap): vs published HV +3.60%, unserved +12.39%, LII +8.24%; latency +1.21% to +2.66% vs all CR-model baselines; unserved better than SA-RF (+1.56%, Holm 0.002), worse than MOEA/D (-1.20%, Holm 0.042) | comparative (secondary) | blind; derived.json `cr|...` | confirmed |
| L8 | Protection survival 0.595 vs 0.491 (published LA-EAACO) | quantitative | blind | confirmed (D1, D2) |
| L9 | Friedman: all CR-model methods rank above all published methods on HV | qualitative-quantitative | blind | confirmed (D3) |
| L10 | Median optimality gap: CR-EAACO+FS 0.99%, CR-EAACO 0.78%, SA-RF 1.76%, MOEA/D 2.11%, NSGA-II 2.62%, SMS-EMOA 3.09% | quantitative | blind + ilp.csv | confirmed (D4-D8, derived.json) |
| L11 | Decoder ablation: HV 0.677 -> 0.646; feasibility 0.890 -> 0.857 | comparative | blind | confirmed (D10, D11, derived.json) |
| L12 | Failure-guided swap gives no benefit in blind data | comparative | blind | confirmed (D12 vs D11) |
| L13 | Feasibility: CR-model 0.86-0.90; published 0.77-0.79 | quantitative | blind | confirmed (D13, derived.json) |
| L14 | ns-3: normal CW delay 4.12 vs 4.51 ms; protection deadline 0.852 vs 0.678; failure delay 50.7 vs 77.7 ms; loss 2.6% vs 3.8% | comparative | results/emulation | confirmed; loss corrected 2.6% -> 2.55% (N6) |
| L15 | Mininet impossible on RunPod (no CAP_NET_ADMIN/SYS_ADMIN, no veth/netns, no OVS module) | qualitative | branch r/mininet-probe probe.txt | confirmed |
| L16 | Chinanet is the closest Zoo network to 42/71 (42 nodes, 66 links, distance 5) | quantitative | data/Chinanet.gml; selection log | confirmed (42/66 re-read) |
| L17 | LP decoder within 0.04-1.9% of LP bound; greedy 3.7-15.8% | quantitative | development measurement (not stored as an artifact) | unverifiable |
| L18 | Decoder runtime 3-20 ms per evaluation | quantitative | development timing | unverifiable |
| L19 | Compute 6.59 pod-hours, about USD 7.50 | operational | RunPod uptime | not a paper claim |
| L-dev | All dev-pilot numbers (seeds 0-9) | — | results/dev | excluded from paper |
| L20 | Draft 1.7 claims (30.8% latency, 59.3% load, 2.4-3.0x HV) and Springer1 claims (3.88% etc.) | comparative | earlier code paths | superseded — cut |
