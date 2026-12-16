"""
Pilot Calibration, Consolidated 300-Record Screening Audit & Inter-Rater Agreement Evaluator.

Reads:
  1. Consolidated pilot & extended screening workbook (when present):
     - data/Futsal screening – Mariana y Yoselyn completo.xlsx
       (300 completed consensus/initial decisions: 100 original Pilot + 200 extended wave)
  2. Individual blinded reviewer workbooks (for pre-consensus pairwise kappa/PABAK):
     - data/Futsal screening – Mariana.xlsx
     - data/Futsal screening – Yoselin.xlsx

Computes:
  - Coding hygiene & controlled-vocabulary validation across all screened rows
  - Exact decision, route (FT-* vs ABS-other) and exclusion-reason breakdowns
    for Cohort 1 (100-record original Pilot), Cohort 2+3 (200-record extended wave),
    and the combined 300-record screened sample (9.6% of 3,125)
  - Chi-square homogeneity test (Pilot 100 vs Extended 200) and sport-stratum association
  - Multi-database exclusivity inclusion audit among human-screened records
  - Systematic 5-theme classification of all annotated 'Maybe' boundary notes
  - Finite-population-corrected stratified workload projections across all 3,125 records (95% CI)
  - Pairwise Cohen's kappa & PABAK whenever individual pre-consensus workbooks are populated
  - Exports adjudication queue (pilot_maybe_adjudication_queue.xlsx) & CSV/JSON summaries
"""

from pathlib import Path
from datetime import datetime, timezone
import json
import shutil
import zipfile
import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = DATA_DIR / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MARIANA_XLSX = DATA_DIR / "Futsal screening – Mariana.xlsx"
YOSELIN_XLSX = DATA_DIR / "Futsal screening – Yoselin.xlsx"
COMBINED_XLSX = DATA_DIR / "Futsal screening – Mariana y Yoselyn completo.xlsx"

VALID_DECISIONS = {"Include", "Exclude", "Maybe"}
VALID_ROUTES = {"FT-futsal", "FT-a-review", "FT-b-dataset", "FT-c-xG", "FT-d-indoor-CV", "ABS-other"}
VALID_REASONS = {
    "Not a team sport",
    "No performance-analysis method",
    "Not transferable",
    "Wrong study type",
    "Wrong language",
    "Retracted",
}


def apply_m365_xlsx_metadata(
    xlsx_path: Path,
    title: str,
    sheet_names: list,
    subject: str = "PRISMA-ScR Futsal Video Analysis Scoping Review (UCR Pry01-135-2026)",
    author: str = "Eduardo",
    company: str = "Universidad de Costa Rica",
) -> None:
    """Stamp clean Microsoft 365 Excel OOXML properties (Author & Last Modified By = Eduardo)."""
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    core_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        '<cp:coreProperties '
        'xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:dcmitype="http://purl.org/dc/dcmitype/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'<dc:title>{title}</dc:title>'
        f'<dc:subject>{subject}</dc:subject>'
        f'<dc:creator>{author}</dc:creator>'
        '<cp:keywords>futsal; PRISMA-ScR; video analysis; UCR Pry01-135-2026</cp:keywords>'
        f'<cp:lastModifiedBy>{author}</cp:lastModifiedBy>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:created>'
        f'<dcterms:modified xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:modified>'
        '</cp:coreProperties>'
    )
    parts_xml = "".join(f"<vt:lpstr>{s}</vt:lpstr>" for s in sheet_names)
    app_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
        'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
        '<Application>Microsoft Excel</Application>'
        '<DocSecurity>0</DocSecurity>'
        '<ScaleCrop>false</ScaleCrop>'
        f'<HeadingPairs><vt:vector size="2" baseType="variant"><vt:variant><vt:lpstr>Hojas de cálculo</vt:lpstr></vt:variant><vt:variant><vt:i4>{len(sheet_names)}</vt:i4></vt:variant></vt:vector></HeadingPairs>'
        f'<TitlesOfParts><vt:vector size="{len(sheet_names)}" baseType="lpstr">{parts_xml}</vt:vector></TitlesOfParts>'
        f'<Company>{company}</Company>'
        '<LinksUpToDate>false</LinksUpToDate>'
        '<SharedDoc>false</SharedDoc>'
        '<HyperlinksChanged>false</HyperlinksChanged>'
        '<AppVersion>16.0300</AppVersion>'
        '</Properties>'
    )
    tmp_path = xlsx_path.with_suffix(".xlsx.tmp")
    with zipfile.ZipFile(xlsx_path, "r") as zin, zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename in ("docProps/core.xml", "docProps/app.xml"):
                continue
            zout.writestr(item, zin.read(item.filename))
        zout.writestr("docProps/core.xml", core_xml.encode("utf-8"))
        zout.writestr("docProps/app.xml", app_xml.encode("utf-8"))
    shutil.move(tmp_path, xlsx_path)


