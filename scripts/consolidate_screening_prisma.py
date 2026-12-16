"""
Full-Screening Consolidation, PRISMA 2020 Count Generator, and Tier-2 SNAM Bridge (v4.1).

Reads:
  - data/Futsal screening – Mariana.xlsx  (100 Pilot + 1,935 Screening -> assignment metadata)
  - data/Futsal screening – Yoselin.xlsx  (100 Pilot + 1,935 Screening -> assignment metadata)
  - data/Futsal screening – Mariana y Yoselyn completo.xlsx (when present -> consolidated pilot + extended decisions)

Capabilities:
  1. Reconciles all 3,125 unique deduplicated non-retracted records (PF3-00001..PF3-03148):
       - 100 Pilot (dual: Mariana + Yoselin)
       - 845 Futsal Block A (dual: Mariana + Yoselin)
       - 1,090 Other Sports (single: Mariana)
       - 1,090 Other Sports (single: Yoselin)
  2. Integrates the 300 completed consolidated decisions from Mariana & Yoselyn's combined workbook
     (100/100 original calibration pilot + 200 extended screening wave) while tracking the remaining 2,825 pending records.
  3. Computes exact PRISMA 2020 Figure 1 screening progress tallies (included FT-* by route,
     ABS-other, Maybe pending adjudication, excluded total & by dropdown reason, pending remainder).
  4. Exports the clean master dataset data/screening_corpus_master_3125.csv and data/outputs/prisma_screening_progress.json.
"""

from pathlib import Path
import json
import pandas as pd
from evaluate_pilot_agreement import cohens_kappa

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = DATA_DIR / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MARIANA_XLSX = DATA_DIR / "Futsal screening – Mariana.xlsx"
YOSELIN_XLSX = DATA_DIR / "Futsal screening – Yoselin.xlsx"
COMBINED_XLSX = DATA_DIR / "Futsal screening – Mariana y Yoselyn completo.xlsx"


def load_and_consolidate():
    mp = pd.read_excel(MARIANA_XLSX, sheet_name="Pilot")
    ms = pd.read_excel(MARIANA_XLSX, sheet_name="Screening")
    yp = pd.read_excel(YOSELIN_XLSX, sheet_name="Pilot")
    ys = pd.read_excel(YOSELIN_XLSX, sheet_name="Screening")

    pilot_ids = set(mp["ID"])
    dual_futsal_ids = set(ms["ID"]) & set(ys["ID"])
    mariana_only_ids = set(ms["ID"]) - set(ys["ID"])
    yoselin_only_ids = set(ys["ID"]) - set(ms["ID"])

    m_all = pd.concat([mp, ms], ignore_index=True)
    y_all = pd.concat([yp, ys], ignore_index=True)

    meta_cols = [
        "ID", "Title", "Abstract", "Year", "Authors", "Journal", "Keywords",
        "Language", "Type", "DOI", "Link", "Databases", "Volume", "Issue",
        "Pages", "ISSN", "Corrections to the record",
    ]
    base = pd.concat([m_all[meta_cols], y_all[meta_cols]], ignore_index=True).drop_duplicates(subset=["ID"])

    m_dec = m_all[["ID", "Decision", "Route (if included)", "Reason (if excluded)", "Note"]].rename(
        columns={
            "Decision": "Decision_Mariana",
            "Route (if included)": "Route_Mariana",
            "Reason (if excluded)": "Reason_Mariana",
            "Note": "Note_Mariana",
        }
    )
    y_dec = y_all[["ID", "Decision", "Route (if included)", "Reason (if excluded)", "Note"]].rename(
        columns={
            "Decision": "Decision_Yoselin",
            "Route (if included)": "Route_Yoselin",
            "Reason (if excluded)": "Reason_Yoselin",
            "Note": "Note_Yoselin",
        }
    )

    master = base.merge(m_dec, on="ID", how="left").merge(y_dec, on="ID", how="left")
    master = master.sort_values("ID").reset_index(drop=True)

    # Merge consolidated decisions from Mariana & Yoselyn's combined workbook when present
    if COMBINED_XLSX.exists():
        cp = pd.read_excel(COMBINED_XLSX, sheet_name="Pilot")
        cs = pd.read_excel(COMBINED_XLSX, sheet_name="Screening")
        c_all = pd.concat([cp, cs], ignore_index=True)
        c_dec = c_all[c_all["Decision"].notna()][
            ["ID", "Decision", "Route (if included)", "Reason (if excluded)", "Note"]
        ].drop_duplicates(subset=["ID"]).rename(
            columns={
                "Decision": "Decision_Consolidated",
                "Route (if included)": "Route_Consolidated",
                "Reason (if excluded)": "Reason_Consolidated",
                "Note": "Note_Consolidated",
            }
        )
        master = master.merge(c_dec, on="ID", how="left")
    else:
        for col in ["Decision_Consolidated", "Route_Consolidated", "Reason_Consolidated", "Note_Consolidated"]:
            master[col] = pd.NA

    def assign_group(rec_id):
        if rec_id in pilot_ids:
            return "Pilot_Dual_M_Y"
        if rec_id in dual_futsal_ids:
            return "Futsal_BlockA_Dual_M_Y"
        if rec_id in mariana_only_ids:
            return "Other_Single_Mariana"
        if rec_id in yoselin_only_ids:
            return "Other_Single_Yoselin"
        return "Unassigned"

    master["Screening_Assignment"] = master["ID"].apply(assign_group)

    # Determine effective screening status per row (prefers consolidated workbook when present)
    def resolve_status(row):
        dc = row["Decision_Consolidated"]
        if pd.notna(dc):
            return str(dc)
        grp = row["Screening_Assignment"]
        dm, dy = row["Decision_Mariana"], row["Decision_Yoselin"]
        rm, ry = row["Route_Mariana"], row["Route_Yoselin"]
        if grp in ("Pilot_Dual_M_Y", "Futsal_BlockA_Dual_M_Y"):
            if pd.isna(dm) or pd.isna(dy):
                return "Pending"
            if dm == dy and (dm == "Exclude" or str(rm) == str(ry)):
                return str(dm)
            return "Conflict_Needs_Consensus"
        elif grp == "Other_Single_Mariana":
            return "Pending" if pd.isna(dm) else str(dm)
        else:
            return "Pending" if pd.isna(dy) else str(dy)

    master["Consolidated_Status"] = master.apply(resolve_status, axis=1)
    return master


