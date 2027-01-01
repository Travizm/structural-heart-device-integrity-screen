<!-- elected: google/gemini-4-argon via openrouter | served: google/gemini-4-argon via openrouter | substituted: false -->
<!-- prompt: review/manuscript-closure-argon-brief.md | 9695 body chars | wall 163s -->

ASSUMPTIONS
The 17 trial SSED PDFs and extracted CSV/RDS files reside in the local project repository; the R script calls `reappraised` v0.2 functions (`baseline_p_fn`, `anova_fn`, `cat_all_fn`); internet access to public FDA pages (`accessdata.fda.gov` and `api.fda.gov`) is available to verify PMA supplement metadata; and the target format is a ~2,000-word short report.


1. ORDERED PLAN TO CLOSE THE SIX OPEN ITEMS

1. Item C (Extraction error rate and RESPECT continuous-variable check) — Unblocks the raw dataset feeding every downstream calculation.
What to do: Inspect the RESPECT SSED PDF directly to determine why zero continuous baseline variables were extracted, then audit a stratified random sample of 100 extracted rows (plus all RESPECT rows) against the source SSED PDFs.
What to compute: Extract all text from the RESPECT baseline section (`python3 -c "import pdfplumber; pdf=pdfplumber.open('RESPECT.pdf'); print('\n'.join(p.extract_text() or '' for p in pdf.pages))" | grep -i -C 5 "age"`) and draw 100 random rows from the master table (`df.sample(100, random_state=42)`). Count cell-level discrepancies `k` out of `n` verified rows and compute the exact Clopper-Pearson 95% confidence interval in R (`binom.test(k, n)$conf.int`).
What result closes it: Confirming RESPECT printed continuous baseline variables only in text or as non-parametric summaries, and measuring an extraction error rate at or below 1% with any detected typos corrected before running Item A.
If the result goes the other way: If `pdfplumber` missed a borderless continuous table in RESPECT or the sample error rate exceeds 2%, manually verify all 545 rows across the 17 PDFs (~32 rows per trial) and update the raw CSV.
Effort: 45 minutes (2 hours if full 545-row manual verification is needed).

2. Item A (One consistent row set across analyses) — Unblocks all statistical numbers in the Abstract, Results, and Tables.
What to do: Establish a single canonical baseline dataset by dropping the 3 post-randomisation outcome rows, 19 complementary binary duplicates, and any genuinely non-estimable rows (such as 0/N vs 0/N binary rows or missing SDs) from both the naive and `reappraised` pipelines. For the 18 `p = 1` rows from identical rounded statistics, include them in `reappraised` and run the naive screen both ways (on the 485-row set and on the full computable set where `p = 1` contributes `Phi^-1(0.5)^2 = 0` to `D` and `+1` to `df`, using a continuity bound `p = 1 - 1e-6` for `S`).
What to compute: Filter the CSV in Python (`df_clean = df[~df['exclusion'].isin(['outcome', 'duplicate', 'uncomputable'])]`), recompute naive `D` and `S` per trial and pooled, and re-run R (`Rscript -e "library(reappraised); d<-read.csv('clean_cont.csv'); b<-read.csv('clean_bin.csv'); saveRDS(list(baseline_p_fn(d), anova_fn(d), cat_all_fn(b)), 'clean_res.rds')"`).
What result closes it: EARLY TAVR remains a severe naive outlier that resolves under `reappraised`, the ECDF AUC 95% CI still spans 0.50, and `cat_all_fn` remains non-significant after removing the 19 duplicate binary rows that previously double-counted identical 2x2 tables.
If the result goes the other way: Keeping `p = 1` rows adds degrees of freedom without adding to `D`, which will likely push PARTNER I Cohort B (`p_D = 0.0248`) and pooled supplements (`p = 0.036`) above the threshold. Report that shift directly: it strengthens the thesis that naive flags are fragile to exclusion rules and rounding.
Effort: 1.5 hours.

