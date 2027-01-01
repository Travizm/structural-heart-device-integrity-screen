<!-- elected: anthropic/claude-opus-5.6 via openrouter | served: anthropic/claude-opus-5.6 via openrouter | substituted: false -->
<!-- prompt: review/manuscript-review-opus56-bundle.md | 9881 body chars | wall 131s -->

ASSUMPTIONS
I had the text only and reran nothing. "Mine" marks hand calculations from printed values; "check" marks outside knowledge to verify. Your brief puts the verdict both first and last; I followed the OUTPUT section.

OBJECTIONS

Fatal to the conclusion as worded, but repairable

1. Abstract, Discussion and Limitations bullet 1, "excludes gross fabrication". At mean p = 0.35, which the paper calls gross, the rule misses 30% of trials at k = 15. The Discussion also concedes that a fabricated table can be internally consistent. Replace with: "The screen can detect some large distortions of baseline p-values; a null result excludes no form of fabrication."

2. §3.4 and §4, the dismissal of EARLY TAVR. The null rests on `reappraised`, whose sensitivity here was never measured; the simulation covers only D and S. Rounding also leaves the flag open: it persists if the unrounded valve-area difference exceeds about 0.06 (mine), and the printed values allow 0 to 0.20. Replace with: "EARLY TAVR met the naive flag. Rounding makes that flag uninterpretable, and the continuous-only re-analysis does not resolve it."

Major

3. §2.2, exclusions. A screen with a similarity arm deleted 18 rows for being perfectly similar. The `reappraised` inputs then restored 3 outcome rows and 19 complementary duplicates, which modelling rounding does not justify. Replace with: "All analyses use one set of baseline variables, excluding outcomes and duplicates; identical rounded rows are retained and handled by simulation over their rounding intervals."

4. §2.3, "Under the null". Uniformity applies to patients as randomised, but Table 1 defines N as the "analysis population as printed". PARTNER 3 (950), Evolut Low Risk (1,403) and SURTAVI (1,660) appear to be as-treated or modified populations (check). Unequal withdrawal before surgery can shift p-values without misconduct. Add randomised N, analysed N and population type to Tables 1 and 2, plus an as-randomised sensitivity analysis.

5. Abstract Results, selective reporting. It gives the reassuring original-approval pool (p ≈ 0.93) and omits the supplement pool (D = 276.6 on 236 df, p = 0.036). §3.2 gives no supplement count below 0.05. Pooled S is never reported; mine is 0.76 for originals, −1.10 for supplements and −0.22 overall. §3.5 prints four of the six bin-by-quantity combinations implied by §2.3. Report all of these, and put all three pooled D values in the abstract.

6. §3.2, "it was not called a flag". PARTNER I Cohort B has p_D = 0.0248, below the 0.025 rule, and the Abstract says two trials were flagged. The continuous re-analysis cannot overrule a signal from binary rows. Replace with: "Two trials met the flag; about 0.85 were expected by chance."

7. §3.4, "0 of 94" reported p-values out of range. §3.2 says only 6 trials printed p-values, while the 94 variables span 16 trials. Replace with: "0 of [n] continuous variables with a printed p-value, from [m] trials", and give the same n for the reported-p AUC of 0.469.

8. §3.5, "as expected". Goodness-of-fit p-values of 0.992 and 0.99999 are suspiciously good by the paper's own logic. Sparse bins and entering both levels of each binary variable are likely causes. Replace with: "Values near 1 suggest the χ² reference is miscalibrated for these dependent, sparse data; we draw no reassurance from them."

Moderate

9. Title and Abstract, "every" PMA "in structural heart". Left atrial appendage occlusion is absent, and HELEX and CardioSEAL are septal-defect devices rather than PFO approvals (check). Replace with: "PMAs under product codes NPT, NKM, NPS and MLV."

10. §2.2 and Limitations, "automated with manual checks". No error rate is given, and RESPECT having no continuous variable, not even age, suggests a parsing failure. Replace with: "A second extractor checked all rows against the PDFs; [x] of 545 were corrected."

11. §2.3, "Screening pipeline". Citing a workflow that begins "pre-register scope" implies registration. Replace with: "This study was not preregistered."

ANSWERS

1. Overclaims, beyond objections 1, 2, 6, 8 and 9:
"There is no evidence of non-random sampling" (Abstract; similarly Discussion, first sentence) becomes "Two of 17 trials met a naive flag; a post hoc continuous-data analysis gave no extreme study-wise probability."
"Shows the approach is feasible on FDA summaries alone" becomes "17 of 31 retrieved summaries yielded a screenable table."
"The absence of prior work is itself a finding" should be deleted.
"The SSED is a complete and free source" becomes "SSEDs are free, but often lack a usable randomised table."
"A document set that has not been examined before" becomes "not, to our knowledge, examined with these statistics."
"The limit is access to the documents, not the statistics" becomes "Both document access and statistical sensitivity limit extension."