def main():
    master = load_and_consolidate()
    master.to_csv(DATA_DIR / "screening_corpus_master_3125.csv", index=False)

    assignment_counts = master["Screening_Assignment"].value_counts().to_dict()
    status_counts = master["Consolidated_Status"].value_counts().to_dict()

    decided = master[master["Consolidated_Status"].isin(["Include", "Exclude", "Maybe"])]
    inc_df = decided[decided["Consolidated_Status"] == "Include"]
    may_df = decided[decided["Consolidated_Status"] == "Maybe"]
    exc_df = decided[decided["Consolidated_Status"] == "Exclude"]

    # Check dual-screened futsal agreement if separate blinded decisions exist
    fut_dual = master[master["Screening_Assignment"] == "Futsal_BlockA_Dual_M_Y"]
    fut_both = fut_dual[fut_dual["Decision_Mariana"].notna() & fut_dual["Decision_Yoselin"].notna()]
    fut_kappa = (
        cohens_kappa(fut_both["Decision_Mariana"], fut_both["Decision_Yoselin"], labels=["Include", "Exclude", "Maybe"])
        if len(fut_both) > 0
        else {"n": 0, "pct_agreement": None, "kappa": None, "pabak": None}
    )

    prisma_snapshot = {
        "total_records_screened_pool": int(len(master)),
        "screened_to_date_n": int(len(decided)),
        "screened_to_date_pct": round(100.0 * len(decided) / len(master), 1),
        "pending_count": int((master["Consolidated_Status"] == "Pending").sum()),
        "assignment_breakdown": assignment_counts,
        "consolidated_status_breakdown": status_counts,
        "included_fulltext_n": int(inc_df["Route_Consolidated"].fillna("").str.startswith("FT-").sum()),
        "included_abstract_other_n": int((inc_df["Route_Consolidated"] == "ABS-other").sum()),
        "included_routes_breakdown": inc_df["Route_Consolidated"].value_counts().to_dict(),
        "maybe_routes_breakdown": may_df["Route_Consolidated"].value_counts().to_dict(),
        "excluded_reasons_breakdown": exc_df["Reason_Consolidated"].value_counts().to_dict(),
        "pilot_100_completed_n": int(((master["Screening_Assignment"] == "Pilot_Dual_M_Y") & (master["Consolidated_Status"] != "Pending")).sum()),
        "extended_screening_completed_n": int(((master["Screening_Assignment"] != "Pilot_Dual_M_Y") & (master["Consolidated_Status"] != "Pending")).sum()),
        "futsal_dual_blinded_agreement": fut_kappa,
        "conflicts_needing_consensus": int((master["Consolidated_Status"] == "Conflict_Needs_Consensus").sum()),
    }

    with open(OUT_DIR / "prisma_screening_progress.json", "w", encoding="utf-8") as f:
        json.dump(prisma_snapshot, f, indent=2, ensure_ascii=False)

    conflicts = master[master["Consolidated_Status"] == "Conflict_Needs_Consensus"]
    if len(conflicts) > 0:
        conflicts.to_excel(OUT_DIR / "dual_screening_conflicts.xlsx", index=False)

    print("=== FULL-SCREENING CONSOLIDATION SNAPSHOT ===")
    print(json.dumps(prisma_snapshot, indent=2, ensure_ascii=False))
    print(f"Master corpus saved: {DATA_DIR / 'screening_corpus_master_3125.csv'}")


if __name__ == "__main__":
    main()
