# E-0112 — Frozen continue-or-force on capped Qwen3-4B attempts (exploratory policy measurement)

**HOLD (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0129** (hypothesis, now parked): For the frozen, untrained Qwen3-4B checkpoint in thinking mode on the E-0102 MathConstruct development panel, attempts that hit the 16,384-token cap and are allowed to continue to a fixed budget below the 32,768-token context have a correct-completion yield (completion probability times correctness given completion) at most half the overall finished-attempt precision; the claim bounds frozen extra thinking only and says nothing about what training can learn.
- Tests **C-0178** (hypothesis, now parked): For frozen untrained Qwen3-4B (thinking mode, no tools) on the E-0102 MathConstruct panel, attempts cut at 16,384 tokens contain solutions that need more budget, so resuming their exact token prefixes to a 32,000-token total raises paired panel accuracy enough that the 32k-cap policy is at least as good as the 16k-cap policy on U = 100*accuracy - 0.5*thousand tokens, with every request's prompt and output tokens charged.
- Tests **C-0179** (hypothesis, now parked): For frozen untrained Qwen3-4B on the E-0102 MathConstruct panel, appending Qwen's documented stop-thinking text to capped attempts whose thinking is still open at 16,384 tokens and forcing an answer of at most 2,048 tokens raises paired panel accuracy by at least 2 points over the plain 16k cap at under 0.6k added tokens per attempt, which shows recoverability under that intervention and not that a correct construction was already in the prefix.

## 1. What the idea changes

```mermaid
flowchart LR
  P[E-0102 problem] --> G[frozen Qwen3-4B attempt]
  G -->|finished ≤16k| F[graded as stored]
  G -->|capped at 16k| C{at the cut}
  C --> K["resume exact prefix to 32k (changed)"]
  C --> S["force answer at 16k if thinking open (changed)"]
  C --> R[restart: pay first attempt, use fresh attempt]
  K --> Gr[validated reader + original reader]
  S --> Gr
  Gr --> Pol[paired accuracy and charged tokens: cap16 / cap32 / force16 / restart]
```

## 2. Prediction vs result

- **not met** [win] — U (cap32 vs cap16) = -1.762, predicted > 0.0 · resuming to 32k pays for its charged tokens on the same attempts; advance to confirmation only, no status change

![U](figures/prediction-1.svg)

- **not met** [kill] — U (cap32 vs cap16) = -1.762, predicted < -2.0 · the extra budget costs more utility than it buys; deprioritize only, no status change

![U](figures/prediction-2.svg)

- **not met** [win] — U (cap32 vs cap16) = -1.762, predicted < -2.0 · the doomed-tail reading predicts a charged utility loss from raising the cap

![U](figures/prediction-3.svg)

- **not met** [kill] — U (cap32 vs cap16) = -1.762, predicted > 0.0 · a utility gain from raising the cap contradicts the doomed-tail reading

![U](figures/prediction-4.svg)

- **not met** [win] — accuracy (force16 vs cap16) = 0.01639, predicted > 0.02 · forced completion at the cut recovers correct answers cheaply

![accuracy](figures/prediction-5.svg)

- **not met** [kill] — accuracy (force16 vs cap16) = 0.01639, predicted < 0.005 · forced completion recovers essentially nothing

![accuracy](figures/prediction-6.svg)

## 3. Figures from the run

### Accuracy vs charged tokens for the four policies at the 16k cut

![Accuracy vs charged tokens for the four policies at the 16k cut](results/figures/acc_tokens.png)

Panel of 61 problems x 8 E-0102 attempts (one seed set); bars = 95% family-clustered bootstrap intervals (20,000 resamples); validated reader. **How to read:** Up is more accurate, right is more tokens charged; U = 100*accuracy - 0.5*ktok is in the legend.

### Outcomes of resumed and forced capped attempts

![Outcomes of resumed and forced capped attempts](results/figures/continuation_outcomes.png)

CAP32 = the exact 16,384-token prefix resumed to 32,000 generated tokens; FORCE16 = stop text + </think> and at most 2,048 answer tokens (open-thinking prefixes only). **How to read:** The green share is the correct-continuation yield for each intervention.

## Ruled out on the way

- C-0103 (parked): For label-free Qwen3-4B LoRA training on MathConstruct in the no-check setting, an efficiency reward can improve accuracy on fresh problems from training families (hash buckets 2-4) and reduce tokens while reducing accuracy on diagnostic unseen families (hash bucket 1) because the learned solution behavior is family-specific.
- C-0126 (parked): For Qwen3-4B in thinking mode on MathConstruct in the standard no-check setting, a small label-free LoRA update with a termination-controlled shortness reward (finish indicator times shortness score) changes finished-attempt precision in the direction of the within-finished covariance between correctness and shortness, and shortens finished attempts even when the finish rate barely changes, as predicted by local exponential reweighting.
- C-0128 (parked): For small GRPO-style LoRA updates of Qwen3-4B on MathConstruct in the standard no-check setting, most of the token change attributed to a termination-controlled shortness reward also appears when the complete reward values are shuffled across all eligible trajectories within each problem (no termination stratification) under matched initialization, update budget, normalization, clipping and KL, so the change does not depend on the trajectory-reward association.
- C-0180 (parked): For frozen untrained Qwen3-4B on the E-0102 MathConstruct panel, a material share of continuation answers graded wrong are valid constructions rejected by the answer reader, so measured continuation yield depends on the reader, which an offline disagreement audit with one validated primary reader applied to all arms can show.
- C-0257 (parked): For Qwen3-4B (thinking mode, 16,384-token cap) on the 16 in-sample MathConstruct probe problems, a constant +2.5 logit bias on the think-closing token raises the finish log-odds by at least 0.95 over the unbiased model at near-zero KL, so any finish-only RL claim must beat this zero-training decoding baseline on accuracy and tokens.
- C-0264 (parked): For Qwen3-4B (thinking mode, 16,384-token cap) on held-out MathConstruct families in the standard no-check setting, a few on-policy policy-gradient LoRA steps with a label-free reward (published-answer indicator times a shortness factor) give higher U = 100*accuracy - 0.5*thousand generated tokens than the frozen decoding policy chosen on separate calibration families at matched token cost.
- C-0265 (parked): Among published Qwen3-4B answers to MathConstruct construction problems, answers matching the plurality formed from a separate set of seeds (reference-free string equality) are correct more often than the average published answer of the same problem.
- C-0347 (parked): For Qwen3-4B (thinking mode, 16,384-token cap, LoRA update) on held-out MathConstruct families in the standard no-check setting, a few on-policy updates with the label-free reward F*[1+0.5*(mu_x-L)/16384] (F = normal termination with a parsable answer, L = generated length, mu_x = mean finisher length of the problem's current rollout group) reach accuracy within 3 points of a frozen decoding policy chosen on separate development families while charging at least 15% fewer tokens per served problem, where charged tokens are mean serving tokens including forced-close stages, failed attempts and retries plus one-time training, smoke and calibration tokens divided by a deployment volume of 100,000 served problems, each judged by a paired family-clustered 95% bound.
  - G-0020: In E-0112 none of 295 parsed-and-rejected continuation answers was valid under the validated reader, the 61 answers that no reader parses only affect continuation arms that are themselves parked, and the Part B finish reward no longer uses the reference-shaped benchmark parser.
  - G-0044: E-0148 found a lift of +1.7 points (95% interval -2.9 to +5.9, 7 selected instances) against a 10-point threshold; the panel had too little headroom to reach that threshold, so this is not a refutation.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6-astra 2) · 132.9k fresh of 852.7k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$2.91 · 3.16M tok | Codex 1 calls (6-astra 1) · 81.4k fresh of 483.2k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
