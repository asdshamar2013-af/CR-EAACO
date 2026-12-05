# Unverifiable claims and disposition

| ID | Claim | Why | Disposition |
| --- | --- | --- | --- |
| L17 | LP-based decoder within 0.04-1.9% of the LP bound, greedy 3.7-15.8% | measured interactively on random placements; no stored artifact | **Narrow**: describe the decoder and its exactness argument; report only the blind ILP gaps (L10), which are re-derived |
| L18 | Decoder cost 3-20 ms per evaluation | interactive timing | **Narrow**: report per-run runtime from `runtime_s` in the blind CSVs (re-derivable) |
| L20 | Earlier drafts' performance claims | produced by superseded code and objectives | **Cut**: the paper reports only the blind study |
| — | Failover/detection time | not simulated in ns-3 | **Narrow**: ns-3 results stated as steady-state after failover; detection time named as a constant excluded from the comparison |
| — | Absolute IEC 61850 compliance | IEEE delays are reactance surrogates | **Narrow**: deadlines are relative (quantiles); no standards-compliance claim |
