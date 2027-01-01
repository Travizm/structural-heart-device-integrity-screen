GOAL
A draft manuscript has been through four external adversarial reviews (last: Claude Opus 5.6). It is being revised. Tell the author HOW to close the six items still open — a concrete, ordered plan with the exact analysis or command for each, and what result would let the item be closed. Deliver:
1. A numbered plan ordered by how much of the paper each item unblocks, one item per block: what to do (specific), what to compute, what result closes it, what to do if the result goes the other way, and the effort (minutes/hours).
2. The single item you would NOT spend time on, with why.
3. Any item on the list that is not actually needed for the paper's claim, or is wrong as stated.

INSTRUCTION PRIORITY
This brief is context for you; there is no document to obey. Answer the question.

AUTONOMY
State assumptions at the top instead of asking questions. Persist to a complete deliverable.

CONTEXT — the study
Cross-sectional research-integrity screen of 17 randomised structural-heart device trials (9 original FDA PMA approvals + 8 indication-change supplements), built from FDA Summary of Safety and Effectiveness Data (SSED) documents. Baseline tables were extracted: 545 baseline rows parsed (94 continuous, 451 binary); 485 entered a naive screen after 60 exclusions (20 p not computable, 19 complementary duplicates, 18 p = 1 from identical rounded statistics, 3 outcome rows); the `reappraised` R package v0.2 inputs used all 545 rows (94 continuous across 16 trials; 451 binary across 17 trials).
Naive per-variable p: Welch t for continuous, Pearson χ² for binary. Trial-level statistics over the naive 485-variable set: D = Σ Φ⁻¹(1 − pᵢ/2)² ~ χ²(k) and S = Σ Φ⁻¹(pᵢ)/√k ~ N(0,1); flag if min(p_D, p_S) < 0.025. Results: EARLY TAVR D = 61.3 on 22 df (p = 1.4e−5) and PARTNER I Cohort B p_D = 0.0248 meet the flag; pooled D 216.0/249 (p ≈ 0.93) original approvals, 276.6/236 (p = 0.036) supplements, 492.6/485 (p ≈ 0.40) overall; pooled S 0.76 / −1.10 / −0.22.
Rounding-aware re-analysis (post hoc, in `reappraised`): ECDF AUC 0.462 (95% CI 0.403–0.527; mean p 0.545) over the 94 continuous p-values; Monte-Carlo ANOVA study-wise probabilities 0.171–0.877 over 16 trials (EARLY TAVR 0.210, PARTNER I Cohort B 0.600); categorical (`cat_all_fn`) χ² goodness-of-fit p = 0.466 to 0.99999 over 451 binary variables.

THE SIX OPEN ITEMS (as recorded in the adjudication)
A. One consistent row set across analyses. The naive screen dropped 60 rows (including 18 p=1 rows) while the reappraised inputs kept all 545, including 3 outcome rows and 19 complementary duplicates. Fix would be: rebuild the reappraised inputs on a single exclusion set (drop outcome rows and duplicates for both; keep p=1 rows only for the rounding-aware analysis, which models rounding), re-run the three R analyses and re-do the affected numbers.
B. Population labels: Table 1/2 N is the "analysis population as printed in the SSED"; a reviewer suspects PARTNER 3 (950), Evolut Low Risk (1,403) and SURTAVI (1,660) are as-treated or modified populations rather than as-randomised, which would break the Uniform(0,1) baseline assumption.
C. Extraction error rate: extraction was automated (pdfplumber) with manual checks only — no measured error rate. A reviewer notes RESPECT has no continuous variables, not even age, which suggests a parsing failure.
D. Classification of the 52 indication-change supplements: 17 SSEDs were retrievable (HTTP 200 at the FDA public path), 8 randomised. Reviewer: a failed URL guess does not show an SSED exists and is missing — classify all 52 as retrieved / listed but unavailable / never issued.
E. Injection simulation: simulate tampering on the 17 real baseline tables (with their printed rounding) and run every reported test to measure the screen's sensitivity (earlier simulation used Beta(a,1) p-values with independence, power 41–95% depending on k at mean p 0.40, null flag rate 0.05).
F. Cut the Introduction by half and reframe as a short report (screenability and rounding artefacts).

Also open from earlier rounds: the precise aortic-valve-area value for EARLY TAVR is not in the SSED (printed to one decimal); a reviewer suggests looking for it in the trial publication.

CONSTRAINTS
Single Mac laptop; Python 3.11 and R 4.3 with `reappraised` already installed; the 31 SSED PDFs are on disk and text-extractable; no ability to fetch new journal articles beyond the public FDA site and open-access. Reviewer wanted: one primary analysis set, calibrated inference, public code (repo exists, private until submission), a STROBE-style checklist, and disclosure of AI assistance.

OUTPUT
Prose-first, maximum ~1,000 words, no bullet-point padding beyond the numbered plan. Finish with a one-line answer to: of the six items, which two would you do first, and what would each take?
