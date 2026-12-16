# Screening, Routing, and Data Charting Operational Protocol (Version 4.1)

**Protocol Version:** v4.1 (Updated December 2026 — Completed 300-Record Pilot & Extended Screening Wave Integrated + Dedicated GitHub Release Package)  
**Target GitHub Repository:** `https://github.com/enavaucr/futsal-scoping-review-protocol` (clean release directory: `github_futsal_prisma_scr_v4/`)  
**Current Operational Status:** Search & deduplication completed (3,125 records); **300 / 3,125 unique records (9.6%) manually screened in `Futsal screening – Mariana y Yoselyn completo.xlsx`** (`100/100` original calibration pilot completed + `200` extended initial wave completed; `0/300` coding hygiene errors; `154` Include [`68` `FT-*`, `86` `ABS-other`], `56` annotated Maybe, `90` Exclude; `2,825` records remaining). Individual pre-consensus blinded pilot sheets remain archived for pairwise $\kappa$/PABAK calculation upon deposit.

---

## 1. Search Execution & Deduplication Summary (Completed 12–24 Nov 2026)
- **Databases searched (4):** Scopus (2,289), Web of Science Core Collection (1,693), IEEE Xplore (954), SPORTDiscus with Full Text (635) $\rightarrow$ **5,571 exported records**.
- **Pre-screening removals:**
  - Out-of-scope record types: **8** (5 IEEE book chapters, 3 SPORTDiscus trade items).
  - Duplicates removed via deterministic Python pipeline: **2,421** (1,825 DOI; 509 normalized title + year $\le 1$; 11 near-identical title $\ge 95\%$; 70 cross-language ISSN + year + first page + author surname; 6 multilingual manual audit).
  - Metadata enrichment logged in `Corrections to the record` across **223 records** (added DOIs, abstracts, article pages via Crossref/OpenAlex/publisher pages without adding new records).
  - Retracted publications removed (24 Nov 2026 OpenAlex + Crossref confirmation): **17**.
- **Final pool entering screening:** **3,125 unique non-retracted records** (`PF3-00001`–`PF3-03125`), reconciled into `data/screening_corpus_master_3125.csv`:
  - **Document types:** 1,849 journal articles (59.2%) and 1,276 conference papers (40.8%).
  - **Years:** 2010–2026 (plus 2 Web of Science Early Access items dated 2027: `PF3-01969`, `PF3-02756`).
  - **Exclusive database contributions in the 3,125 pool:** Scopus 530, IEEE Xplore 389, Web of Science 210, SPORTDiscus 186 (1,315 single-database exclusive records [42.1%]; 1,810 multi-database records [57.9%]).

---

## 2. Blinded Reviewer Workbooks & Option B Workload Split (Mariana & Yoselin)
- **Workbooks:** `data/Futsal screening – Mariana.xlsx` and `data/Futsal screening – Yoselin.xlsx` (private blinded copies; tabs: `Léame`, `Pilot`, `Screening`).
- **Stage 0 — Completed Manual Pilot Calibration & Extended Initial Wave (`n = 300 / 3,125`, `9.6%`):**
  - Consolidated workbook: `data/Futsal screening – Mariana y Yoselyn completo.xlsx` contains **300 unique decided rows** with **0/300 coding hygiene errors**:
    - **Original Calibration Pilot (`n = 100`, 100% completed):** `49` Include (`25 FT-*`, `24 ABS-other`), `20` Maybe (`10 FT-*`, `10 ABS-other`), `31` Exclude (`20` No PA method, `11` Not a team sport).
    - **Extended Screening Wave (`n = 200` from tail of both lists):** `105` Include (`43 FT-*`, `62 ABS-other`), `36` Maybe (`17 FT-*`, `19 ABS-other`), `59` Exclude (`33` No PA method, `25` Not a team sport, `1` Wrong study type). Homogeneity between waves: $\chi^2 = 0.352, \mathrm{df} = 2, p = 0.839$.
    - **Actionable Adjudication Queue (`data/outputs/pilot_maybe_adjudication_queue.xlsx`):** All **56 annotated `Maybe` records** classified into 5 operational boundary rules (`19` match play vs. isolated drills/skill tests; `11` broadcast/VR/spectator tools; `10` futsal borderline scope [surveys, gaze, load, injury, referees]; `9` multi-sport datasets; `7` review/notational/metadata checks) to be resolved prior to screening the remaining 2,825 records.
  - **Pairwise Pre-Consensus $\kappa$/PABAK Rule:** Because the submitted consolidated workbook stores a single consensus decision column, separate pre-consensus blinded pilot workbooks (`Futsal screening – Mariana.xlsx` & `Futsal screening – Yoselin.xlsx`) remain tracked by `python scripts/evaluate_pilot_agreement.py` to compute unweighted Cohen's $\kappa$ and PABAK as soon as individual files are deposited.
