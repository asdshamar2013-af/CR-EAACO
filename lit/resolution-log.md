# Resolution log for candidates_raw.txt → candidates.bib

Date: 2026-11-02. There are 63 input lines and 63 BibTeX entries. No entries were dropped and no exact duplicates were found. S6, R3 and D18 are three different Keramati and Mozayani papers, not duplicates.

**How it was checked.** Every entry was first matched by title in Consensus (`mcp__Consensus__search`). That search gives the title, first author, year, venue and DOI. Volume, issue, pages and full author lists were then checked on repository, catalogue or index pages where one could be fetched.

The allowlist blocked or returned empty pages for IEEE Xplore, ScienceDirect, SpringerLink, Wiley, ACM DL, dblp (Anubis), Crossref and OpenAlex. Many entries therefore have only a confirmed DOI, year and venue.

**Field policy.**
- `volume`, `number` and `pages` are in the .bib only where a source I viewed confirmed them. Otherwise they are left out. The "Omitted (raw values)" column lists the dropped raw values so they can be checked against the publisher PDF.
- Co-authors listed as "raw" in the "Co-authors" column were taken from the input string and not checked independently. Only the first author was confirmed for them.
- Where the raw string said "et al.", the .bib uses `and others`. **These author lists must be completed before submission.**
- "Consensus" in the Source column means the Consensus search record, which links to the given DOI.

