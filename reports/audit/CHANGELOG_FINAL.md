# Changelog — ART report v11 → final

## Scientific corrections

1. **1,010 → 908 exclusions** — Replaced “remain undocumented in detail” with verified ledger: **9** invalid numeric ages + **93** under-18 → **908** adults (demographics article package / notebook 09).
2. **Score-band provenance** — Clarified that band counts are recomputed from the 908×98 / 908×104 matrices (not only “from report v0.2”).
3. **Aggregates regenerated** from authoritative packages and fixed-calibration EAP; embedded `A,G,H,P,M,E` match verified sources (parameters exact; group CIs within floating-point noise).

No changes to reported headline statistics (hits/corrected means, Doyle count, genre rates, AIC/BIC, a/b, TIF peak −0.14, humanities 0.64 / sex 0.19) — all already matched sources.

## Implementation / layout

1. Added `scripts/report/build_art_report_aggregates.py` and `build_art_research_report.py`.
2. Wrote machine-readable aggregates under `reports/aggregate/`.
3. Version label: v0.11 → **final**; preserved v11 visual identity.
4. Light CSS polish: dark-mode bar contrast, people-chart mobile columns, inspect-panel accent, `prefers-reduced-motion`.
5. Snapshot link in sources made an explicit tree link to pin `12fa895`.
6. Publication polish (2026-12-14 integration): byline/footer no longer mark the aggregate report as private / “pending authorization”; `robots` remains `noindex,nofollow` while GitHub Pages stays disabled.

## Preserved

- Section order, narrative voice, progressive disclosure, native SVG/HTML interactions, artwork, teal/terracotta theme, light/dark modes.
- `reports/baseline/art_research_report_v11.html` unchanged comparison baseline.
