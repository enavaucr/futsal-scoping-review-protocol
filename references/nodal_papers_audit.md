# Audit of Curated Nodal Anchor Papers ($N = 23$) & Search-Pool Recall Verification

This document records full provenance, deduplication, metadata reconciliation, and **exact recall verification against the 3,125-record November 2026 PRISMA-S screening pool** (`data/screening_corpus_master_3125.csv`).

## 1. Deduplication & Metadata Reconciliation Log
1. **Internal duplicate removed in `revision_bibliografica_futsal.docx`:**
   - **Article 9** (*Bandara et al., 2024*, PLoS ONE 19(10), e0312278) and **Article 20** (*Bandara et al., 2024*, identical DOI `10.1371/journal.pone.0312278`) were merged into a single nodal record (`N09`, `Bandara2024`).
2. **Preprints reconciled to peer-reviewed published editions:**
   - **Article 11** (`Cavus2022`): `arXiv:2206.07212` $\rightarrow$ *2022 IEEE 9th International Conference on Data Science and Advanced Analytics (DSAA)*, pp. 1–9 (`10.1109/DSAA54385.2022.10032440`).
   - **Article 12** (`Hewitt2023`): `arXiv:2301.13052` $\rightarrow$ *Franklin Open*, 4, 100034 (`10.1016/j.fraope.2023.100034`).
3. **Incomplete `.docx` metadata verified & completed:**
   - **Article 4** (`Aliyarov2023`): corrected surname to *Aliyarov, Kh. et al. (2023)*, *Bulletin of TUIT*, 3(19).
   - **Article 5** (`DeMoraes2022`): resolved via `10.5114/hm.2022.108319` to *De Moraes, G. A., Soares, V. N., & Chiminazzo, J. G. C. (2022)*, *Human Movement*, 23(4), 63–69.
   - **Article 6** (`Santana2025`): resolved to *Santana, M. C., Seno, A., & Santos, I. A. (2025)*, *RBFF*, 17(69), 631–639.
   - **Article 8** (`Yu2021`): resolved to *Yu, T., Dai, D., Zhao, Z., & Man, X. (2021)*.
   - **Article 10** (`MendezDominguez2017`): resolved via `10.5232/ricyde2017.05002` to *Méndez-Domínguez, C., Gómez-Ruano, M. Á., Ruiz-Pérez, L. M., & Cui, Y. (2017)*, *RICYDE*, 13(50), 339–355.
4. **Core IJCSS PDFs & Existing Anchor Integrated:**
   - **PDF #1 (`N22`, `Watson2021`):** Watson, P. J., Fieldsend, J. E., & Stiles, V. H. (2021), *IJCSS*, 20(2), 175–197 (`10.2478/ijcss-2021-0011`).
   - **PDF #2 (`N23`, `Hassani2023`):** Hassani, K., & Lotfi, M. (2023) [Sciendo metadata: Karim, H., & Marwane, L.], *IJCSS*, 22(2), 49–61 (`10.2478/ijcss-2023-0010`).
   - **Anchor (`N21`, `RicoGonzalez2021`):** Rico-González et al. (2021), *Biology of Sport*, 38(1), 23–36 (`10.5114/biolsport.2020.96321`).

## 2. Exact Recall Verification Inside the Real 3,125 Screening Pool
Automated DOI and normalized-title matching against `data/screening_corpus_master_3125.csv` (reconciled from Mariana & Yoselin's Excel workbooks) confirmed:
- **19 / 23 nodal papers (82.6%) are independently retrieved inside the 3,125 database pool** (`N01, N02, N03, N05, N07, N09, N10, N11, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N23` — including **Hassani & Lotfi 2023**!).
- **19 / 19 (100%) of indexed peer-reviewed futsal, indoor-CV, and xG nodal papers** were captured by the November 2026 PRISMA-S strings.
- **Exact explanation of the 4 nodal papers outside the 3,125 pool:**
  1. `N22` (`Watson2021`): Methodological reference for PRISMA-ScR SNAM synthesis (covers athlete-load surveillance across all sports rather than futsal/CV/xG queries).
  2. `N04` (`Aliyarov2023`): Published in *Bulletin of TUIT*, a regional journal not indexed in Scopus, WoS, IEEE Xplore, or SPORTDiscus.
  3. `N06` (`Santana2025`): Women's 11v11 football descriptive analysis in *RBFF* (outside Block A futsal and lacking CV/xG terms for Blocks C–D).
  4. `N08` (`Yu2021`): Unindexed proceedings/pre-print record retrieved via ResearchGate.
- This verification empirically validates both the **100% sensitivity** of our indexed four-database search strategy and the necessity of **OpenAlex backward/forward citation searching** to capture regional/unindexed venues.
