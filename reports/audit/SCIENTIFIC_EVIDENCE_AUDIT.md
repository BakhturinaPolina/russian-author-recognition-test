# Scientific evidence audit — ART research report (final)

Date: 2026-12-14  
Baseline: `reports/baseline/art_research_report_v11.html`  
Final: `reports/art_research_report_final.html`  
Public snapshot pin: `12fa895fce2d0a1e39611d6a15c3916a0a601bdf`  
Method: independent recomputation from local matrices and archived article packages; no models refitted.

Status key: **VERIFIED** · **CORRECTED** · **UNRESOLVED** · **DESCRIPTIVE ONLY**

---

## 1. Controlling sources

| Role | Path |
|---|---|
| Adult matrices (908×98 / 908×104) | `data/stepwise_cleaned_versions/05_dimensionality_inputs/` |
| Strict 2PL parameters | `archive/irt_item_calibration_strict_fa_article_package_2026-04-06/table_2pl_item_parameters.csv` |
| Model comparison | `…/table_model_comparison_1pl_2pl_3pl.csv` |
| Dimensionality summary | `archive/dimensionality_check_strict_fa_article_package_2026-04-06/table_trimmed_analysis_summary.csv` |
| Score descriptives (April 17) | `results/item_level_descriptives_article_package_2026-04-17/` |
| Age exclusion ledger | `archive/participant_demographics_eda_article_package_2026-04-06/table_age_quality_summary_pre_adult_filter.csv` |
| Fixed-scale scoring | `scripts/irt_analysis/16_score_full_fixed_calibration.py` |
| Regenerated aggregates | `reports/aggregate/report_data.json`, `report_summary.json` |

---

## 2. Evidence registry (material claims)

| ID | Claim (report) | Displayed | Source | Sample | Status |
|---|---|---|---|---|---|
| S01 | Analytic adults | 908 | author/foil matrices; demographics | 908 | VERIFIED |
| S02 | Strict FA calibration | 688 (FA ≤ 5) | matrices; FA sum | 688 | VERIFIED |
| S03 | High-FA subset | 220 (FA ≥ 6) | matrices | 220 | VERIFIED |
| S04 | 1,010 → 908 exclusions | previously “undocumented” | age QC table: 9 invalid age + 93 under-18 | 1010 | **CORRECTED** |
| S05 | Recruitment window | 14 Jan–5 Feb 2020 | `table_submitted_date_range_summary.csv` | — | VERIFIED |
| S06 | Age 18–65; mean 29.10 (SD 8.96) | same | demographics CSV | 908 | VERIFIED |
| S07 | Age bands / sex / humanities / occupation counts | as in §01 | demographics | varies | VERIFIED |
| S08 | Hits mean 52.73 (SD 19.95) | table | matrices / April 17 Table 1 | 908 | VERIFIED |
| S09 | Corrected mean 48.90 (SD 19.87) | table | matrices | 908 | VERIFIED |
| S10 | Mean FA / paired Δ 3.837; t(907)=23.09; dz=0.77 | prose/table | matrices | 908 | VERIFIED |
| S11 | Score-band histogram counts | H array (16 values) | recomputed bands | 908 | VERIFIED |
| S12 | Calibration vs excluded means | hits/FA/corrected table | matrices | 688/220 | VERIFIED |
| S13 | Doyle recognition | 897 / 908 | author matrix | 908 | VERIFIED |
| S14 | Genre mean recognition rates | 73.9% … 39.2% | author rates × genre | 908 | VERIFIED |
| S15 | Eigenvalue ratio 6.37; PA 16→9 | diagnostics table | trimmed summary package | 688 | VERIFIED (vs package summary) |
| S16 | CFA/EFA indices | RMSEA/CFI/TLI/SRMR | trimmed summary | 688 | VERIFIED |
| S17 | AIC/BIC 1PL/2PL/3PL | model table | calibration package | 688 | VERIFIED |
| S18 | All 98 a, b parameters | ICC data + table | 2PL CSV via display-name map | 688 cal. | VERIFIED |
| S19 | ICC formula D=1: 1/(1+exp(−a(θ−b))) | JS | matches mirt/export convention used in archive | — | VERIFIED |
| S20 | TIF peak near θ=−0.14 (info≈50.33) | interactive | recomputed from 98 params | — | VERIFIED |
| S21 | Humanities Δθ ≈ 0.64; sex Δθ ≈ 0.19 | prose | fixed EAP; rounded means | 800 / 908 | VERIFIED |
| S22 | Group means, n, 95% CIs | forest plot E/P | fixed EAP + Student/Welch | varies | VERIFIED (≤2e−4) |
| S23 | Hedges g hum. 0.69/0.76; sex 0.20/0.21 | prose | fixed EAP | — | VERIFIED |
| S24 | Moore & Gordon (2015) DOI | link | `10.3758/s13428-014-0534-3` | — | VERIFIED |
| S25 | Snapshot links under `12fa895` | sources | exists on `origin/main` | — | VERIFIED |
| S26 | Eigenvalues in PA table λ1/λ2≈7.02 vs summary 6.37 | — | different table within same package | 688 | Note: report uses **summary** ratio 6.37 |

---

## 3. Sample flow (updated)

1. **1,035** pretest rows → **25** QC exclusions → **1,010** (notebooks 06/07).  
2. **1,010 → 908**: **9** invalid numeric ages + **93** under 18 = **102** (**CORRECTED**; local demographics article package).  
3. **908 → 688**: FA ≤ 5 retained for IRT calibration; **220** remain in descriptive/fixed-scoring analyses on the same θ scale.

Exclusion from calibration is not exclusion from all descriptive analyses.

---

## 4. Privacy check (report HTML)

| Check | Result |
|---|---|
| Participant IDs | Not present |
| Response matrices | Not embedded |
| Person-level scatter arrays | Not present (grouped counts only) |
| Aggregate author rates / a,b | Present (intentional) |

Release authorization for public distribution remains a separate gate (`docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md`).

---

## 5. Remaining limitations

- Full-N 2PL refit / sensitivity vs fixed scoring: not run (out of scope).  
- Dimensionality on N=908: not re-verified beyond N=688 package.  
- Short-form optimization: illustrative item selection only; not a validated short form.  
- Demographics CSV tables for age QC are local/archive; public pin keeps notebook 09 + evidence docs.  
- Archived strict `table_score_type_descriptives.csv` corrected-score discrepancy (documented in fixed-calibration audit) is **not** used in the report.

---

## 6. Regeneration

```bash
.venv/bin/python scripts/report/build_art_report_aggregates.py
.venv/bin/python scripts/report/build_art_research_report.py
```
