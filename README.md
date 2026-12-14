# Russian Author Recognition Test (ART)

**Research question.** When someone picks out *familiar* literary author names from a list salted with plausible fake names (foils), what does that measure — and how do you turn it into a calibrated reading-exposure *ability* score instead of a raw hit count that false alarms can inflate?

**Where it stands.** This is a replication and extension of the Moore & Gordon (2015) IRT-based ART methodology, adapted to Russian. Verified so far:

- **Recognition vs. false alarms are scored separately.** A guessing-corrected view (hits minus foil endorsements) and a model-based ability estimate can rank people differently; both are kept.
- **Item calibration.** A 2PL IRT model is calibrated on the strict sample, and item parameters are saved.
- **Person scoring on a common scale.** Fixed-parameter EAP applies the saved strict-sample 2PL parameters to the full adult sample (no refit), so everyone is scored on the same latent scale.
- **Dimensionality is mixed.** Evidence supports a dominant factor with residual misfit; unidimensionality is **not** established.

**Sample flow (verified).** 1,035 → 1,010 → **908** (full adult analytic sample) → **688** (strict: foil false-alarm count ≤ 5; 220 excluded, 24.2% of 908). The **1,010 → 908** step (102 rows) is reconciled as **9** invalid numeric ages + **93** under-18 (local demographics article package / notebook 09).

**My contribution.** End-to-end pipeline for a Russian ART: data preparation and sample filtering, CTT/EDA, R-based dimensionality analysis, 2PL item calibration, fixed-parameter EAP person scoring, reproducible article-export packages, and a standalone aggregate portfolio report with interactive psychometric exploration.

**Canonical portfolio report.** Open [`reports/art_research_report_final.html`](reports/art_research_report_final.html) (self-contained; light/dark; ICC / information / author explorer). Rebuild from the approved baseline with `python3 scripts/report/build_art_research_report.py` after regenerating aggregates if needed.

## What is public here (and what is not)

This repository holds **analysis code, methodology notes, aggregate item-level outputs, and the aggregate portfolio HTML**. Participant-level response matrices, demographics, and individual score exports are **restricted** and kept local-only (not in the tracked tip after the 2026-12-14 privacy purge). Residual historical exposure via GitHub `refs/pull/*` may still exist until GitHub Support GC — do not re-commit person-level files.

There is no live hosted demo. The previous GitHub Pages workflow that auto-published `results/**` is **disabled** (no push trigger; manual dispatch refuses). Do not re-enable it until disclosure review clears public hosting. The portfolio HTML keeps `noindex,nofollow` while Pages stays off.

To inspect the work from a fresh clone:

```bash
git clone https://github.com/BakhturinaPolina/russian-author-recognition-test.git
cd russian-author-recognition-test
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/set_version.py strict_fa     # or: full  — switches the active sample
# open reports/art_research_report_final.html in a browser
```

## Reading map

| Location | Purpose |
|---|---|
| [reports/art_research_report_final.html](reports/art_research_report_final.html) | Canonical interactive portfolio report (aggregate only) |
| [docs/REPORT_EVIDENCE_MAP.md](docs/REPORT_EVIDENCE_MAP.md) | Each reported claim → the script/notebook, cells and sample behind it |
| [docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md](docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md) | 2026-12-09 verified common-scale EAP (N=908) and public-release gates |
| [docs/irt_analysis_plan/RESEARCH_PLAN.md](docs/irt_analysis_plan/RESEARCH_PLAN.md) | Analysis plan and rationale |
| [scripts/data_prep/](scripts/data_prep/) | `01_*`–`05_*` sample preparation and filtering |
| [scripts/eda/](scripts/eda/) | `06_*`–`10_*` CTT and item-level descriptives |
| [scripts/dimensionality_analysis/](scripts/dimensionality_analysis/) | `11_*`–`12_*` (+ R env: `20_*` setup, `21_*` conda env, `22_*` renv lock) |
| [scripts/irt_analysis/](scripts/irt_analysis/) | `13_*`–`16_*` calibration and person scoring |
| [scripts/report/](scripts/report/) | Aggregate builders for the portfolio HTML |
| [scripts/article_exports/](scripts/article_exports/) | `17_*`–`19_*` R export scripts |
| [results/](results/) | Aggregate item-level article packages (figures/tables) |
| [archive/](archive/) | Prior article packages, figures and moved reports |

## Environments

Python (venv) for preparation, EDA, IRT and scoring:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt
```

R (micromamba/conda) for dimensionality work:

```bash
micromamba create -f scripts/dimensionality_analysis/21_environment.yml
micromamba activate r_dimensionality
Rscript scripts/dimensionality_analysis/20_setup_renv.R
```

Set the active sample version with `scripts/config.json` via `python3 scripts/set_version.py {full|strict_fa}`.

## Limitations

- Unidimensionality is not established (dominant factor with residual misfit); full N=908 numerical sensitivity for the dimensionality conclusion is not verified.
- Fixed-parameter EAP on N=908 is not a separately fitted full-sample 2PL sensitivity analysis.
- Group-difference findings are descriptive associations on the common scale, not causal or DIF-cleared results.

## Credit and data use

Methodology after **Moore, M. & Gordon, P. C. (2015)**, *Reading ability and print exposure: item response theory analysis of the Author Recognition Test* (Behavior Research Methods), adapted to Russian by Polina Bakhturina. Participant response-level data remain restricted research data; the public tip publishes aggregates and code only.
