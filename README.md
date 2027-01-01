# Structural-heart device trial integrity screen

Preprint: **Statistical integrity screening of pivotal structural-heart device trials: a
baseline-distribution study of 17 randomised trials from FDA premarket summaries**
(v1.0, 1 January 2027 — not peer reviewed). DOI: [10.5281/zenodo.25858341](https://doi.org/10.5281/zenodo.25858341) (all versions) · v1 [10.5281/zenodo.25858342](https://doi.org/10.5281/zenodo.25858342) · v2 [10.5281/zenodo.25858436](https://doi.org/10.5281/zenodo.25858436) — https://zenodo.org/records/25858436

Author: Travis Driessen — ORCID
[0009-0007-0610-1442](https://orcid.org/0009-0007-0610-1442).

Read the paper: `preprint.pdf` (16 pp., the file to upload to a preprint server), `manuscript.html` (rendered) or `manuscript.md` (source).

## What is here

| path | what |
|---|---|
| `preprint.pdf`, `manuscript.md`, `manuscript.html`, `manuscript.css` | the preprint (4 tables, 2 figures) |
| `STROBE_checklist.md` | STROBE cross-sectional checklist mapped to the manuscript |
| `evidence/` | extracted baseline statistics, per-trial screen results, `reappraised` outputs, extraction audit, exclusion log, population labels, supplement classification, power simulation |
| `sseds/`, `sseds_supp/` | the 14 original and 17 supplemental FDA Summary of Safety and Effectiveness Data (public documents) |
| `figures/` | Figure 1 (flow) and Figure 2 (ECDF), SVG |
| `run_reappraised_*.R`, `screen_v2.py`, `canonical_rows.py`, … | the analysis pipeline (§2.4 of the manuscript) |
| `lean-spec/` | Lean 4 statement of the four distributional claims (specification: 2 proved, 7 `sorry`) |
| `review/` | the adversarial review record: briefs, model replies, point-by-point adjudication, rounds 1–9 |
| `SHA256SUMS` | SHA-256 of every file, `sha256sum -c SHA256SUMS` |
| `LICENSE`, `LICENSE-CC-BY-4.0.md` | MIT (code) and CC BY 4.0 (manuscript text and figures) |

## Run

Python 3.11 with `pdfplumber`, `PyMuPDF`; R 4.3 with `reappraised` 0.2.

```bash
python3 integrity_screen.py selftest            # self-tests on fixtures that must fail
python3 screen_v2.py                            # trial-level D and S on the canonical row set
Rscript run_reappraised_cont.R                  # rounding-aware continuous re-analysis
python3 power_simulation.py                     # null calibration and power
python3 make_figures.py                         # Figures 1-2
```

The pipeline ran from the repository root. A few helper scripts carry the path
they were run with (`evidence/`); set the working directory to the root.

## What the screen says — and does not say

The baseline p-values of these 17 trials are consistent with the uniform
expectation under randomisation; two trials met a nominal flag on the naive
statistic and both clear the rounding-aware re-analysis (study-wise p 0.17 and
0.56). **A flag is a prompt to look, not evidence of fabrication**, and no trial
is cleared by the screen.

## How it was written

An AI agent harness (Hermes Agent) did the retrieval, extraction, analysis and
drafting; three external models reviewed the draft adversarially (muse-ember-1.1,
Claude Opus 5.6, Gemini 4 Argon); the author ruled on every finding. The briefs,
replies and adjudication are in `review/`, and the manuscript's §7 describes the
process.

## Licence

Code: MIT (`LICENSE`). Manuscript text, figures and the STROBE checklist:
Creative Commons Attribution 4.0 International (`LICENSE-CC-BY-4.0.md`).
