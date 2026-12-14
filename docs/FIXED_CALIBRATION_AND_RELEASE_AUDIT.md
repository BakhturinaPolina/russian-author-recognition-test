# Fixed-calibration scoring and public-release audit

Date: 2026-12-09. Follow-up to [REPORT_EVIDENCE_MAP.md](REPORT_EVIDENCE_MAP.md). This addendum supersedes its provisional scoring entries. Scope: portfolio draft, not final psychometric validation. All reported values below are aggregate calculations; no new respondent-level data are committed.

## 1. Fixed calibration: execution and verification

The archived [strict-FA 2PL parameters](../archive/irt_item_calibration_strict_fa_article_package_2026-04-06/table_2pl_item_parameters.csv) were applied to the full 908 x 98 author matrix. Reconstructed strict membership from the 104 foil responses (FA <= 5, n=688). Aligned parameter and response columns by matrix_item_id and checked all 98 labels against the committed item key; no discrepancies. All 908 participant IDs match across response, summary and demographic files. One missing author response, zero missing foils. No refit.

EAP was calculated directly using the 2PL likelihood P(Y=1|theta)=logistic(a*(theta-b)), D=1, standard-normal prior, equally spaced quadrature [-6,6] with 121 points, log-sum-exp normalization, missing responses omitted from the likelihood. Conditional SE = posterior SD. Same calculation with 241 points changed theta by at most 0.00000232 and SE by at most 0.00000588.

The reconstructed strict subset reproduces all 98 archived item endorsement rates to rounding (maximum difference 0.05 percentage points). It reproduces archived theta aggregate mean, sample SD, minimum, maximum and all four sets of demographic group means/SDs to floating-point precision. Archived individual theta CSV is not in the committed tree; direct person-level comparison with that CSV is not possible. Reproduction of aggregate values is strong evidence of the correct calibration, not proof of external validity.

| Strict theta check | Archived R | Recomputed |
|---|---:|---:|
| N | 688 | 688 |
| Mean | -0.001387501315280 | -0.001387501315280 |
| SD | 0.985294463638604 | 0.985294463638605 |
| Minimum | -2.18899920045261 | -2.18899920045261 |
| Maximum | 3.35439018702886 | 3.35439018702886 |

The calculation was executed using JavaScript numeric code in the audit environment against the repository CSVs. A matching reproducibility implementation is provided in [16_score_full_fixed_calibration.py](../scripts/irt_analysis/16_score_full_fixed_calibration.py), to run locally:

```bash
python scripts/irt_analysis/16_score_full_fixed_calibration.py
```

It prints aggregate JSON only, validates identifiers, item labels, binary values, strict endorsement rates, score consistency, numerical quadrature stability and archived strict theta aggregates. The Python entrypoint itself has not yet been executed against the private/local project copy; run and compare before using it as a production export. No changes were made to the original R notebooks or config.

Source Git blob SHA-1 fingerprints for the executed calculation:
- author response matrix: 3f9d11689f1cb43acd1685438a07d1a8130d8a46
- foil response matrix: f85f7c61753a89b38fb937d6595550305069ee12
- author item key: 5445fa7b7f459041952c2d3ebd765cde31a6ab04
- demographics: b740a1413bdef56dd6e210669cc6f49c2d861391
- archived strict 2PL parameters: 2eb3605b7aaf64fe2f3f22e7a223c5604526f395
- archived strict theta descriptives: 0bdfbb3353dd55e76ef34c02fa5ac7a6e03ee2b4
- archived strict item decisions: 750d7c6c005233eed989ad0cda5c65ed1b725f48

## 2. Updated scoring results (same calibration for every participant)

| Statistic | Full | Strict FA | Excluded |
|---|---:|---:|---:|
| N | 908 | 688 | 220 |
| Mean theta | 0.044222 | -0.001388 | 0.186855 |
| SD theta | 0.969486 | 0.985294 | 0.905694 |
| Mean conditional SE | 0.170291 | 0.170365 | 0.170061 |
| Mean hits | 52.7346 | 51.4608 | 56.7182 |
| Mean false alarms | 3.8370 | 1.5552 | 10.9727 |
| Mean corrected ART | 48.8976 | 49.9055 | 45.7455 |
| Pearson r(hits, theta) | .982749 | .984925 | .976300 |
| Pearson r(corrected ART, theta) | .958568 | .983027 | .936627 |

Theta reflects modeled author recognition, not direct reading volume. The excluded group has higher mean theta on the common scale, but higher foil endorsement. This is consistent with a response-style difference; it does not demonstrate guessing, nor establish measurement invariance. The overlap of full and strict samples means these are not independent replications. A common fixed calibration is not the independent full-sample parameter sensitivity analysis, which remains open.

## 3. Corrected-score discrepancy

Archived [strict score descriptives](../archive/person_scoring_strict_fa_article_package_2026-04-06/table_score_type_descriptives.csv) report mean hits 51.4608 and mean corrected 47.4869, implying mean FA 3.9739 instead of 1.5552. Minimum corrected = -18; minimum hits = 11. Since all retained participants should have FA <=5, corrected scores must be >=6. Archived Pearson r(corrected ART, theta)=.957601, compared with recomputed .983027. The full committed participant summary matches both matrices for every participant (zero discrepancies in hits and FA), including the reconstructed strict subset. Archive theta and demographic summaries match; the discrepancy is specific to the archived score comparisons or their intermediate inputs. Exact cause unverified because strict participant summary export is absent from the committed tree. Do not reuse the archived corrected-score correlations or floor/ceiling results; regenerate from verified matrices. The stronger-penalty multiplier 104/98 in notebook 15 is a chosen weighting, not a validated optimal penalty or normalization of endorsement rates.

