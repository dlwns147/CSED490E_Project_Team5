# E-0130 — does a one-step label-free finish-only LoRA update of Qwen3-4B raise the finish rate on unseen MathConstruct families?

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0101** (problem, now open): Part B: with fresh Qwen3-4B LoRA rollouts on MathConstruct (families disjoint between train and test, bucket 0 kept untouched for confirmation), can label-free RL reduce tokens and active-parameter tokens at stable accuracy in the standard no-check setting? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model, all compared with a frozen policy class. A reward screen and small matched updates come first.
- Tests **C-0221** (hypothesis, now hypothesized): For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, one accumulated LoRA step with a label-free finish-only reward, trained on 42 source families, raises the whole-panel finish rate on 34 disjoint held-out families by at least 0.10 over the frozen model, with a held-out-to-in-sample log-odds transfer ratio of at least 0.5.

## 1. What the idea changes

```mermaid
flowchart LR
  B[512 stored base rollouts, 42 train families] --> R[finish-only reward, no label]
  R --> S["one Adam LoRA step, lr grid (changed)"]
  S --> P[in-sample probe: 16 problems, fresh seeds]
  P -->|"log odds ratio >= stage-0 requirement"| E["held-out panel: 98 problems, 34 families"]
  Base[frozen Qwen3-4B] --> E
  E --> M["finish-rate change m (primary)"]
  E --> T[tokens, accuracy, utility: descriptive]
```

## 2. Prediction vs result