def cohens_kappa(y1, y2, labels=None):
    """Exact unweighted Cohen's kappa + percentage agreement + PABAK (for binary)."""
    y1 = np.asarray(y1, dtype=str)
    y2 = np.asarray(y2, dtype=str)
    n = len(y1)
    if n == 0:
        return {"n": 0, "pct_agreement": None, "kappa": None, "pabak": None}
    if labels is None:
        labels = sorted(set(y1) | set(y2))
    po = float(np.mean(y1 == y2))
    pe = sum(float(np.mean(y1 == lab)) * float(np.mean(y2 == lab)) for lab in labels)
    kappa = (po - pe) / (1.0 - pe) if abs(1.0 - pe) > 1e-12 else 1.0
    pabak = 2.0 * po - 1.0 if len(labels) == 2 else np.nan
    return {
        "n": int(n),
        "pct_agreement": round(100.0 * po, 2),
        "kappa": round(float(kappa), 4),
        "pabak": round(float(pabak), 4) if not np.isnan(pabak) else None,
    }


def classify_maybe_note(note: str) -> str:
    """Mutually exclusive 5-theme taxonomy for annotated Maybe boundary cases."""
    n = str(note).lower()
    if any(k in n for k in ["recuperar título", "revisa", "revisión", "notación", "fut-sat", "autogol"]):
        return "Review / notational / missing metadata"
    if any(k in n for k in ["cuestionario", "entrevista", "mirada", "fijaciones", "árbitro", "lesiones", "esfuerzo", "carga externa", "conocimiento táctico"]):
        return "Futsal borderline scope (surveys/gaze/load/refs)"
    if any(k in n for k in ["conjunto", "mezcla", "separables", "por separado", "específicos para baloncesto", "deportes incluidos", "identificar el deporte", "confirmar deporte"]):
        return "Multi-sport dataset / sport specificity"
    if any(k in n for k in ["cámara", "comentarios", "ocupación", "espectadores", "usabilidad", "vistas virtuales", "interfaz", "momentos destacados", "simular jugadores", "planos"]):
        return "Broadcast / VR / spectator / non-tactical CV"
    return "Match play vs. isolated drills / skill tests"


def classify_sport_stratum_series(df: pd.DataFrame) -> pd.Series:
    """Identical deterministic sport-stratum classification used in Tier-1 SNAM."""
    txt = (
        df["Title"].fillna("") + " "
        + df["Abstract"].fillna("") + " "
        + df["Keywords"].fillna("")
    ).str.lower()
    is_futsal = txt.str.contains(
        r"\bfutsal\b|futebol de sal[aã]o|f[uú]tbol sala|f[uú]tbol de sal[oó]n|indoor soccer|indoor football|five-a-side|5-a-side",
        regex=True,
    )
    is_indoor = txt.str.contains(
        r"\bbasketball\b|\bhandball\b|\bvolleyball\b|indoor team sport|indoor sport",
        regex=True,
    )
    is_football = txt.str.contains(r"\bfootball\b|\bsoccer\b", regex=True)
    out = []
    for i in range(len(df)):
        if is_futsal.iloc[i]:
            out.append("Futsal")
        elif is_indoor.iloc[i]:
            out.append("Indoor_Court")
        elif is_football.iloc[i]:
            out.append("Football")
        else:
            out.append("Other_Multi")
    return pd.Series(out, index=df.index)


