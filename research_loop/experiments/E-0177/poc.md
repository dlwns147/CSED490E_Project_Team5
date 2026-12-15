# E-0177 — Do wrong translation meanings concentrate on one class? (original wording only, cross-fitted, redesign)

**HOLD (engine)** · audit ✓ passed · 6.45 GPU-h (self_reported)

- Tests **C-0316** (hypothesis, now parked): For Qwen3-4B formal translations of true theorems under the original wording, the most common wrong meaning class among guard-passed draws is at least as large as the faithful class on at least half of the theorems that have a faithful guard-passed draw among 16 original draws.
- Tests **C-0320** (hypothesis, now parked): For Qwen3-4B formal translations of true theorems under the original wording, wrong guard-passed draws spread over at least five effective meaning classes per theorem, so the faithful class is the strict plurality among guard-passed draws on most theorems that have a faithful draw, and its plurality rate keeps rising as draws increase from 8 to 32.

## 1. What the idea changes

```mermaid
flowchart LR
  T[111 eval theorems] --> G["Qwen3-4B original-wording draws, 32 then 64"]
  G --> P[guard, class key, reference label, no Lean]
  P --> S["split draws into halves A and B"]
  S --> A["A: eligibility and top wrong class"]
  S --> B["B: shares, cross-fit Y (no-wrong-class counts 0) and vote V(m) (changed)"]
  A --> B
  B --> D["win / kill / imprecise"]
```

## 2. Prediction vs result

- **not met** [win] — Y_ci_low_keys_asis (cross_fit) = 0.275, predicted > 0.5 · The lower end of the cluster-bootstrap 95% interval for the cross-fitted rate Y, with class keys as-is, is above 0.5, so one wrong class is at least as common as the faithful one on most eligible theorems.

![Y_ci_low_keys_asis](figures/prediction-1.svg)

- **not met** [win] — Y_ci_low_keys_merged (cross_fit) = 0.2426, predicted > 0.5 · The same lower bound survives merging unresolved equivalent classes, so the result is not an artifact of class-key fragmentation.

![Y_ci_low_keys_merged](figures/prediction-2.svg)

- **not met** [kill] — Y_ci_high_keys_asis (cross_fit) = 0.55, predicted < 0.5 · The upper end of the interval for Y is below 0.5, so wrong mass is not concentrated on a recurring class at the rate the hypothesis needs.

![Y_ci_high_keys_asis](figures/prediction-3.svg)

- **not met** [kill] — V32_plurality_ci_low (vote) = 0.3962, predicted > 0.7 · The faithful class is the strict plurality among 32 draws on more than 70% of eligible theorems with the whole interval above 0.7, which is the falsifier stated in the claim.

![V32_plurality_ci_low](figures/prediction-4.svg)

- **not met** [win] — V_gain_32_vs_8_ci_low (vote) = -0.02404, predicted > 0.0 · The plurality success rate rises between 8 and 32 draws with the whole interval above zero, so spending tokens on more draws pays, as diffuse wrong mass predicts.

![V_gain_32_vs_8_ci_low](figures/prediction-5.svg)

## 3. Figures from the run

### Plain vote curves, cross-fitted Y and paired vote gain

![Plain vote curves, cross-fitted Y and paired vote gain](results/figures/vote_and_Y.png)

111 evaluation theorems, 32 original-wording draws each; left, three cohorts (exact-key eligible n=57, answer-time eligible n=65, all 111); vote classes are formed without the reference and graded afterwards. **How to read:** Y intervals: exact keys 0.275 to 0.550 (contains 0.5, mean 0.40); answer-time classes 0.243 to 0.484 (upper end 0.484, just below 0.5). Paired V(32)-V(8): exact keys -0.043 to 0.080, answer-time -0.024 to 0.099; both contain 0. V(32) interval (answer-time, eligible): 0.396 to 0.693.

## Ruled out on the way

- C-0302 (parked): For Qwen3-4B formal translations of true theorems, taking the most common meaning class among those not dominated in logical strength (weaker-or-equal hypotheses and stronger-or-equal conclusion, certified in Lean, at least one strict) among Lean-proved candidates selects a faithful statement more often than taking the most common class among the same proved candidates, with no extra model tokens.
- C-0303 (parked): For Qwen3-4B formal translation at equal total model tokens, sampling across audited meaning-preserving paraphrases of the English theorem yields a faithful, Lean-proved selection more often than resampling the original wording, under the same proof-filtered plurality selector and Lean budget.
- C-0317 (parked): For Qwen3-4B formal translation at equal total model tokens, scoring each Lean-proved meaning class by the number of distinct phrasings (original plus four audited paraphrases) in which it appears, with ties broken by pooled count, selects a faithful statement more often than original-wording resampling under proof-filtered plurality.
- C-0318 (parked): For Qwen3-4B formal translations of true theorems, two wrong guard-passed draws from different rendered wordings of the English theorem land in the same meaning class at most 0.60 times as often as two wrong draws from the same wording, beyond what shuffling wording labels within a theorem produces.
- C-0319 (parked): For Qwen3-4B formal translations of true theorems with the English wording fixed, giving the translator different frozen source-only symbol-hint lists decorrelates wrong guard-passed meaning classes more than giving different English wordings does, measured as a larger drop of the cross-variant collision rate below the within-variant rate on the same theorems.
- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.
- C-0327 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.
  - G-0054: It cannot run without a reviewer retry_ok, and whether wrong meanings decorrelate across wordings, the premise of the vote, is untested.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6.2-sol 2) · 163.0k fresh of 1.11M tok
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$0.62 · 1.54M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
