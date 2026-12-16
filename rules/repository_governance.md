# Repository Governance, Blinded Screening Integrity, and Reproducibility Rules (Version 4.1)

## 1. Source-of-Truth, Version Preservation & GitHub Packaging
- **Active v4 Manuscripts:** `main_v4.tex` / `main_v4.pdf` (English), `main_v4_es.tex` / `main_v4_es.pdf` (Spanish), and verbatim search appendices `appendix_search_strings_v4.tex` / `appendix_search_strings_v4_es.tex`.
- **Archived v3 Manuscripts (Isolated outside working folder):** Legacy `main_v3.tex` / `main_v3.pdf`, `main_v3_es.tex` / `main_v3_es.pdf`, `appendix_search_strings_v3*.tex`, and `fig_kos_angle_futsal_adaptation.*` have been isolated in `../archivo_main_v3/` so the active project contains exclusively v4.1 files.
- **Clean GitHub Release Directory (`github_futsal_prisma_scr_v4/`):** Mirrors only the clean v4.1 release package (manuscripts, verbatim appendices, protocols, rules, blinded and consolidated 300-record workbooks, datasets, scripts, executed notebook, 7 v4.1 figures, `LICENSE`, `CONTRIBUTING.md`, `CITATION.cff`, and `.github/workflows/verify_reproducibility.yml`) ready for direct push to `https://github.com/enavaucr/futsal-scoping-review-protocol` and Overleaf synchronization.
- **Reviewer Workbooks (`data/Futsal screening – Mariana.xlsx`, `data/Futsal screening – Yoselin.xlsx`, and `data/Futsal screening – Mariana y Yoselyn completo.xlsx`):** Individual blinded assignment sheets plus the consolidated workbook capturing the first **300 / 3,125 screened records** (`100/100` calibration pilot + `200` extended wave). Keep individual pre-consensus copies separate so `evaluate_pilot_agreement.py` can audit pairwise Cohen's $\kappa$ and PABAK independently of consensus consolidation.
- **Consolidated Master Table (`data/screening_corpus_master_3125.csv`):** Reproducibly regenerated via `python scripts/consolidate_screening_prisma.py`.
- **Derived Outputs (`data/outputs/`) & Figures (`figures/`):** Regenerated deterministically via `scripts/run_bibliometric_pipeline.py` and `notebooks/bibliometric_snam_analysis.ipynb`.

## 2. Scientific Integrity, Non-Extrapolation & Two-Tier SNAM Rules
1. **No placeholder fabrication:** Completed initial screening counts (`300/3,125` screened: `154 Include [68 FT-*, 86 ABS-other]`, `56 Maybe`, `90 Exclude`) are reported verbatim, while remaining unscreened records (`2,825/3,125`) and pre-consensus pairwise $\kappa$ MUST remain transparently marked as pending until full screening and individual blinded files are archived.
2. **No synthetic parameter extrapolation in PRISMA-ScR (v4.0 rule):** Do not run synthetic geometric or predictive simulations based solely on football-trained parameters inside the scoping-review results. Report published findings of nodal papers faithfully (e.g., Hassani & Lotfi, 2023 football xG gains) and reserve empirical futsal calibration for real UCR video data in Project `Pry01-135-2026`.
3. **Strict Tier-1 vs. Tier-2 SNAM separation:**
   - **Tier-1 SNAM** operates on the 3,125 pre-screening candidate records (stratified by Futsal, Indoor Court, and Football) to audit the candidate literature landscape and empirically justify the four-block PRISMA-S architecture; it MUST always be labelled *pre-screening candidate corpus* and paired with absolute counts to control for search-block denominator asymmetry.
   - **Tier-2 SNAM** will be executed solely on the **human-verified charted full-text matrix** after screening and charting conclude.
4. **Deterministic seeds:** Screening split (`seed = 20261125`) and deterministic angular SNAM layouts ensure 100% reproducible outputs.

## 3. GitHub ↔ Overleaf Synchronization Workflow
1. `git pull origin main`
2. Run `python scripts/consolidate_screening_prisma.py` and `python scripts/evaluate_pilot_agreement.py`.
3. Run `python scripts/run_bibliometric_pipeline.py` and `jupyter nbconvert --to notebook --execute --inplace notebooks/bibliometric_snam_analysis.ipynb`.
4. Commit with conventional prefixes (`feat:`, `data:`, `manuscript:`, `protocol:`), push to GitHub, and pull in Overleaf (`pdfLaTeX` on `main_v4.tex` or `main_v4_es.tex`).
