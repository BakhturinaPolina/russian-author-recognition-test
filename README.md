# Russian Author Recognition Test (ART)

*Polina Bakhturina · Russian adaptation of Moore and Gordon’s (2015) Author Recognition Test*

**Which author names help distinguish readers with different levels of print exposure?**

Participants select familiar names from a list of real authors and plausible invented names (foils). Selecting a foil counts as a false alarm. Two readers can recognize the same number of authors yet differ in which names they recognize and how often they select foils.

[Interactive report](reports/art_research_report_final.html) · [Data for 98 authors](reports/aggregate/author_item_aggregates.csv) · [Evidence map](docs/REPORT_EVIDENCE_MAP.md)

Download the HTML file and open it in a browser. No installation is needed. In the interactive chart, compare **Jules Verne** and **Arthur Conan Doyle**. Almost everyone selected both names (898 and 897 of 908 adults). Doyle’s fitted curve rises more steeply, so the two items provide different information despite nearly identical totals.

## How scoring works

The simple score subtracts false alarms from the number of authors recognized. The model-based score uses the response pattern across author names. A two-parameter logistic model (2PL) estimates where each recognition curve reaches 50% and how steeply it rises there.

| Stage | Participants | How they enter the analysis |
|---|---:|---|
| Adult sample | 908 | Of 1,035 initial records, 1,010 reached age screening. Among these, 9 had invalid ages and 93 were under 18. |
| Item calibration | 688 | Adults with at most five false alarms determine the item parameters. |
| Common-scale scoring | 908 | All adults, including the 220 excluded from calibration, receive expected a posteriori (EAP) scores using the same fixed parameters. |

The [sample summary](reports/aggregate/report_summary.json) records the analysis groups. The [scoring audit](docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md) explains how the fixed parameters are used. A dominant factor emerged, but residual patterns leave open whether one dimension adequately captures recognition.

## Data access and reproduction

The public checkout contains analysis code, aggregate results and the standalone report. Participant responses, demographics and individual scores are restricted. Keep these files local. Earlier pull request references may retain historical copies pending removal by GitHub Support. GitHub Pages remains disabled pending disclosure review.

To rebuild the report from the existing baseline and aggregates, run `python3 scripts/report/build_art_research_report.py`. Repeating participant-level analyses requires authorized access to the original data.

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

- The full-sample sensitivity check for dimensionality remains unverified.
- Fixed-parameter EAP on N=908 is not a separately fitted full-sample 2PL sensitivity analysis.
- Group-difference findings are descriptive associations on the common scale, not causal or DIF-cleared results.

## Credit and data use

Methodology after **Moore, M. & Gordon, P. C. (2015)**, *Reading ability and print exposure: item response theory analysis of the Author Recognition Test* (Behavior Research Methods), adapted to Russian by Polina Bakhturina.