3. Item B (Population labels: as-randomised vs as-treated/mITT) — Unblocks the validity of the Uniform(0,1) null hypothesis and interpretation of the supplement dispersion.
What to do: Check the Consort diagram, text, and baseline table headers in all 17 SSED PDFs (especially PARTNER 3 N=950, Evolut Low Risk N=1,403, and SURTAVI N=1,660) to record both total randomised N and baseline-table N, classifying each table as strict Intention-to-Treat (as-randomised) vs As-Treated/mITT (attempted implant).
What to compute: Tabulate `delta_N = N_randomised - N_table` per trial and compute stratified pooled `D` and `S` statistics separately for strict as-randomised trials versus as-treated/mITT trials.
What result closes it: Showing either that the tables are as-randomised or that stratifying by ITT vs as-treated does not alter the core findings (EARLY TAVR's flag is ITT).
If the result goes the other way: In FDA structural-heart SSEDs, PARTNER 3 (1,000 randomised vs 950 implanted), Evolut Low Risk (1,468 vs 1,403), and SURTAVI (1,746 vs 1,660) do report implanted/as-treated populations in their primary baseline tables. If the pooled supplement dispersion (`p = 0.036`) concentrates in as-treated tables where 3–6% post-randomisation attrition before valve implant breaks the `Uniform(0,1)` null, report this as a second core finding on SSED screenability alongside rounding artefacts.
Effort: 1 hour.

4. Item D (Classification of all 52 indication-change supplements) — Unblocks the STROBE flow diagram and cohort denominator.
What to do: Replace URL-guessing with an audit of the official FDA PMA database index for the 35 unretrieved supplements to distinguish broken links from supplements where no SSED was ever issued (such as 180-day or real-time supplements).
What to compute: Query the openFDA PMA endpoint (`curl -s "https://api.fda.gov/device/pma.json?search=pma_number:P130021&limit=100"`) and scrape the FDA PMA approval listing pages for all 52 supplements to classify each as retrieved (17), listed on FDA's index but broken URL, or no SSED issued.
What result closes it: All 35 unretrieved supplements had no SSED issued or had broken FDA links, confirming complete capture of available SSEDs.
If the result goes the other way: If any supplement has a valid SSED at a non-standard FDA URL containing a randomised trial, download it and add its baseline table to Item A.
Effort: 45 minutes.

5. Item F (Cut Introduction by half and reframe as a short report) — Unblocks final manuscript assembly once numbers from C, A, B, and D are frozen.
What to do: Cut the Introduction by at least 50% (to ~350 words), framing the paper around empirical screenability of regulatory SSEDs and how coarse rounding and as-treated reporting break naive integrity screens. Add the STROBE checklist and AI disclosure.
What to compute: Verify section and total word counts (`wc -w`).
What result closes it: An Introduction under 400 words aligned with the empirical short-report framing.
If the result goes the other way: Move mathematical definitions of `D`, `S`, and `reappraised` into Methods or an appendix rather than expanding the Introduction.
Effort: 1.5 hours.

6. Item E (Injection simulation on the 17 rounded baseline tables) — Unblocks only a secondary sensitivity claim.
What to do: Perturb the empirical baseline tables by scaling between-arm differences before re-rounding to printed precision, then run naive and `reappraised` tests across 500 replicates.
What to compute: Empirical flag rates at `alpha = 0.025` across perturbation multipliers in R/Python.
What result closes it: Showing `reappraised` preserves type-I error on the empirical 1-decimal tables while detecting moderate-to-large tampering.
If the result goes the other way: Report low sensitivity on small tables (`k < 15`) as an intrinsic information limit of rounded summary statistics.
Effort: 3.5 hours.


2. THE SINGLE ITEM NOT TO SPEND TIME ON

Do not spend time on Item E (the empirical injection simulation across all tests). Once the manuscript is reframed under Item F as a short report on SSED screenability and rounding artefacts, the paper is no longer pitching a new fraud detector that needs power benchmarks; its empirical contribution is demonstrating specificity failure of naive screens on real FDA tables (such as EARLY TAVR's 1-decimal aortic valve area, where a rounded 0.7 vs 0.8 cm² difference at N=901 yields `|t| ~ 7.5`, contributing `z^2 ~ 56` of `D = 61.3`) and showing that rounding-aware reanalysis resolves the false positive. Nesting `reappraised`'s Monte Carlo routines inside a multi-level simulation loop across 17 trials takes hours of laptop compute to confirm what the existing Beta calibration already shows.


3. ITEMS NOT NEEDED FOR THE CLAIM OR WRONG AS STATED

First, the earlier-round request to look up EARLY TAVR's 2-decimal aortic valve area in the journal publication is not needed for the claim (and conflicts with the no-external-journal constraint). The paper evaluates whether FDA SSEDs can be screened as published; the 1-decimal value in the SSED is the exact regulatory artefact under study, and `reappraised` already bounds it across the uniform rounding interval (`p = 0.210`).

Second, Item A is wrong as stated in two ways. First, its proposed fix (dropping 3 outcomes and 19 duplicates from both, while keeping 18 `p = 1` rows only in `reappraised`) overlooks the 20 "p not computable" rows (`545 - 3 - 19 - 18 = 505`, not `485`), leaving the two pipelines on different row sets by 38 rows. Second, dropping `p = 1` rows from the naive screen is only forced by `S = sum(Phi^-1(p_i))/sqrt(k)` blowing up at `Phi^-1(1) = +Inf`; in `D = sum(Phi^-1(1 - p_i/2)^2)`, a `p = 1` row validly contributes `0` to `D` and `+1` to `df`. Dropping `p = 1` rows from `D` selectively deletes balanced variables, reducing `df` by 18 without reducing `D` and biasing `p_D` downward (anti-conservatively).


FIRST TWO ITEMS TO DO

Do Item C first (45 minutes to check RESPECT and audit 100 sampled rows so the raw CSV is locked) and Item A second (1.5 hours to unify the exclusion set and re-run the naive and `reappraised` pipelines once on the verified data).
