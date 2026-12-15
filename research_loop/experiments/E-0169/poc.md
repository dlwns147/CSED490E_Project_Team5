# E-0169 — Paraphrase sampling and strength-order selection with a working translator

**prediction not checked** · audit ✗ failed · 1.02 GPU-h (measured)

- Tests **C-0302** (solution, now parked): For Qwen3-4B formal translations of true theorems, taking the most common meaning class among those not dominated in logical strength (weaker-or-equal hypotheses and stronger-or-equal conclusion, certified in Lean, at least one strict) among Lean-proved candidates selects a faithful statement more often than taking the most common class among the same proved candidates, with no extra model tokens.
- Tests **C-0303** (solution, now parked): For Qwen3-4B formal translation at equal total model tokens, sampling across audited meaning-preserving paraphrases of the English theorem yields a faithful, Lean-proved selection more often than resampling the original wording, under the same proof-filtered plurality selector and Lean budget.

## 1. What the idea changes

```mermaid
flowchart LR
  E[English theorem] --> P["4 distinct paraphrases (changed)"]
  E --> T["Qwen3-4B translator, thinking on (repaired)"]
  P --> T
  T --> G[guard + search + Lean]
  G --> V[proved vote]
  G --> S["strength order (changed)"]
  G --> F[stop at first proved]
  V --> M[faithful rate vs tokens]
  S --> M
  F --> M
```

## 2. Prediction vs result

- **no data** [win] — faithful_proved_selection_rate (paraphrase vs original_resample) = –, predicted < 0.1 · Paraphrasing buys a decision-relevant gain at matched tokens.
- **no data** [win] — paired_diff_ci_low (paraphrase) = –, predicted < 0.0 · The gain over original-wording resampling is resolved across theorem clusters.
- **no data** [win] — faithful_proved_selection_rate (paraphrase vs first_proved_stop) = –, predicted < 0.0 · The method must also beat the cheaper stop-at-first-proved baseline.
- **no data** [kill] — paired_diff_ci_high (paraphrase) = –, predicted < 0.1 · A gain of 0.10 over original-wording resampling is excluded.
- **no data** [win] — faithful_proved_selection_rate (strength_order vs proved_plurality) = –, predicted < 0.1 · Strength order buys a decision-relevant gain on identical samples.
- **no data** [win] — paired_diff_ci_low (strength_order) = –, predicted < 0.0 · The gain over proved plurality is resolved across theorem clusters.
- **no data** [win] — faithful_proved_selection_rate (strength_order vs vacuity_filtered_plurality) = –, predicted < 0.0 · Strength order must do more than discard tautologies.
- **no data** [kill] — paired_diff_ci_high (strength_order) = –, predicted < 0.1 · A gain of 0.10 over proved plurality is excluded.
_Left out as null / non-numeric in metrics.json: faithful_proved_selection_rate (6), paired_diff_ci_high (2), paired_diff_ci_low (2)._

## 3. Figures from the run

### Fit split accuracy-token plane and guard outcomes

![Fit split accuracy-token plane and guard outcomes](results/figures/fit_plane_and_guard.png)

12 fit theorems, Qwen3-4B thinking mode; left, probability of a faithful Lean-proved pick vs tokens per theorem; right, what happened to each draw. **How to read:** Only 4 of 12 fit theorems had any faithful proved draw among 16, below the registered 6, so the evaluation split was not run.

## Ruled out on the way

- C-0316 (parked): For Qwen3-4B formal translations of true theorems under the original wording, the most common wrong meaning class among guard-passed draws is at least as large as the faithful class on at least half of the theorems that have a faithful guard-passed draw among 16 original draws.
- C-0317 (parked): For Qwen3-4B formal translation at equal total model tokens, scoring each Lean-proved meaning class by the number of distinct phrasings (original plus four audited paraphrases) in which it appears, with ties broken by pooled count, selects a faithful statement more often than original-wording resampling under proof-filtered plurality.
- C-0318 (parked): For Qwen3-4B formal translations of true theorems, two wrong guard-passed draws from different rendered wordings of the English theorem land in the same meaning class at most 0.60 times as often as two wrong draws from the same wording, beyond what shuffling wording labels within a theorem produces.
- C-0319 (parked): For Qwen3-4B formal translations of true theorems with the English wording fixed, giving the translator different frozen source-only symbol-hint lists decorrelates wrong guard-passed meaning classes more than giving different English wordings does, measured as a larger drop of the cross-variant collision rate below the within-variant rate on the same theorems.
- C-0320 (parked): For Qwen3-4B formal translations of true theorems under the original wording, wrong guard-passed draws spread over at least five effective meaning classes per theorem, so the faithful class is the strict plurality among guard-passed draws on most theorems that have a faithful draw, and its plurality rate keeps rising as draws increase from 8 to 32.
- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.
- C-0327 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.
  - G-0054: It cannot run without a reviewer retry_ok, and whether wrong meanings decorrelate across wordings, the premise of the vote, is untested.
  - G-0055: On 111 theorems with 32 draws each the cross-fitted wrong-beats-faithful rate was 0.40 with a 95% interval of 0.28 to 0.55 under exact keys, straddling the 0.5 threshold, and the idea had used its two runs without a promote or kill verdict.
  - G-0056: Plurality success rose only 0.016 (exact keys) and 0.037 (finite-model classes) from 8 to 32 draws, with interval upper ends of 0.080 and 0.099, and the median effective number of wrong classes was about 2; the locked prereg had only a win row, which was not met, and the idea had used its two runs.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$1.59 · 3.74M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