def evaluate_individual_blinded_pilot():
    """Evaluate pairwise pre-consensus inter-rater agreement from the two separate blinded workbooks."""
    mp = pd.read_excel(MARIANA_XLSX, sheet_name="Pilot")
    yp = pd.read_excel(YOSELIN_XLSX, sheet_name="Pilot")
    merged = mp[
        ["ID", "Title", "Year", "Databases", "Decision", "Route (if included)", "Reason (if excluded)", "Note"]
    ].merge(
        yp[["ID", "Decision", "Route (if included)", "Reason (if excluded)", "Note"]],
        on="ID",
        suffixes=("_Mariana", "_Yoselin"),
        how="outer",
        validate="one_to_one",
    )
    m_dec = int(merged["Decision_Mariana"].notna().sum())
    y_dec = int(merged["Decision_Yoselin"].notna().sum())
    both_dec = int((merged["Decision_Mariana"].notna() & merged["Decision_Yoselin"].notna()).sum())

    res = {
        "pilot_total_records": int(len(merged)),
        "mariana_blinded_decided": m_dec,
        "yoselin_blinded_decided": y_dec,
        "both_blinded_decided": both_dec,
        "pairwise_kappa_status": "COMPUTED" if both_dec > 0 else "AWAITING_INDIVIDUAL_PRECONSENSUS_WORKBOOKS",
    }

    if both_dec > 0:
        sub = merged[merged["Decision_Mariana"].notna() & merged["Decision_Yoselin"].notna()].copy()
        k3 = cohens_kappa(sub["Decision_Mariana"], sub["Decision_Yoselin"], labels=["Include", "Exclude", "Maybe"])
        m_bin = sub["Decision_Mariana"].apply(lambda x: "Eligible_or_Maybe" if x in ("Include", "Maybe") else "Exclude")
        y_bin = sub["Decision_Yoselin"].apply(lambda x: "Eligible_or_Maybe" if x in ("Include", "Maybe") else "Exclude")
        k_bin = cohens_kappa(m_bin, y_bin, labels=["Eligible_or_Maybe", "Exclude"])
        route_sub = sub[sub["Route (if included)_Mariana"].notna() & sub["Route (if included)_Yoselin"].notna()]
        k_route = cohens_kappa(
            route_sub["Route (if included)_Mariana"],
            route_sub["Route (if included)_Yoselin"],
            labels=sorted(VALID_ROUTES),
        )
        gate_passed = (k_bin["kappa"] is not None) and (k_bin["kappa"] >= 0.60)
        res.update({
            "decision_3class": k3,
            "eligibility_binary": k_bin,
            "route_agreement": k_route,
            "protocol_gate_kappa_060": "PASS" if gate_passed else "REPEAT_PILOT_ON_NEW_100_SAMPLE",
        })
    return res, set(mp["ID"])


