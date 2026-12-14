# Russian Author Recognition Test (ART)

**Research question.** When someone picks out *familiar* literary author names from a list salted with plausible fake names (foils), what does that measure — and how do you turn it into a calibrated reading-exposure *ability* score instead of a raw hit count that false alarms can inflate?

**Where it stands.** This is a replication and extension of the Moore & Gordon (2015) IRT-based ART methodology, adapted to Russian. Verified so far:

- **Recognition vs. false alarms are scored separately.** A guessing-corrected view (hits minus foil endorsements) and a model-based ability estimate can rank people differently; both are kept.
- **Item calibration.** A 2PL IRT model is calibrated on the strict sample, and item parameters are saved.
- **Person scoring on a common scale.** Fixed-parameter EAP applies the saved strict-sample 2PL parameters to the full adult sample (no refit), so everyone is scored on the same latent scale.
- **Dimensionality is mixed.** Evidence supports a dominant factor with residual misfit; unidimensionality is **not** established.

**Sample flow (verified lineage, one gap).** 1,035 → 1,010 → **908** (full adult analytic sample) → **688** (strict: foil false-alarm count ≤ 5; 220 excluded, 24.2% of 908). The **1,010 → 908 step (102 rows) is not yet reconciled by an exclusion ledger** — do not attribute it to age or any single cause by subtraction.

**My contribution.** End-to-end pipeline for a Russian ART: data preparation and sample filtering, CTT/EDA, R-based dimensionality analysis, 2PL item calibration, fixed-parameter EAP person scoring, and reproducible article-export packages — plus a December 2026 fixed-calibration and public-release audit that re-derived the common-scale results and listed outstanding release gates.

**One meaningful limitation.** Beyond the unreconciled 102-row exclusion step, the **full write-up report is internal and not published here**; the public status of this *code* confers no permission to release the report, participant data, or individual scores.

## What is public here (and what is not)

This repository holds the **analysis code, methodology notes, and aggregate item-level outputs**. It does **not** include the narrative research report (internal). Participant-level response matrices, demographics, and individual scores are **restricted** and are kept local-only (not in the proposed tracked tip). Tip-level removal does **not** erase Git history — a history purge still needs an explicit authorized decision.

There is no hosted demo and no `docs/index.html`. The previous GitHub Pages workflow that auto-published `results/**` is **disabled** (no push trigger; manual dispatch refuses). Do not re-enable it until disclosure review clears public hosting.

To inspect the work from a fresh clone:

```bash
git clone https://github.com/BakhturinaPolina/russian-author-recognition-test.git
cd russian-author-recognition-test
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/set_version.py strict_fa     # or: full  — switches the active sample
```

Then read the methodology and evidence map below, and browse the aggregate figures/tables in `results/`.

## Reading map

| Location | Purpose |
|---|---|
| [docs/REPORT_EVIDENCE_MAP.md](docs/REPORT_EVIDENCE_MAP.md) | Each reported claim → the script/notebook, cells and sample behind it |
| [docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md](docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md) | 2026-12-09 verified common-scale EAP (N=908) and public-release gates |
| [docs/irt_analysis_plan/RESEARCH_PLAN.md](docs/irt_analysis_plan/RESEARCH_PLAN.md) | Analysis plan and rationale |
| [scripts/data_prep/](scripts/data_prep/) | `01_*`–`05_*` sample preparation and filtering |
| [scripts/eda/](scripts/eda/) | `06_*`–`10_*` CTT and item-level descriptives |
| [scripts/dimensionality_analysis/](scripts/dimensionality_analysis/) | `11_*`–`12_*` (+ R env: `20_*` setup, `21_*` conda env, `22_*` renv lock) |
| [scripts/irt_analysis/](scripts/irt_analysis/) | `13_*`–`16_*` calibration and person scoring |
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
micromamba create -f scripts/dimensionality_analysis/21_21_environment.yml
micromamba activate r_dimensionality
Rscript scripts/dimensionality_analysis/20_20_setup_renv.R
```

Set the active sample version with `scripts/config.json` via `python3 scripts/set_version.py {full|strict_fa}`.

## Limitations

- Unidimensionality is not established (dominant factor with residual misfit); full N=908 numerical sensitivity for the dimensionality conclusion is not verified.
- The 1,010 → 908 exclusion (102 rows) lacks a reconciling ledger; sample-flow reasons must not be inferred by subtraction.
- Group-difference and external-validity findings depend on disclosure permissions and are kept in the internal report, not here.

## Credit and data use

Methodology after **Moore, M. & Gordon, P. C. (2015)**, *Reading ability and print exposure: item response theory analysis of the Author Recognition Test* (Behavior Research Methods), adapted to Russian by Polina Bakhturina. Participant data are restricted research data; obtain access and disclosure clearance separately. No open license is granted for the data; treat the report as internal pending review.
