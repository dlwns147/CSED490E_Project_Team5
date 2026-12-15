# Preregistration — L1-style length RL versus the frozen frontier (pilot)

**In plain words:** We train Qwen3-4B for six small steps with a length-controlled reward that uses gold correctness, then compare it with decoding tricks that need no training, at the same token cost. A resolved gain means the trained arm is worth confirming; an excluded gain means frozen decoding is kept at this training budget.

- Type: poc
- Target claims: C-0295
- Code change: new
- Depends on: E-0160 (done)
- Actions: win → keep frozen decoding at this dose and report the L1-style row as a baseline without further training; kill → run a second training seed and a confirmation of the trained arm
- Retry because: none
- Rival mechanism: Length-controlled training improves solving or allocates tokens across problems better than any global frozen setting, giving positive paired accuracy excess at matched tokens; the null account gives excess near zero.
- Threshold basis: 3 accuracy points is the smallest gain taken here to justify further training. Gate G1 requires 2.80 × SE ≤ 3 points, so the run starts only if that gain is detectable.
- Size: Independent units are 19 held-out families (53 problems, 8 seeds per arm), bootstrapped by family with problems and seeds intact. Accuracy noise is not yet measured; G1 estimates it. One training seed.
- Inputs: host/rloop/experiments/E-0147/inputs/, host/rloop/experiments/E-0147/code/, host/rloop/experiments/E-0112/code/, host/rloop/experiments/E-0102/results/graded.jsonl
- Start from: E-0147 code (e0147_lane.sh, e0147_gen.py, e0147_batch.py, e0147_step.py, e0147_grade.py); change the prompt suffix, the reward, add grading inside the training loop, and keep every rollout
- One-item command: none (new code; smoke is one training step on 2 problems × 8 rollouts, then one generation from the saved adapter)
- Expected fields: arm, step, checkpoint, problem, family, split, seed, target_length, n_gen, finish_reason, think_closed, F_pub, correct, reward, advantage, token log probabilities
- Question (one sentence): Does a six-step L1-style adaptation beat the frozen mixture in accuracy at the same mean tokens on held-out families?

```predictions
- claim: C-0295
  role: win
  metric: acc_excess_ub95
  group: trained_minus_frozen
  direction: below
  threshold: 0.03
  p: 0.6
  why: "A gain of 3 accuracy points or more over the frozen mixture is excluded."
- claim: C-0295
  role: kill
  metric: acc_excess_lb95
  group: trained_minus_frozen
  direction: above
  threshold: 0.0
  p: 0.1
  why: "A resolved positive gain contradicts the claim that the arm is on or below the frozen frontier."
- claim: C-0295
  metric: acc_excess
  group: trained_minus_instructed_base
  direction: above
  threshold: 0.0
  why: "Separates the effect of training from the effect of the length instruction."
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0295 (no gain of 3 points over frozen decoding) | Upper 95% limit of excess below 3 points | Lower 95% limit above 0 |

## Design
- **Manipulated variable:** weights (six LoRA steps with the L1-style reward) versus frozen decoding.
- **Reward (adaptation of LCPO-Max):** r = correct × clip(0.0003 × (target − n_gen) + 0.5, 0, 1). The prompt ends with "Think for {target} tokens.", with target uniform on [2048, 12288]. The target range and the use of α = 0.0003 for the Max form are our choices and are labelled as such.
- **Training:** as E-0147: 6 steps × 32 problems × 8 rollouts, same problem sampling and seeds, LoRA rank 16, AdamW lr 1e-5, mean-centred advantage, no clipping. Gold labels are used only to build training rewards.
- **Evaluation target length:** choose from {4096, 8192, 12288} on the 45 calibration problems × 4 seeds (highest accuracy, then fewest tokens). Freeze it before evaluation.
- **Controlled:** Qwen3-4B fingerprint, family split, 16,384-token cap, temperature 0.6, top-p 0.95, top-k 20, grader, token accounting.
- **Strongest simple baseline:** mixtures of E-0160's four frozen points (temperature 0.6 and 0.3, forced close at 8k and 12k). The eligible pair is chosen on calibration problems. Its weight matches the trained arm's mean charged tokens on evaluation and is recomputed in each bootstrap draw.
- **Control:** the untrained model with the same length instruction and target, on evaluation.
- **Seeds / items:** 53 problems × 8 seeds per new evaluation arm.
- **Gate G1 (CPU, before GPU):** from E-0102 graded rows, estimate the paired per-problem accuracy-difference noise between disjoint seed sets of 8 where available (otherwise the largest equal split, extrapolated to 8). Apply the 19-family structure and also report an assumed 5-point between-family effect spread. Stop as infeasible if 2.80 × SE exceeds 3 points. This proxy uses training-bucket problems; report realized precision afterwards.
- **Known-answer test:** identical arms give 0; a planted +5-point shift is recovered; mixture endpoints and midpoint are exact.
- **Evaluation audit:** before attribution, check up to 20 disagreeing pairs for grader, gold and specification errors.

## Metrics
- **Primary:** paired accuracy excess over the frozen mixture at matched mean tokens, family-clustered 95% interval.
- **Secondary:** accuracy and tokens per arm, finish and cap rates, thinking closure, length versus target, log probabilities, failure kinds, transitions from capped failure to completed wrong or right answer, training tokens and GPU-hours.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Upper limit < 3 points and lower limit ≤ 0 | No deployment-sized gain at this dose | per audit | keep frozen decoding |
| Lower limit > 0 | Training adds accuracy at matched tokens | per audit | second seed |
| Neither | Imprecise | none | report points |
| Trained cost outside the frozen range | No matched-token verdict | none | report points |
| G1 or smoke fails | Infeasible | none | redesign |

## Budget
- Max GPU-hours: 16 (estimate: training 7, calibration 2, evaluation with control 4, margin 3). Run on gpu-server first, in parallel shards.
- Max wall-clock: 24 h

## Pseudocode
```
check splits and fingerprint; run G1; smoke
for step 1..6: generate; grade; reward; one update; save rollouts
pick target length on calibration; generate evaluation: trained, instructed base
load E-0160 frozen rows; grade; mixture; family bootstrap; audit
```
