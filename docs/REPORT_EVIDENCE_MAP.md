# ART report evidence map — first-pass audit

> **Follow-up (2026-12-09):** [Fixed-calibration scoring and public-release audit](FIXED_CALIBRATION_AND_RELEASE_AUDIT.md) supersedes the provisional full-sample scoring, strict corrected-score comparisons, and profession-data availability entries below. It provides verified common-scale EAP results for 908 participants and documents outstanding release gates. This file remains the record of the first-pass audit.

Date: 2026-12-09. Scope: December 15 portfolio report, not final psychometric validation. Read-only review of existing sources plus independent aggregate recomputation from the committed full author/foil matrices. No models refitted. This document contains aggregate results only. The existing public data and item-level materials require a separate permissions/privacy review before report publication.

## 1. Controlling sources and sample provenance

Use [stage map](../scripts/ANALYSIS_STAGE_NOTEBOOK_MAP.md) as intended design, not proof of execution. Treat saved notebook code and printed outputs, manifests, and dated exports as evidence of actual runs; prefer April 17 descriptive exports to April 6 versions. The current [config](../scripts/config.json) says full, but several saved notebook outputs say strict_fa.

| Stage | Actual evidence | Status |
|---|---|---|
| Earlier merged pretest, 1,835 | [data README](../data/README.md), [February cleaning notes](../archive/CLEANING_DECISIONS.md) | Historical branch; do not present as direct parent of current adult sample without lineage evidence. |
| Current stepwise source, 1,035 | [06 participant checks](../scripts/eda/06_participant_level_checks.ipynb), cells 2, 18 (zero-based): reads ART_pretest_(for Castano)_EN.csv; excludes 25 participants | Saved output confirms 1,010 remain. Original source file not available in committed tree for rechecking. |
| Post-step01, 1,010 | [07 exclusion validation](../scripts/eda/07_exclusion_decision_validation.ipynb), cells 2, 4, 6: 207 items (100 real, 107 foil); no residual extreme patterns under specified rules | Saved output only; does not establish that all remaining responses are valid. |
| Adult analytic sample, 908 | [08 descriptives](../scripts/eda/08_item_level_descriptives.ipynb), cells 3, 16, 30; [manifest](../data/stepwise_cleaned_versions/05_dimensionality_inputs/ART_pretest_(for%20Castano)_EN__dimensionality_input__manifest.csv); [age QC table](../archive/participant_demographics_eda_article_package_2026-04-06/table_age_quality_summary_pre_adult_filter.csv) | Confirmed 908 x 98 author and 908 x 104 foil matrices. **Updated 2026-12-14:** 1,010 → 908 reconciles as 9 invalid numeric ages + 93 under-18 (local demographics article package). |
| Strict FA, 688 | 08 cell 16; keep FA count <=5, exclude >=6 | Independently reproduced: 220 excluded (24.23% of 908); 688 retained. Same item counts. |
| IRT calibration | [13 calibration](../scripts/irt_analysis/13_irt_item_calibration.ipynb), cells 2, 4–7, 17 | Saved strict_fa run, 688 x 98; EAP via fscores(mod_2pl) on calibration responses. |
| Person scoring | [15 person scoring](../scripts/irt_analysis/15_person_scoring.ipynb), cells 3, 7, 27 | Saved strict_fa run: 688 theta, summary and demographic rows; 688 merged and exported, zero missing theta. Both input directories selected by same SAMPLE_VERSION. No verified application of fixed strict parameters to all 908. |

## 2. Evidence map for the single HTML report

