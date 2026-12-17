pilot1_v1model/   First pilot (1 Nov 2026): v1 CR model, case39/118/300, dev seeds 0-9, 500 evaluations.
repilot_v2/       Re-pilot (2 Nov 2026): v2 model (traffic v2, quantile deadlines, LP+FFD+swap decoder,
                  overload as constraint), anytime metrics at 250/500/1000 evaluations.
  tune_v2.csv                 search-variant tuning, seeds 0-4 (Deltacom, HiberniaGlobal, case118)
  confirm_v2_olddecoder.csv   confirmation seeds 5-9 before the FFD/swap decoder fix (superseded)
  confirm_v3.csv              confirmation seeds 5-9, final v2 decoder, 13 methods
  oldform_v3.csv              published LA-EAACO / EAACO++ / HACA scored in the v2 CR model
Run: python -m la_eaaco.cr_pilot2 --output out.csv --algorithms CR2,MOEA/D,... (see cr_pilot2.py)
Blind seeds reserved for the full study: 1000-1029 (never used).
