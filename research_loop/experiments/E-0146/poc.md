# E-0146 — KL-dosed one-step finish update of Qwen3-4B with a power-consistent decision rule (redesign of E-0145)

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0256** (hypothesis, now parked): For Qwen3-4B (thinking mode, 16,384-token cap) on 16 mixed in-sample MathConstruct probe problems, a single AdamW LoRA step on the 200-trace finish-only batch at some learning rate between 1e-5 and 1e-3 raises the finish log-odds on fresh seeds by at least 0.95 over the frozen model and by at least 0.5 over a label-shuffled step at the same learning rate.
- Tests **C-0257** (hypothesis, now parked): For Qwen3-4B (thinking mode, 16,384-token cap) on the 16 in-sample MathConstruct probe problems, a constant +2.5 logit bias on the think-closing token raises the finish log-odds by at least 0.95 over the unbiased model at near-zero KL, so any finish-only RL claim must beat this zero-training decoding baseline on accuracy and tokens.
- Tests **C-0259** (hypothesis, now parked): For Qwen3-4B (thinking mode, 16,384-token cap) on the 16 in-sample MathConstruct probe problems, a non-sign LoRA step (plain SGD or gradient-norm-matched, step size set by line search to a measured KL of 0.3 nats on the 200-trace finish-reward batch) raises the finish log-odds by at least 0.95 over the frozen model, because the KL needed for that shift is at least p(1-p)*delta^2/2, about 0.11 nats at base finish rate 0.375.
- Tests **C-0261** (hypothesis, now parked): For the E-0144 LoRA adapter trained with one AdamW step at learning rate 1e-5 on 200 finish-reward traces of Qwen3-4B, the KL on fresh base traces of the 16 probe problems, measured as the mean negative sequence log-ratio over 256 new traces, is below 0.5 nats, against 1.58 nats measured on the 200 training traces, because the training-trace figure contains a first-order term from the step being fitted to those traces.

## 1. What the idea changes

```mermaid
flowchart LR
  T[200 finish-reward traces] --> G[per-trace gradients]
  G --> D["one-step LoRA update, KL dose set on fresh traces (changed rule: lower bound >= 0.55)"]
  S[label-shuffled twin] --> D
  B[256 to 512 fresh base traces] --> W[exact importance weights]
  D --> W
  W --> E[finish log-odds shift, KL, ESS]
  E --> R{"W / N / I"}
```

## 2. Prediction vs result

- **not met** [win] — delta_lb80_max (eligible_real) = 0.1249, predicted > 0.55 · Some real update within 0.6 nats of the base policy has an 80% lower bound on its finish log-odds shift of at least 0.55, so a single step from 200 traces is not noise-limited at that size.

![delta_lb80_max](figures/prediction-1.svg)

- **not met** [kill] — delta_ub95_max (eligible_real) = 1.131, predicted < 0.75 · Every eligible real update has a 95% upper bound on its finish shift below 0.75 logits (against the design effect 0.95): the one-step finish update is noise-limited at this size and C-0260 is supported.

![delta_ub95_max](figures/prediction-2.svg)

- **met** — delta_real_minus_shuffled (eligible_real) = 0.5383, predicted > 0.5 · Shown, not used for the verdict: the label-driven part of the shift must exceed its shuffled twin at matched KL by at least 0.5 logits.

![delta_real_minus_shuffled](figures/prediction-3.svg)

- **met** — kl_fresh (adam_lr1e-05) = -0.1821, predicted < 0.5 · Shown, not used for the verdict: below 0.5 nats on fresh traces (against 1.58 in-sample) means the in-sample KL was inflated.

![kl_fresh](figures/prediction-4.svg)

- **not met** — eta (bias) = 0.0005087, predicted > 0.35 · Shown, not used for the verdict: stop bias counts as the minimal-KL finish shift only if its efficiency reaches the optimal-tilt level.

![eta](figures/prediction-5.svg)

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
- C-0260 (parked): For Qwen3-4B (thinking mode, 16,384-token cap) on the 16 in-sample MathConstruct probe problems, one-step LoRA updates computed from the 200 finish-reward traces reach a KL-efficiency eta = P(1-P)*delta^2/(2*kappa) of at most 0.05 in both the Adam-sign and the plain-gradient direction, where delta is the finish log-odds shift and kappa the KL on fresh base traces, because the 200-trace gradient is dominated by sampling noise; so delta at kappa = 0.3 nats is at most about 0.36 logits and grows roughly as the square root of kappa.
- C-0264 (parked): For Qwen3-4B (thinking mode, 16,384-token cap) on held-out MathConstruct families in the standard no-check setting, a few on-policy policy-gradient LoRA steps with a label-free reward (published-answer indicator times a shortness factor) give higher U = 100*accuracy - 0.5*thousand generated tokens than the frozen decoding policy chosen on separate calibration families at matched token cost.
- C-0265 (parked): Among published Qwen3-4B answers to MathConstruct construction problems, answers matching the plurality formed from a separate set of seeds (reference-free string equality) are correct more often than the average published answer of the same problem.
- C-0347 (parked): For Qwen3-4B (thinking mode, 16,384-token cap, LoRA update) on held-out MathConstruct families in the standard no-check setting, a few on-policy updates with the label-free reward F*[1+0.5*(mu_x-L)/16384] (F = normal termination with a parsable answer, L = generated length, mu_x = mean finisher length of the problem's current rollout group) reach accuracy within 3 points of a frozen decoding policy chosen on separate development families while charging at least 15% fewer tokens per served problem, where charged tokens are mean serving tokens including forced-close stages, failed attempts and retries plus one-time training, smoke and calibration tokens divided by a deployment volume of 100,000 served problems, each judged by a paired family-clustered 95% bound.
  - G-0016: Exploratory E-0112 gave a utility difference for 32k resumption of -1.76 [-6.71, +4.11] and a forced-answer accuracy gain of +1.6 points [+0.4, +3.2], both between their registered thresholds; the realized detectable effects (about 7.7 utility units and 2 accuracy points) mean about 900 problems would be needed, and the utility sign depends on whether the re-sent prefix is charged rather than on the model.
  - G-0020: In E-0112 none of 295 parsed-and-rejected continuation answers was valid under the validated reader, the 61 answers that no reader parses only affect continuation arms that are themselves parked, and the Part B finish reward no longer uses the reference-shaped benchmark parser.
  - G-0044: E-0148 found a lift of +1.7 points (95% interval -2.9 to +5.9, 7 selected instances) against a 10-point threshold; the panel had too little headroom to reach that threshold, so this is not a refutation.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.74 · 1.49M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