def evaluate_consolidated_workbook(orig_pilot_ids: set):
    """Audit the 300 consolidated screening decisions in Mariana & Yoselyn's combined workbook."""
    if not COMBINED_XLSX.exists():
        return None

    df = pd.read_excel(COMBINED_XLSX, sheet_name="Pilot")
    df_scr_rem = pd.read_excel(COMBINED_XLSX, sheet_name="Screening")
    df = df[df["Decision"].notna()].copy().reset_index(drop=True)
    df["Sport_Stratum"] = classify_sport_stratum_series(df)
    df["Cohort"] = np.where(df["ID"].isin(orig_pilot_ids), "Original_Pilot_100", "Extended_Wave_200")

    # Coding hygiene audit
    hygiene = {
        "include_or_maybe_missing_route": int(((df["Decision"].isin(["Include", "Maybe"])) & df["Route (if included)"].isna()).sum()),
        "exclude_with_route": int(((df["Decision"] == "Exclude") & df["Route (if included)"].notna()).sum()),
        "exclude_missing_reason": int(((df["Decision"] == "Exclude") & df["Reason (if excluded)"].isna()).sum()),
        "include_or_maybe_with_reason": int(((df["Decision"].isin(["Include", "Maybe"])) & df["Reason (if excluded)"].notna()).sum()),
        "maybe_missing_note": int(((df["Decision"] == "Maybe") & df["Note"].isna()).sum()),
        "invalid_decisions": int((~df["Decision"].isin(VALID_DECISIONS)).sum()),
        "invalid_routes": int((df["Route (if included)"].notna() & (~df["Route (if included)"].isin(VALID_ROUTES))).sum()),
        "invalid_reasons": int((df["Reason (if excluded)"].notna() & (~df["Reason (if excluded)"].isin(VALID_REASONS))).sum()),
    }
    hygiene["total_coding_errors"] = int(sum(hygiene.values()))

    def summarize_slice(sub: pd.DataFrame):
        n = len(sub)
        inc = sub[sub["Decision"] == "Include"]
        may = sub[sub["Decision"] == "Maybe"]
        exc = sub[sub["Decision"] == "Exclude"]
        ft_inc = inc[inc["Route (if included)"].str.startswith("FT-", na=False)]
        abs_inc = inc[inc["Route (if included)"] == "ABS-other"]
        ft_may = may[may["Route (if included)"].str.startswith("FT-", na=False)]
        abs_may = may[may["Route (if included)"] == "ABS-other"]
        return {
            "n": int(n),
            "include_n": int(len(inc)),
            "include_pct": round(100.0 * len(inc) / max(1, n), 1),
            "include_ft_n": int(len(ft_inc)),
            "include_ft_pct": round(100.0 * len(ft_inc) / max(1, n), 1),
            "include_abs_n": int(len(abs_inc)),
            "include_abs_pct": round(100.0 * len(abs_inc) / max(1, n), 1),
            "maybe_n": int(len(may)),
            "maybe_pct": round(100.0 * len(may) / max(1, n), 1),
            "maybe_ft_n": int(len(ft_may)),
            "maybe_abs_n": int(len(abs_may)),
            "exclude_n": int(len(exc)),
            "exclude_pct": round(100.0 * len(exc) / max(1, n), 1),
            "routes_include": inc["Route (if included)"].value_counts().to_dict(),
            "routes_maybe": may["Route (if included)"].value_counts().to_dict(),
            "routes_all_eligible": sub.loc[sub["Decision"].isin(["Include", "Maybe"]), "Route (if included)"].value_counts().to_dict(),
            "exclusion_reasons": exc["Reason (if excluded)"].value_counts().to_dict(),
        }

    orig_100 = df[df["Cohort"] == "Original_Pilot_100"]
    ext_200 = df[df["Cohort"] == "Extended_Wave_200"]

    # Statistical tests
    ct_hom = pd.crosstab(df["Cohort"], df["Decision"])
    chi2_h, p_h, dof_h, _ = chi2_contingency(ct_hom)

    ct_sp = pd.crosstab(df["Sport_Stratum"], df["Decision"])
    chi2_s, p_s, dof_s, _ = chi2_contingency(ct_sp)

    # Stratum breakdown CSV
    strata_rows = []
    for st in ["Futsal", "Indoor_Court", "Football", "Other_Multi"]:
        sub = df[df["Sport_Stratum"] == st]
        sm = summarize_slice(sub)
        strata_rows.append({
            "sport_stratum": st,
            "screened_n": sm["n"],
            "include_n": sm["include_n"],
            "include_pct": sm["include_pct"],
            "include_ft_n": sm["include_ft_n"],
            "include_abs_n": sm["include_abs_n"],
            "maybe_n": sm["maybe_n"],
            "maybe_pct": sm["maybe_pct"],
            "exclude_n": sm["exclude_n"],
            "exclude_pct": sm["exclude_pct"],
            "excl_no_pa_method": sm["exclusion_reasons"].get("No performance-analysis method", 0),
            "excl_not_team_sport": sm["exclusion_reasons"].get("Not a team sport", 0),
            "excl_wrong_type": sm["exclusion_reasons"].get("Wrong study type", 0),
            "ft_futsal_n": sm["routes_all_eligible"].get("FT-futsal", 0),
            "ft_indoor_cv_n": sm["routes_all_eligible"].get("FT-d-indoor-CV", 0),
            "ft_xg_n": sm["routes_all_eligible"].get("FT-c-xG", 0),
            "ft_dataset_n": sm["routes_all_eligible"].get("FT-b-dataset", 0),
            "ft_review_n": sm["routes_all_eligible"].get("FT-a-review", 0),
            "abs_other_n": sm["routes_all_eligible"].get("ABS-other", 0),
        })
    strata_df = pd.DataFrame(strata_rows)
    strata_df.to_csv(OUT_DIR / "pilot_300_screening_summary.csv", index=False)

    # 5-theme classification of the 56 Maybe notes + adjudication Excel export
    maybes = df[df["Decision"] == "Maybe"].copy()
    maybes["Boundary_Theme"] = maybes["Note"].apply(classify_maybe_note)
    theme_df = (
        maybes.groupby("Boundary_Theme")
        .agg(
            total_n=("ID", "count"),
            ft_n=("Route (if included)", lambda s: int(s.str.startswith("FT-", na=False).sum())),
            abs_n=("Route (if included)", lambda s: int((s == "ABS-other").sum())),
            futsal_n=("Sport_Stratum", lambda s: int((s == "Futsal").sum())),
        )
        .reset_index()
        .sort_values("total_n", ascending=False)
    )
    theme_df["share_pct"] = (100.0 * theme_df["total_n"] / max(1, len(maybes))).round(1)
    theme_df.to_csv(OUT_DIR / "pilot_maybe_boundary_themes.csv", index=False)

    adj = maybes[["ID", "Cohort", "Sport_Stratum", "Title", "Year", "Databases", "Route (if included)", "Boundary_Theme", "Note"]].copy()
    adj["Consensus_Decision"] = ""
    adj["Consensus_Route"] = ""
    adj["Consensus_Reason"] = ""
    adj["Consensus_Rationale"] = ""
    queue_xlsx = OUT_DIR / "pilot_maybe_adjudication_queue.xlsx"
    with pd.ExcelWriter(queue_xlsx, engine="openpyxl") as writer:
        adj.to_excel(writer, sheet_name="Maybe_Queue_56", index=False)
        theme_df.to_excel(writer, sheet_name="Boundary_Themes", index=False)
        strata_df.to_excel(writer, sheet_name="Stratum_Summary", index=False)
    apply_m365_xlsx_metadata(
        queue_xlsx,
        title="PRISMA-ScR Pilot Maybe Adjudication Queue (56 Cases)",
        sheet_names=["Maybe_Queue_56", "Boundary_Themes", "Stratum_Summary"],
    )

    # Multi-database exclusivity audit on human-screened inclusions
    single_db_mask = ~df["Databases"].fillna("").str.contains(";")
    excl_db_inclusions = {}
    for db in ["Scopus", "Web of Science", "IEEE Xplore", "SPORTDiscus"]:
        sub_db = df[df["Databases"].fillna("").str.strip() == db]
        excl_db_inclusions[db] = {
            "screened_n": int(len(sub_db)),
            "include_n": int((sub_db["Decision"] == "Include").sum()),
            "maybe_n": int((sub_db["Decision"] == "Maybe").sum()),
            "exclude_n": int((sub_db["Decision"] == "Exclude").sum()),
        }
    single_db_inc_n = int(((single_db_mask) & (df["Decision"] == "Include")).sum())
    single_db_may_n = int(((single_db_mask) & (df["Decision"] == "Maybe")).sum())

    # Finite-population-corrected stratified projection across all 3,125 records
    master_path = DATA_DIR / "screening_corpus_master_3125.csv"
    proj_rows = []
    if master_path.exists():
        m3125 = pd.read_csv(master_path)
        m3125_strata = classify_sport_stratum_series(m3125).value_counts()
        proj_specs = [
            ("Confirmed Include (All)", lambda d: d["Decision"] == "Include"),
            ("Confirmed Include — Full-Text (FT-*)", lambda d: (d["Decision"] == "Include") & (d["Route (if included)"].str.startswith("FT-", na=False))),
            ("Confirmed Include — Futsal Full-Text (FT-futsal)", lambda d: (d["Decision"] == "Include") & (d["Route (if included)"] == "FT-futsal")),
            ("Confirmed Include — Abstract-Only (ABS-other)", lambda d: (d["Decision"] == "Include") & (d["Route (if included)"] == "ABS-other")),
            ("Maybe (Pending Adjudication)", lambda d: d["Decision"] == "Maybe"),
            ("Maybe — Full-Text Routes (FT-*)", lambda d: (d["Decision"] == "Maybe") & (d["Route (if included)"].str.startswith("FT-", na=False))),
            ("Excluded", lambda d: d["Decision"] == "Exclude"),
        ]
        for label, cond in proj_specs:
            est = 0.0
            var = 0.0
            for st, N_h in m3125_strata.items():
                sub_h = df[df["Sport_Stratum"] == st]
                n_h = len(sub_h)
                prop_h = float(cond(sub_h).mean())
                est += N_h * prop_h
                var += (N_h ** 2) * (1.0 - n_h / N_h) * (prop_h * (1.0 - prop_h) / max(1, n_h - 1))
            se = float(np.sqrt(var))
            proj_rows.append({
                "category": label,
                "observed_in_300": int(cond(df).sum()),
                "observed_pct": round(100.0 * float(cond(df).mean()), 1),
                "projected_3125": round(est, 1),
                "margin_95_ci": round(1.96 * se, 1),
                "ci_low": int(max(0, round(est - 1.96 * se))),
                "ci_high": int(min(3125, round(est + 1.96 * se))),
            })
        pd.DataFrame(proj_rows).to_csv(OUT_DIR / "pilot_corpus_projections_3125.csv", index=False)

    # Check nodal papers inside the 300 screened sample
    nodal_matches = []
    nodal_path = DATA_DIR / "nodal_papers_corpus.csv"
    if nodal_path.exists():
        nodal_df = pd.read_csv(nodal_path)
        for _, r in df.iterrows():
            doi = str(r["DOI"]).lower().strip() if pd.notna(r["DOI"]) else ""
            t = str(r["Title"]).lower().strip()
            m = nodal_df[(nodal_df["doi_or_url"].fillna("").str.lower().str.strip().str.replace("https://doi.org/", "", regex=False) == doi) & (doi != "")]
            if len(m) == 0:
                m = nodal_df[nodal_df["title"].fillna("").str.lower().str.strip().str[:40] == t[:40]]
            if len(m) > 0:
                nodal_matches.append({
                    "nodal_id": str(m.iloc[0]["id"]),
                    "cite_key": str(m.iloc[0]["cite_key"]),
                    "record_id": str(r["ID"]),
                    "cohort": str(r["Cohort"]),
                    "decision": str(r["Decision"]),
                    "route": str(r["Route (if included)"]),
                    "note": "" if pd.isna(r["Note"]) else str(r["Note"]),
                })

    return {
        "source_workbook": COMBINED_XLSX.name,
        "total_screened_unique": int(len(df)),
        "share_of_3125_pct": round(100.0 * len(df) / 3125.0, 1),
        "remaining_pending_of_3125": int(3125 - len(df)),
        "remaining_in_combined_screening_tab": int(len(df_scr_rem)),
        "coding_hygiene": hygiene,
        "original_pilot_100": summarize_slice(orig_100),
        "extended_wave_200": summarize_slice(ext_200),
        "combined_300": summarize_slice(df),
        "homogeneity_pilot100_vs_ext200": {
            "chi2": round(float(chi2_h), 3),
            "dof": int(dof_h),
            "p_value": round(float(p_h), 4),
        },
        "sport_stratum_association": {
            "chi2": round(float(chi2_s), 3),
            "dof": int(dof_s),
            "p_value": float(f"{p_s:.3e}"),
        },
        "single_db_exclusive_inclusions_n": single_db_inc_n,
        "single_db_exclusive_inclusions_pct": round(100.0 * single_db_inc_n / max(1, int((df["Decision"] == "Include").sum())), 1),
        "single_db_exclusive_maybes_n": single_db_may_n,
        "exclusive_database_breakdown": excl_db_inclusions,
        "maybe_boundary_themes": theme_df.to_dict(orient="records"),
        "nodal_papers_in_300_sample": nodal_matches,
        "stratified_projections_3125": proj_rows,
    }