- **no data** [win] — finish_rate (fin vs base) = –, predicted < 0.1 · A whole-panel finish-rate gain of at least 0.10 on unseen families is the decision size: it is resolvable (planning MDE about 0.06 to 0.08) and is the smallest gain at which any utility gain is plausible.
- **no data** [kill] — finish_rate (fin vs base) = –, predicted < 0.03 · A held-out finish gain below 0.03 with the in-sample requirement met means the one-step update does not transfer, which stops the one-step line; the interval-based version of this stop is in the decision table.
- **no data** [kill] — accuracy (fin vs base) = –, predicted < -0.04 · An accuracy loss of about the detectable size (4 points) vetoes a finish-only reward whatever its token saving; preservation of accuracy is not powered, so no accuracy win row exists.
- **no data** — ktok (fin vs base) = –, predicted < 0.0 · Shown, not used for the verdict: whether the update lowers generated thousands of tokens per attempt; any efficiency statement requires this to be below zero with an interval excluding zero.
- **no data** — U (fin vs base) = –, predicted < 3.5 · Shown, not used for the verdict: 3.5 is the detectable utility difference; the exact-tilt prediction computed in stage 0 is the comparison, and the row is meaningful only if the finish gain reaches 0.20.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0103 (parked): For label-free Qwen3-4B LoRA training on MathConstruct in the no-check setting, an efficiency reward can improve accuracy on fresh problems from training families (hash buckets 2-4) and reduce tokens while reducing accuracy on diagnostic unseen families (hash bucket 1) because the learned solution behavior is family-specific.
- C-0126 (parked): For Qwen3-4B in thinking mode on MathConstruct in the standard no-check setting, a small label-free LoRA update with a termination-controlled shortness reward (finish indicator times shortness score) changes finished-attempt precision in the direction of the within-finished covariance between correctness and shortness, and shortens finished attempts even when the finish rate barely changes, as predicted by local exponential reweighting.
- C-0128 (parked): For small GRPO-style LoRA updates of Qwen3-4B on MathConstruct in the standard no-check setting, most of the token change attributed to a termination-controlled shortness reward also appears when the complete reward values are shuffled across all eligible trajectories within each problem (no termination stratification) under matched initialization, update budget, normalization, clipping and KL, so the change does not depend on the trajectory-reward association.
- C-0129 (parked): For the frozen, untrained Qwen3-4B checkpoint in thinking mode on the E-0102 MathConstruct development panel, attempts that hit the 16,384-token cap and are allowed to continue to a fixed budget below the 32,768-token context have a correct-completion yield (completion probability times correctness given completion) at most half the overall finished-attempt precision; the claim bounds frozen extra thinking only and says nothing about what training can learn.
- C-0178 (parked): For frozen untrained Qwen3-4B (thinking mode, no tools) on the E-0102 MathConstruct panel, attempts cut at 16,384 tokens contain solutions that need more budget, so resuming their exact token prefixes to a 32,000-token total raises paired panel accuracy enough that the 32k-cap policy is at least as good as the 16k-cap policy on U = 100*accuracy - 0.5*thousand tokens, with every request's prompt and output tokens charged.
- C-0179 (parked): For frozen untrained Qwen3-4B on the E-0102 MathConstruct panel, appending Qwen's documented stop-thinking text to capped attempts whose thinking is still open at 16,384 tokens and forcing an answer of at most 2,048 tokens raises paired panel accuracy by at least 2 points over the plain 16k cap at under 0.6k added tokens per attempt, which shows recoverability under that intervention and not that a correct construction was already in the prefix.
- C-0180 (parked): For frozen untrained Qwen3-4B on the E-0102 MathConstruct panel, a material share of continuation answers graded wrong are valid constructions rejected by the answer reader, so measured continuation yield depends on the reader, which an offline disagreement audit with one validated primary reader applied to all arms can show.
- C-0257 (parked): For Qwen3-4B (thinking mode, 16,384-token cap) on the 16 in-sample MathConstruct probe problems, a constant +2.5 logit bias on the think-closing token raises the finish log-odds by at least 0.95 over the unbiased model at near-zero KL, so any finish-only RL claim must beat this zero-training decoding baseline on accuracy and tokens.
- C-0264 (parked): For Qwen3-4B (thinking mode, 16,384-token cap) on held-out MathConstruct families in the standard no-check setting, a few on-policy policy-gradient LoRA steps with a label-free reward (published-answer indicator times a shortness factor) give higher U = 100*accuracy - 0.5*thousand generated tokens than the frozen decoding policy chosen on separate calibration families at matched token cost.
- C-0265 (parked): Among published Qwen3-4B answers to MathConstruct construction problems, answers matching the plurality formed from a separate set of seeds (reference-free string equality) are correct more often than the average published answer of the same problem.
- C-0347 (parked): For Qwen3-4B (thinking mode, 16,384-token cap, LoRA update) on held-out MathConstruct families in the standard no-check setting, a few on-policy updates with the label-free reward F*[1+0.5*(mu_x-L)/16384] (F = normal termination with a parsable answer, L = generated length, mu_x = mean finisher length of the problem's current rollout group) reach accuracy within 3 points of a frozen decoding policy chosen on separate development families while charging at least 15% fewer tokens per served problem, where charged tokens are mean serving tokens including forced-close stages, failed attempts and retries plus one-time training, smoke and calibration tokens divided by a deployment volume of 100,000 served problems, each judged by a paired family-clustered 95% bound.
  - G-0016: Exploratory E-0112 gave a utility difference for 32k resumption of -1.76 [-6.71, +4.11] and a forced-answer accuracy gain of +1.6 points [+0.4, +3.2], both between their registered thresholds; the realized detectable effects (about 7.7 utility units and 2 accuracy points) mean about 900 problems would be needed, and the utility sign depends on whether the re-sent prefix is charged rather than on the model.
  - G-0020: In E-0112 none of 295 parsed-and-rejected continuation answers was valid under the validated reader, the 61 answers that no reader parses only affect continuation arms that are themselves parked, and the Part B finish reward no longer uses the reference-shaped benchmark parser.
  - G-0044: E-0148 found a lift of +1.7 points (95% interval -2.9 to +5.9, 7 selected instances) against a 10-point threshold; the panel had too little headroom to reach that threshold, so this is not a refutation.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.71 · 2.88M tok | Codex 1 calls (6-astra 1) · 57.5k fresh of 378.7k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
