# E-0173 — Meaning-class mass profile and phrasing-breadth vote for formal translation

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0316** (hypothesis, now parked): For Qwen3-4B formal translations of true theorems under the original wording, the most common wrong meaning class among guard-passed draws is at least as large as the faithful class on at least half of the theorems that have a faithful guard-passed draw among 16 original draws.
- Tests **C-0317** (solution, now parked): For Qwen3-4B formal translation at equal total model tokens, scoring each Lean-proved meaning class by the number of distinct phrasings (original plus four audited paraphrases) in which it appears, with ties broken by pooled count, selects a faithful statement more often than original-wording resampling under proof-filtered plurality.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — faithful_proved_selection_rate (breadth_vote vs original_resample_8) = –, predicted < 0.12 · A phrasing-balanced vote buys a decision-relevant gain over resampling the same wording at equal tokens.
- **no data** [win] — paired_diff_ci_low (breadth_vote vs original_resample_8) = –, predicted < 0.0 · The gain is resolved across premise-set clusters.
- **no data** [kill] — paired_diff_ci_high (breadth_vote vs original_resample_8) = –, predicted < 0.12 · A gain of 0.12 over original-wording resampling is excluded.
- **no data** [win] — top_wrong_share_at_least_faithful_fraction (original) = –, predicted < 0.5 · Wrong meanings out-mass the faithful class on at least half of the theorems that have a faithful draw.
- **no data** [kill] — faithful_strict_plurality_fraction (original) = –, predicted < 0.7 · If the faithful class is already the plurality on most theorems, majority selection does not fail by concentration.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0302 (parked): For Qwen3-4B formal translations of true theorems, taking the most common meaning class among those not dominated in logical strength (weaker-or-equal hypotheses and stronger-or-equal conclusion, certified in Lean, at least one strict) among Lean-proved candidates selects a faithful statement more often than taking the most common class among the same proved candidates, with no extra model tokens.
- C-0303 (parked): For Qwen3-4B formal translation at equal total model tokens, sampling across audited meaning-preserving paraphrases of the English theorem yields a faithful, Lean-proved selection more often than resampling the original wording, under the same proof-filtered plurality selector and Lean budget.
- C-0318 (parked): For Qwen3-4B formal translations of true theorems, two wrong guard-passed draws from different rendered wordings of the English theorem land in the same meaning class at most 0.60 times as often as two wrong draws from the same wording, beyond what shuffling wording labels within a theorem produces.
- C-0319 (parked): For Qwen3-4B formal translations of true theorems with the English wording fixed, giving the translator different frozen source-only symbol-hint lists decorrelates wrong guard-passed meaning classes more than giving different English wordings does, measured as a larger drop of the cross-variant collision rate below the within-variant rate on the same theorems.
- C-0320 (parked): For Qwen3-4B formal translations of true theorems under the original wording, wrong guard-passed draws spread over at least five effective meaning classes per theorem, so the faithful class is the strict plurality among guard-passed draws on most theorems that have a faithful draw, and its plurality rate keeps rising as draws increase from 8 to 32.
- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.
- C-0327 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.
  - G-0056: Plurality success rose only 0.016 (exact keys) and 0.037 (finite-model classes) from 8 to 32 draws, with interval upper ends of 0.080 and 0.099, and the median effective number of wrong classes was about 2; the locked prereg had only a win row, which was not met, and the idea had used its two runs.

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 5 calls · ≈$0.43 · 640.4k tok | Codex 2 calls (6.2-sol 2) · 64.2k fresh of 494.5k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