## 4. Demographic comparisons on the fixed scale

Descriptive, unadjusted associations only; valid N per variable is explicit, groups do not imply causal effects. No external criterion or DIF test was conducted here.

| Group | Full n | Full mean theta | Full SD | Strict n | Strict mean theta |
|---|---:|---:|---:|---:|---:|
| Non-humanities | 599 | -0.085 | 0.941 | 449 | -0.153 |
| Humanities | 201 | 0.551 | 0.837 | 159 | 0.551 |
| F | 597 | 0.109 | 0.903 | 441 | 0.073 |
| M | 311 | -0.080 | 1.076 | 247 | -0.135 |
| <=25 | 365 | -0.245 | 0.898 | 278 | -0.336 |
| 26–35 | 372 | 0.187 | 1.016 | 289 | 0.176 |
| 36–50 | 143 | 0.334 | 0.835 | 103 | 0.328 |
| 51+ | 28 | 0.430 | 0.915 | 18 | 0.425 |
| Science and Education | 276 | 0.356 | 0.859 | 217 | 0.309 |
| Service Industry | 258 | -0.009 | 0.971 | 191 | -0.072 |
| IT and Engineering | 143 | -0.352 | 0.938 | 115 | -0.356 |
| Art and Culture | 74 | 0.301 | 0.906 | 49 | 0.328 |
| Student/School | 26 | -0.631 | 0.605 | 19 | -0.606 |

Hedges g (humanities minus non-humanities) = 0.693804 full (valid n=800) vs 0.763808 strict (valid n=608). Hedges g (F minus M) = 0.195712 full vs 0.211876 strict. Age has complete data (908/688). Profession data are present for 777/591 valid labelled participants; the prior stage map's assertion that profession is available only in the strict sample is not supported by the committed full demographic matrix. Small older/student groups require caution. Report only if sharing permissions and disclosure review permit. Full model group significance tests and confidence intervals not rerun here.

## 5. Public-release gate: findings and recommended action

The repository is public. Review of the current main tree, .gitignore and Pages workflow establishes the following exposure routes. No consent/data-use agreement was located by filename in the repository tree; this is NOT proof that permission is absent.

| Surface | Verified observation | Action before portfolio publication |
|---|---|---|
| Full dimensionality input bundle | Author and foil matrices, demographic and participant summary CSVs share participant IDs. Item keys map matrix columns to names. | Confirm consent, data controller authorization, data minimization and test-key publication rights. Do not distribute new respondent rows. |
| .gitignore | Global CSV/data ignore rules explicitly exempt the seven dimensionality input files. Already tracked files are unaffected by ignore rules. | If permission is not established, remove allowlist exceptions and coordinate removal from tracked files plus any required history remediation; keep authorized local copies. |
| Interactive HTML | Four paired-score HTML files (two in results, two in archive) contain encoded individual x/y score arrays, marker-color data and customdata, even though no literal participant_id field was found. | Replace participant-level interactive scatterplots with binned or aggregate displays, not just hiding hover labels. |
| GitHub Pages | Workflow copies all results/ to the site, including nested appendices. Some strict links target files now in archive. Actual deployed site contents/history were not independently inspected. | Replace blanket copy with a narrowly allowlisted, approved self-contained report and no respondent-level assets. Do not deploy until approval. |
| Archived artifacts/notebooks | Existing archive is tracked despite ignore rule; notebooks contain saved outputs. | Review outputs, images, model/score exports and test item labels. Redact identifying/row-level material if required; do not assume deleting from HEAD removes history. |
| Git history/releases/forks | Not exhaustively audited. | Discuss appropriate containment/remediation with repository owner/data controller, including visibility, history, releases, prior Pages artifacts and copies. |

Recommendation: retain the new calculation code and aggregate audit notes, but do not publish a new report or trigger a Pages deployment until the sharing gate is resolved. For the report, use only approved aggregated figures and summaries; avoid full test keys, individual dots, small-cell cross-tabs, respondent IDs, and row-level downloads. If data publication authorization cannot be established, consider restricting repository visibility temporarily and preparing a separate sanitized portfolio repository. No visibility change, deletion, history rewrite, workflow change or deployment was performed in this stage.

## 6. Remaining methodological gates

- ~~Recover the 1,010 -> 908 exclusion ledger~~ **Done 2026-12-14:** 9 invalid numeric ages + 93 under-18 (local demographics article package); report final updated. Full-sample lineage documentation can still be expanded in README.
- Run a separately fitted full-N 2PL sensitivity analysis with aligned item order, compare a/b correlations and meaningful differences, and assess local dependence. The fixed-scoring exercise above is not that analysis.
- Validate the dimensionality conclusion on full N=908; current strict evidence supports a dominant factor but residual misfit.
- Re-run the Python entrypoint in the project environment and reproduce published aggregate outputs; consider CIs and preregistered group-analysis choices for article use.
- Complete data-sharing authorization before public report. Use the approved report to update README and Pages only after the gate.

**Report readiness:** full descriptive results and new common-scale theta summaries are numerically supported. Publication readiness remains conditional on data-sharing authorization and source/figure review. No participant-level score output has been committed.
