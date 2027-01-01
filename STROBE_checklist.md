# STROBE checklist — cross-sectional study

Manuscript: "Statistical integrity screening of pivotal structural-heart device trials: a
baseline-distribution study of 17 randomised trials from FDA premarket summaries" (v0.8).

| # | STROBE item (cross-sectional) | Where addressed |
|---|---|---|
| 1 | Title and abstract — informative, balanced | Title; Abstract |
| 2 | Background / rationale | §1 |
| 3 | Objectives, pre-specified hypotheses | §1 last sentence; §2.3 ("not preregistered") |
| 4 | Study design | §2.1 (cross-sectional study of public FDA documents) |
| 5 | Setting, locations, relevant dates | §2.1; §3.1; retrieval dates 1 January 2027 |
| 6 | Participants — eligibility, sources, selection | §2.1 (product codes NPT, NKM, NPS, MLV; PMA + indication-change supplements) |
| 7 | Variables — outcomes, exposures, predictors, confounders | §2.3 (baseline p-values; D, S; `reappraised` outputs) |
| 8 | Data sources / measurement | §2.1–2.2 (SSED documents; pdfplumber extraction; audit, 98 of 98) |
| 9 | Bias | §2.3, §4, Limitations (post hoc rounding-aware analysis; p-dependent exclusion; missing-at-random untested) |
| 10 | Study size | §2.1 (14 originals, 52 indication-change supplements; 17 trials, 13,865 participants) |
| 11 | Quantitative variables — how handled | §2.3 (Welch t, Pearson χ²; rounding intervals via `reappraised`) |
| 12 | Statistical methods — subgroups, interaction, missing data | §2.3 (trial-level D and S; pooled D; stratified by population label and by original/supplement; power simulation) |
| 13 | Participants — numbers at each stage | §3.1; Figure 1; Table 1, Table 2 |
| 14 | Descriptive data | §3.1; Table 1, Table 2; `evidence/canonical_rows.json` |
| 15 | Outcome data | §3.2–3.5; Tables 3–4 |
| 16 | Main results — estimates, precision | §3.2–3.5 (D, p_D, S, p_S, AUC with bootstrap CI, study-wise p) |
| 17 | Other analyses — subgroups, sensitivity | §3.4 (post hoc rounding-aware sensitivity); §3.1 (ITT vs AT/mITT strata) |
| 18 | Key results | §3.2–3.5; Abstract |
| 19 | Limitations | §5 |
| 20 | Interpretation | §4 |
| 21 | Generalisability | §4 (structural heart only; SSEDs only) |
| 22 | Funding | Declarations |

STROBE reference: von Elm E, et al. The Strengthening the Reporting of Observational Studies in
Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet
2007;370:1453–7; cross-sectional checklist (Vandenbroucke JP, et al. PLoS Med 2007;4:e296).
