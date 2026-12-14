#!/usr/bin/env python3
"""Build art_research_report_final.html from the approved v11 baseline.

Preserves visual identity and interactions. Injects verified aggregates and
applies scientific/source text corrections identified by the evidence audit.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASELINE = ROOT / "reports" / "baseline" / "art_research_report_v11.html"
OUT = ROOT / "reports" / "art_research_report_final.html"
AGG = ROOT / "reports" / "aggregate" / "report_data.json"
SUMMARY = ROOT / "reports" / "aggregate" / "report_summary.json"

PIN = "12fa895fce2d0a1e39611d6a15c3916a0a601bdf"
REPO = "https://github.com/BakhturinaPolina/russian-author-recognition-test"


def js_dump(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"Missing expected text for {label}: {old[:120]!r}")
    return text.replace(old, new, 1)


def main() -> None:
    if not BASELINE.exists():
        raise SystemExit(f"Missing baseline: {BASELINE}")
    data = json.loads(AGG.read_text())
    summary = json.loads(SUMMARY.read_text())

    html = BASELINE.read_text(encoding="utf-8")

    # Inject verified A,G,H,P,M payload
    m = re.search(r"const \[A,G,H,P,M\]=", html)
    if not m:
        raise SystemExit("Could not find data payload marker")
    start = m.end()
    depth = 0
    end = None
    for i, ch in enumerate(html[start:]):
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                end = start + i + 1
                break
    payload = js_dump([data["A"], data["G"], data["H"], data["P"], data["M"]])
    html = html[:start] + payload + html[end:]

    # Inject verified E object
    m = re.search(r"const E=", html)
    if not m:
        raise SystemExit("Could not find E marker")
    start = m.end()
    depth = 0
    end = None
    for i, ch in enumerate(html[start:]):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = start + i + 1
                break
    html = html[:start] + js_dump(data["E"]) + html[end:]

    # Version / byline — portfolio release wording (aggregate report only)
    html = replace_once(
        html,
        "Polina Bakhturina · Private research report · v0.11",
        "Polina Bakhturina · Research portfolio report · final",
        "byline",
    )
    html = replace_once(
        html,
        "Research portfolio draft v0.11 · 14 December 2026 · Not for public distribution pending authorization.",
        "Russian Author Recognition Test · Research portfolio report · final · 14 December 2026.",
        "footer",
    )

    # Exclusion reconstruction (scientific correction)
    old_excl = (
        "Repository snapshot · 12fa895 · April 2026 analyses and December scoring audit. "
        "The 102 exclusions between 1,010 records and the 908 analysed adults remain undocumented in detail. "
        "No models were refitted for this report."
    )
    new_excl = (
        f'Repository snapshot · <a target="_blank" rel="noopener" href="{REPO}/tree/{PIN}">12fa895</a> '
        "· April 2026 analyses and December scoring audit. "
        "Of the 1,010 post-QC records, 9 were removed for invalid numeric ages and 93 for ages under 18, "
        "leaving 908 adults "
        f'(local demographics package tables; see also <a target="_blank" rel="noopener" href="{REPO}/blob/{PIN}/scripts/eda/09_participant_demographics_eda.ipynb">notebook 09</a>). '
        "No models were refitted for this report."
    )
    html = replace_once(html, old_excl, new_excl, "exclusion note")

    # Clarify score-band provenance
    html = replace_once(
        html,
        "Score bands use grouped counts from report v0.2. The two series each sum to 908.",
        "Score bands use grouped counts recomputed from the 908×98 author and 908×104 foil matrices. The two series each sum to 908.",
        "score bands note",
    )

    # Light layout polish: keep identity, improve small-screen group chart and dark-mode marks
    polish = """
<style id="final-polish">
/* Final production polish — preserve v11 identity */
html[data-theme=dark] .bar{opacity:.95}
html[data-theme=dark] .gplot{opacity:.95}
html[data-theme=dark] .rail{background:#2a3b40}
#peopleChart .grow small{display:block;color:var(--muted);font-weight:500;margin-top:2px}
#peopleChart .numG{font-size:13px}
#inspectGroup{border-left:3px solid var(--primary)}
@media(max-width:600px){
  #peopleChart .grow,#peopleChart .gaxis{grid-template-columns:34% 1fr 52px;gap:8px}
  #peopleChart .numG{font-size:11px}
  .histRow{grid-template-columns:46px 1fr 48px 72px;gap:8px;font-size:12px}
  .genreRow,.groupRow{grid-template-columns:34% 1fr 52px}
}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  #progress{transition:none}
}
</style>
"""
    if "final-polish" not in html:
        html = html.replace("</head>", polish + "</head>", 1)

    # Machine-readable provenance comment for auditors (no participant data)
    meta = (
        f"<!-- ART report final | baseline=v11 | pin={PIN} | "
        f"tif_peak_theta={summary['tif']['peak_theta']:.2f} | "
        f"exclusion=9_invalid_age+93_under18 | aggregates=reports/aggregate/ -->\n"
    )
    if "ART report final" not in html:
        html = html.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n" + meta, 1)

    OUT.write_text(html, encoding="utf-8")
    # Baseline remains only under reports/baseline/; do not overwrite a v11 sibling.
    print(
        json.dumps(
            {
                "wrote": str(OUT),
                "bytes": OUT.stat().st_size,
                "exclusion_status": summary["exclusion_1010_to_908"]["status"],
                "tif_peak": summary["tif"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