| Proposed section / claim | N / source | Figure or table | Readiness / interpretation |
|---|---|---|---|
| ART as indirect indicator of print exposure | Moore & Gordon (2015), DOI 10.3758/s13428-014-0534-3 | Explanatory diagram | Recognition is not direct reading volume or proof of having read an author. Adaptation, not exact replication of English instrument. |
| Sample selection and response quality | 1,035 -> 1,010 -> 908 -> 688; 06/07/08 and manifest | New aggregate flow diagram | Use current source lineage; 102-row transition verified as age filters (9 + 93). |
| Hits and foil-corrected scores | 908, [April 17 package](../results/item_level_descriptives_article_package_2026-04-17/README.md), Table 1 and primary descriptives CSV | figure_1_kde_two_scoring_methods.png | Independently reproduced; ready. Hits 52.7346 (SD 19.9465); corrected 48.8976 (SD 19.8671); mean FA 3.8370; 3.6894% of 104 foils; paired t(907)=23.0931, dz=.7664. Difference mechanically equals FA count, not evidence that correction improves validity. |
| Author/genre variation | 908, April 17 package | figure_2_author_selection_rates_lollipop_by_genre.png, table_2_genre_intensity_and_coverage.csv | Candidate visualization; verify genre item denominators before prose; do not publish test key without clearance. |
| Dimensionality | 688, [11 dimensionality](../scripts/dimensionality_analysis/11_dimensionality_unidimensionality_check.ipynb), cells 2, 13–14, 33 | [strict dimensionality package](../archive/dimensionality_check_strict_fa_article_package_2026-04-06), scree and loadings | Mixed evidence; see section 4. Full N=908 numerical sensitivity not verified; do not claim established unidimensionality. |
| Model selection | 688, 13 cells 4–7; [strict model table](../archive/irt_item_calibration_strict_fa_article_package_2026-04-06/table_model_comparison_1pl_2pl_3pl.csv) | Model comparison table | 2PL minimizes AIC/BIC among fitted models. Relative fit is not proof of adequate absolute fit. 3PL information-matrix warning. |
| Which items are informative? | 688, 98 author items; 13 cells 9–12 | [strict calibration package](../archive/irt_item_calibration_strict_fa_article_package_2026-04-06), ICC and parameter distributions | Saved results: 80 keep, 13 review, 5 drop flags; proposed flags, not approved final removal. Review content and replication. |
| Precision along latent scale | 688, 13 cell 15 | strict calibration figure_test_information_function.png and figure_conditional_standard_error.png | Peak information 50.33 at theta=-0.14; confirm plot source and labels; precision conditional on chosen model. |
| Scoring agreement | 688, 15 cell 22 and [strict score correlations](../archive/person_scoring_strict_fa_article_package_2026-04-06/table_correlation_matrix_pearson.csv) | Aggregate correlation panel | Hits vs theta r=.985; corrected ART vs theta r=.958; not independent validity evidence. Full-N results on common calibration scale pending. |
| Group differences | 688, 15 cells 18–20; [strict person scoring package](../archive/person_scoring_strict_fa_article_package_2026-04-06) | Aggregate effects, group sizes and intervals | Humanities n=608 valid (449/159), means -0.153/0.551, g=.764; age n=688, oldest n=18; profession valid n=591, not 688 (217+191+115+49+19), epsilon squared=.094. Exploratory, selected sample; not causal or direct evidence of reading volume. Suppress small cells if disclosure risk. |
| Full adult demographic findings | [archived narrative](../archive/theta_demographic_results_report.md), N=908 nominal | Historical reference only | Archived report exists but provenance of fixed strict calibration is unverified. Do not mix with strict estimates. |
| Frequency, external validation, fairness, shorter test | Future work | None claimed | No verified current external criterion analysis, name-frequency correlation, DIF/invariance or independent short-form validation in reviewed sources. |

## 3. Independent descriptive recomputation

Joined by participant_id; both matrices have 908 unique IDs and matching ID sets. Numeric normalization accepts 0/1 and 0.0/1.0; one author response missing, no foil responses missing. Sum available endorsements (as in 08 export), without interpreting missing responses as definite nonrecognition. No respondent records reproduced here.

| Metric | Full | Strict FA (<=5) | Excluded (>=6) |
|---|---:|---:|---:|
| N | 908 | 688 | 220 |
| Mean hits | 52.7346 | 51.4608 | 56.7182 |
| Mean false alarms | 3.8370 | 1.5552 | 10.9727 |
| Mean corrected ART | 48.8976 | 49.9055 | 45.7455 |
| Mean foil endorsement (%) | 3.6894 | 1.4954 | 10.5507 |
| Zero false alarms (count) | 193 | 193 | 0 |

Full means, sample SDs, score ranges (86 hits, 87 corrected), FA rate, paired t and dz match April 17 exports at published precision. Strict selection removes participants with higher mean raw hits as well as higher false alarms; it is not neutral with respect to scores. Do not claim that it simply excludes low-ability respondents or proves guessing. Report as a response-style selection and test sensitivity.

Reproduction (run locally from repository root with pandas; no participant-level outputs):

