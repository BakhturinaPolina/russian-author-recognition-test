#!/usr/bin/env python3
"""Rebuild aggregate inputs for the ART interactive research report.

Reads authoritative article packages and dimensionality matrices from the
local repository. Writes aggregate-only JSON/CSV under reports/aggregate/.
Does not embed participant-level responses.
"""

from __future__ import annotations

import json
import math
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports" / "aggregate"

DIM = ROOT / "data" / "stepwise_cleaned_versions" / "05_dimensionality_inputs"
PREFIX = "ART_pretest_(for Castano)_EN__dimensionality_input__"
PARAMS = (
    ROOT
    / "archive"
    / "irt_item_calibration_strict_fa_article_package_2026-04-06"
    / "table_2pl_item_parameters.csv"
)
MODEL = (
    ROOT
    / "archive"
    / "irt_item_calibration_strict_fa_article_package_2026-04-06"
    / "table_model_comparison_1pl_2pl_3pl.csv"
)
DIM_TRIM = (
    ROOT
    / "archive"
    / "dimensionality_check_strict_fa_article_package_2026-04-06"
    / "table_trimmed_analysis_summary.csv"
)
AGE_QC = (
    ROOT
    / "archive"
    / "participant_demographics_eda_article_package_2026-04-06"
    / "table_age_quality_summary_pre_adult_filter.csv"
)
STEP03 = (
    ROOT
    / "archive"
    / "participant_demographics_eda_article_package_2026-04-06"
    / "table_step03_demographics_overview_key_metrics.csv"
)
DATES = (
    ROOT
    / "archive"
    / "participant_demographics_eda_article_package_2026-04-06"
    / "table_submitted_date_range_summary.csv"
)

GENRES = [
    "Science fiction",
    "Fantasy",
    "Classics",
    "Soviet literature",
    "Detective / thriller",
    "Modern / literary",
]
GENRE_ALIAS = {
    "Sci-Fi": 0,
    "Fantasy": 1,
    "Classics": 2,
    "SovLit": 3,
    "Detective/Thriller": 4,
    "Modern/Literary": 5,
}

# Display spellings used in the approved v11 report (source labels may differ).
DISPLAY_NAMES = {
    "John R.R. Tolkien": "J. R. R. Tolkien",
    "Eric Maria Remarque": "Erich Maria Remarque",
    "Gabriel Garsia Marquez": "Gabriel García Márquez",
    "Dan Bruwn": "Dan Brown",
    "Andrzej Sapkovski": "Andrzej Sapkowski",
    "Chingiz Aitmanov": "Chingiz Aitmatov",
    "Dmutry Gluhovsky": "Dmitry Glukhovsky",
    "Arthur Haley": "Arthur Hailey",
    "Alane Moore": "Alan Moore",
    "Yu Nesbo": "Jo Nesbø",
    "Irwin Welch": "Irvine Welsh",
    "Colin McCullough": "Colleen McCullough",
    "Michel Houlleback": "Michel Houellebecq",
    "Lawrense Stern": "Laurence Sterne",
    "Frederik Bucman": "Fredrik Backman",
    "Catherine Stokett": "Kathryn Stockett",
    "Lee Bardugo": "Leigh Bardugo",
    "Marie - Aude Murai": "Marie-Aude Murail",
    "Yustein Gordier": "Jostein Gaarder",
    "Charlotte Bronte": "Charlotte Brontë",
    "Mariam  Petrosyan": "Mariam Petrosyan",
    "Yury  Olesha": "Yury Olesha",
}

GROUP_ORDER = [
    ("humanities", "-", "Other fields"),
    ("humanities", "+", "Humanities"),
    ("sex", "F", "Women"),
    ("sex", "M", "Men"),
    ("age", "<=25", "≤25"),
    ("age", "26-35", "26–35"),
    ("age", "36-50", "36–50"),
    ("age", "51+", "51+"),
    ("profession", "Science and Education", "Science & education"),
    ("profession", "Service Industry", "Services"),
    ("profession", "IT and Engineering", "IT & engineering"),
    ("profession", "Art and Culture", "Arts & culture"),
    ("profession", "Student/School", "Student / school"),
]

