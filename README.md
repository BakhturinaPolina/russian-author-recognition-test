# Russian Author Recognition Test (ART)

The Russian Author Recognition Test estimates exposure to literature through recognition of authors’ names. Participants identify familiar names in a list that also contains invented names, called foils. Endorsing a foil counts as a false alarm.

This repository contains the psychometric analysis of the Russian test. It examines whether a single score adequately describes recognition across authors, how precisely the test measures readers at different levels of exposure, and how the choice of scoring method affects individual estimates.

## Study design

The analysis covers 908 adults, 98 author names and 104 foils. The conventional score subtracts false alarms from the number of authors recognized. This gives every recognized author the same weight. The item response theory (IRT) analysis uses the pattern of responses to account for differences in how readily each name is recognized and how well it distinguishes readers.

The analysis proceeds in three stages.

1. **Test structure.** Item statistics and factor analyses assess whether recognition across authors can be summarized by a single underlying dimension.
2. **Item calibration.** A two-parameter logistic model estimates difficulty and discrimination for each author. Calibration uses the 688 participants who selected at most five foils.
3. **Reader scoring.** The estimated item parameters remain fixed when scoring all 908 adults. This places participants on a common scale and allows comparison with the conventional score. Each estimate comes with a measure of uncertainty.

The calibration sample shows a dominant factor, although some response patterns remain unexplained. The evidence for a single dimension still needs to be checked in the full sample. The [research report](reports/art_research_report_final.html) presents the item curves, measurement precision and score distributions.

## Reproducibility

The public repository includes the analysis scripts, aggregate estimates and a report template. To rebuild the HTML report from the saved estimates, run the following command from the repository root with Python 3.

```bash
python3 scripts/report/build_art_research_report.py
```

The script writes `reports/art_research_report_final.html`. It uses the Python standard library. Repeating calibration and scoring requires restricted participant responses and the Python and R analysis environments. The [scoring protocol](docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md) documents how the estimates were checked.

Participant data must remain private. GitHub Pages is disabled pending disclosure review. Earlier pull request references may still retain historical files.
