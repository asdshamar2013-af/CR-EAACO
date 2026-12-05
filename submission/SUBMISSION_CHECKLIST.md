# Submission checklist — Computer Networks (Elsevier)

Manuscript: *Protecting critical smart-grid traffic under controller failure: joint primary–backup assignment in multi-objective SDN controller placement* (CR-EAACO)

## Done
- [x] Double-column build (`main.pdf`, CAS cas-dc) and single-column double-spaced review build (`review.pdf`, elsarticle, line numbers)
- [x] Abstract: 250 words, one paragraph, no citations. Keywords: 6
- [x] Highlights: 5, each 85 characters or fewer (`highlights.txt`)
- [x] 6 figures (vector PDF + 300 dpi PNG), 8 tables, 2 algorithms. Every float is cited in the text before it appears
- [x] Numeric citation style (model1-num-names), numbered in order of first citation
- [x] All 78 references verified in Consensus as the cited papers (`lit/consensus-refcheck.md`)
- [x] Evidence gate: every number in the prose traces to a re-derived row in `evidence/verified.md`. Audit: 0 FAIL
- [x] Back matter: CRediT, competing interests, acknowledgments/funding, data availability
- [x] LA-EAACO and the EAACO family are defined inside the article (no citation; not described as published)

## To do by the authors before upload
- [x] ORCID iDs: removed at the owner's decision (2026-11-30); add them in the submission system if wanted
- [x] Generative-AI declaration completed (Claude, Anthropic: drafting, structuring and language editing); authors to confirm it is accurate
- [x] CRediT roles and the "no specific grant" funding statement confirmed by the owner (2026-11-30)
- [x] Data availability: kept as "upon publication" (owner, 2026-11-30); add the Zenodo DOI after acceptance
- [ ] Bibliography: complete the 46 entries listed in `references_to_complete.md` (volume, pages, full author lists; all have DOIs)
- [ ] Optional: a graphical abstract (not required by Computer Networks)
- [ ] Cover letter: state that the work is not under consideration elsewhere and that the earlier SLR manuscript is not submitted

## Known limitations stated in the paper (expect reviewer questions)
- Deadlines are relative quantiles; no IEC 61850 compliance claim (Sec. 6.3)
- Class weights, quantiles and capacity factors: one-at-a-time post hoc sensitivity only, on 6 networks and 10 seeds (Sec. 5.6); joint variation not examined (Sec. 6.3)
- Failure-foresight comparison and sensitivity are post hoc (protocol addendum A, written before the runs) and labelled exploratory (Sec. 5.6)
- Single controller failures only; failure detection not simulated (Secs 5.8, 6.3)
- CR-EAACO (without FS) tests are post hoc; the pre-registered primary was CR-EAACO+FS (Secs 4.3, 5.2)
- ns-3 simulation, not Mininet/testbed: the cloud hosts lack CAP_NET_ADMIN (Sec. 5.8)
- Total length ~9,900 words, below the 11–14.5k exemplar range; this is acceptable for the journal

## Files
- `paper/` — LaTeX source (main.tex, sections/, figures/, refs.bib, class files), `main.pdf`, `review.pdf`
- `evidence/` — claim ledger, verified numbers, unverifiable claims and their disposition, re-derivation scripts
- `figscripts/` — scripts that regenerate Figs 1, 3–6 from the results
- `lit/` — literature map, Consensus log, resolution log
