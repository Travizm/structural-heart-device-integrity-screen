# Adjudication — external adversarial review of manuscript.md (muse-ember-1.1)

Review: `review/manuscript-adversarial-muse-ember-20270101.md` (muse-ember-1.1 via meta-ai, substituted=false,
9,162 in / 8,138 out, 35 s, $0.0). Brief: `review/manuscript-review-brief.md`; bundle sent: 33,218 chars.
Pre-dispatch prediction: `review/2027-01-01-manuscript-prediction.md`.

Verdict returned: *"Needs major revision bordering on not a paper yet, publishable only as a reframed
feasibility short report after audit, transparent reanalysis and public data release."*

## Disposition of each objection

| # | Finding (short) | Disposition | What changed in manuscript v0.2 |
|---|---|---|---|
| 1 | Post-hoc endpoint switching: rounding-aware analysis ran after the naive flags | ACCEPT in part | Abstract Methods: "The rounding-aware re-analysis was a sensitivity analysis run after the naive screen had flagged two trials." Claim language in abstract Conclusions softened |
| 2 | "exactly calibrated" is false as implemented (asymptotic, discrete, correlated, p-dependent exclusions) | ACCEPT | Methods now: exact **for exact, independent** p-values; in this analysis the p-values are asymptotic, correlated within a trial, rows dropped on their own p-value, so D and S "describe the table rather than test it" |
| 3 | Denominators: 94 + 451 = 545 ≠ 485; Table 3 has TRILUMINATE, omits RESPECT; §3.4 says P230007 has no continuous rows | ACCEPT (and the reviewer's own reading was partly wrong) | Verified at source: 545 parsed rows (94 cont + 451 binary); 485 after 60 exclusions — Methods now states 545 → 485. §3.4 corrected: **RESPECT (P120021)**, not P230007, has no continuous rows (P230007 has 5); P120021 is the trial absent from the anova study-wise table |
| 4 | No multiplicity control; ~0.85 false flags over 17 trials; 0.22 assumed nine tests | ACCEPT | Methods: threshold stated as not multiplicity-controlled, "about 0.8 false flags would be expected over 17 trials"; Results: Bonferroni 0.22 across 9 original approvals, 0.42 across all 17 |
| 5 | Priority claims ("first application", "no study has applied them") exceed a PubMed search | ACCEPT | Abstract Background/Conclusions and Discussion: "we found no study… (PubMed search, 1 January 2027)"; "To our knowledge… no prior study has been found" |
| 6 | Corpus selection and missingness understated | ACCEPT | Discussion: added the missing-at-random sentence (missing documents could be larger, older or less completely reported) |
| 7 | AUC is a mean-p summary; Monte-Carlo error; p_XS tests pooled distributions | ACCEPT | Discussion: limits paragraph on AUC tails, 200-sim Monte-Carlo error, p-dependent exclusions; §3.5 now states what p_XS does and does not test |
| 8 | Reproducibility: driver variable not named for both flags; declarations missing | PARTIAL | §3.3 now names the EARLY TAVR driver with contribution (AVA, z² = 39.7 of 61.3) and the three PARTNER I Cohort B rows (z² 4.5/4.3/4.3 of 34.2). Added Declarations (competing interests, funding, ethics, contributions). Public repository deposit: outstanding |
| 9 | Arithmetic | ACCEPT where verified | "Removing that row leaves D = 20.0 on 21 df" was wrong → **D = 21.6 on 21 df, p = 0.43** (recomputed from the stored p). Pooled D footnote added (276.7 from rounded values vs 276.6 unrounded). Reviewer's own estimate of the AVA contribution (≈40.7, leaving 20.6) differs slightly from the stored p (39.73, leaving 21.56) — the stored p is the value used |
| 10 | Cut the literature review; add flow diagram, ECDF figure, power simulation | PARTIAL | Power statement added to Limitations (SE of mean p = 0.030, shift < 0.06 undetectable). No figures cut or added in this pass |

## Where the review was wrong or self-answering

- The reviewer states the denominators "do not reconcile" and treats the 545-variable count as a discrepancy
  needing a missing trial. They reconcile exactly: 94 + 451 of 545 parsed rows, 485 after the 60 exclusions.
  The reviewer had the manuscript only, not the evidence files; the finding was a real ambiguity in the text
  (nothing stated the exclusion count) and is fixed.
- "Table 3 omits RESPECT" — correct as an observation and now explained: P120021 has no continuous variables.

## What the prediction got right

Predicted: priority overclaim (#5), post-hoc feel (#1), no power statement (#4-power), the 0.025 threshold /
multiplicity gap (#4), selection/denominators (#6), correlated variables (#2). Seven of ten predicted. The
finding I did not predict was the 545 vs 485 reconciliation and the P230007/RESPECT error — both real.

## Changes still open

- Public deposit of the row-level inputs and code (the reviewer's cheapest remedy).
- An ECDF figure for the continuous p-values (the reviewer asked for it; current text reports AUC only).
- The rounding-aware analysis is still reported as a sensitivity analysis; whether to pre-register a frozen
  protocol before any resubmission is the author's call.


---

# Round 2 — review of the ANSWER (v0.2), muse-ember-1.1

Review: `review/manuscript-adversarial-r2-muse-ember-20270101.md` (muse-ember-1.1 via meta-ai, substituted=false,
12,714 in / 7,518 out, 29 s, $0.0; bundle: brief + round-1 review + adjudication + v0.2, 48,266 chars).
Verdict: *"Not publishable yet; minimum change is to demote the rounding-aware analysis to post hoc sensitivity in
every inferential sentence and stop using its continuous study-wise p to clear PARTNER I Cohort B."*

## Disposition

| Finding | Disposition | Change in v0.3 |
|---|---|---|
| **Strongest: data-type mismatch** — PARTNER I Cohort B's signal comes from binary variables; the study-wise p = 0.600 used to "uncall" it comes from continuous variables only | ACCEPT — genuine defect | Discussion and §6 rewritten: the 0.600 does not retest those rows, the only categorical evidence is the corpus-level test (p ≥ 0.47), no trial is cleared, inference is hypothesis-generating |
| Discussion opening still said "both rounding artefacts … single variable printed to one decimal" (wrong for PARTNER I Cohort B) | ACCEPT | Sentence replaced with the two separate accounts |
| "Sensitivity analysis" sentence conflicted with Limitations ("the primary inference rests on the rounding-aware re-analysis") and §6 ("consistent with randomisation once rounded summary statistics are modelled") | ACCEPT | Both rewritten to post hoc sensitivity language |
| §2.2 exclusion sets conflict: 60 rows dropped for the naive screen, all 545 used in reappraised | ACCEPT | Reason breakdown added (20 p not computable, 19 complementary duplicates, 18 p = 1, 3 outcome rows) plus why the sets differ (reappraised models rounding, so p = 1 rows are admissible there) |
| Bonferroni 0.22/0.42 are D-only; the min(p_D, p_S) family over 34 trial-statistics gives ≈ 0.84 | ACCEPT | Both relabelled "for D alone" and the 0.84 figure added |
| Power sentence overstates (ignores clustering; at 2 SE power is about even) | ACCEPT | Reworded: "sits at two standard errors, where power is roughly even… optimistic" |
| Leave-one-out D = 21.6 with p = 0.43 has no testing meaning | ACCEPT | Relabelled a descriptive leave-one-out value; the nominal tail qualified |
| "indistinguishable from uniform" from an AUC | ACCEPT | Reworded to "showed no departure by the ECDF AUC (0.462 against 0.5 expected)" |
| Declarations phrasing weak; "[email]" placeholder; local path only | PARTIAL | Declarations reworded (competing interests, funder had no role, contributions). Email placeholder and public repository deposit remain open |
| Literature dump, no figures (ECDF, flow diagram), power simulation | NOT CLOSED | Outstanding — deferred to the author |
| Adjudication renumbered round-1 items; treated reviewer's 20.6 as an error when it is rounding-consistent | NOTE | Accepted: 20.6 (reviewer, from printed means) and 21.6 (stored unrounded p) are both rounding-consistent; the stored value is used |

## Where the round-2 review was right that round 1 was not

Round 1 accepted the claim that both flags were rounding artefacts; round 2 pinpointed that only EARLY TAVR was
a rounding case. The v0.2 Discussion sentence was carried over from the earlier note unchallenged by round 1.


---

# Round 3 — closing the items the reviews left open (manuscript v0.4)

| Item | Closed by |
|---|---|
| ECDF figure | `figures/fig2_ecdf.svg` (Figure 2), plotted from `evidence/continuous_p_calc.csv`; AUC computed exactly as `reappraised::auc_calc` does (ranks, ties max) → 0.462, the value quoted in the text. Embedded in §3.4 with a legend; the legend states the AUC definition |
| Corpus flow diagram | `figures/fig1_flow.svg` (Figure 1) — 14 originals / 9 randomised; 52 supplements / 17 retrieved / 8 randomised; 17 trials, 13,865 participants; 545 rows parsed → 485 after 60 exclusions (by reason); 545 used in reappraised. Embedded in §3.1 |
| Power simulation | `power_simulation.py` → `evidence/power_simulation.json`. Null flag rate 0.0515 at k = 22, 0.0455 at k = 15; 0.55 of 16-trial corpora flag at least one trial by chance. Power at mean p = 0.40: 41% (k=15), 51% (k=22), 75% (k=40), 95% (k=76); at 0.35: 70/84/97/100%; at 0.45: 14–43%. Pooled D and any-flag tests: power 1.0 at mean p 0.35. Limitation bullet replaced with these numbers; assumption of independence stated |
| Exclusion log | `make_exclusion_log.py` → `evidence/exclusion_log.csv`: 545 rows, 60 excluded, reason per row (20 p not computable, 19 complementary duplicates, 18 p = 1, 3 outcome rows); the same counts now in §2.2 |
| Package versions | §2.4 corrected: Python **3.11** (v0.3 wrongly said 3.14), pdfplumber 0.11.10, PyMuPDF 1.27.2.3, R 4.3.0, reappraised 0.2 |
| Correspondence placeholder | replaced with the author email |
| Public repository | local git repository initialised and committed (commit `5efaaec` at the time of writing) with all code, data, exclusion log and figures; `deposit_github.sh` (dry-run tested) creates the public repo and pushes. Not run: creating a public repository is the author's action |

Still the author's decision: the public push, and whether to pre-register a frozen protocol before submission.


---

# Round 4 — fresh-family adversarial review (Claude Opus 5.6, OpenRouter)

Review: `review/manuscript-opus56-adversarial-20270101.md` (anthropic/claude-opus-5.6 via openrouter,
substituted=false, 16,675 in / 14,862 out, $0.380611, 131 s, 9,881 body chars; brief `review/manuscript-review-opus56-brief.md`,
bundle `review/manuscript-review-opus56-bundle.md` 39,561 chars = brief + v0.4; prediction `review/2027-01-01-manuscript-opus56-prediction.md`).
**Verdict: Needs major revision** (fresh family, no prior reviews supplied).

## Verified against the record before accepting

| Opus claim | Check | Result |
|---|---|---|
| Pooled S = 0.76 originals, −1.10 supplements, −0.22 overall | recomputed from the stored p-rows | 0.7635 / −1.0997 / −0.2201 — exact |
| AUC ~ 1 − mean p; 0.462 implies mean ≈ 0.54; CI 0.40–0.52 | mean p 0.545; bootstrap 95% CI 0.403–0.527 (2,000 resamples) | confirmed |
| "0 of 94" printed p-values out of range | 45 of the 94 continuous rows carry a printed p | confirmed — wording fixed to 0 of 45 |
| 0.55 any-flag is for 16 trials; 17 trials → 0.58; expected flags 0.85 | 1 − 0.95^17 ×17 = 0.84; 1 − 0.95^17 = 0.58 | confirmed — fixed |
| EARLY TAVR survives Bonferroni across 34 tests (~0.0005) | 1.4e-5 × 34 = 4.8e-4 | confirmed |
| "Tables: 5" but only 4 appear | Tables 1–4 exist | confirmed — fixed to 4 |
| Reappraised inputs include 3 outcome rows and 19 complementary duplicates | build_reappraised_inputs.py keeps all parsed rows | confirmed — real gap; open |

## Disposition

| # | Finding | Disposition | v0.5 change |
|---|---|---|---|
| 1 | "excludes gross fabrication" overclaim | ACCEPT | Abstract conclusion now: "can detect some large distortions … a null result excludes no form of fabrication" |
| 2 | EARLY TAVR dismissal rests on a `reappraised` sensitivity never measured; rounding leaves it open | ACCEPT in part | abstract says the rounding-aware analysis of the continuous p-values gave no extreme study-wise probability, and that two trials met the flag; the §3.4 "neither naive flag stayed extreme" line remains — open |
| 3 | Single row set: p=1 rows deleted for S; reappraised restores outcome rows + duplicates | ACCEPT — open | Needs a rebuild of the reappraised inputs on one consistent exclusion set and a re-run of the three R analyses; not done in this pass |
| 4 | Analysis-population N may be as-treated (PARTNER 3, Evolut Low Risk, SURTAVI) | ACCEPT — open | Needs the SSED population label read for each trial and a randomised-N column |
| 5 | Abstract omitted supplemental pool p = 0.036; pooled S never reported; 4 of 6 p_XS bins | ACCEPT | Abstract now carries all three pooled D; §3.2 adds pooled S (0.76 / −1.10 / −0.22) |
| 6 | "it was not called a flag" contradicts the 0.025 rule | ACCEPT | §3.2: both trials meet the flag; ~0.85 expected by chance across 17 |
| 7 | "0 of 94" should be the number with a printed p | ACCEPT | "0 of 45"; reported-p AUC 0.469 computed on those 45 |
| 8 | p_XS ≈ 0.99 taken as reassurance | ACCEPT | §3.5 now says values near 1 indicate miscalibration of the χ² reference for these data |
| 9 | "every PMA in structural heart" — product-code definition | ACCEPT — open | Title/abstract wording unchanged (noted) |
| 10 | "automated with manual checks" gives no error rate; RESPECT has no age row | ACCEPT — open | Needs a second-extractor check |
| 11 | "pre-register scope" implies registration | ACCEPT | "This study was not preregistered" added |
| — | Power simulation: Beta(a,1) untested similarity arm; the "pooled D over 94" is not the paper's 485 pool | ACCEPT in part | Text now names it a pooled D over the 94 simulated continuous values and says the paper's 485-variable pool was not simulated |
| — | "The limit is access, not the statistics"; "complete and free source"; "absence of prior work is itself a finding" | ACCEPT | all three reworded/removed |
| — | Disclose AI assistance | ACCEPT | Declarations: Use of AI paragraph added |

## Where the prediction landed

Predicted: the self-undermining calibration disclaimer (#2), the post-hoc framing (#1/#2), the power-simulation
critique of Beta(a,1) and of the 94-variable pool, the "pivotal" wording and the length/novelty demand. Opus found
additionally: the two-trials-meet-the-flag inconsistency (#6), the printed-p denominator (#7), the missing
supplement pool in the abstract and the unreported S arm (#5), the analysis-population issue (#4), the exclusion
asymmetry (#3), the product-code definition of "structural heart" (#9), "Tables: 5" and the missing
AI-assessment disclosure.

## Still open after round 4

- One consistent row set across naive and reappraised analyses (re-run needed).
- Population labels (ITT vs as-treated) from the SSED text.
- Extraction error rate (second extractor).
- Classification of the 52 supplements (retrieved / listed but 404 / never issued).
- Injection simulation on the 17 real tables with printed rounding; a positive-control test of `reappraised`.
- Cut Introduction by half; consider reframing as a short report on screenability and rounding artefacts.


---

# Round 5 — closure plan from Google Gemini 4 Argon (OpenRouter)

`review/manuscript-closure-argon-20270101.md` (google/gemini-4-argon via openrouter, substituted=false,
1,974 in / 12,207 out, 163 s, $0.252). Asked only: how to close the six items left open by Opus 5.6 — no
verdict requested.

Ordered plan it gave (effort in its estimate):

1. **C — extraction error rate / RESPECT (45 min).** Check the RESPECT SSED text for continuous variables,
   then audit a stratified random sample of 100 extracted rows against the PDFs; report error rate with
   Clopper-Pearson 95% CI; if > 2%, verify all 545 rows (~32 per trial).
2. **A — one consistent row set (1.5 h).** Drop 3 outcome + 19 duplicate + 20 uncomputable from both
   pipelines; keep the 18 p = 1 rows; re-run naive and `reappraised`; report any shift in PARTNER I Cohort B
   and the pooled supplements p.
3. **B — population labels (1 h).** Read Consort/text for randomised N vs table N (PARTNER 3 1,000 vs 950;
   Evolut Low Risk 1,468 vs 1,403; SURTAVI 1,746 vs 1,660 are its examples); classify ITT vs as-treated and
   stratify D/S.
4. **D — supplement classification (45 min).** openFDA PMA endpoint + FDA index for the 35 unretrieved
   supplements: retrieved / listed but broken URL / no SSED issued.
5. **F — reframe (1.5 h).** Cut Introduction to ~350 words; short report on SSED screenability and rounding
   artefacts; add STROBE checklist and AI disclosure.
6. **E — injection simulation (3.5 h).** Do NOT do it (its advice) — the paper does not pitch a new
   detector once reframed.

Its two corrections to the brief:
- Item A as stated was wrong: 545 − 3 − 19 − 18 = 505, not 485 — the 20 "p not computable" rows were left out
  of the arithmetic.
- Dropping p = 1 rows from the naive D calculation is not neutral: a p = 1 row contributes 0 to D but +1 to
  df, so deleting it lowers df with D unchanged, biasing p_D downward (anti-conservative).
- Also: the EARLY TAVR valve area need not be looked up in the publication — the 1-decimal value is the
  regulatory artefact under study.

One slip in Argon's own answer: it wrote the EARLY TAVR row as "0.7 vs 0.8 cm² … |t| ~ 7.5, z² ~ 56"; the
SSED prints 0.9 vs 0.8, the stored p = 2.9e−10 gives z² = 39.7 of D = 61.3 (t ≈ 6.4). The conclusion it
supports (one row carries most of D) is unchanged.


---

# Round 6 — closure executed after Argon's plan (manuscript v0.6, 1 January 2027)

## Item C — extraction error / RESPECT (done)

- RESPECT (P120021) SSED p.17 Table 6 prints two continuous variables the first parse missed:
  age 45.7 (9.7) vs 46.2 (10.0), N = 492 / 476, printed p 0.491; time from stroke to randomisation
  130 (70) vs 130 (69), N = 499 / 481, printed p 0.891. Added to `evidence/baseline_data.json`.
- Audit (`audit_extraction.py`, `evidence/extraction_audit.json`): 98 rows sampled stratifying by trial
  (seed 42); line-block check (label line + next line carries every parsed number) → **98/98 pass**.
  First version of the audit (page-level existence + full text normalisation that stripped decimal points)
  gave 83 pass / 13 label-not-found / 2 value-missing; the failures were the audit's own bugs.

## Item A — canonical row set (done)

`canonical_rows.py` → `evidence/canonical_rows.json`; `screen_v2.py` → `evidence/screen_v2_results.json`;
naive screen and `reappraised` inputs both built on the same rows (505):

| | v0.5 | v0.6 |
|---|---|---|
| parsed rows | 545 (94 cont + 451 bin) | 547 (96 cont + 451 bin) |
| excluded | 60 (20 uncomputable, 19 compl. dup, 18 p=1, 3 outcome) | 42 (20, 19, 3) |
| canonical set | 485 | 505 |
| p = 1 rows | dropped | kept (0 to D, +1 df); S over the 486 rows p<1 |
| pooled D (orig) | 216.0 / 249, p ≈ 0.93 | 216.6 / 258, p ≈ 0.97 |
| pooled D (supp) | 276.6 / 236, p = 0.036 | 276.6 / 247, p = 0.095 |
| pooled D (all) | 492.6 / 485, p ≈ 0.40 | 493.2 / 505, p ≈ 0.64 |
| EARLY TAVR | D 61.3 / 22 df, 1.4e-5 | D 61.3 / 23 df, 2.5e-5 |
| PARTNER I Cohort B | 0.0248 | 0.0248 (unchanged) |
| ECDF AUC | 0.462 (reported 0.469), 94 vars / 16 trials | 0.459 (reported 0.462), 96 vars / 17 trials |
| reported p-values checked | 0 of 45 | 0 of 47 |
| study-wise p min | 0.171 (EARLY TAVR 0.210; P1B 0.600) | 0.167 (EARLY TAVR 0.167; P1B 0.555) |
| categorical | 451 vars / 902 rows; p 0.466–0.99999 | 409 vars / 818 rows; p 0.102–0.9998 |
| reported-p agreement | 121 of 121 (6 trials) | 206 of 206 (8 trials) |

Re-ran `run_reappraised_cont.R`, `run_reappraised_anova.R`, `run_reappraised_cat_all.R` on the 505-row inputs
(96 continuous / 17 trials; 818 categorical rows / 409 variables); `export_cont_v2.R` → `continuous_p_calc.csv`
(96 rows); `power_simulation.py` re-run on the 17-trial k distribution (numbers unchanged: null 0.0515 at
k = 22, corpus any-flag 0.554, power 39/51/75/95% at mean p 0.40); `make_exclusion_log.py` re-based on the
canonical set (547 rows, 42 excluded); figures regenerated with the new numbers; manuscript v0.6.

## Still open

- Item B (ITT vs as-treated population labels from the SSED text), Item D (52-supplement classification),
  Item F (Introduction cut) — not done in this pass; Item E (injection simulation) not done (Argon: not needed).


---

# Round 7 — Items B and D executed (manuscript v0.7)

## Item D — supplement classification (done)

`fetch_pma_supplements.py` pulls every PMA supplement for the seven PMAs from openFDA: 664 records.
Exactly 52 carry `supplement_reason` "Labeling Change - Indications/instructions/shelf life/tradename" —
the enumerated 52. `classify_supplements.py` reads the FDA PMA page for each of the 52 and checks for an
SSED link (`.../<PMA><SN>B.pdf`):

| retrieved | page has SSED link | n | openFDA `supplement_type` |
|---|---|---|---|
| yes | yes | 17 | Panel Track (17) |
| no | no | 35 | Special (Immediate Track) 13, Real-Time Process 11, Normal 180 Day Track 9, Normal 180 Day Track No User Fee 2 |

No mismatches: the 35 unretrieved supplements have no SSED link on their FDA page, so the earlier
"35 of 52 unretrievable" was an artefact of URL guessing — the SSED was never published. All 17
published are Panel Track.

## Item B — population labels (done)

`population_labels.py` + SSED table title lines (`evidence/population_labels.tsv`): 12 of 17 baseline
tables are ITT (all randomised); 5 are AT/mITT with table N below the randomised total:

| trial | randomised | table N | label |
|---|---|---|---|
| PARTNER 3 (P140031S085) | 1,000 | 950 | AT |
| SURTAVI (P130021S033) | 1,746 | 1,660 | mITT |
| Evolut Low Risk (P130021S058) | 1,468 | 1,403 | AT |
| CLASP IID (P220003) | 300 | 180 | mITT (interim analysis of 180 of 300) |
| CLASP II TR (P220003S029) | 450 | 442 | mITT |

Stratified: 12 as-randomised trials D = 367.8 on 365 df (p = 0.45), S = 0.05; 5 AT/mITT trials
D = 125.4 on 140 df (p = 0.81), S = −0.51. Null in both strata. Population column added to Tables 1–2;
abstract, §3.1, Limitations and the supplement list updated; v0.7 committed.

## Remaining

- Item F (cut Introduction to ~350 words; short-report framing).
- Item E (injection simulation) — not done, Argon advised against it.


---

# Round 8 — Item F executed: short-report reframe (manuscript v0.8)

- Introduction cut from 583 to 328 words (one page). All 26 references remain cited somewhere in the body
  (checked: numbers 1–26 all present); the citation cluster is kept in the shortened §1.
- Framing: "This short report assembles the structural-heart corpus from FDA premarket summaries and runs
  the screen."; header carries "short report".
- STROBE cross-sectional checklist written to `STROBE_checklist.md` (22 items mapped to sections) and cited
  in Declarations (supplementary item 13).
- AI disclosure now names all three reviewing models.


---

# Round 9 — Lean 4 specification of the distributional statements (manuscript v0.9)

Not a reviewer item: a deliberate decision recorded after asking whether Lean 4 could "prove out the
mathematics". Verdict: it cannot help the paper; the statements are textbook and the binding premises
fail in these data. What was delivered instead is a specification.

- `lean-spec/` — Lake project, Lean 4 v4.37.1 + Mathlib. `LeanSpec/IntegrityScreen.lean` defines
  `stdGauss`, `Phi`, `twoSidedP`, `chiSq`, `invPhi`, `zOfP`, `D`, `S` and states S1–S4 plus the combined
  conditional statement and a non-theorem (the naive Stouffer sum is not N(0,1)).
- 9 declarations: 2 proved (`twoSidedP_nonneg`, `twoSidedP_le_two`), 7 `sorry`.
  `axioms_check.lean` prints the axiom sets; only the proved two omit `sorryAx`.
- `lake build` completes (18453 jobs); all `sorry` warnings remain (expected).
- Mathlib coverage checked with Loogle: `gaussianReal`, `gammaMeasure`, `cdf` exist; no CDF lemma for
  `gaussianReal`; `quantile` 0 hits; `chiSquare` 0 hits.
- Manuscript v0.9: one clause in §2.3 and supplementary item 14, both labelled "a specification with
  open proofs, not a verification".


---

# Round 10 — AI-use section, deposit manifest, Lean cache removed (manuscript v1.0)

- New §7 "AI use and review process": names the harness (Hermes Agent, macOS), the running model
  (DeepSeek deepseek-flash) and its role (retrieval, extraction, screens, R re-analyses, simulation,
  Lean spec, drafting), the three external reviewing models (muse-ember-1.1 rounds 1–2, Claude Opus
  5.6 round 4, Gemini 4 Argon round 5), where the record lives (`review/`), and that no model is an
  author. Declarations "Use of AI" reduced to a pointer.
- `SHA256SUMS` — SHA-256 over all 166 files tracked at v1.0 (167 tracked incl. the manifest itself),
  verified 166/166 after generation.
- `lean-spec/BUILD_LOG.txt` — lean --version (4.37.1, commit 6be762c…), mathlib rev
  58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf, "Build completed successfully (18453 jobs)", the
  `#print axioms` lines, and sha256 of the two built LeanSpec oleans.
- `lean-spec/.lake` (7.6 GB) removed through `pf_prune.py` (plan 20270101-140922, 149,389 files,
  all hashes verified; receipt burned). Repo now 100 MB. Rebuild: `lake exe cache get && lake build`.

## v1.1 — affiliation

The affiliation line now reads "Independent researcher, Brisbane, Queensland, Australia"; an earlier draft named a planned company affiliation, removed at the author's instruction because the company is not incorporated. The historic review bundles still show the old line; they are records of what was reviewed, not the manuscript.

## v1.2 — CRediT statement

Author contributions replaced with a CRediT-role list (11 roles; no Funding acquisition, no Supervision or Resources) and a pointer to §7 for the AI contributions. No ORCID iD in the byline yet.

## v1.3 — ORCID iD in the byline

Author ORCID iD 0009-0007-0610-1442 (registered 1 January 2027) added to the byline. Checked against the ORCID public API (HTTP 200; name Travis Driessen, public) and the ISO 7064 MOD 11-2 check digit recomputes to the final 2. The record shows no public works or affiliations (all blank or private) and `verified-email: false` at the time of the check — the email verification link still needs clicking; it does not affect the iD.

## v1.4 — preprint scrub for public release

- Header is now "Preprint v1.0 — 1 January 2027 — short report; not peer reviewed", with the repository URL.
- Removed the working-directory path from §2.4 and from Data and code availability; the repository URL
  replaces it; "private until submission" wording removed; Zenodo deposit sentence added.
- Root `README.md` rewritten as a public repository README (was the internal toolkit note pointing at the
  vault); added `LICENSE` (MIT, code) and `LICENSE-CC-BY-4.0.md` (manuscript text, figures, evidence).
- A clean public snapshot is built in `~/travops/projects/shd-public/` (single commit, no history):
  internal files dropped (COST_ESTIMATE.md, cost_estimate.json, token_cost_model.py, deposit_github.sh,
  zotero_*.py, Rplots.pdf, debug_cat_all*.R, test_si_cat_all.R, probe_*.py, summarise_d.py);
  absolute working paths in scripts replaced by repository-relative paths.

## v1.5 — two limitations added

Limitations now also state: the study was not preregistered (§2.3); and single author with no independent human re-extraction (the extraction audit, §2.2, is a scripted check), with the analysis AI-assisted throughout (§7).

## v1.6 — DOI added

Zenodo record published: https://zenodo.org/records/25858342, DOI 10.5281/zenodo.25858342 (concept DOI 10.5281/zenodo.25858341); one file, shd-public-v1.0.zip, 41,325,289 bytes — byte-identical in size to the local v1.5 zip. DOI added to the header line and to Data and code availability; README carries it too.

## v1.7 — DOI versions

Zenodo v2 published: https://zenodo.org/records/25858436, DOI 10.5281/zenodo.25858436, file shd-public-v2.0.zip 41,326,269 bytes (same as local). Concept DOI 10.5281/zenodo.25858341 now cited in the header and Data and code availability, with the version DOIs listed. Zenodo shows 'Version v2' from the version count although the Version field is empty (v1 also had it empty); the keyword 'randomised control trials' typo carried over to v2.

## v1.8 — competing interests disclosed

The author is an employee of Abbott (structural heart). The Declarations line 'The author declares no competing interests' was replaced with a disclosure naming the six of 17 screened trials that involve Abbott devices (MitraClip: EVEREST II, COAPT, CLASP IID; Amplatzer PFO Occluder: RESPECT; Portico: PORTICO; TriClip: TRILUMINATE) and stating the work is in the author's own time, not sanctioned by Abbott, no Abbott funding/data/support and no Abbott role.

## v1.9 — concept DOI only in the text

A version DOI printed in the file goes stale the moment a new version is published (the v3 text would have cited the v2 DOI). The header and Data and code availability now cite the concept DOI 10.5281/zenodo.25858341 only; the version DOIs live in the Zenodo record metadata, the README and ORCID.