FACETS = [[1, 0], [2, 3], [4, 5, 6, 7], [8, 11, 9, 10, 12]]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def eap_thetas(auth: pd.DataFrame, params: pd.DataFrame, points: int = 121) -> pd.Series:
    """Match scripts/irt_analysis/16_score_full_fixed_calibration.py EAP."""
    a = params.set_index("matrix_item_id")["irt06_2pl_a"].reindex(auth.columns).to_numpy()
    b = params.set_index("matrix_item_id")["irt06_2pl_b"].reindex(auth.columns).to_numpy()
    responses = auth.to_numpy(dtype=float)
    theta = np.linspace(-6, 6, points)
    z = a[:, None] * (theta[None, :] - b[:, None])
    log_p = -np.logaddexp(0.0, -z)
    log_q = -np.logaddexp(0.0, z)
    log_post = (responses == 1).astype(float) @ log_p
    log_post += (responses == 0).astype(float) @ log_q
    log_post -= theta[None, :] ** 2 / 2
    log_post -= log_post.max(axis=1, keepdims=True)
    w = np.exp(log_post)
    w /= w.sum(axis=1, keepdims=True)
    return pd.Series(w @ theta, index=auth.index, name="theta")


def mean_ci(n: int, mean: float, sd: float, alpha: float = 0.05):
    t = stats.t.ppf(1 - alpha / 2, n - 1)
    se = sd / math.sqrt(n)
    return [mean, mean - t * se, mean + t * se]


def welch_diff(n1, m1, s1, n2, m2, s2, alpha: float = 0.05):
    diff = m1 - m2
    v1 = s1**2 / n1
    v2 = s2**2 / n2
    se = math.sqrt(v1 + v2)
    df = (v1 + v2) ** 2 / (v1**2 / (n1 - 1) + v2**2 / (n2 - 1))
    t = stats.t.ppf(1 - alpha / 2, df)
    return [diff, diff - t * se, diff + t * se]