```python
from pathlib import Path
import pandas as pd
from math import sqrt
base = Path("data/stepwise_cleaned_versions/05_dimensionality_inputs")
prefix = "ART_pretest_(for Castano)_EN__dimensionality_input__"
a = pd.read_csv(base / (prefix + "author_response_matrix.csv")).set_index("participant_id")
f = pd.read_csv(base / (prefix + "foil_response_matrix.csv")).set_index("participant_id")
assert a.index.is_unique and f.index.is_unique and set(a.index) == set(f.index)
assert a.shape == (908, 98) and f.shape == (908, 104)
assert a.stack().isin([0, 1]).all() and f.stack().isin([0, 1]).all()
s = pd.DataFrame({"hits": a.sum(axis=1), "fa": f.sum(axis=1)})
s["corrected"] = s.hits - s.fa
for name, subset in [("full", s), ("strict", s[s.fa <= 5]), ("excluded", s[s.fa >= 6])]:
    print(name, len(subset), subset.mean().round(4).to_dict(),
          "foil_pct", round(100 * subset.fa.mean() / f.shape[1], 4))
print("full SDs", s[["hits","corrected"]].std().round(4).to_dict())
print("paired t", s.fa.mean() / (s.fa.std() / sqrt(len(s))),
      "dz", s.fa.mean() / s.fa.std())
```

## 4. Dimensionality and IRT — saved numerical evidence

Strict FA, 688 participants, 11 cell 33. "Full" below means all 98 **items**, not the full participant sample.

| Metric | 98 items | Trimmed 82 items |
|---|---:|---:|
| Sparse pairs with zero cells | 251 (5.28%) | 24 (0.72%) |
| First/second eigenvalue ratio | 6.37 | 6.90 |
| Parallel analysis suggested factors | 16 | 9 |
| One-factor EFA variance explained | 41.0% | 46.0% |
| CFA RMSEA | .0537 | .0597 |
| CFA CFI | .9729 | .9753 |
| CFA TLI | .9723 | .9746 |
| CFA SRMR | .1155 | .1040 |

Trimming removed 16 very low/high endorsement items for this diagnostic. A dominant general factor is plausible, but parallel analysis and SRMR indicate residual multidimensionality/misfit; do not say one factor proven. Sparse tetrachoric cells complicate interpretation. Check robust/scaled WLSMV measures and local dependence before stronger claims. Distinguish trimmed diagnostic from 98-item calibration.

Strict FA 13, cells 4–7:

| Model | LogLik | AIC | BIC |
|---|---:|---:|---:|
| 1PL (Rasch) | -27906.10 | 56010.20 | 56459.05 |
| 2PL | -27062.92 | 54517.85 | 55406.47 |
| 3PL | -26984.31 | 54556.61 | 55889.55 |

All report optimizer convergence, but 3PL warns "Could not invert information matrix; model may not be (empirically) identified." 2PL M2=17575.53, df=4655, RMSEA=.064 [.063,.065], SRMSR=.059, TLI=.935, CFI=.936, p reported as 0 (display precision; do not literally report p=0). Model is useful but imperfect. Avoid treating conventional 2PL vs 3PL LR test as decisive given boundary/identification issues. No new fits here.

## 5. Open gates, in priority order

- P0: confirm authorization and privacy of public individual response/demographic/summary CSVs, notebook outputs, interactive participant scatterplots, test keys/foils, Git history and Pages. Existing Pages workflow copies all results and links to some paths now in archive. Do not add or deploy individual data. Check actual consent and sharing terms with data owner; audit does not establish a breach or permission.
- P1: preserve original dataset lineage; produce explicit participant exclusion ledger from 1,035 -> 1,010 -> 908; confirm age definition and transformations; reconcile historical merged 1,835 with this branch if relevant.
- P1: decouple calibration sample from scoring sample. Use saved strict 2PL parameters/model, identical item order and EAP prior/metric; score all 908 without refitting. Validate strict subset scores match saved EAP within numerical tolerance, IDs unique and complete; compare against an independently fitted full model on linked/common scale where appropriate. Regenerate full-N score and demographic aggregate exports with sample/model provenance.
- P1: locate or regenerate full-N=908 dimensionality and 2PL sensitivity results; report parameter correlation and substantive differences, not expected >.95 as observed. Check local dependence and conditional precision.
- P2: revise floor/ceiling terminology (empirical extrema or percentile tails are not automatically true floor/ceiling); verify stronger penalty formula/units; no external validity claims from score correlations or mechanical score differences.
- P2: report and README should explain the active analysis stages, not obsolete February notebooks; separate historical archives. Keep output labels and relative links explicit.

**Decision for December 15:** a portfolio draft may use verified full descriptive results and clearly labelled strict calibration/diagnostics. Present full-N latent-score and group findings only after provenance is verified or regenerated; otherwise label strict group comparisons as exploratory and defer full results. Do not publish until P0 is resolved. No changes to data, models, existing reports or workflow made by this audit.