| ID | Verdict | What was corrected / notes | Co-authors | Omitted (raw values) | Source checked |
|---|---|---|---|---|---|
| S1 | resolved | — | confirmed | — | https://researchconnect.stonybrook.edu/en/publications/enabling-resilient-microgrid-through-programmable-network/ ; Consensus |
| S2 | resolved | Venue confirmed as Proc. 1st ACM Workshop on Cyber-Physical System Security (CPSS '15) | confirmed | pp. 61–68 | Consensus (DOI 10.1145/2732198.2732203); https://www.ideals.illinois.edu/items/100599 |
| S3 | **corrected** | The raw string gave the first author as "Tong, D.". The first author is **Duan, Tong**; the raw string had given name and surname swapped. The official title is hyphenated "Dataplane-Based". | confirmed (Duan, Dinavahi) | 19(7), 8148–8158 | Consensus; https://era.library.ualberta.ca/items/562845ac-2a18-4c64-a664-01a5681d6f6c (AAM) |
| S4 | resolved | — | raw | 12, 63400–63416 | Consensus; https://doaj.org/article/28392c0fab324f2ba995e3aaf07f0969 |
| S5 | resolved | — | raw | 18(2), 1430–1444 | Consensus; https://ieeexplore.ieee.org/document/9317839/ (search hit only) |
| S6 | resolved (year flagged) | Consensus gives the year as 2025, which is probably the online-first year. The raw 2026 issue year is kept but was not confirmed. | raw | 89, art. 5 | Consensus (DOI 10.1007/s11235-025-01381-0) |
| S7 | resolved | DOI confirmed. Consensus gives no booktitle, so "HotSDN" comes from the raw string. The DOI prefix belongs to the HotSDN '12 proceedings. | raw | pp. 7–12 | Consensus |
| S8 | resolved (year flagged) | Consensus gives 2019, probably the online year. The raw 2020 issue year is kept but was not confirmed. | raw | 22(1), 472–503 | Consensus |
| S9 | resolved | — | confirmed | — | https://researchspace.csir.co.za/signposting/describedby/116ea996-a138-4669-a9b2-1da23f27d1ac |
| S10 | resolved | — | raw | 15(3), 991–1005 | Consensus |
| S11 | resolved | — | confirmed | — | https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/138562/Details |
| S12 | resolved | — | confirmed | — | https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/69632/Details |
| S13 | resolved | — | confirmed | — | https://certs.lbl.gov/node/8009.html |
| S14 | resolved | — | raw | 147, 112–131 | Consensus; https://www.sciencedirect.com/science/article/abs/pii/S1389128618310417 (search hit only) |
| S15 | resolved | — | confirmed | — | https://discovery.fiu.edu/display/pub113533 |
| S16 | resolved | The "Agnew Jr." form is correct. The arXiv preprint (2212.09990) was replaced by the published PESGM 2023 version. | confirmed | — | https://www.pnnl.gov/publications/distributed-software-defined-network-architecture-smart-grid-resilience-denial-service ; Consensus |
| S18 | resolved | — | raw | 31(5), 21–27 | Consensus |
| S19 | resolved | — | raw | 18(8), 1339–1342 | Consensus |
| S20 | resolved | Second author's full form is "Sufyan T. Faraj Al-Janabi" | confirmed | — | https://doaj.org/article/728c2eed20554535a6d7e42d7236569c |
| S21 | resolved | — | confirmed | — | https://doaj.org/article/78afbaf9e7b7463488e95a2479ba146c |
| S22 | resolved | — | raw | pp. 1–9 | Consensus |
| S23 | resolved | — | raw | 163, 35–50 | Consensus |
| S24 | resolved | — | confirmed | — | https://journal.hep.com.cn/dcn/EN/1218233471832306405 |
| S25 | resolved | — | raw | 35, art. 101842 | Consensus |
| S26 | resolved | — | confirmed | — | https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/138563/Details |
| S29 | resolved | — | confirmed | pp. 411–440 (dblp record has no pages) | https://dblp1.uni-trier.de/pers/hb/i/Imada:Ryo.html |
| S30 | resolved | — | n/a | — | https://en.wikipedia.org/wiki/Wilcoxon_signed-rank_test ; https://en.wikipedia.org/wiki/Frank_Wilcoxon (secondary sources) |
| S32 | resolved | — | n/a | vol. 3, art. 11.IT.3.1 | Consensus |
| S33 | resolved | DOI 10.2307/4615733 added (missing in the raw string) | n/a | — | https://en.wikipedia.org/wiki/Holm%E2%80%93Bonferroni_method (secondary); Consensus |
| S35 | resolved | — | confirmed | art. e12801 | https://doaj.org/article/b544dc46c63347fbb5e5329facd4e384 |
| S36 | resolved | — | n/a | — | https://dspace.lib.ntua.gr/xmlui/handle/123456789/19533?show=full |
| R3 | resolved | DOI added | raw | — | Consensus (DOI 10.1109/AISP61396.2024.10475281) |
| R4 | resolved | DOI added. The raw author list was truncated ("et al."). | **incomplete → `and others`** | 133, 115–128 | Consensus (DOI 10.1016/j.comcom.2018.08.003) |
| R5 | resolved (year flagged) | DOI added. Consensus gives 2019 (online). The search-result page title confirms Vol. 31, Issue 2, e3761, and year 2020 is kept to match. The raw author list was truncated. | **incomplete → `and others`** | — | Consensus; https://onlinelibrary-wiley-com-443.webvpn.zafu.edu.cn/doi/epdf/10.1002/ett.3761 (search hit title) |
| R6 | resolved | DOI added | confirmed | 48(9), 2809–2823 | Consensus; https://datalearner.com/academic/journal-papers/0924-669X/volumes-and-issues/871/paper-detail/7824 |
| R12 | resolved | DOI added | raw | 27(3), 1311–1326 | Consensus; https://link.springer.com/article/10.1007/s11036-021-01894-3 (search hit only) |
| R14 | resolved | DOI added | confirmed | — | https://pureportal.bcu.ac.uk/en/publications/an-adapted-nondominated-sorting-genetic-algorithm-iii-nsga-iii-wi/ |
| R19 | resolved | DOI added. The surname "Frdiesa" looks like a typo but is correct (single author, Musie Frdiesa). | n/a | 31(2), 142–154 | Consensus (DOI 10.1007/s10776-024-00620-6) |
| R20 | resolved | DOI added | raw | 241, art. 108330 | Consensus (DOI 10.1016/j.knosys.2022.108330) |
| R31 | resolved (year flagged) | DOI added. Consensus gives 2021 (online). The raw 2022 issue year is kept but was not confirmed. | raw | 35(4), e5056 | Consensus |
| R44 | resolved | DOI added. Full author list confirmed. | confirmed | art. 660 | https://ubmr.hds.hebis.de/EdsRecord/edssjs%252Cedssjs.BE4BA82C ; Consensus |
| R50 | resolved (year flagged) | DOI added. Consensus gives 2021 (online). The raw 2022 issue year is kept but was not confirmed. | raw | 78(4), 5626–5649 | Consensus |
| R51 | resolved | DOI added. Surname capitalised as "Firouz" (the raw string had "firouz"). The raw author list was truncated. | **incomplete → `and others`** | 30(3), art. 51 | Consensus (DOI 10.1007/s10922-022-09650-y) |
| R55 | resolved | DOI added | raw | 36(24), e8254 | Consensus |
| R63 | resolved | DOI added. The raw author list was truncated. | **incomplete → `and others`** | 29, art. 109631 | Consensus (DOI 10.1016/j.rineng.2026.109631) |
| R64 | resolved | DOI added. The raw author list was truncated. | **incomplete → `and others`** | 242, art. 104253 | Consensus (DOI 10.1016/j.jnca.2025.104253) |
| D2 | resolved | DOI added | raw | 96, 270–282 | Consensus |
| D8 | **corrected** | The raw string gave **2018** and no edition. The chapter is in the **3rd edition (2019)** of the Handbook of Metaheuristics, eds. Gendreau and Potvin, Springer ISOR series, pp. 311–351, DOI 10.1007/978-3-319-91086-4_10. Consensus gave the 2nd-edition DOI (978-1-4419-1665-5_8, which has different pages), so that DOI was not used. | confirmed | — | https://ideas.repec.org/h/spr/isochp/978-3-319-91086-4_10.html |
| D12 | resolved | DOI added. The second author's spelling "Etemedi" comes from the raw string and was not confirmed; check it against the PDF. | raw | 228, art. 107984 | Consensus |
| D18 | resolved | DOI added | raw | 38(3), e6095 | Consensus |
| D39 | resolved | DOI added | confirmed | — | https://researchdata.edu.au/internet-topology-zoo-data-set/4045587 |
| X1 | resolved | Pages and DOI added | confirmed | — | https://repository.ias.ac.in/9403 |
| X2 | resolved | Pages and DOI added | confirmed | — | https://scholars.cityu.edu.hk/en/publications/moead-a-multiobjective-evolutionary-algorithm-based-on-decomposit/ |
| X3 | resolved | Pages and DOI added | confirmed | — | https://ls11-www.cs.tu-dortmund.de/people/beume/ ; Consensus (DOI) |
| X4 | resolved | DOI added | n/a | 10(1) (pages not in raw) | Consensus (DOI 10.1109/TEVC.2005.851274) |
| X5 | resolved | Pages and DOI added | confirmed | — | https://github.com/wangyexiang/pymoo (README citation); Consensus |
| X6 | resolved | Pages and DOI added | n/a | — | https://mlanthology.org/mlj/2001/breiman2001mlj-random |
| X7 | resolved | Issue, pages and DOI added. The "(HiGHS)" annotation was removed from the reference itself. | confirmed | — | https://ftp.fau.de/cran/web/packages/highs/citation.html |
| X8 | resolved | DOI added. Book editors and chapter pages were not confirmed and are left out. | raw | — | Consensus (DOI 10.1007/978-3-642-12331-3_2) |
| X9 | resolved (year flagged) | DOI added. Consensus gives 2009 (online). The raw 2010 issue year is kept but was not confirmed. | raw | 55(3) | Consensus (DOI 10.1002/net.20371) |
| X10 | resolved | Pages and DOI added | n/a | — | https://en.wikipedia.org/wiki/Friedman_test (secondary) |
| X11 | resolved | Issue and pages added | n/a | — | https://www.jmlr.org/papers/v7/demsar06a.html |
| X12 | resolved | DOI added. The "(hypervolume)" annotation was removed. This paper introduces SPEA and its coverage metric, the origin of the hypervolume indicator; check that this is what the manuscript cites it for. | raw | 3(4) | Consensus (DOI 10.1109/4235.797969) |

## Summary
- **Resolved: 61** (6 of them with the year flagged: S6, S8, R5, R31, R50, X9). **Corrected: 2** (S3, D8). **Dropped: 0.** Duplicates: none.
- **Before submission, complete the co-authors** for R4, R5, R51, R63 and R64.
- **Check the year** for S6, S8, R31, R50 and X9 (online-first year versus issue year).
- **Restore the omitted volume and pages** after checking them against the publisher PDF. The raw values are listed in the "Omitted" column.

| kariv1979algorithmic | added at Section 3 (hardness proof) | resolved: DOI 10.1137/0137041 (epubs.siam.org) |
| garey1979computers | added at Section 3 (bin packing) | standard monograph, W. H. Freeman 1979 |
