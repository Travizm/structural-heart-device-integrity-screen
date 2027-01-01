<!-- elected: muse-ember-1.1 via meta-ai | served: muse-ember-1.1 via meta-ai | substituted: false -->
<!-- prompt: review/manuscript-review-bundle.md | 8169 body chars | wall 35s -->

Assumptions: I treat all numbers as claims from the manuscript alone because the evidence files were not supplied for this review. I take the searches and dates as written. Because no timestamped protocol is cited, I read the rounding-aware analysis described after the naive screen as post hoc. I assume trials do not share participants unless an SSED says so.

OBJECTIONS

1. Fatal — Abstract Results and §3.3: the paper converts two naive flags into non-flags after a second analysis was run in response to them. That is endpoint switching unless rounding-aware analysis was designated primary before the naive results were seen. Replace the abstract claim with: “A naive screen flagged two trials; a post hoc rounding-aware sensitivity analysis did not retain either signal, so the primary inference is hypothesis-generating.”

2. Fatal — §2.2–2.3: “exactly calibrated” is false for the analysis as implemented. Removing zero-event and p = 1 rows conditions on the observed p-value, binary χ² p-values are discrete and asymptotic, and baseline variables within a trial are correlated. Replace with: “D and S are marginally calibrated only for exact independent p-values; exclusions for sparse or identical rows may bias both statistics and require sensitivity analysis.”

3. Fatal — §2.3, §3.4 and Tables 3–4: the denominators do not reconcile. The naive corpus is 485 variables, yet 94 continuous plus 451 categorical variables equals 545. Table 3 includes TRILUMINATE (P230007) and omits RESPECT, while §3.4 says P230007 contributes no continuous rows. Replace these passages only after an audit table reconciles every variable from extraction to each analysis.

4. Major — §2.3 and §3.2: min(p_D, p_S) < 0.025 is not adequately multiplicity-controlled. Two correlated one-sided statistics give a per-trial error rate approaching 0.05, and 17 trials would produce about 0.85 false flags. The stated Bonferroni 0.22 uses nine original-approval trials, not 17 trials or 34 trial-statistics. Replace with a single familywise statement covering all screened trials and both statistics.

5. Major — Abstract Background and Conclusions, §1 and Discussion: “no study has applied them,” “first application,” and “shows the approach is feasible” exceed a narrow PubMed title/abstract search and mixed retrieval success. Replace with: “We found no prior structural-heart device study in a limited PubMed search; retrieval was complete for original approvals but poor for supplements.”

6. Major — Abstract Results, §3.1 and Discussion: the corpus denominators are stated but their bias implications are minimised. Only 9/14 originals and 8/52 supplements yielded an evaluable randomised table; missingness may correlate with trial size, era, sponsor reporting and integrity. Replace “the corpus is only the part FDA chose to publish” with a flow account and an explicit statement that missing-at-random is untested.

7. Major — §3.4–3.5: ECDF AUC near 0.5 is only mean calculated p and can conceal excesses at both tails; study-wise Monte-Carlo probabilities from 200 simulations have appreciable simulation error; and the categorical χ² p-values test pooled level frequencies, not directly within-trial randomisation. The p = 0.99999 result especially needs a generative-model explanation rather than “as expected.”

8. Moderate — §2.4 and §3.3: reproducibility is asserted through a local path, placeholder email and unspecified package versions, while the PARTNER I Cohort B driver variable is never named. Replace §3.3 with the variable, printed statistics, rounding interval and contribution to D for both flagged trials, and deposit data and code in a public repository with versions and an exclusion log.

ANSWERS

1. Overclaims: “first application” in the abstract and Discussion; “no study” in §1; “indistinguishable from uniform” from AUC 0.462; “consistent with randomisation once rounded statistics are modelled” in §6; and “the limit is access, not the statistics.” Weaker accurate version: “In the retrievable subset we detected no large baseline-distribution departure; precision and coverage were limited.”

2. Construction: the marginal transformations for D and S are correct, but trial-level χ²(k) and N(0,1) calibration fails under within-table dependence, discreteness and p-dependent row removal. Pooling over trials additionally assumes independent trials. The 0.025 rule and absence of a 17-trial multiplicity statement are not sound as a confirmatory screen.

3. reappraised: AUC is a legitimate mean-p summary but insufficient evidence of uniformity. A per-trial study-wise probability is not interchangeable with p_D, needs Monte-Carlo error and multiplicity context, and its missing RESPECT result is unexplained. p_XS tests pooled categorical frequency distributions against a model-based expectation; the manuscript never states that model clearly enough.

4. Corpus selection: denominators are mostly present, but the risk is understated. The evaluable fraction is 9/14 originals, 8/17 retrieved supplements and only 8/52 supplements overall. HTTP failure, product-code completeness, non-randomised SSED tables and selective baseline reporting could all bias toward larger, better-reported trials.

5. Power: inadequate. With 94 continuous p-values, the standard error of mean p is about 0.03, so only shifts around 0.08 or larger are reliably detectable. Per trial, with roughly 15–25 variables, only gross distributional distortion would be caught. The paper needs an injection or simulation power statement defining “gross.”

6. Reproduction: not yet sufficient. Missing are row-level extracted data, counts dropped by each rule and trial, manual adjudication logs, per-variable denominators, parser and package versions, complete reappraised settings, public repository identifiers, and conflict, funding and author-contribution statements.

7. Journal practicality: a methods editor would demand removal of endpoint switching, an ECDF figure, reconciled denominators, public data/code, a defensible novelty search, ethics/data statements and substantial shortening of the literature dump. Without those, desk rejection or rejection after review is likely; with them, a niche short feasibility report is conceivable.

8. Arithmetic: Table 1 and Table 2 k totals give 249, 236 and 485; participant totals give 5,068 + 8,797 = 13,865; original pooled D is 216.0. But table D values sum to 276.7 for supplements, not 276.6, and 492.7 overall. The EARLY TAVR printed values imply a D contribution near 40.7, leaving about 20.6, not 20.0. The 0.22 adjustment assumes nine tests. The 94 + 451 = 545 conflict is the largest numerical failure.

9. Largest threat: data-dependent adjudication and exclusions could manufacture a null. Cheapest remedy: freeze one rounding-aware primary analysis, apply the same one-decimal sensitivity rule to every trial rather than only flagged trials, publish row-level inputs, and resolve RESPECT and the 545-variable discrepancy.

10. Cut the general integrity literature review, retraction counts and pipeline narrative. Add a corpus flow diagram, ECDF figure, per-variable supplement, quantitative power simulation, public code/data and a short section separating feasibility from integrity inference.

WHAT WOULD FALSIFY MY VIEW

A timestamped protocol showing the rounding-aware analysis was primary before naive screening, plus a public row-level audit resolving the missing trial and 545-variable discrepancy, would move my verdict to minor revision as a short report.

WHAT THIS BRIEF GOT WRONG OR LEFT AMBIGUOUS

The brief orders the verdict first but later requires it last; I followed the later instruction. It emphasises dependence between trials, whereas dependence between variables and p-dependent exclusions are more damaging. Calling all 17 “pivotal” also assumes what the supplement corpus must prove.

Verdict: Needs major revision bordering on not a paper yet, publishable only as a reframed feasibility short report after audit, transparent reanalysis and public data release.
