# Pre-dispatch prediction — Opus 5.6 adversarial review of manuscript v0.4 (fresh family)

Written before reading the review. 1 January 2027.

## Expected findings

1. **The self-undermining statistics**: the manuscript says D and S "describe the table rather than test it"
   (calibration limits) yet reports p_D per trial and treats min(p_D, p_S) < 0.025 as a flag. A fresh reader
   is likely to say the paper cannot both disclaim calibration and use the calibrated thresholds.
2. **The post hoc sensitivity framing**: even with the "sensitivity analysis" disclosure, the abstract's
   Results and Conclusion report the rounding-aware result as the primary evidence — a reviewer may ask for
   a single primary analysis to be named and the other demoted entirely.
3. **The power simulation** (new in v0.4): Beta(a,1) is an arbitrary alternative, assumes independence, and
   the per-trial power presented does not match a corpus-level method. Expect a demand for a sensitivity
   sweep over alternative shapes (two-sided tails, a subset of tampered variables) and for clarity that the
   simulation is illustrative.
4. **The flow figure's messages**: the 545 → 485 reconciliation and "reappraised uses all 545" may be seen
   as inconsistent until the text (not just the legend) explains the differing sets; already covered in
   v0.3 Methods, so maybe fine.
5. **Novelty and publishability**: a null screen on 17 trials with no effect sizes and no external validation
   may still be called thin; expect a demand to frame it as a methods/feasibility note with a shorter
   literature review.
6. **Minor arithmetic / wording**: e.g. "about 0.8 false flags" vs the simulation's 0.55 of corpora with ≥1
   flagged; the definition of "pivotal" for supplements; the "N = analysis population" footnote; the
   ECDF AUC CI not reported.
7. **What it may find that earlier rounds did not**: a tension between "no trial is cleared" and the
   per-trial p-values / Table 3 study-wise probabilities being printed; or a demand for a one-sided
   pre-specified rule for the corpus-level test.

## What would move my own view

- If Opus finds a numeric error in a headline value (AUC, D, N, k, power numbers) it outranks all of the above.
- If it judges the simulation's numbers wrong (implementation bug), the fix is a re-run.
