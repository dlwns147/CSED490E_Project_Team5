# E-0186 — CPU to first witness on exact-refutable translations

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0327** (solution, now parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.

## 1. What the idea changes

```mermaid
flowchart LR
  T[wrong Lean candidate] --> P[premise rate p_A from stored ensemble]
  T --> G["existing generator, reseeded (baseline)"]
  T --> F["premise-first constructor (changed)"]
  T --> X[exact solver, secondary]
  G --> R[CPU to first validated witness]
  F --> R
  X --> R
  R --> M["log2 rate ratio vs log2 p_A"]
  R --> S[veto, vote, theorem-level room]
```

## 2. Prediction vs result

- **not met** [win] — log2_rate_ratio_lower95_lowpA (premise_first vs existing_generator) = 0.4389, predicted > 1.0 · Among exact-refutable candidates with rebuilt premise rate p_A below 0.03, the cluster-bootstrap lower 95% bound of the mean paired log2 ratio of witnesses per CPU second (premise-first over reseeded generator) exceeds 1, i.e. at least 2 times faster; this is the model's prediction S proportional to 1/p_A

![log2_rate_ratio_lower95_lowpA](figures/prediction-1.svg)

- **not met** [win] — room_above_gen_5s_theorems (existing_generator) = 1.077, predicted > 3.0 · The optimistic bound minus the expected theorem gain of the reseeded generator at 5 CPU seconds per candidate is above 3 of 111 theorems, so there is room that a better witness source could change

![room_above_gen_5s_theorems](figures/prediction-2.svg)

- **not met** [kill] — log2_rate_ratio_upper95_lowpA (premise_first vs existing_generator) = 2.042, predicted < 1.0 · The upper 95% bound of the same paired log2 rate ratio is below 1, so premise-first is excluded from being 2 times faster than the generator on low-premise-rate candidates, which is what the rival (rare goal-failing region) predicts

![log2_rate_ratio_upper95_lowpA](figures/prediction-3.svg)

- **met** [kill] — room_above_gen_5s_theorems (existing_generator) = 1.077, predicted < 3.0 · With 5 CPU seconds per candidate the reseeded generator already leaves under 3 theorems of room, so no better witness source can change 3 theorems on this panel

![room_above_gen_5s_theorems](figures/prediction-4.svg)

- **not met** [kill] — optimistic_gain_bound_theorems (existing_generator) = 10.2, predicted < 3.0 · The repaired optimistic bound (faithful ties, all removable candidates removed, mean of 5 frozen 8-draw subsets) is below 3 of 111 theorems, the ledger falsifier of C-0327

![optimistic_gain_bound_theorems](figures/prediction-5.svg)

- **not met** — log2_rate_ratio_slope_vs_log2_pA (premise_first vs existing_generator) = 0.2777, predicted < -0.5 · Mechanism row, shown and not used for the verdict: the slope of the per-candidate log2 rate ratio on log2 p_A over all exact-refutable candidates; the model predicts about -1 and the rival predicts about 0

![log2_rate_ratio_slope_vs_log2_pA](figures/prediction-6.svg)

## 3. Figures from the run

### CPU-to-witness rate ratio and theorem-level gain

![CPU-to-witness rate ratio and theorem-level gain](results/figures/rates.png)

Exact-refutable candidates of the E-0177 panel, equal end-to-end CPU cap of 5 s per run, 60 seeds per randomized arm. **How to read:** Left, per-candidate log2 rate ratio against log2 p_A (no negative slope). Middle, low-p_A mean 1.18 with 95% interval 0.44 to 2.04 (straddles the 1.0 margin). Right, the reseeded generator at 5 s already gains 9.1 of the 10.2-theorem bound, leaving 1.1.

## Ruled out on the way

- C-0302 (parked): For Qwen3-4B formal translations of true theorems, taking the most common meaning class among those not dominated in logical strength (weaker-or-equal hypotheses and stronger-or-equal conclusion, certified in Lean, at least one strict) among Lean-proved candidates selects a faithful statement more often than taking the most common class among the same proved candidates, with no extra model tokens.
- C-0303 (parked): For Qwen3-4B formal translation at equal total model tokens, sampling across audited meaning-preserving paraphrases of the English theorem yields a faithful, Lean-proved selection more often than resampling the original wording, under the same proof-filtered plurality selector and Lean budget.
- C-0316 (parked): For Qwen3-4B formal translations of true theorems under the original wording, the most common wrong meaning class among guard-passed draws is at least as large as the faithful class on at least half of the theorems that have a faithful guard-passed draw among 16 original draws.
- C-0317 (parked): For Qwen3-4B formal translation at equal total model tokens, scoring each Lean-proved meaning class by the number of distinct phrasings (original plus four audited paraphrases) in which it appears, with ties broken by pooled count, selects a faithful statement more often than original-wording resampling under proof-filtered plurality.
- C-0318 (parked): For Qwen3-4B formal translations of true theorems, two wrong guard-passed draws from different rendered wordings of the English theorem land in the same meaning class at most 0.60 times as often as two wrong draws from the same wording, beyond what shuffling wording labels within a theorem produces.
- C-0319 (parked): For Qwen3-4B formal translations of true theorems with the English wording fixed, giving the translator different frozen source-only symbol-hint lists decorrelates wrong guard-passed meaning classes more than giving different English wordings does, measured as a larger drop of the cross-variant collision rate below the within-variant rate on the same theorems.
- C-0320 (parked): For Qwen3-4B formal translations of true theorems under the original wording, wrong guard-passed draws spread over at least five effective meaning classes per theorem, so the faithful class is the strict plurality among guard-passed draws on most theorems that have a faithful draw, and its plurality rate keeps rising as draws increase from 8 to 32.
- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.
  - G-0054: It cannot run without a reviewer retry_ok, and whether wrong meanings decorrelate across wordings, the premise of the vote, is untested.
  - G-0055: On 111 theorems with 32 draws each the cross-fitted wrong-beats-faithful rate was 0.40 with a 95% interval of 0.28 to 0.55 under exact keys, straddling the 0.5 threshold, and the idea had used its two runs without a promote or kill verdict.
  - G-0056: Plurality success rose only 0.016 (exact keys) and 0.037 (finite-model classes) from 8 to 32 draws, with interval upper ends of 0.080 and 0.099, and the median effective number of wrong classes was about 2; the locked prereg had only a win row, which was not met, and the idea had used its two runs.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6-luna 1) · 18.4k fresh of 85.3k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.98 · 1.78M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
