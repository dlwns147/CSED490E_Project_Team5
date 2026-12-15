# E-0121 — one accumulated finish-only label-free LoRA step of Qwen3-4B vs frozen model and a matched logit-bias policy

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0101** (problem, now open): Part B: with fresh Qwen3-4B LoRA rollouts on MathConstruct (families disjoint between train and test, bucket 0 kept untouched for confirmation), can label-free RL reduce tokens and active-parameter tokens at stable accuracy in the standard no-check setting? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model, all compared with a frozen policy class. A reward screen and small matched updates come first.
- Tests **C-0124** (hypothesis, now hypothesized): For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, a small label-free LoRA update with a finish-only reward (normal termination with a parsable answer) moves probability from capped runaway attempts to the model's own completing modes while leaving each problem's finished-attempt precision and finished-length distribution unchanged.
- Tests **C-0125** (hypothesis, now hypothesized): For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, a label-free efficiency reward makes the model close its thinking earlier and answer from partial reasoning, so attempts that newly finish after the update are as accurate as the frozen model's runaway attempts cut at the updated median finish position and forced to answer.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — U (fin vs base) = –, predicted < 3.5 · A finish-only update that moves mass at base precision gains about +5 U at a finish-rate change of 0.10; +3.5 is the computed minimum detectable effect, so crossing it is a resolvable utility gain over the frozen model.
- **no data** [win] — U (fin vs bias) = –, predicted < 3.5 · To count as more than a stop bias, the update must beat the matched-finish-rate logit-bias policy on utility by the minimum detectable effect.
- **no data** [win] — dm (fin) = –, predicted < -0.15 · The residual D/m must lie inside +/-0.15 (lower side) for newly finishing attempts to keep the frozen finished precision.
- **no data** [win] — dm (fin) = –, predicted < 0.15 · Upper side of the same two-sided tilt prediction; a resolved residual above +0.15 is classed as another mechanism, not as support.
- **no data** [kill] — dm (fin) = –, predicted < -0.3 · A residual resolved below -0.30 rejects the idealized trajectory-tilt model; it does not by itself establish premature answering.
- **no data** [kill] — accuracy (fin vs base) = –, predicted < -0.02 · A label-free efficiency reward that costs more than 2 accuracy points on unseen families is dead whatever its token saving.
- **no data** — U (fin vs bias) = –, predicted < 3.5 · Shown, not used for the verdict: fin not beating the matched logit-bias policy by the minimum detectable effect is what a scalar stop bias predicts.
- **no data** — ktok (fin vs base) = –, predicted < 0.0 · Shown: whether the update reduces generated tokens per attempt on unseen families.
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
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$3.02 · 3.32M tok | Codex 1 calls (6-astra 1) · 104.4k fresh of 573.5k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