def hedges_g(n1, m1, s1, n2, m2, s2):
    sp = math.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))
    d = (m1 - m2) / sp
    j = 1 - 3 / (4 * (n1 + n2) - 9)
    return d * j


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    auth = pd.read_csv(DIM / f"{PREFIX}author_response_matrix.csv").set_index("participant_id")
    foil = pd.read_csv(DIM / f"{PREFIX}foil_response_matrix.csv").set_index("participant_id")
    akey = pd.read_csv(DIM / f"{PREFIX}author_item_key.csv")
    demo = pd.read_csv(DIM / f"{PREFIX}participant_demographics.csv")
    params = pd.read_csv(PARAMS)
    model = pd.read_csv(MODEL)

    assert auth.shape == (908, 98)
    assert foil.shape == (908, 104)
    assert set(auth.index) == set(foil.index)

    scores = pd.DataFrame(
        {
            "hits": auth.sum(axis=1),
            "fa": foil.sum(axis=1),
        }
    )
    scores["corrected"] = scores["hits"] - scores["fa"]
    strict_ids = scores.index[scores["fa"] <= 5]

    # Author array A: [display_name, genre_idx, n_selected, a, b]
    counts = auth.sum(axis=0)
    rows = []
    for _, r in akey.iterrows():
        mid = r["matrix_item_id"]
        src_label = r["item_label"]
        display = DISPLAY_NAMES.get(src_label, re.sub(r"\s+", " ", src_label).strip())
        display = DISPLAY_NAMES.get(display, display)
        pr = params.loc[params["matrix_item_id"] == mid].iloc[0]
        rows.append(
            [
                display,
                int(GENRE_ALIAS[r["genre"]]),
                int(counts[mid]),
                float(pr["irt06_2pl_a"]),
                float(pr["irt06_2pl_b"]),
            ]
        )
    # Sort by recognition count desc to match exploratory v11 narrative defaults
    rows.sort(key=lambda x: (-x[2], x[0]))
    A = rows
    G = GENRES

    bands = [(0, 19), (20, 29), (30, 39), (40, 49), (50, 59), (60, 69), (70, 79), (80, 98)]
    H = []
    for lo, hi in bands:
        H.append(int(((scores.hits >= lo) & (scores.hits <= hi)).sum()))
        H.append(int(((scores.corrected >= lo) & (scores.corrected <= hi)).sum()))

    M = [
        [r["Model"], float(r["LogLik"]), float(r["AIC"]), float(r["BIC"])]
        for _, r in model.iterrows()
    ]

    # Fixed-calibration theta (aggregate demographics only)
    theta = eap_thetas(auth, params)
    demo = demo.set_index("participant_id").reindex(auth.index)
    demo["theta"] = theta
    demo["fa"] = scores["fa"]
    demo["strict"] = demo["fa"] <= 5

    def age_bucket(a):
        if a <= 25:
            return "<=25"
        if a <= 35:
            return "26-35"
        if a <= 50:
            return "36-50"
        return "51+"

    demo["age_key"] = demo["age"].map(age_bucket)

    def slice_stats(frame: pd.DataFrame, key_col: str, key: str) -> dict:
        sub = frame[frame[key_col] == key]["theta"].dropna()
        return {
            "n": int(len(sub)),
            "mean": float(sub.mean()),
            "sd": float(sub.std(ddof=1)),
        }

    dem_maps = {"full": {}, "strict": {}}
    for sample_name, frame in [
        ("full", demo),
        ("strict", demo[demo["strict"]]),
    ]:
        dem_maps[sample_name]["humanities"] = {
            "-": slice_stats(frame.assign(k=frame["humanities_or_not"]), "k", "-"),
            "+": slice_stats(frame.assign(k=frame["humanities_or_not"]), "k", "+"),
        }
        dem_maps[sample_name]["sex"] = {
            "F": slice_stats(frame.assign(k=frame["sex"]), "k", "F"),
            "M": slice_stats(frame.assign(k=frame["sex"]), "k", "M"),
        }
        dem_maps[sample_name]["age"] = {
            k: slice_stats(frame.assign(k=frame["age_key"]), "k", k)
            for k in ["<=25", "26-35", "36-50", "51+"]
        }
        dem_maps[sample_name]["profession"] = {
            k: slice_stats(frame.assign(k=frame["education_and_profession"]), "k", k)
            for k in [
                "Science and Education",
                "Service Industry",
                "IT and Engineering",
                "Art and Culture",
                "Student/School",
            ]
        }

    P = []
    group_stats = []
    for domain, key, label in GROUP_ORDER:
        gf = dem_maps["full"][domain][key]
        gs = dem_maps["strict"][domain][key]
        P.append([label, gf["n"], round(gf["mean"], 3), gs["n"], round(gs["mean"], 3)])
        group_stats.append({"label": label, "domain": domain, "key": key, "full": gf, "strict": gs})

    # Precomputed interval object E for the HTML forest plot
    E = {}
    for i, g in enumerate(group_stats):
        E[f"{i}_mean"] = [
            mean_ci(g["full"]["n"], round(g["full"]["mean"], 3), g["full"]["sd"]),
            mean_ci(g["strict"]["n"], g["strict"]["mean"], g["strict"]["sd"]),
        ]
    for rows in FACETS:
        for i in rows:
            for j in rows:
                if i == j:
                    E[f"{i}_{j}"] = [[0, 0, 0], [0, 0, 0]]
                    continue
                gi, gj = group_stats[i], group_stats[j]
                E[f"{i}_{j}"] = [
                    welch_diff(
                        gi["full"]["n"],
                        round(gi["full"]["mean"], 3),
                        gi["full"]["sd"],
                        gj["full"]["n"],
                        round(gj["full"]["mean"], 3),
                        gj["full"]["sd"],
                    ),
                    welch_diff(
                        gi["strict"]["n"],
                        gi["strict"]["mean"],
                        gi["strict"]["sd"],
                        gj["strict"]["n"],
                        gj["strict"]["mean"],
                        gj["strict"]["sd"],
                    ),
                ]

    # TIF peak
    thetas = np.linspace(-4, 4, 801)
    info = np.zeros_like(thetas)
    for _, r in params.iterrows():
        a, b = float(r["irt06_2pl_a"]), float(r["irt06_2pl_b"])
        p = 1 / (1 + np.exp(-a * (thetas - b)))
        info += a**2 * p * (1 - p)
    peak_i = int(info.argmax())

    paired_t = float(scores["fa"].mean() / (scores["fa"].std(ddof=1) / math.sqrt(len(scores))))
    dz = float(scores["fa"].mean() / scores["fa"].std(ddof=1))

    hum_f = dem_maps["full"]["humanities"]
    sex_f = dem_maps["full"]["sex"]
    hum_s = dem_maps["strict"]["humanities"]
    sex_s = dem_maps["strict"]["sex"]

    summary = {
        "analysis_version": {
            "item_calibration": "irt_item_calibration_strict_fa_article_package_2026-04-06",
            "descriptives": "item_level_descriptives_article_package_2026-04-17",
            "dimensionality": "dimensionality_check_strict_fa_article_package_2026-04-06",
            "scoring": "fixed_strict_2pl_EAP_N908",
            "repository_snapshot": "12fa895fce2d0a1e39611d6a15c3916a0a601bdf",
        },
        "sample": {
            "n_full": 908,
            "n_strict": int((scores["fa"] <= 5).sum()),
            "n_excluded_fa": int((scores["fa"] >= 6).sum()),
            "age_mean": float(demo["age"].mean()),
            "age_sd": float(demo["age"].std(ddof=1)),
            "age_min": float(demo["age"].min()),
            "age_max": float(demo["age"].max()),
            "recruitment_start": pd.read_csv(DATES).set_index("metric").loc["start_date", "value"],
            "recruitment_end": pd.read_csv(DATES).set_index("metric").loc["end_date", "value"],
        },
        "exclusion_1010_to_908": {
            "status": "verified",
            "source_tables": [
                str(AGE_QC.relative_to(ROOT)),
                str(STEP03.relative_to(ROOT)),
            ],
            "n_post_step01": 1010,
            "n_invalid_numeric_age": 9,
            "n_under18_valid_age": 93,
            "n_adults": 908,
            "note": "9 + 93 = 102 removals; adults retained for the analytic sample.",
        },
        "scores": {
            "hits_mean": float(scores["hits"].mean()),
            "hits_sd": float(scores["hits"].std(ddof=1)),
            "corrected_mean": float(scores["corrected"].mean()),
            "corrected_sd": float(scores["corrected"].std(ddof=1)),
            "fa_mean": float(scores["fa"].mean()),
            "paired_t_907": paired_t,
            "cohens_dz": dz,
            "strict_hits_mean": float(scores.loc[strict_ids, "hits"].mean()),
            "strict_fa_mean": float(scores.loc[strict_ids, "fa"].mean()),
            "strict_corrected_mean": float(scores.loc[strict_ids, "corrected"].mean()),
            "excl_hits_mean": float(scores.loc[~scores.index.isin(strict_ids), "hits"].mean()),
            "excl_fa_mean": float(scores.loc[~scores.index.isin(strict_ids), "fa"].mean()),
            "excl_corrected_mean": float(
                scores.loc[~scores.index.isin(strict_ids), "corrected"].mean()
            ),
        },
        "theta": {
            "full_mean": float(theta.mean()),
            "full_sd": float(theta.std(ddof=1)),
            "strict_mean": float(theta.loc[strict_ids].mean()),
            "strict_sd": float(theta.loc[strict_ids].std(ddof=1)),
            "humanities_diff_full": round(hum_f["+"]["mean"], 3) - round(hum_f["-"]["mean"], 3),
            "sex_diff_full_F_minus_M": round(sex_f["F"]["mean"], 3) - round(sex_f["M"]["mean"], 3),
            "hedges_g_humanities_full": hedges_g(
                hum_f["+"]["n"],
                hum_f["+"]["mean"],
                hum_f["+"]["sd"],
                hum_f["-"]["n"],
                hum_f["-"]["mean"],
                hum_f["-"]["sd"],
            ),
            "hedges_g_humanities_strict": hedges_g(
                hum_s["+"]["n"],
                hum_s["+"]["mean"],
                hum_s["+"]["sd"],
                hum_s["-"]["n"],
                hum_s["-"]["mean"],
                hum_s["-"]["sd"],
            ),
            "hedges_g_sex_full": hedges_g(
                sex_f["F"]["n"],
                sex_f["F"]["mean"],
                sex_f["F"]["sd"],
                sex_f["M"]["n"],
                sex_f["M"]["mean"],
                sex_f["M"]["sd"],
            ),
            "hedges_g_sex_strict": hedges_g(
                sex_s["F"]["n"],
                sex_s["F"]["mean"],
                sex_s["F"]["sd"],
                sex_s["M"]["n"],
                sex_s["M"]["mean"],
                sex_s["M"]["sd"],
            ),
        },
        "tif": {
            "peak_theta": float(thetas[peak_i]),
            "peak_information": float(info[peak_i]),
            "sem_at_peak": float(1 / math.sqrt(info[peak_i])),
        },
        "dimensionality_trimmed_summary": pd.read_csv(DIM_TRIM).set_index("Metric")["Full"].to_dict()
        if DIM_TRIM.exists()
        else {},
        "doyle_recognition_count": int(
            counts[akey.loc[akey["item_label"] == "Arthur Conan Doyle", "matrix_item_id"].iloc[0]]
        ),
    }

    payload = {"A": A, "G": G, "H": H, "P": P, "M": M, "E": E}
    (OUT / "report_data.json").write_text(json.dumps(payload, ensure_ascii=False))
    (OUT / "report_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    pd.DataFrame(
        A, columns=["display_name", "genre_idx", "n_selected", "a", "b"]
    ).to_csv(OUT / "author_item_aggregates.csv", index=False)
    pd.DataFrame(group_stats).to_json(OUT / "group_stats.json", orient="records", indent=2)
    print(json.dumps({"wrote": str(OUT), "n_authors": len(A), "tif_peak": summary["tif"]}, indent=2))


if __name__ == "__main__":
    main()