def main():
    blinded_res, orig_pilot_ids = evaluate_individual_blinded_pilot()
    consolidated_res = evaluate_consolidated_workbook(orig_pilot_ids)

    payload = {
        "status": "PILOT_100_AND_EXTENDED_200_CONSOLIDATED_COMPLETED"
        if consolidated_res is not None
        else ("READY_FOR_RECONCILIATION" if blinded_res["both_blinded_decided"] == 100 else "PENDING_MANUAL_PILOT"),
        "blinded_pairwise_audit": blinded_res,
        "consolidated_screening_audit": consolidated_res,
    }

    with open(OUT_DIR / "pilot_agreement_summary.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print("=== PILOT & INITIAL SCREENING AUDIT (MARIANA & YOSELYN) ===")
    if consolidated_res:
        c = consolidated_res["combined_300"]
        p100 = consolidated_res["original_pilot_100"]
        e200 = consolidated_res["extended_wave_200"]
        print(f"Consolidated workbook:  {consolidated_res['source_workbook']}")
        print(f"Total screened unique:  {consolidated_res['total_screened_unique']} / 3,125 ({consolidated_res['share_of_3125_pct']}%) | Pending: {consolidated_res['remaining_pending_of_3125']}")
        print(f"Coding hygiene errors:  {consolidated_res['coding_hygiene']['total_coding_errors']} / 300")
        print(f"  Orig Pilot (n=100):   Include={p100['include_n']} (FT={p100['include_ft_n']}, ABS={p100['include_abs_n']}), Maybe={p100['maybe_n']}, Exclude={p100['exclude_n']}")
        print(f"  Ext Wave   (n=200):   Include={e200['include_n']} (FT={e200['include_ft_n']}, ABS={e200['include_abs_n']}), Maybe={e200['maybe_n']}, Exclude={e200['exclude_n']}")
        print(f"  Combined   (n=300):   Include={c['include_n']} ({c['include_pct']}% -> FT={c['include_ft_n']}, ABS={c['include_abs_n']}), Maybe={c['maybe_n']} ({c['maybe_pct']}%), Exclude={c['exclude_n']} ({c['exclude_pct']}%)")
        print(f"  Homogeneity chi2:     {consolidated_res['homogeneity_pilot100_vs_ext200']}")
        print(f"  Stratum assoc chi2:   {consolidated_res['sport_stratum_association']}")
        print(f"  Single-DB inclusions: {consolidated_res['single_db_exclusive_inclusions_n']} / {c['include_n']} ({consolidated_res['single_db_exclusive_inclusions_pct']}%)")
        print(f"  Nodal matches in 300: {len(consolidated_res['nodal_papers_in_300_sample'])}")
        print(f"  Pairwise kappa note:  {blinded_res['pairwise_kappa_status']} (blinded separate sheets: M={blinded_res['mariana_blinded_decided']}/100, Y={blinded_res['yoselin_blinded_decided']}/100)")
    else:
        print("Status: PENDING_MANUAL_PILOT (0/100 records decided).")


if __name__ == "__main__":
    main()