2. The algebra is sound and the application is not. D and S are calibrated for exact, independent p-values. Correlation between variables inflates the variance of both, so nominal tails are too small. §2.3 says D and S "describe the table rather than test it", yet the paper prints tail probabilities and applies a threshold. The 0.025 rule is acceptable as triage at roughly 5% per trial. The multiplicity disclosure is fair, but Bonferroni is applied only to PARTNER I Cohort B; EARLY TAVR survives it at about 0.0005 across 34 tests (mine). Replace the χ² and normal references with a parametric bootstrap that reproduces rounding, plausible correlation and the exclusion rules.

3. Only partly. The ECDF AUC is about 1 minus the mean p, so 0.462 implies a mean near 0.54, a lean towards similarity the text never mentions. Under independence its approximate 95% interval is 0.40 to 0.52 (mine); print an interval. The Abstract's "reported p 0.469" reads as a significance test but is a second AUC. The study-wise probability needs its direction, its combination rule and the number of variables per trial. Both tails matter, so report the range 0.171 to 0.877. With 200 simulations, the Monte-Carlo error near 0.21 is about 0.03, if each probability is a simple simulated proportion. The categorical test is pooled and cannot clear any trial.

4. The counts are stated; the risk is understated. A guessed URL that fails does not show that an SSED exists and is missing, since many supplements may never have had one. HTTP 200 does not prove the file is the right PDF. Classify all 52 as retrieved, listed but unavailable, or never issued. The flow figure, judged from its legend, helps with counts but should show those categories, exclusion reasons by document, and the separate row sets.

5. Inadequate. "Gross" is defined after the fact as mean p around 0.35. Beta(a,1) at these means generates only excess small p-values, so the similarity arm is untested. The "pooled D test over 94 variables" was never run; the actual pool has 485. Power of 1.0 for "any trial flagged" means little when its false-positive rate is 0.55. Per-trial power belongs in the paper because flags are per trial, but corpus power needs scenarios with one, two or several tampered trials.

6. No. The inventory is good, but home-directory paths and a private repository are unusable to readers. Release now, with a DOI, the PDFs or their hashes, retrieval dates, a dependency lockfile, all seeds, manual corrections and one run command.

7. An editor would probably question importance first: a small, unregistered null using an existing method. Reviewers would demand validated extraction, calibrated inference, a STROBE-style checklist, public code, and disclosure of AI assistance, including model review. Because trials are named, sponsors should be offered a chance to comment. Remove the internal review path from the title block, and correct "Tables: 5", since only four appear.

8. The page arithmetic mostly holds. Expected count is 12.45. 94 + 451 = 545, and 20 + 19 + 18 + 3 = 60 leaves 485. Table Ns sum to 5,068 + 8,797 = 13,865. The k values sum to 249 and 236. D sums to 216.0 and 276.7, consistent with the rounding note, and the three pooled p-values check out. The 0.55 any-flag rate fits 1 − 0.95^16 = 0.56, but the naive screen had 17 trials, giving 0.58. Expected flags are 0.85, not "about 0.8". I cannot verify the AUC or the remaining power figures from the page.

9. The largest threat is that the analysis producing the null may be unable to detect tampering in these tables. The cheapest adequate answer is to simulate the 17 tables under the null with their printed rounding, tamper with one or more in each direction, and run every reported test. Separately, look for a more precise EARLY TAVR valve area in the trial publication.

10. Cut the Introduction by half, along with the workflow paragraph, Table 4 and the speculative extensions. Add the injection simulation, population types, extraction error and supplement classification. Reframe it as a short report on how often SSEDs permit screening and how rounding creates false signals.

WHAT WOULD FALSIFY MY VERDICT
I would move to publishable if the injection study showed useful, calibrated sensitivity, independent extraction found negligible error, and results held on one consistent row set. I would move to "not a paper" if sensitivity were near the false-positive rate, or if extraction errors or non-randomised populations explained the results.

WHAT THE BRIEF GOT WRONG OR LEFT AMBIGUOUS
Besides the verdict's position, "the reported result is null" adopts the author's framing: the naive screen flagged two trials, and only the post hoc analysis was null. "14 of 14 original SSEDs but only 9 randomised" conflates trial design with whether the SSED printed a two-arm randomised table. The target journal is unstated, and the figures were not supplied, so I judged them from legends.

VERDICT
Needs major revision.
