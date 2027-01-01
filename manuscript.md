# Statistical integrity screening of pivotal structural-heart device trials: a baseline-distribution study of 17 randomised trials from FDA premarket summaries

**Preprint v1.0 — 1 January 2027** — short report; not peer reviewed. DOI: [10.5281/zenodo.25858341](https://doi.org/10.5281/zenodo.25858341) (all versions; this version [10.5281/zenodo.25858436](https://doi.org/10.5281/zenodo.25858436)). Affiliation: independent researcher, Brisbane. AI-use and review process in §7; CRediT author statement; SHA-256 manifest (`SHA256SUMS`); the review record is in `review/manuscript-review-adjudication.md`; code, data and the source SSEDs: https://github.com/Travizm/structural-heart-device-integrity-screen

**Author:** Travis Driessen¹ (ORCID [0009-0007-0610-1442](https://orcid.org/0009-0007-0610-1442))
¹ Independent researcher, Brisbane, Queensland, Australia.
**Correspondence:** travisdriessen@gmail.com

**Tables:** 4. **Figures:** 2.

---

## Abstract

**Background.** Statistical tests of baseline comparability can detect non-random sampling in groups of randomised trials. They have been applied to large corpora of trials in anaesthesia and general medicine, but we found no study applying them to the premarket trials that support FDA approval of high-risk medical devices (PubMed search, 1 January 2027).

**Methods.** We enumerated every FDA premarket approval (PMA) in structural heart (transcatheter aortic valve replacement, patent foramen ovale closure, mitral and tricuspid valve repair) from the openFDA device database, retrieved the Summary of Safety and Effectiveness Data (SSED) for each original approval and for every indication-change supplement, extracted the two-arm baseline tables of randomised trials, and recomputed baseline p-values (Welch t for continuous variables, Pearson χ² for binary counts). Trial-level evidence was summarised with two null-calibrated statistics: a dissimilarity statistic D (χ² with k degrees of freedom) and a similarity statistic S (N(0,1)). Every result was then re-analysed with the published rounding-aware R package `reappraised` (ECDF of calculated continuous p-values; Monte-Carlo ANOVA study-wise probabilities; categorical frequency distributions). The rounding-aware re-analysis was a sensitivity analysis run after the naive screen had flagged two trials.

**Results.** Fourteen original PMA SSEDs and 17 of 52 indication-change supplement SSEDs were retrievable; 9 and 8 respectively carried an evaluable two-arm baseline table, giving 17 trials and 13,865 participants. Twelve of the 17 baseline tables were as-randomised intention-to-treat populations and five as-treated or modified intention-to-treat; stratified by this, both strata were null (D p = 0.45 and 0.81). Across 505 baseline variables two trials met the nominal flag: EARLY TAVR (D = 61.3 on 23 df, p = 2.5 × 10⁻⁵) and PARTNER I Cohort B (p_D = 0.0248); 8 of 258 variables in the original-approval trials had p < 0.05 against 12.9 expected, and the pooled D was 216.6 on 258 df (p ≈ 0.97) in the original approvals, 276.6 on 247 df (p = 0.095) in the supplements and 493.2 on 505 df (p ≈ 0.64) combined. Of the 52 indication-change supplements, 17 had a published SSED (all Panel Track) and the other 35 had no SSED posted on the FDA page. The EARLY TAVR signal came from a single variable printed to one decimal (aortic valve area 0.9 ± 0.23 vs 0.8 ± 0.23); the PARTNER I Cohort B signal came from three categorical variables each at p ≈ 0.034–0.039. Under the rounding-aware analysis the study-wise probability was 0.167 for EARLY TAVR and 0.555 for PARTNER I Cohort B; the smallest of 17 study-wise probabilities was 0.167. The ECDF of 96 calculated continuous p-values had AUC 0.459 (reported p 0.462; 0.5 expected), no reported p-value lay outside its rounding-possible range, and the categorical distribution tests gave p between 0.102 and 0.9998.

**Conclusions.** In 17 pivotal structural-heart device trials, two met the naive flag and a post hoc rounding-aware analysis of the continuous baseline p-values gave no extreme study-wise probability (smallest 0.167). To our knowledge, and on a limited PubMed search, no prior study has applied this screen to device trials; 17 of the 31 retrieved SSEDs yielded a screenable two-arm baseline table. The screen can detect some large distortions of the baseline p-values; a null result excludes no form of fabrication and does not establish integrity.

---

## 1. Introduction

Randomised trials of medical devices support approval decisions, and their integrity has been examined less than their reporting. Under randomisation the p-values comparing baseline characteristics between arms are uniform, and systematic departures suggest non-random sampling or fabricated data [1–3]. The tests are cheap and use data every trial already publishes.

Where applied, the signals are large: in 5,087 anaesthesia and general-medicine trials, 43% of 72 retracted trials had a baseline p within 0.05 of 0 or 1, and a 1-in-10,000 study-wise threshold flagged 8 of 72 retracted against 82 of 5,015 unretracted [1]. At one journal 14% of 526 submitted trials carried false data [2]; in a consecutive sample 26.2% of trials had a combined baseline p ≤ 0.05 or ≥ 0.95 against 10% expected [4]; in spine journals 5.5% of baseline frequencies did not sum to N and 33% of reported p-values could not be reproduced [5]. A Bayesian dispersion model outperformed the uniform-p test, which false-positived on rounded data [6]. Single-paper checks complement these: GRIM [7], statcheck [8], image duplication [9], tortured phrases [10], paper-mill submission screening [11]; more than 10,000 papers were retracted in 2023 [12], a rate of 0.048% across 100 countries [13].

None of these methods decides fraud: the appraisal of the Carlisle method lists ten limitations and recommends several methods at once [14], and the study-level checklists (INSPECT-SR [15], TRACT [16], RIA [17]) and author-group dossiers [18] proceed the same way.

Device trials have an integrity literature about reporting, not fabrication: of 177 studies behind 106 cardiovascular device approvals, 49% were published and 11% of primary results differed from the FDA summary [19]; registration and outcome concordance improved after FDAAA [20]; 35.3% of lockbox-eligible records were hidden in 2018 [21]; device investigators draw more warning letters [22]; seeding studies persist [23]. A PubMed search on 1 January 2027 returned no study applying baseline-distribution statistics to device trials. This short report assembles the structural-heart corpus from FDA premarket summaries and runs the screen.

## 2. Methods

### 2.1 Design and corpus

Cross-sectional study of publicly available FDA documents; no human participants; no ethics approval required. The unit of analysis was the randomised trial as reported in an SSED.

Structural-heart PMAs were identified from the openFDA device PMA endpoint by product code (NPT, NKM, NPS, MLV) for transcatheter aortic valve replacement (TAVR), patent foramen ovale (PFO) closure, and mitral and tricuspid valve repair. For each original approval and for each indication-change supplement we requested the SSED at the FDA's public path `accessdata.fda.gov/cdrh_docs/pdf<yy>/<PMA><supplement>B.pdf` (the original approval carries no supplement suffix). A document was accepted when the request returned HTTP 200.

We also counted the completed randomised device studies registered on ClinicalTrials.gov for the same indications (215 records) as a check on the size of the underlying evidence base, and enumerated the indication-change supplements: of the 664 PMA supplements recorded for these seven PMAs in openFDA, 52 carry supplement_reason "Labeling Change - Indications/instructions/shelf life/tradename". For a supplement whose SSED URL did not resolve, the FDA PMA page for that supplement was read to check whether it links an SSED at all, and the supplement's review track was taken from openFDA (`supplement_type`).

### 2.2 Extraction

Baseline tables were extracted with pdfplumber's table parser and a text-based parser; the extracted cells were converted to summary statistics: arithmetic mean and SD with n for continuous variables, and counts with arm totals for binary variables. Rows that were not baseline characteristics (adverse-event tables, outcome rows), rows with zero events in both arms, exact duplicate rows and complementary duplicate rows were removed before the statistical analysis. The same parser and rules were applied to the original approvals and to the supplements. 547 baseline rows were parsed in total (96 continuous, 451 binary); 505 rows form the canonical set used by every analysis below (42 binary rows excluded: 20 where p could not be computed, 19 complementary duplicates, 3 outcome rows). The 19 rows giving p = 1 from identical rounded statistics were kept: each contributes 0 to D and 1 to the degrees of freedom, and they remain in the rounding-aware inputs. The `reappraised` inputs are built from the same 505 rows. A stratified audit of 98 randomly drawn rows (seed 42) against the SSED text found no discrepancy, and it also showed that RESPECT prints two continuous baseline variables (age; time from stroke to randomisation) that the first parsing pass had missed; they were added after checking against the printed table. Trials whose SSED baseline table did not compare two randomised arms (for example, tables that compared access routes, or roll-in cohorts) were excluded and counted.

### 2.3 Statistical analysis

**Per-variable p-values.** Baseline p-values were recomputed for every included variable: Welch's t-test from the reported mean, SD and n for continuous variables; Pearson χ² for a 2×2 table of counts for binary variables. Where the SSED printed its own p-value, the recomputed value was compared with it (agreement defined as the same side of 0.05 and an absolute difference ≤ 0.05).

**Trial-level statistics.** For a trial with k baseline p-values:

- Dissimilarity: D = Σᵢ Φ⁻¹(1 − pᵢ/2)², distributed as χ²(k) under the null. Large D means p-values too extreme.
- Similarity: S = Σᵢ Φ⁻¹(pᵢ)/√k, distributed as N(0,1) under the null. Large S means p-values clustering near 1.

Both statistics are exactly calibrated for exact, independent two-sided p-values — the halving in Φ⁻¹(1 − p/2) makes the variable standard normal under the null — which is the property a naive Stouffer sum of two-sided p-values lacks; those four statements are written out as Lean 4 types in `lean-spec/LeanSpec/IntegrityScreen.lean` (a specification with open proofs, not a verification). In this analysis the recomputed p-values are asymptotic (χ²), correlated within a trial, and rows were dropped on the basis of their own p-value, so D and S describe the table rather than test it. A row with p = 1 enters D (its χ² term is 0) but not S, whose Φ⁻¹(p) is infinite at p = 1; S is computed over the 486 rows with p < 1. A trial was flagged when min(p_D, p_S) < 0.025 (two tails at 0.05); that threshold carries no multiplicity control across 17 trials and two statistics, at which level about 0.85 false flags would be expected over 17 trials. A pooled statistic across the corpus was computed by summing D and k. Pooled values are computed from unrounded per-trial D, so a column of rounded table values can differ in the last digit (Table 2 sums to 276.7 from rounded values, 276.6 unrounded). The per-variable p in this analysis is asymptotic; a trial flag is a prompt to look, not a finding.

**Rounding-aware re-analysis.** Because reported means and SDs are rounded, the exact p computed from a rounded mean is not the p a reader should rely on. All results were re-analysed with the R package `reappraised` v0.2 [24], which simulates the distribution expected given rounded summary statistics:

- continuous baseline p-values (96 variables, 17 trials): `pval_cont_fn` (empirical-AUC of the calculated-p ECDF against 0.5) and its reported-p check (flags a reported p outside the range possible after rounding);
- study-wise probability: `anova_fn` (Carlisle's Monte-Carlo ANOVA with rounded summary statistics, `method = "orig"`, sims = 200, btsp = 50, seed = 1), which gives each trial a probability;
- categorical baseline frequencies (17 trials, 409 binary variables, 818 level rows): `cat_all_fn`, which compares the observed distribution of the number of participants with a characteristic per group, and the difference between groups, with the expected distribution (χ² goodness-of-fit p, `p_XS_5`/`p_XS_10`/`p_XS_40`).

**Screening pipeline.** The corpus was assembled and screened in the order: enumerate → retrieve → extract baseline table → recompute p → trial-level D and S → rounding-aware re-analysis → adjudication. That order corresponds to the general staged workflow for a targeted integrity screen (pre-register scope, metadata triage, study-level checklist, group statistical screen, redundancy, adjudication). This study was not preregistered.

### 2.4 Software and reproducibility

Python 3.11 with pdfplumber 0.11.10 and PyMuPDF 1.27.2.3 for extraction; R 4.3.0 with `reappraised` 0.2 (installed from source). Scripts and evidence files are in the repository (https://github.com/Travizm/structural-heart-device-integrity-screen): `screen_ssed_baselines.py`, `screen_supp_baselines.py` (D and S), `build_reappraised_inputs.py`, `run_reappraised_cont.R` (pval_cont_fn), `run_reappraised_anova.R`, `run_reappraised_cat_all.R`, `canonical_rows.py`, `screen_v2.py`, `audit_extraction.py`, `make_figures.py` (Figures 1–2), `power_simulation.py`, `make_exclusion_log.py`, `population_labels.py`, `fetch_pma_supplements.py`, `classify_supplements.py`; results in `evidence/ssed_screen_results.json`, `supp_screen_results.json`, `reappraised_pval_cont_result.rds`, `reappraised_anova_result.rds`, `reappraised_cat_all_result.rds`, `exclusion_log.csv` (row level, one row per parsed baseline row with its exclusion reason), `canonical_rows.json`, `extraction_audit.json`, `continuous_p_calc.csv`, `power_simulation.json`, and `figures/`. The extraction and the statistics can be re-run end to end from the SSEDs, which are public.

## 3. Results

### 3.1 Corpus

Fourteen original PMA SSEDs were retrieved (14 of 14). Nine of the 14 carried a baseline table of two randomised arms (Table 1); the remaining five (CoreValve extreme-risk, SAPIEN 3 high-risk, Trilogy, Gore HELEX, CardioSEAL) do not, and could not enter the screen. Of 52 indication-change supplements across the seven main PMAs, 17 SSEDs were retrievable from the FDA public path (17 of 52) and 8 of those carried a randomised two-arm baseline table (Table 2). The other 35 have no SSED published: the FDA PMA page for each carries no SSED link (0 mismatches with the 35 unretrieved), and every one of the 17 published SSEDs is a Panel Track supplement while the 35 without one are 13 Special (Immediate Track), 11 Real-Time Process, 9 Normal 180 Day Track and 2 Normal 180 Day Track No User Fee. The final corpus is 17 trials, 13,865 participants (Figure 1).

Twelve of the 17 baseline tables are labelled by the SSEDs as the intention-to-treat (all-randomised) population; five are as-treated or modified intention-to-treat — PARTNER 3 (as treated; 1,000 randomised, 950 in the table), SURTAVI (mITT; 1,746 vs 1,660), Evolut Low Risk (as treated; 1,468 vs 1,403), CLASP IID (mITT; an interim analysis of 180 of 300 randomised) and CLASP II TR (mITT; 450 vs 442) (Table 1, Table 2, `evidence/population_labels.tsv`). The uniformity of baseline p-values is exact only for the as-randomised population, so the five non-ITT tables draw the screen on the as-analysed subset. Stratified, the null does not move: the 12 as-randomised trials give D = 367.8 on 365 df (p = 0.45), S = 0.05, and the 5 as-treated or mITT trials D = 125.4 on 140 df (p = 0.81), S = −0.51.

![Figure 1. Corpus flow](figures/fig1_flow.svg)

**Table 1. Original-approval trials (n = 9)**

| PMA | Trial (arms) | N | Population | k | D | p_D | S | p_S |
|---|---|---|---|---|---|---|---|---|
| P100009 | EVEREST II (MitraClip vs surgery) | 279 | ITT | 16 | 11.1 | 0.804 | 0.99 | 0.160 |
| P120021 | RESPECT (Amplatzer PFO occluder vs medical therapy) | 980 | ITT | 17 | 10.9 | 0.864 | 0.77 | 0.222 |
| P130009 | PARTNER II Cohort B (SAPIEN XT vs SAPIEN) | 560 | ITT | 26 | 18.6 | 0.855 | 0.12 | 0.451 |
| P180029 | REPRISE III (Lotus vs CoreValve) | 912 | ITT | 43 | 32.4 | 0.882 | 0.16 | 0.437 |
| P190023 | PORTICO RCT (Portico vs CAV) | 750 | ITT | 44 | 36.8 | 0.769 | 0.83 | 0.203 |
| P220003 | CLASP IID (PASCAL vs MitraClip) | 180 | mITT | 39 | 27.0 | 0.926 | 1.28 | 0.100 |
| P230007 | TRILUMINATE (TriClip vs OMT) | 350 | ITT | 30 | 27.9 | 0.578 | −0.63 | 0.737 |
| P110021 | PARTNER I Cohort A (SAPIEN vs surgical AVR) | 699 | ITT | 23 | 17.8 | 0.767 | 0.44 | 0.329 |
| P100041 | PARTNER I Cohort B (SAPIEN vs standard therapy) | 358 | ITT | 20 | 34.2 | **0.025** | −2.05 | 0.980 |

N = analysis population as printed in the SSED baseline table (arms summed); Population = the label the SSED puts on that table (ITT = intention-to-treat, the all-randomised set; AT = as treated; mITT = modified ITT); k = number of analysable baseline variables; D and S as defined in the Methods. p_D is the upper tail of χ²(k); p_S the upper tail of N(0,1). In the five AT/mITT trials the randomised total is larger than N: PARTNER 3 1,000, SURTAVI 1,746, Evolut Low Risk 1,468, CLASP IID 300 (interim analysis of 180), CLASP II TR 450 (evidence/population_labels.tsv).

**Table 2. Supplement (indication-change) trials (n = 8)**

| PMA supplement | Trial (arms) | N | Population | k | D | p_D | S | p_S |
|---|---|---|---|---|---|---|---|---|
| P140031 S182 | EARLY TAVR (TAVR vs clinical surveillance) | 901 | ITT | 23 | 61.3 | **2.5 × 10⁻⁵** | −1.88 | 0.970 |
| P140031 S085 | PARTNER 3 (TAVR vs SAVR, low risk) | 950 | AT | 17 | 23.3 | 0.141 | −1.75 | 0.960 |
| P130021 S033 | SURTAVI (TAVR vs SAVR, intermediate risk) | 1,660 | mITT | 15 | 11.4 | 0.725 | −0.61 | 0.729 |
| P130021 S058 | Evolut Low Risk (TAVR vs SAVR) | 1,403 | AT | 19 | 20.2 | 0.385 | −1.85 | 0.968 |
| P130021 S002 | CoreValve High Risk (TAVR vs SAVR) | 795 | ITT | 25 | 28.7 | 0.278 | 0.12 | 0.450 |
| P130009 S057 | PARTNER II Cohort A (SAPIEN XT vs SAVR) | 2,032 | ITT | 18 | 21.7 | 0.247 | 0.02 | 0.491 |
| P100009 S028 | COAPT (MitraClip + GDMT vs GDMT) | 614 | ITT | 80 | 66.6 | 0.857 | 0.60 | 0.276 |
| P220003 S029 | CLASP II TR (PASCAL + OMT vs OMT) | 442 | mITT | 50 | 43.5 | 0.729 | 0.41 | 0.343 |

### 3.2 Naive screen

Original approvals (258 variables): 8 had p < 0.05 against 12.9 expected, one had p < 0.01, the smallest was 0.0064. Pooled over the 9 trials, D = 216.6 on 258 df (p ≈ 0.97). One trial, PARTNER I Cohort B, sat at the flag boundary (p_D = 0.0248 against a threshold of 0.025); across 9 trials that is what chance produces (expected 0.45 at p < 0.05; Bonferroni-adjusted p = 0.22 across the 9 original approvals for D alone and 0.42 across all 17 trials for D alone; across the 34 trial-statistics that form the min(p_D, p_S) family the adjustment is 0.84) and the rounding-aware re-analysis gave it a study-wise p of 0.555. Under the stated rule (min(p_D, p_S) < 0.025) it meets the flag, as does EARLY TAVR; about 0.85 flags would be expected by chance across 17 trials.

Where the SSED printed its own baseline p-value (8 trials, 206 variables), the recomputation agreed in 206 of 206.

Supplements (247 variables): one trial met the flag, EARLY TAVR, D = 61.3 on 23 df, p = 2.5 × 10⁻⁵. Pooled over the 8 supplement trials, D = 276.6 on 247 df (p = 0.095); after removing EARLY TAVR, D = 215.3 on 224 df (p = 0.65). Combined across all 17 trials, D = 493.2 on 505 df (p ≈ 0.64). Pooled S was 0.75 for the original approvals, −1.10 for the supplements and −0.23 combined (nothing in the similarity arm).

### 3.3 The two boundary signals

The EARLY TAVR flag was driven by a single variable: aortic valve area 0.9 ± 0.23 vs 0.8 ± 0.23 (n = 436 and 425), both means printed to one decimal (p = 2.9 × 10⁻¹⁰; contribution to D, z² = 39.7 of 61.3). At one decimal the difference is bounded by the rounding interval (0.85–0.95 vs 0.75–0.85), so the p-value ranges from near 0 to 1 depending on the unrounded values. Removing that row leaves a descriptive leave-one-out D of 21.6 on 22 df; the nominal tail of that value (0.49) has no testing meaning, since the row was chosen after seeing it.

The PARTNER I Cohort B signal (p_D = 0.0248) was not one row: three binary variables each sat at p ≈ 0.034–0.039 — any comorbidity 74/179 vs 94/179 (p = 0.034), extensively calcified aorta 34/179 vs 20/179 (p = 0.039), atrial fibrillation 28/85 vs 39/80 (p = 0.039), contributing z² = 4.5, 4.3 and 4.3 of 34.2. No single row is extreme, and the trial's continuous-variable study-wise probability is 0.555.

### 3.4 Rounding-aware re-analysis

Continuous variables (96 variables in 17 trials):
- the ECDF of the 96 calculated p-values had AUC 0.459 (bootstrap 95% CI 0.400 to 0.525; mean p 0.548; the AUC is about one minus the mean p, so this is a modest lean towards similarity), and the ECDF of the 47 variables with a printed p-value gave AUC 0.462 (0.5 expected under the null);
- none of the 47 printed p-values lay outside the range possible after rounding (0 of 47).

Figure 2 plots the ECDF of the 96 calculated p-values against the uniform line.

![Figure 2. ECDF of calculated baseline p-values](figures/fig2_ecdf.svg)

**Table 3. Study-wise probabilities from Carlisle's Monte-Carlo ANOVA (reappraised `anova_fn`; the 17 trials with at least one continuous baseline variable)**

| Trial | study-wise p | Trial | study-wise p |
|---|---|---|---|
| EARLY TAVR (P140031 S182) | 0.167 | CoreValve High Risk (P130021 S002) | 0.541 |
| EVEREST II (P100009) | 0.171 | TRILUMINATE (P230007) | 0.541 |
| PARTNER I Cohort A (P110021) | 0.179 | PARTNER I Cohort B (P100041) | 0.555 |
| PARTNER 3 (P140031 S085) | 0.334 | CLASP IID (P220003) | 0.654 |
| Evolut Low Risk (P130021 S058) | 0.374 | PORTICO RCT (P190023) | 0.770 |
| PARTNER II Cohort B (P130009) | 0.375 | CLASP II TR (P220003 S029) | 0.780 |
| SURTAVI (P130021 S033) | 0.405 | COAPT (P100009 S028) | 0.830 |
| PARTNER II Cohort A (P130009 S057) | 0.433 | REPRISE III (P180029) | 0.864 |
| RESPECT (P120021) | 0.929 | | |

The smallest study-wise probability was 0.167; neither naive flag stayed extreme (EARLY TAVR 0.167; PARTNER I Cohort B 0.555).

### 3.5 Categorical variables

409 binary baseline variables across 17 trials (818 level rows) entered `cat_all_fn`:

| Test | χ² p |
|---|---|
| Number with characteristic per group, 5-bin | 0.102 |
| Number with characteristic per group, 40-bin | 0.9998 |
| Difference between trial groups, 5-bin | 0.943 |
| Difference between trial groups, 10-bin | 0.9997 |

p_XS compares the observed distribution of counts per group, and of the difference between groups, with a model-based expected distribution pooled across variables: a goodness-of-fit test of the pooled distribution, not a per-trial test. Values near 1 indicate that the χ² reference is miscalibrated for these dependent, sparse data rather than reassurance; no evidential weight is drawn from them.

**Table 4. Summary of all screens**

| Screen | n | Result |
|---|---|---|
| Naive D (original approvals) | 258 variables, 9 trials | D = 216.6 on 258 df, p ≈ 0.97 |
| Naive D (supplements) | 247 variables, 8 trials | D = 276.6 on 247 df, p = 0.095 (0.65 without EARLY TAVR) |
| Naive D (all) | 505 variables, 17 trials | D = 493.2 on 505 df, p ≈ 0.64 |
| Reappraised continuous ECDF | 96 variables, 17 trials | AUC 0.459 (reported 0.462); 0 rounding-flagged p |
| Reappraised study-wise p | 17 trials | min 0.167 |
| Reappraised categorical | 409 variables, 17 trials | p 0.102–0.9998 |

## 4. Discussion

In 17 pivotal structural-heart device trials, covering 13,865 participants, we found no evidence of non-random sampling in the baseline data. The naive screen produced two boundary signals. For EARLY TAVR the driver was one continuous variable printed to one decimal (aortic valve area), and the rounding-aware continuous analysis did not retain it (study-wise p = 0.167). For PARTNER I Cohort B the signal came from three binary variables at p ≈ 0.034–0.039, and the continuous-variable study-wise probability (0.555) does not retest those rows; the only categorical evidence is the corpus-level test (p ≥ 0.10), which is not trial-specific. No trial is cleared by this screen; the inference it supports is hypothesis-generating. The distribution of continuous baseline p-values showed no departure by the ECDF AUC (0.459 against 0.5 expected), the categorical frequency distributions were consistent with expectation, and the smallest study-wise probability across the 17 trials with continuous data was 0.167.

To our knowledge no prior study has applied the baseline-distribution screen to device trials; a limited PubMed search found none. The result on the other hand does not show the trials are clean; the screen cannot say that (a fabricated table can be internally consistent), the corpus is small (17 trials, 505 variables), and the corpus is only the part the FDA chose to publish.

Several features of the corpus are worth noting for anyone repeating it. SSEDs are a free source of the baseline table but often lack a usable randomised one: 14 of 14 original approvals and 17 of 52 indication-change supplements were retrievable. But only 9 of 14 originals and 8 of 17 supplements carried a two-arm randomised baseline table; the rest compare access routes, roll-in cohorts or observational arms. The share of the evidence base that can be screened this way is therefore a fraction of the approvals, and should be reported as such. The evaluable subset may differ systematically from the approvals it came from — missing-at-random is untested, and the missing documents could be larger, older or less completely reported trials.

A second limit of the re-analysis: the ECDF AUC is a summary of the mean calculated p-value and could conceal departures at both tails; the study-wise probabilities come from 200 Monte-Carlo simulations; and the exclusion rules depend on the observed p-value, so a data-dependent rule can by itself manufacture a null. An earlier recommendation — that the first question for a device field is what fraction of pivotal trials report assessable baseline data — applies here too: in implant dentistry 26.6% of trials reported no usable baseline data [25].

The method's limits apply unchanged. Carlisle's method assumes independent variables, which a baseline table violates; the study-wise probabilities are Monte-Carlo approximations; a negative screen can only exclude gross fabrication. And the corpus was not screened for duplication, text anomalies, or image reuse — the checks that catch the paper-mill class of fraud [9,10] and the author-group duplication that shows in pairwise table comparison [26]. This study is the distributional part of a full screen, on a document set that has not been examined before.

What would strengthen the result: the supplement types that publish no SSED (35 of 52) cannot be screened from the FDA document set at all without the sponsor's own report; the withdrawals and recalls since each approval; the ClinicalTrials.gov records' outcome concordance, which the literature shows is where device trials do fail [19,20]; and a field-wide corpus of the 165 pivotal cardiovascular device trials enumerated elsewhere [20].

## 5. Limitations

- 17 trials only; the group tests have modest power and a null result excludes gross fabrication, not subtler anomalies.
- Corpus restricted to structural heart; generalisability to other device fields is untested.
- 5 of 14 original approvals and 9 of 17 retrieved supplements could not be screened because SSED baseline tables were not two randomised arms; the 35 other indication-change supplements have no SSED published (the FDA page carries no SSED link; all 17 published ones are Panel Track).
- 5 of the 17 baseline tables are as-treated or mITT populations (randomised totals larger than N), so the uniformity assumption is exact only for the 12 as-randomised tables; stratified, both strata are null (p = 0.45 and 0.81).
- Extraction was automated with manual checks; some rows (label text, continuous vs binary handling) depend on parsing and were dropped when ambiguous.
- Naive per-variable p uses asymptotic χ² on sparse counts. The rounding-aware analysis was run post hoc, after the naive screen produced two boundary signals; it is a sensitivity analysis, not a pre-specified primary analysis.
- `reappraised`'s continuous functions assume independence and, with 96 variables in 17 trials, the AUC has a wide interval.
- No post-baseline outcome checks, no image or text checks in this study.
- Power (simulation, 2,000 replicates per cell, p-values independent): the per-trial false-flag rate under the null is 0.05 (0.0515 at k = 22), and 0.55 of simulated 17-trial corpora flag at least one trial by chance. For a tampered baseline table whose p-values follow Beta(a,1) with mean p = 0.40 the flag rule detects 39% of trials at k = 15, 51% at k = 22, 75% at k = 40 and 95% at k = 76; at mean p = 0.35 the rates are 70%, 84%, 97% and 100%, and at 0.45 they are 14% to 43%. So the screen detects gross distortion (mean p around 0.35 or lower in a moderate-sized table) and is underpowered for smaller shifts; in the simulation a pooled D over the 96 simulated continuous p-values, and the any-trial-flagged test over 17 trials, both reach power 1.0 at mean p = 0.35 (the paper's own pooled test uses 505 variables and was not simulated). The simulation assumes independent p-values, so the trial-level figures are optimistic.
- The exclusion of rows (42 of 547) depended on their observed p-values.
- The study was not preregistered (§2.3); the screen definition, the flag rule and the analysis choices were fixed while the work was in progress, and the review record (`review/`) is the trace of what changed and why.
- Single author: no independent human re-extraction or re-coding of the baseline tables (the extraction audit, §2.2, is a scripted 98-row comparison against the SSED text), and the analysis was AI-assisted throughout (§7).

## 6. Conclusion

In 17 pivotal structural-heart device trials, a post hoc rounding-aware sensitivity analysis found no departure in the continuous baseline p-values and the corpus-level categorical tests were consistent with expectation; no trial is cleared by that screen. The approach runs on the FDA's public summaries and could be extended to the whole device field; both document access and statistical sensitivity limit that extension.

## 7. AI use and review process

The study was carried out in an AI agent harness (Hermes Agent, macOS): a language model (DeepSeek deepseek-flash) with web access, code execution and a file tree retrieved the FDA documents, extracted the baseline tables, wrote and ran the Python screens, the R (`reappraised`) analyses, the power simulation and the Lean 4 specification, and drafted this report.

The draft was then reviewed by three further models under a scripted adversarial brief — muse-ember-1.1 (rounds 1–2), Claude Opus 5.6 (round 4) and Gemini 4 Argon (round 5). The briefs, replies and the point-by-point adjudication (rounds 1–9) are in `review/`. A finding was accepted only after it was re-derived from the deposited files; the record includes findings rejected after re-checking, and a correction to one reviewer's own arithmetic. No model is an author. The author set the question and scope, ruled on each review finding, approved the corpus and analyses, and is solely responsible for the content.

---

## Declarations

**Competing interests:** The author is an employee of Abbott, a manufacturer of structural-heart devices; six of the 17 screened trials involve Abbott devices (MitraClip: EVEREST II, COAPT, CLASP IID; Amplatzer PFO Occluder: RESPECT; Portico: PORTICO; TriClip: TRILUMINATE). The work was carried out in the author's own time and is not sanctioned by Abbott; no Abbott funding, data or other support was received, and Abbott had no role in the design, analysis, interpretation or writing. **Funding:** This research received no specific grant from any funding agency; no funder had a role in the design, analysis or writing. **Ethics:** study of public regulatory documents; no human participants; no ethics approval required. **Author contributions (CRediT):** Travis Driessen — Conceptualization; Data curation; Formal analysis; Investigation; Methodology; Project administration; Software; Validation; Visualization; Writing – original draft; Writing – review & editing. **Use of AI:** AI-assisted throughout; the harness, the models and the review process are described in §7. **Reporting guideline:** the report follows the STROBE checklist for cross-sectional studies (`STROBE_checklist.md`; supplementary item 13).

## Data and code availability

FDA SSEDs are public: `sseds/` (14) and `sseds_supp/` (17). Derived data, the extraction and analysis scripts, the exclusion log and the figure files are in the repository https://github.com/Travizm/structural-heart-device-integrity-screen (`evidence/`, `figures/`, scripts in §2.4); archived at Zenodo, DOI [10.5281/zenodo.25858341](https://doi.org/10.5281/zenodo.25858341) (all versions; v1 [10.5281/zenodo.25858342](https://doi.org/10.5281/zenodo.25858342); v2 [10.5281/zenodo.25858436](https://doi.org/10.5281/zenodo.25858436)). No proprietary data.

## Figure legends

**Figure 1.** Flow of documents and baseline rows, from FDA SSEDs to the screened variable sets. Original PMA SSEDs: 14 retrieved, 9 with two randomised arms. Indication-change supplements: 52 enumerated, 17 retrieved, 8 with two randomised arms. 17 randomised trials, 13,865 participants, 547 baseline rows parsed (96 continuous, 451 binary): 505 rows form the canonical set used by every analysis (42 excluded: 20 p not computable, 19 complementary duplicates, 3 outcome rows); the same 505 rows are used in the `reappraised` inputs.

**Figure 2.** Empirical distribution function of the 96 calculated continuous baseline p-values (17 trials) against the uniform line (dashed). ECDF AUC 0.459 against 0.5 expected; the AUC is computed as `reappraised::auc_calc` does (ranks, ties = max).

## References

1. Carlisle JB. Data fabrication and other reasons for non-random sampling in 5087 randomised, controlled trials in anaesthetic and general medical journals. Anaesthesia 2017;72:944–52. doi:10.1111/anae.13938
2. Carlisle JB. False individual patient data and zombie randomised controlled trials submitted to Anaesthesia. Anaesthesia 2021;76:472–9. doi:10.1111/anae.15263
3. Bolland MJ, Avenell A, Grey A. Statistical techniques to assess publication integrity in groups of randomized trials: a narrative review. J Clin Epidemiol 2024;170:111365. doi:10.1016/j.jclinepi.2024.111365
4. Distribution of combined p-values for baseline variables in a consecutive sample of randomized controlled trials. BMC Med Res Methodol 2026. doi:10.1186/s12874-026-03082-x
5. Bolland MJ, Avenell A, Grey A. Accuracy and distribution of baseline categorical variables and p-values in spine randomized controlled trials. R Soc Open Sci 2025;12:240170. doi:10.1098/rsos.240170
6. Barnett A. Automated detection of over- and under-dispersion in baseline tables in randomised controlled trials. F1000Research 2023;11:783. doi:10.12688/f1000research.123002.2
7. Brown NJL, Heathers JAJ. The GRIM test: a simple technique detects numerous anomalies in the reporting of results in psychology. PeerJ Preprints 2016;4:e2064v1. https://peerj.com/preprints/2064
8. Nuijten MB, Hartgerink CHJ, van Assen MALM, Epskamp S, Wicherts JM. The prevalence of statistical reporting errors in psychology (1985–2013). Behav Res Methods 2016;48:1205–26. doi:10.3758/s13428-015-0664-2
9. Bik EM, Casadevall A, Fang FC. The prevalence of inappropriate image duplication in biomedical research publications. mBio 2016;7:e00809-16. doi:10.1128/mBio.00809-16
10. Cabanac G, Labbé C, Magazinov A. Tortured phrases: a dubious writing style emerging in science. arXiv:2107.06751, 2021
11. COPE & STM. Paper mills: research report from COPE & STM. Version 1, June 2022. https://members.publicationethics.org/files/paper-mills-cope-stm-research-report.pdf
12. Van Noorden R. More than 10,000 research papers were retracted in 2023 — a new record. Nature 2023;624:479–81. doi:10.1038/d41586-023-03974-8
13. Sebo P, Sebo M. Geographical disparities in research misconduct: retraction patterns by country. J Med Internet Res 2025;27:e65775. doi:10.2196/65775
14. Mascha EJ, Vetter TR, Pittet JF. An appraisal of the Carlisle–Stouffer–Fisher method for assessing study data integrity and fraud. Anesth Analg 2017;125:1381–5. PMID 28786843
15. Wilkinson J, et al. INSPECT-SR tool for assessing trustworthiness of randomised controlled trials. BMJ 2026;394:e100611. doi:10.1136/bmj-2026-100611
16. Mol BW, et al. Checklist to assess Trustworthiness in RAndomised Controlled Trials (TRACT checklist). Res Integr Peer Rev 2023;8:6. doi:10.1186/s41073-023-00130-8
17. Weibel S, et al. Identifying and managing problematic trials: a research integrity assessment tool for RCTs in evidence synthesis. Res Synth Methods 2023;14:357–69. doi:10.1002/jrsm.1599
18. Nielsen J, et al. Assessing the scientific integrity of the collected work of one author or author group. J Clin Epidemiol 2025;180:111603. doi:10.1016/j.jclinepi.2024.111603
19. Chang L, et al. Selective reporting in trials of high risk cardiovascular devices. BMJ 2015;350:h2613. doi:10.1136/bmj.h2613
20. Swanson MJ, Johnston JL, Ross JS. Registration, publication, and outcome reporting among pivotal clinical trials that supported FDA approval of high-risk cardiovascular devices. Trials 2021;22:817. doi:10.1186/s13063-021-05790-9
21. Lockbox for registered trials of unapproved devices. N Engl J Med 2018. doi:10.1056/NEJMc1800780
22. Garmendia CA, Bhansali N, Madhivanan P. Research misconduct in FDA-regulated clinical trials: warning letters and disqualification proceedings. Ther Innov Regul Sci 2018. PMID 29714564
23. Steffen JE, et al. Grave fraudulence in medical device research: the PIN seeding study for the Pinnacle hip system. Account Res 2018;25:37–66. doi:10.1080/08989621.2017.1405259
24. Bolland M. reappraised: statistical tools for assessing publication integrity of groups of trials. R package v0.2. https://cran.r-project.org/web/packages/reappraised/index.html
25. Shi J-Y, et al. Evidence and risk indicators of non-random sampling in clinical trials in implant dentistry. J Clin Periodontol 2022;49:144–52. doi:10.1111/jcpe.13571
26. Mol BW, et al. Data integrity of 14 randomised controlled trials. Eur J Obstet Gynecol Reprod Biol 2024;298:98–103. doi:10.1016/j.ejogrb.2024.05.007

---

## Supplementary material (available in the project directory)

1. `evidence/baseline_data.json` — 9 original trials, per-variable summary statistics.
2. `evidence/supp_baseline_data.json` — 8 supplement trials.
3. `evidence/ssed_screen_results.json`, `supp_screen_results.json` — per-trial statistics.
4. `evidence/reappraised_cont.csv`, `reappraised_cat_all.csv` — the data frames fed to `reappraised`.
5. `evidence/reappraised_pval_cont_result.rds`, `reappraised_anova_result.rds`, `reappraised_cat_all_result.rds` — rounding-aware outputs.
6. `evidence/pubmed_probe.json` — the evidence-gap probe queries and counts.
7. `evidence/exclusion_log.csv` — 547 rows, 42 excluded with the reason for each.
8. `evidence/power_simulation.json`, `power_simulation.py` — the null calibration and power simulation.
9. `figures/fig1_flow.svg`, `figures/fig2_ecdf.svg` — Figures 1 and 2.
10. `evidence/extraction_audit.json` — the 98-row stratified extraction audit (seed 42): 98 of 98 rows matched the SSED text.
11. `evidence/population_labels.tsv` — randomised N, table N and population label for the 17 trials.
12. `evidence/supplement_classification.json`, `evidence/openfda_supplements.json` — the 52 supplements: SSED link on the FDA page, retrieved status, track.
13. `STROBE_checklist.md` — STROBE cross-sectional checklist mapped to the manuscript.
14. `lean-spec/LeanSpec/IntegrityScreen.lean` — Lean 4 statements of the four distributional claims (S1–S4) with the hypotheses as types; seven of nine declarations are `sorry` (`lean-spec/axioms_check.lean` prints `sorryAx`), two elementary lemmas are proved: a specification, not a verification.
15. `review/` — the review briefs, model replies and point-by-point adjudication (rounds 1–9).
16. `SHA256SUMS` — SHA-256 of every file in the deposit at the v1.0 commit; `lean-spec/BUILD_LOG.txt` — Lean toolchain, Mathlib revision, build result and `#print axioms` output.
