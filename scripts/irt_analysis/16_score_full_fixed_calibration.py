"""Score the full adult ART sample on the archived strict-FA 2PL scale.

Run from any directory: python scripts/irt_analysis/16_score_full_fixed_calibration.py
No calibration is fitted; no participant records are exported. JSON aggregates
are printed to stdout. Requires numpy, pandas (existing Python environment).
"""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/stepwise_cleaned_versions/05_dimensionality_inputs"
PREFIX = "ART_pretest_(for Castano)_EN__dimensionality_input__"
CAL = ROOT / "archive/irt_item_calibration_strict_fa_article_package_2026-04-06"
N_FULL, N_STRICT, K_AUTHOR, K_FOIL = 908, 688, 98, 104
MAX_FA = 5


def read_input(suffix):
    df = pd.read_csv(BASE / (PREFIX + suffix), dtype={"participant_id": str})
    if "participant_id" in df:
        if df.participant_id.isna().any() or not df.participant_id.is_unique:
            raise ValueError(f"Invalid participant IDs: {suffix}")
        return df.set_index("participant_id")
    return df


def same_ids(a, b):
    if set(a.index) != set(b.index):
        raise ValueError("Participant ID sets differ")
    return b.reindex(a.index)


def validate_binary(df):
    arr = df.to_numpy(dtype=float)
    if not np.all(np.isnan(arr) | (arr == 0) | (arr == 1)):
        raise ValueError("Non-binary responses")
    return arr


def eap(responses, a, b, points=121):
    """Standard-normal prior, logistic D=1, equally spaced grid [-6, 6].
    Missing responses contribute no likelihood; posterior SD is conditional SE.
    """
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
    estimate = w @ theta
    se = np.sqrt(np.sum(w * (theta[None, :] - estimate[:, None]) ** 2, axis=1))
    return estimate, se


def desc(x):
    return {"n": len(x), "mean": float(x.mean()), "sd": float(x.std(ddof=1)),
            "min": float(x.min()), "max": float(x.max())}


def groups(frame, column, levels):
    out = {}
    for value in levels:
        x = frame.loc[frame[column] == value, "theta"]
        # Do not export small-cell summaries.
        if len(x) >= 10:
            out[value] = desc(x)
    return out


def hedges_g(x, y):
    nx, ny = len(x), len(y)
    if min(nx, ny) < 10:
        return None
    pooled = np.sqrt(((nx-1)*x.var(ddof=1)+(ny-1)*y.var(ddof=1))/(nx+ny-2))
    return float((x.mean()-y.mean())/pooled*(1-3/(4*(nx+ny)-9)))


def summarize(frame):
    result = {
        "n": len(frame),
        "theta": desc(frame.theta),
        "mean_conditional_se": float(frame.se.mean()),
        "hits": desc(frame.hits),
        "false_alarms": desc(frame.fa),
        "corrected_art": desc(frame.corrected),
        "pearson_hits_theta": float(frame.hits.corr(frame.theta)),
        "pearson_corrected_theta": float(frame.corrected.corr(frame.theta)),
    }
    # Excluded participants are not reported by demographic subgroup.
    return result


def blob_sha(path):
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode()
    return hashlib.sha1(header + data).hexdigest()


