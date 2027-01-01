/-
  IntegrityScreen.lean — a specification, not a verification.

  The statistical screen in `manuscript.md` §2.3 rests on four distributional
  statements. This file states each of them in Lean 4, with its hypotheses as
  types. Every proof is `sorry`: this is a specification document, not a
  machine-checked proof. Nothing here should be cited as "formally verified".

  The four statements (manuscript §2.3):

  (S1) Unifomity. If Z ~ N(0,1) and p = 2(1 - Φ(|z|)) is the two-sided p-value,
       then p ~ Uniform(0,1).                     [map_twoSidedP_stdGauss]

  (S2) Per-variable term. If p ~ Uniform(0,1) and z = Φ⁻¹(1 - p/2), then
       z² ~ χ²(1).                                [map_sq_zOfP_uniform]

  (S3) Trial-level dissimilarity. If X₁,…,X_k are independent χ²(1), then
       Σ Xᵢ ~ χ²(k).                              [sum_chiSq_one]

  (S4) Trial-level similarity. If Z₁,…,Z_k are independent N(0,1) (each
       Zᵢ = Φ⁻¹(pᵢ) for pᵢ uniform, by the probability integral transform),
       then (Σ Zᵢ)/√k ~ N(0,1).                   [map_S_stdGauss,
                                                   map_invPhi_uniform]

  What these statements do NOT say — and why the paper does not claim them:

  * They assume exact, continuous, independent p-values. The paper's p-values
    are asymptotic (Welch t, Pearson χ²) and the baseline variables within a
    trial are correlated, so neither hypothesis holds exactly for the data.
  * Formalising these does not establish that the screen is valid on the
    17-trial corpus; that is an empirical question, measured by
    `power_simulation.py`, not a theorem.
  * The distance between the true null distribution and χ²(k) when baseline
    variables are correlated is what the simulation estimates (null flag rate
    0.0515 at k = 22 against nominal 0.025).
-/

import Mathlib

open MeasureTheory ProbabilityTheory
open scoped ENNReal

namespace IntegrityScreen

noncomputable section

/-- Standard normal measure on ℝ. -/
def stdGauss : Measure ℝ := ProbabilityTheory.gaussianReal 0 1

/-- The standard normal CDF Φ(x). -/
def Phi (x : ℝ) : ℝ := (ProbabilityTheory.cdf stdGauss) x

/-- Two-sided p-value from a z statistic: p = 2(1 − Φ(|z|)). -/
def twoSidedP (z : ℝ) : ℝ := 2 * (1 - Phi |z|)

/-- χ² distribution with k degrees of freedom, as Γ(k/2, 1/2)
    (`gammaMeasure a r` is the gamma law with shape `a` and rate `r`). -/
def chiSq (k : ℝ) : Measure ℝ := ProbabilityTheory.gammaMeasure (k / 2) (1 / 2)

/-- Upper quantile of the standard normal CDF: Φ⁻¹(t) = inf {x | t ≤ Φ(x)}. -/
def invPhi (t : ℝ) : ℝ := sInf {x : ℝ | t ≤ Phi x}

/-- p-value back to z: z = Φ⁻¹(1 − p/2). -/
def zOfP (p : ℝ) : ℝ := invPhi (1 - p / 2)

/-- (Proved, no `sorry`) The two-sided p-value lies in [0, 2] — in particular it
    is a probability scale quantity. Both facts come straight from
    `ProbabilityTheory.cdf_le_one` and `cdf_nonneg` for the standard normal. -/
theorem twoSidedP_nonneg (z : ℝ) : 0 ≤ twoSidedP z := by
  unfold twoSidedP Phi
  have h := ProbabilityTheory.cdf_le_one stdGauss |z|
  linarith

theorem twoSidedP_le_two (z : ℝ) : twoSidedP z ≤ 2 := by
  unfold twoSidedP Phi
  have h := ProbabilityTheory.cdf_nonneg stdGauss |z|
  linarith

/-- (S1) The two-sided p-value of a standard normal statistic is Uniform(0,1). -/
theorem map_twoSidedP_stdGauss :
    Measure.map twoSidedP stdGauss = volume.restrict (Set.Icc (0 : ℝ) 1) := by
  sorry

/-- (S2) Φ⁻¹(1 − p/2)² is χ²(1) when p is Uniform(0,1). -/
theorem map_sq_zOfP_uniform :
    Measure.map (fun p : ℝ => (zOfP p) ^ 2) (volume.restrict (Set.Icc (0 : ℝ) 1)) =
      chiSq 1 := by
  sorry

/-- Probability integral transform: Φ⁻¹ maps Uniform(0,1) to N(0,1). -/
theorem map_invPhi_uniform :
    Measure.map invPhi (volume.restrict (Set.Icc (0 : ℝ) 1)) = stdGauss := by
  sorry

/-- (S3) A sum of independent χ²(1) variables is χ²(k). -/
theorem sum_chiSq_one {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {k : ℕ} {X : Fin k → Ω → ℝ}
    (hX : ∀ i, Measure.map (X i) μ = chiSq 1)
    (hindep : ProbabilityTheory.iIndepFun X μ) :
    Measure.map (fun ω => ∑ i, X i ω) μ = chiSq (k : ℝ) := by
  sorry

/-- (S4) A normalised sum of k independent N(0,1) variables is N(0,1). -/
theorem map_S_stdGauss {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {k : ℕ} (hk : 0 < k) {Z : Fin k → Ω → ℝ}
    (hZ : ∀ i, Measure.map (Z i) μ = stdGauss)
    (hindep : ProbabilityTheory.iIndepFun Z μ) :
    Measure.map (fun ω => (∑ i, Z i ω) / Real.sqrt k) μ = stdGauss := by
  sorry

/-- The paper's trial-level statistics, defined from their p-value vectors:
    D = Σ Φ⁻¹(1 − pᵢ/2)² and S = Σ Φ⁻¹(pᵢ)/√k. -/
def D (k : ℕ) (p : Fin k → ℝ) : ℝ := ∑ i, (zOfP (p i)) ^ 2
def S (k : ℕ) (p : Fin k → ℝ) : ℝ := (∑ i, invPhi (p i)) / Real.sqrt k

/-- (S1–S4 combined, conditional form.) If the p-values are independent and
    Uniform(0,1) — the null with exact, continuous, independent tests — then
    D has the χ²(k) law and S has the standard normal law. -/
theorem D_and_S_null_laws {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {k : ℕ} (hk : 0 < k) {p : Fin k → Ω → ℝ}
    (hp : ∀ i, Measure.map (p i) μ = volume.restrict (Set.Icc (0 : ℝ) 1))
    (hindep : ProbabilityTheory.iIndepFun p μ) :
    Measure.map (fun ω => D k (fun i => p i ω)) μ = chiSq (k : ℝ) ∧
      Measure.map (fun ω => S k (fun i => p i ω)) μ = stdGauss := by
  sorry

/-- A note in types: the naive alternative is NOT standard normal. Mapping a
    two-sided p-value through Φ⁻¹ without the halving (the naive Stouffer sum)
    sends N(0,1) to the half-normal law on [0,∞), not to N(0,1); the two
    measures differ (e.g. the half-normal puts no mass below 0). The paper
    uses Φ⁻¹(1 − p/2) for exactly this reason. -/
theorem naive_stouffer_ne_stdGauss :
    Measure.map (fun z : ℝ => invPhi (twoSidedP z)) stdGauss ≠ stdGauss := by
  sorry

end

end IntegrityScreen
