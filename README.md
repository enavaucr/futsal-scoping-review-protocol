# AI-Based Video Analysis for Performance Assessment in Futsal: PRISMA-ScR Protocol & Scoping Review (v4.1)

[![PRISMA-ScR](https://img.shields.io/badge/Standard-PRISMA--ScR%20%7C%20PRISMA--S-1f618d.svg)](protocol/PRISMA_ScR_checklist.md)
[![UCR Project](https://img.shields.io/badge/UCR%20Project-Pry01--135--2026-27ae60.svg)](protocol/ucr_project_alignment.md)
[![Screening Progress](https://img.shields.io/badge/Screening-300%2F3125%20(Pilot%20100%2F100%20Done)-167a70.svg)](protocol/manual_pilot_guide_mariana_yoselin.md)
[![Manuscript](https://img.shields.io/badge/Release-v4.1%20(EN%20%2B%20ES)-16324f.svg)](main_v4.pdf)
[![License: MIT + CC BY 4.0](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-555555.svg)](LICENSE)

Official open-science GitHub release package for the *International Journal of Computer Science in Sport* (IJCSS) scoping review protocol and empirical screening audit:

> **Artificial Intelligence-Based Video Analysis for Performance Assessment in Futsal: A PRISMA-ScR Protocol and Scoping Review**  
> *Sede de Occidente, Universidad de Costa Rica — Project Pry01-135-2026 (2026–2027)*

This repository archives the complete **v4.1** publication-formatted manuscripts (English 25 pp. and Spanish 26 pp., LaTeX + compiled PDFs), verbatim PRISMA-S search strings, blinded and consolidated reviewer Excel workbooks (`N = 3,125` deduplicated records; `300/3,125` completed including `100/100` calibration pilot + `200` extended wave), audited nodal anchor corpus (`N = 23`), FIFA Futsal 2024–2025 regulatory and visual annotation specifications, deterministic Python screening/reproducibility scripts, GitHub Actions CI verification, and an executed Jupyter notebook reproducing every **Bibliometric**, **300-Record Pilot**, **Two-Tier PRISMA-aligned SNAM** (Watson et al., 2021), and **Seven-Stage Nodal Evidence & Gap Map** figure and table.

> **Methodological Integrity Policy (v4.1):** Every quantitative computation in this repository is strictly grounded in audited PRISMA-ScR bibliographic records, human screening outcomes (`n = 300`), and published nodal evidence (`N = 23`). Synthetic football-to-futsal geometric or xG extrapolations are excluded; candidate spatial predictors (such as unobstructed shooting-angle occlusion from Hassani & Lotfi, 2023) are documented faithfully as published football findings and testable feature specifications awaiting calibration on empirical UCR futsal match footage. Because the submitted consolidated screening workbook stores consensus decisions in a single column, pairwise pre-consensus Cohen's $\kappa$ and PABAK are transparently left pending until separate individual pre-consensus workbooks are archived.

---

## Repository Structure

```text
github_futsal_prisma_scr_v4/
├── main_v4.tex / main_v4.pdf                   # v4.1 journal-formatted LaTeX manuscript & PDF (English, 25 pp.)
├── main_v4_es.tex / main_v4_es.pdf             # v4.1 journal-formatted LaTeX manuscript & PDF (Spanish, 26 pp.)
├── appendix_search_strings_v4.tex              # Verbatim PRISMA-S search strings (English)
├── appendix_search_strings_v4_es.tex           # Verbatim PRISMA-S search strings (Spanish headers)
├── README.md                                   # Repository overview, key empirical findings & quick-start guide
├── CITATION.cff                                # Standardized academic citation metadata (v4.1.0)
├── LICENSE                                     # MIT (code/notebooks) + CC BY 4.0 (protocols/data/figures)
├── CONTRIBUTING.md                             # Blinded reviewer workflow, commit rules & CI checklist
├── requirements.txt                            # Pinned minimum Python dependencies
├── .gitignore / .gitattributes                 # Git hygiene & Overleaf sync configuration
├── .github/
│   └── workflows/
│       └── verify_reproducibility.yml          # GitHub Actions CI: 3,125 + 300-pilot + full script verification
├── protocol/
│   ├── PRISMA_ScR_checklist.md                 # 22-item PRISMA-ScR checklist mapped to main_v4 (v4.1)
│   ├── screening_and_charting_protocol.md      # Eligibility, Option B split, dropdowns & Two-Tier SNAM spec
│   ├── manual_pilot_guide_mariana_yoselin.md   # Spanish operational guide + 5 actionable Maybe adjudication rules
│   └── ucr_project_alignment.md                # Engineering alignment with UCR Project Pry01-135-2026
├── rules/
│   ├── futsal_rules_2024_2025.md               # FIFA Futsal 2024–25 regulatory constraints for AI modelling
│   ├── annotation_and_event_taxonomy.md        # 5 visual classes (Roboflow), 17 events & futsal KPIs
│   └── repository_governance.md                # Screening integrity, non-extrapolation & versioning rules
├── data/
│   ├── Futsal screening – Mariana.xlsx         # Original blinded workbook: 100 Pilot + 1,935 Screening
│   ├── Futsal screening – Yoselin.xlsx         # Original blinded workbook: 100 Pilot + 1,935 Screening
│   ├── Futsal screening – Mariana y Yoselyn completo.xlsx # Completed 300-record Pilot + Extended wave
│   ├── screening_corpus_master_3125.csv        # Consolidated master corpus (300 decided + 2,825 pending)
│   ├── search_corpus_summary.csv               # Nov 2026 database & concept-block yields (5,571 exported)
│   ├── deduplication_summary.csv               # Deduplication & retraction audit (5,571 → 3,125)
│   ├── nodal_papers_corpus.csv                 # Curated N = 23 nodal anchor papers + 6 transparency metrics
│   ├── nodal_method_matrix.csv                 # Nodal paper method incidence matrix
│   └── outputs/                                # Programmatically generated v4.1 CSVs, JSONs & 56-item Maybe queue
├── scripts/
│   ├── consolidate_screening_prisma.py         # Integrates 300 completed decisions & updates master CSV/PRISMA counts
│   ├── evaluate_pilot_agreement.py             # Audits 300 decisions, chi-square tests, CIs & 56-item Maybe queue
│   └── run_bibliometric_pipeline.py            # Regenerates all 7 v4.1 PDF/PNG figures & audit CSVs/JSONs
├── notebooks/
│   └── bibliometric_snam_analysis.ipynb        # Executed v4.1 Jupyter notebook reproducing all quantitative results
├── figures/
│   ├── fig_search_corpus_audit.{png,pdf}       # Fig. 3: PRISMA-S yields, funnel & live 300/3,125 progress
│   ├── fig_corpus_bibliometrics_3125.{png,pdf} # Fig. 4: 2010–2026 growth, top venues & Watson bubble plot
│   ├── fig_pilot_screening_300.{png,pdf}       # Fig. 5 (NEW v4.1): 300-record outcomes, SNAM validation & CIs
│   ├── fig_nodal_evidence_gap_matrix.{png,pdf} # Fig. 6: 23x7 Nodal Evidence & Gap Map + RQ1–RQ5 gaps
│   ├── fig_snam_stratified_networks.{png,pdf}  # Fig. 7: Tier-1 PRISMA-aligned SNAM (Futsal vs Indoor vs Football)
│   ├── fig_fiedler_seriated_heatmap.{png,pdf}  # Fig. 8: Normalized Laplacian Fiedler seriation & centrality ranks
│   └── fig_nodal_bibliometrics.{png,pdf}       # Fig. 9: Nodal corpus (N=23), 19/23 recall & reproducibility audit
└── references/
    ├── references.bib                          # Complete BibTeX library (26 entries)
    └── nodal_papers_audit.md                   # Provenance, deduplication & 19/23 search-pool recall audit
```

---

## Key Empirical PRISMA-ScR Findings (v4.1)

| Pillar | Audited Empirical Metric | Significance for PRISMA-ScR |
|---|---|---|
| **PRISMA-S Multi-Database Audit** | **5,571** exported → **3,125** unique non-retracted (`-8` out-of-scope, `-2,421` duplicates, `-17` retractions) | **42.1% (1,315/3,125)** overall and **36.4% (56/154)** of human-confirmed inclusions are exclusive to a single index (Scopus 31, WoS 12, IEEE 9, SPORTDiscus 4). |
| **300-Record Pilot & Extended Wave** | **300 / 3,125 (9.6%)** decided (`100/100` pilot + `200` extended; `0` coding errors): **154 Include** (`68 FT-*`, `86 ABS-other`), **56 Maybe**, **90 Exclude** | Zero drift across waves ($\chi^2 = 0.352, p = 0.839$); 56 annotated `Maybe` items yield 5 actionable adjudication rules (`pilot_maybe_adjudication_queue.xlsx`); Option B cuts full-text load by **57.2%** (`699 ± 136 FT-*` vs. `934 ± 135 ABS-other`). |
| **Empirical Tier-1 SNAM Validation** | Human outcomes vs. 4 Tier-1 SNAM strata: $\chi^2 = 40.864, \mathrm{df} = 6, p = 3.08 \times 10^{-7}$ | Unstratified *Other/Generic CV* excluded at **66.7%** (`17/18` *Not a team sport*); **97.0%** (`32/33`) of futsal exclusions are *No PA method*, confirming Block A sensitivity. |
| **Tier-1 PRISMA-Aligned SNAM** | Strong-tie density ($\ge 1\%$): **Futsal `0.152`** vs. Indoor Court `0.514` vs. Football `0.686` ($\lambda_2 = 0.788$) | Reveals a **4.5× structural sparsity gap**: only **22 (2.5%)** futsal records mention CV/tracking/calibration and **0 standard FIFA futsal xG models** exist globally (vs. 188 in football). |
| **Nodal Evidence & Gap Map ($N=23$)** | **19/19 (100%)** indexed recall; mean **2.43 / 7** stages/paper; **2 / 23 (8.7%)** bridge CV → metrics; **0 / 23** full end-to-end | Exposes severe disciplinary fragmentation and acute futsal-specific gaps: **1/10** calibration, **2/10** detection/tracking, **0/10** xG models, **0/10** open-data/code/XAI. |
| **Reproducibility Audit ($N=23$)** | **50.0%** no open dataset; **65.0%** no open code; **47.4%** no unseen-data validation | Establishes open-science targets for UCR Project Pry01-135-2026 (250+ annotated futsal video sequences). |

---

## Quick Start: Local Reproduction

```bash
# 1. Create virtual environment & install dependencies
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux / macOS:      source .venv/bin/activate
pip install -r requirements.txt

# 2. Consolidate completed 300-record Excel workbook into master CSV & PRISMA counts
python scripts/consolidate_screening_prisma.py

# 3. Audit 300-record pilot + extended wave, chi-square tests, CIs & 56-item Maybe queue
python scripts/evaluate_pilot_agreement.py

# 4. Regenerate all 7 publication-grade figures (PDF + 300 DPI PNG) & CSV/JSON outputs
python scripts/run_bibliometric_pipeline.py

# 5. Re-execute the complete Jupyter notebook end-to-end
jupyter nbconvert --to notebook --execute --inplace notebooks/bibliometric_snam_analysis.ipynb
```

---

## Publishing to GitHub (`enavaucr/futsal-scoping-review-protocol`)

This folder is structured to initialize and push directly to GitHub (and sync cleanly with Overleaf):

```bash
cd github_futsal_prisma_scr_v4
git init -b main
git add .
git commit -m "release(v4.1): 300-record pilot audit, journal-formatted EN/ES manuscripts, SNAM & Nodal EGM"
git remote add origin https://github.com/enavaucr/futsal-scoping-review-protocol.git
git push -u origin main
```

Once pushed, GitHub Actions (`.github/workflows/verify_reproducibility.yml`) automatically verifies the 3,125-record master CSV (with 300 decided rows), all 23 nodal papers, all 7 publication figures, and clean execution of every Python pipeline script on every commit and pull request.

---

## Acknowledgments

This work is supported by the **High-Performance Computing Cluster of the Universidad de Costa Rica**, the **Vicerrectoría de Investigación de la Universidad de Costa Rica**, and the **Coordinación de Investigación de la Sede de Occidente** under **Project Pry01-135-2026** (*Implementación de un protocolo para el análisis del rendimiento deportivo mediante videos, utilizando algoritmos de inteligencia artificial: una aplicación en Fútbol Sala*), in collaboration with the **men's and women's futsal teams of the Universidad de Costa Rica, Sede de Occidente**.
