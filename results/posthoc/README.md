Post hoc experiments (PROTOCOL.md addendum A), run 2026-11-02 on RunPod pod 6bxu9fe5xmdx5g
(cpu3c, 32 vCPU, USD 0.96/h, 2,171 s uptime = about USD 0.58; terminated).
- posthoc_runs.csv         5,760 runs: ff (FF-W, FF-U; 75 cells x 30 seeds) and sens (7 settings x 6 networks x K 3/5/7 x 10 seeds)
- la_eaaco_rescored.csv    LA-EAACO (original objectives) blind-study placements re-scored in every setting
- pod.log                  pod log
Analysis: python manuscript/evidence/rederive_posthoc.py