- **Stage 1 — Remaining Full Title/Abstract Screening (`2,825` records remaining of `3,125`):**
  - **Dual-screened futsal pool ($n = 845$ original; `51` already screened, `794` remaining):** All non-pilot Block A futsal records are embedded identically inside both reviewers' `Screening` tabs (reviewers remain blinded as to which rows are dual vs. single-assigned).
  - **Single-screened transferable pool ($n = 2,180$ original; `149` already screened [`67` Mariana, `82` Yoselin], `2,031` remaining):** Randomly split (`seed = 20261125`) across both reviewers.
  - After completion, run `python scripts/consolidate_screening_prisma.py` to merge decisions, export dual-screening conflicts for consensus/third-reviewer arbitration, and finalize PRISMA 2020 Figure 1 counts.

### Controlled Dropdown Vocabularies (Embedded in Both Excel Workbooks)
- **`Decision`:** `Include`, `Exclude`, `Maybe`
- **`Route (if included)`:** `FT-futsal` (all futsal), `FT-a-review` (reviews/surveys), `FT-b-dataset` (video/tracking/event datasets), `FT-c-xG` (xG/xA/xT/action-value models), `FT-d-indoor-CV` (indoor court-sport CV/tracking), `ABS-other` (all other eligible non-futsal studies, charted from abstract only).
- **`Reason (if excluded)`:** `Not a team sport`, `No performance-analysis method`, `Not transferable`, `Wrong study type`, `Wrong language`, `Retracted`.

---

## 3. Data Charting, Two-Tier SNAM & Nodal Evidence–Gap Map Protocol (v4.0)
- **Two-Level Charting:** Piloted on 10 studies per route; 100% independent verification of all futsal studies and 20% random verification of other-sport studies.
- **Strict Non-Extrapolation Rule (v4.0):** Quantitative analyses within this PRISMA-ScR are strictly restricted to empirical bibliographic evidence, corpus topology, and audited literature synthesis. Candidate cross-sport geometric features (such as Hassani & Lotfi's 2023 *Kos Angle*) are documented faithfully from their published football results and specified as empirical hypotheses for UCR Project `Pry01-135-2026` rather than simulated synthetically inside the scoping review.
- **Tier-1 SNAM (Pre-Screening Candidate-Corpus Landscape, Completed):** Stratified co-occurrence network analysis (Watson et al., 2021) across all 3,125 candidate records (Futsal $n=877$, Indoor Court $n=910$, Football $n=1,098$) using a transparent 15-node methodological dictionary to map field structure and empirically validate the four-block PRISMA-S design. Explicitly does **not** substitute for human screening.
- **Tier-2 SNAM (Post-Screening Definitive Evidence Network, Pending):** Executed via the identical Python SNAM engine on the **human-verified charted full-text matrix** (separating abstract-charted records) once Mariana and Yoselin complete screening and data charting.
- **Nodal Evidence & Gap Map ($N = 23$, Completed):** Maps all 23 curated nodal anchor papers across the 7 conceptual pipeline stages and PRISMA RQ1–RQ5, quantifying direct futsal coverage ($n=10$) vs. transferable evidence ($n=13$), pipeline fragmentation (mean `2.43/7` stages/paper), and zero-evidence gaps (`0/23` full end-to-end studies; `0/10` futsal xG and open-science/XAI studies).
