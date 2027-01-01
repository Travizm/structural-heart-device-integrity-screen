# lean-spec — Lean 4 specification of the screen's distributional statements

`LeanSpec/IntegrityScreen.lean` states the four distributional claims the screen
(`../manuscript.md` §2.3) rests on, with their hypotheses as types:

| # | Statement | Lean name |
|---|---|---|
| S1 | two-sided p of a N(0,1) statistic is Uniform(0,1) | `map_twoSidedP_stdGauss` |
| S2 | Φ⁻¹(1 − p/2)² is χ²(1) for p ~ Uniform | `map_sq_zOfP_uniform` |
| S3 | sum of k independent χ²(1) is χ²(k) | `sum_chiSq_one` |
| S4 | (Σ Φ⁻¹(pᵢ))/√k is N(0,1) for iid uniform pᵢ | `map_S_stdGauss`, `map_invPhi_uniform` |
| — | the combined conditional statement | `D_and_S_null_laws` |
| — | the naive Stouffer sum is *not* N(0,1) | `naive_stouffer_ne_stdGauss` |

**It is a specification, not a verification.** Nine declarations: two elementary
lemmas (`twoSidedP_nonneg`, `twoSidedP_le_two`) are proved; seven are `sorry`.

```bash
lake exe cache get                  # after a fresh clone: fetch Mathlib oleans for the pinned rev
lake build                          # Lean 4 v4.37.1 + Mathlib, builds
lake env lean axioms_check.lean    # #print axioms for every declaration
```

`.lake` (7.6 GB) is not kept in the repository; `lake exe cache get` re-fetches the Mathlib
cache for the revision pinned in `lake-manifest.json` (mathlib rev
`58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`, v4.37.1). What was verified before the cache was
deleted is recorded in `BUILD_LOG.txt`.

`axioms_check.lean` output: the two proved lemmas depend only on
`[propext, Classical.choice, Quot.sound]`; the seven statement-only declarations
carry `sorryAx`.

## What this file does not establish

- It does not say the screen is valid on the 17-trial corpus. The hypotheses
  (exact, continuous, independent p-values) do not hold there: the p-values are
  asymptotic (Welch t, Pearson χ²), and baseline variables within a trial are
  correlated. The size of that departure is measured empirically, in
  `../power_simulation.py` (null flag rate 0.0515 at k = 22 against nominal 0.025).
- Nothing here should be cited as "formally verified".

## Why the proofs are open

Mathlib v4.37.1 has `ProbabilityTheory.gaussianReal` and
`ProbabilityTheory.gammaMeasure` with `cdf`, but no CDF lemma for `gaussianReal`
and no quantile function (Loogle, 1 January 2027: `quantile` 0 hits, `chiSquare`
0 hits). The chain therefore starts by defining Φ and Φ⁻¹ and proving the
probability integral transform — weeks of work, for textbook statements the
paper cites rather than proves.
