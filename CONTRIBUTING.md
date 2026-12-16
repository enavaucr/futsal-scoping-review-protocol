# Contributing & Reviewer Workflow Guidelines

Thank you for contributing to the **PRISMA-ScR Futsal AI Video Analysis Protocol & Scoping Review** repository (Universidad de Costa Rica, Sede de Occidente — Project Pry01-135-2026).

## 1. Strict Scientific Integrity & Non-Extrapolation Rules

1. **Never fabricate or simulate screening outcomes.**
   - Blinded manual pilot (`100` dual records) and main screening (`1,935` records per reviewer) are executed solely by **Mariana Soto-Bustamante** and **Yoselin Gamboa-Carballo** in their respective Excel workbooks.
   - Until separate pre-consensus reviewer pilot workbooks are archived and the remaining `2,825` records are completed, scripts and manuscripts must report exact live screening counts (`300/3,125` decided: `100/100` pilot + `200` extended wave; pairwise pre-consensus $\kappa$/PABAK pending).
2. **No synthetic football-to-futsal geometric or xG extrapolations.**
   - In v4.0+, quantitative analyses must directly serve PRISMA-ScR evidence synthesis, corpus bibliometrics, PRISMA-aligned SNAM topology, and the Nodal Corpus Evidence & Gap Map.
   - Published football parameters (e.g., Hassani & Lotfi, 2023) must be reported faithfully as published findings and candidate empirical predictors to be calibrated on real UCR futsal match video—never simulated synthetically.
3. **Preserve immutable archival files.**
   - Never overwrite the original `Screening` columns (`ID`, `Title`, `Abstract`, `Database`, `Concept Block`, `Screening_Assignment`) in `data/Futsal screening – Mariana.xlsx`, `data/Futsal screening – Yoselin.xlsx`, or `data/Futsal screening – Mariana y Yoselyn completo.xlsx`.
   - Reviewers only fill columns `Decision (Include/Exclude/Maybe)`, `Exclusion_Reason` (when excluding), and `Notes`.

## 2. Blinded Reviewer Workflow (Mariana & Yoselin)

1. Follow the step-by-step Spanish manual in [`protocol/manual_pilot_guide_mariana_yoselin.md`](protocol/manual_pilot_guide_mariana_yoselin.md).
2. Complete the **100-record dual pilot** independently without sharing decisions.
3. Submit completed workbooks via a dedicated branch (e.g., `screening/pilot-mariana`, `screening/pilot-yoselin`) or deliver them to the data coordinator.
4. Once both pilot workbooks are committed, run the automated calibration check:
   ```bash
   python scripts/evaluate_pilot_agreement.py
   ```
   - Target threshold: **Cohen's $\kappa \ge 0.70$** (or ≥85% raw agreement). If below threshold, hold a documented consensus meeting and log rule refinements in `protocol/screening_and_charting_protocol.md` before unlocking the remaining 3,025 records.
5. After full title/abstract screening finishes, run:
   ```bash
   python scripts/consolidate_screening_prisma.py
   ```
   This updates PRISMA Figure 1 tallies (`data/outputs/prisma_screening_progress.json`) and prepares the human-verified corpus for **Tier-2 definitive SNAM**.

## 3. Code, Notebook & Manuscript Verification Checklist

Before opening a pull request or tagging a new release:

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run all verification scripts cleanly (exit code 0):**
   ```bash
   python scripts/consolidate_screening_prisma.py
   python scripts/evaluate_pilot_agreement.py
   python scripts/run_bibliometric_pipeline.py
   ```
3. **Re-execute the Jupyter notebook end-to-end (if data or scripts changed):**
   ```bash
   jupyter nbconvert --to notebook --execute --inplace notebooks/bibliometric_snam_analysis.ipynb
   ```
4. **Recompile both LaTeX manuscripts (`main_v4.tex` & `main_v4_es.tex`):**
   ```bash
   pdflatex -interaction=nonstopmode main_v4.tex
   pdflatex -interaction=nonstopmode main_v4.tex
   pdflatex -interaction=nonstopmode main_v4.tex

   pdflatex -interaction=nonstopmode main_v4_es.tex
   pdflatex -interaction=nonstopmode main_v4_es.tex
   pdflatex -interaction=nonstopmode main_v4_es.tex
   ```
   Confirm zero undefined references/citations and clean figure rendering before committing.

## 4. Commit Message Conventions

Use clear, scoped prefixes:
- `protocol:` changes to PRISMA-ScR/PRISMA-S checklists or screening rules
- `screening:` updates to reviewer decisions or consensus adjudication logs
- `analysis:` updates to `scripts/` or `notebooks/bibliometric_snam_analysis.ipynb`
- `manuscript:` edits to `main_v4.tex`, `main_v4_es.tex`, appendices, or `references/references.bib`
- `ci:` updates to `.github/workflows/`