def main():
    authors = read_input("author_response_matrix.csv")
    foils = same_ids(authors, read_input("foil_response_matrix.csv"))
    demos = same_ids(authors, read_input("participant_demographics.csv"))
    summary = same_ids(authors, read_input("participant_summary.csv"))
    key = read_input("author_item_key.csv").set_index("matrix_item_id")
    params = pd.read_csv(CAL / "table_2pl_item_parameters.csv").set_index("matrix_item_id")
    if authors.shape != (N_FULL, K_AUTHOR) or foils.shape != (N_FULL, K_FOIL):
        raise ValueError("Unexpected audited matrix dimensions")
    if not authors.columns.is_unique or not foils.columns.is_unique:
        raise ValueError("Duplicate item identifiers")
    if not key.index.is_unique or not params.index.is_unique:
        raise ValueError("Duplicate item IDs in key or parameters")
    if set(authors.columns) != set(key.index) or set(authors.columns) != set(params.index):
        raise ValueError("Item ID sets differ")
    key, params = key.loc[authors.columns], params.loc[authors.columns]
    if not key.item_label.equals(params.item_label):
        raise ValueError("Author label mismatch")
    a = params.irt06_2pl_a.to_numpy(dtype=float)
    b = params.irt06_2pl_b.to_numpy(dtype=float)
    if not np.isfinite(a).all() or not np.isfinite(b).all() or not (a > 0).all():
        raise ValueError("Invalid 2PL parameters")
    ar, fr = validate_binary(authors), validate_binary(foils)
    hits, fa = np.nansum(ar, axis=1), np.nansum(fr, axis=1)
    if np.isnan(fr).any():
        raise ValueError("Strict FA count ambiguous with missing foil responses")
    np.testing.assert_array_equal(hits, summary.author_hits.to_numpy())
    np.testing.assert_array_equal(fa, summary.false_alarms.to_numpy())
    strict = fa <= MAX_FA
    if strict.sum() != N_STRICT:
        raise ValueError("Strict-FA sample size differs from archived calibration")
    decision = pd.read_csv(CAL / "table_item_decision_keep_review_drop.csv").set_index("matrix_item_id")
    archived_rates = decision.loc[authors.columns, "selection_rate_pct"].to_numpy()
    rate_diff = float(np.max(np.abs(100*np.nanmean(ar[strict], axis=0)-archived_rates)))
    if rate_diff > 0.051:
        raise ValueError("Strict item endorsement rates differ from archive beyond rounding")

    est, se = eap(ar, a, b)
    finer, finer_se = eap(ar, a, b, points=241)
    grid_error = float(np.max(np.abs(est-finer)))
    grid_se_error = float(np.max(np.abs(se-finer_se)))
    if not (np.isfinite(est).all() and np.isfinite(se).all()):
        raise ValueError("Nonfinite EAP output")
    if max(grid_error, grid_se_error) > 1e-4:
        raise ValueError("EAP quadrature is insufficiently stable")
    scores = pd.DataFrame({"theta": est, "se": se, "hits": hits,
                           "fa": fa, "corrected": hits-fa}, index=authors.index)
    scores = scores.join(demos, validate="one_to_one")
    scores["age_group"] = pd.cut(pd.to_numeric(scores.age, errors="coerce"),
                                 [-np.inf, 25, 35, 50, np.inf],
                                 labels=["<=25", "26-35", "36-50", "51+"])
    reference = pd.read_csv(CAL / "table_theta_descriptives.csv").iloc[0]
    recovered = desc(scores.loc[strict, "theta"])
    for metric in ("n", "mean", "sd", "min", "max"):
        np.testing.assert_allclose(recovered[metric], reference[metric], atol=1e-8, rtol=0)
    # This proves aggregate reproduction, not per-person agreement to a missing
    # archived theta CSV. Do not equate correlations with external validation.
    out = {"calibration": "strict_fa_2pl_2026-04-06_fixed",
           "scoring": "EAP_normal_prior_D1_grid121",
           "strict_max_false_alarms": MAX_FA,
           "validation": {"strict_theta_aggregate_match": True,
                          "max_item_endorsement_difference_pp": rate_diff,
                          "max_theta_grid_difference": grid_error,
                          "max_se_grid_difference": grid_se_error,
                          "author_missing_cells": int(np.isnan(ar).sum()),
                          "foil_missing_cells": int(np.isnan(fr).sum())},
           "samples": {"full": summarize(scores),
                       "strict": summarize(scores.loc[strict]),
                       "excluded": summarize(scores.loc[~strict])},
           "input_git_blob_sha1": {},
           "demographics": {}}
    for path in [BASE / (PREFIX+s) for s in ("author_response_matrix.csv",
                    "foil_response_matrix.csv", "author_item_key.csv",
                    "participant_demographics.csv", "participant_summary.csv")] + [
                    CAL / "table_2pl_item_parameters.csv",
                    CAL / "table_theta_descriptives.csv",
                    CAL / "table_item_decision_keep_review_drop.csv"]:
        out["input_git_blob_sha1"][str(path.relative_to(ROOT))] = blob_sha(path)
    for name, frame in (("full", scores), ("strict", scores.loc[strict])):
        out["demographics"][name] = {
            "humanities": groups(frame, "humanities_or_not", ["-", "+"]),
            "sex": groups(frame, "sex", ["F", "M"]),
            "age": groups(frame, "age_group", ["<=25", "26-35", "36-50", "51+"]),
            "profession": groups(frame, "education_and_profession", [
                "Science and Education", "Service Industry", "IT and Engineering",
                "Art and Culture", "Student/School"]),
            "humanities_g": hedges_g(frame.loc[frame.humanities_or_not=="+", "theta"],
                                    frame.loc[frame.humanities_or_not=="-", "theta"]),
            "sex_g_F_minus_M": hedges_g(frame.loc[frame.sex=="F", "theta"],
                                        frame.loc[frame.sex=="M", "theta"])}
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
