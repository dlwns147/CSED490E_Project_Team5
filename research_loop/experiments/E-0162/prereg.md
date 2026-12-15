# Preregistration — TTRL-style majority-reward RL versus the frozen frontier (pilot)

**In plain words:** We train Qwen3-4B for six small steps, rewarding attempts that agree with the most common answer among eight, with no gold labels. We compare it with no-training decoding at equal token cost, and check whether the reward tracks correct or wrong answers.

- Type: poc
- Target claims: C-0296
- Code change: new
- Depends on: E-0160 (done)
- Actions: win → keep frozen decoding and report majority reward as a measured label-free baseline at this dose; kill → run a second training seed of the majority-reward arm
- Retry because: none
- Rival mechanism: Plurality agreement carries usable correctness information, so the trained arm gains accuracy at matched tokens. A harmful version predicts negative Cov(M, C) among submitted attempts and lower accuracy.
- Threshold basis: 3 accuracy points is the smallest gain taken here to justify further training. Gate G1 requires 2.80 × SE ≤ 3 points.
- Size: 19 held-out families (53 problems, 8 seeds), family-clustered bootstrap. The reward diagnostic uses the first training batch (32 problems × 8 attempts from the untrained model) and is descriptive; it may have too few mixed groups to resolve. One training seed.
- Inputs: host/rloop/experiments/E-0147/inputs/, host/rloop/experiments/E-0147/code/, host/rloop/experiments/E-0112/code/, host/rloop/experiments/E-0102/results/graded.jsonl
- Start from: E-0147 code (e0147_lane.sh, e0147_gen.py, e0147_batch.py, e0147_step.py, e0147_grade.py); change the reward and keep every rollout
- One-item command: none (new code; smoke is one training step on 2 problems × 8 rollouts, then one generation from the saved adapter)
- Expected fields: arm, step, checkpoint, problem, family, split, seed, extracted_answer, majority_answer, majority_count, tie_flag, reward, advantage, n_gen, finish_reason, think_closed, F_pub, correct, token log probabilities
- Question (one sentence): Does six-step majority-reward training beat the frozen mixture in accuracy at the same mean tokens on held-out families?

```predictions
- claim: C-0296
  role: win
  metric: acc_excess_ub95
  group: trained_minus_frozen
  direction: below
  threshold: 0.03
  p: 0.65
  why: "A gain of 3 accuracy points or more over the frozen mixture is excluded."
- claim: C-0296
  role: kill
  metric: acc_excess_lb95
  group: trained_minus_frozen
  direction: above
  threshold: 0.0
  p: 0.06
  why: "A resolved positive gain contradicts the claim that majority reward is on or below the frozen frontier."
- claim: C-0296
  metric: cond_cov_reward_correct
  group: submitted_step1
  direction: above
  threshold: 0.0
  why: "Shows whether the reward favours correct answers among submitted attempts."
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0296 (sparse completion-like signal, no gain) | Excess upper limit below 3 points; conditional covariance near 0 | Lower limit of excess above 0 |
| Reinforcement of wrong answers (rival) | Negative conditional covariance, accuracy not above frozen | Covariance zero or positive |

## Design
- **Reward:** M = 1 if the attempt's answer equals the group's most frequent extracted answer, else 0. Canonical answer: last boxed string after thinking closes, with whitespace removed. Missing answers get 0 and cannot be the majority. Ties, including all-singleton groups, are broken by one seeded random choice. A group with no answers gets all zeros.
- **Training:** as E-0147 (6 steps × 32 problems × 8 rollouts, LoRA rank 16, AdamW lr 1e-5, mean-centred advantage, no clipping), on training families disjoint from evaluation. This is an inductive adaptation, not the published test-time procedure.
- **Strongest simple baseline:** the same calibrated mixture of E-0160's frozen points as in the L1-style run, matched on mean charged tokens and recomputed in each bootstrap draw.
- **Controlled:** checkpoint, split, cap, sampling settings, grader, accounting.
- **Diagnostic:** on the step-1 batch, Cov(M, C) within group among submitted attempts, compared with shuffles of M within group and submission status that preserve the rewarded count. Also report the share of reward coming from singleton ties.
- **Seeds / items:** 53 problems × 8 seeds.
- **Gate G1 (CPU, before GPU):** the same accuracy-noise estimate as the L1-style run; stop as infeasible if 2.80 × SE exceeds 3 points.
- **Known-answer test:** planted groups with known majority, tie and missing answers give the expected rewards; identical arms give 0; a planted +5-point shift is recovered.
- **Evaluation audit:** check up to 20 disagreeing pairs and the majority answers of rewarded wrong groups for grader, gold, specification and extraction errors.

## Metrics
- **Primary:** paired accuracy excess over the frozen mixture at matched mean tokens, family-clustered 95% interval.
- **Secondary:** accuracy and tokens, finish and cap rates, thinking closure, reward activity per step, conditional covariance, log probabilities, failure kinds, training tokens and GPU-hours.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Upper limit < 3 points and lower limit ≤ 0 | No deployment-sized gain | per audit | keep frozen decoding |
| Lower limit > 0 | Held-out gain; check that it is not driven by singleton ties before attributing it to agreement | per audit | second seed |
| Neither | Imprecise | none | report points |
| Trained cost outside the frozen range | No matched-token verdict | none | report points |
| G1 or smoke fails | Infeasible | none | redesign |

## Budget
- Max GPU-hours: 12 (estimate: training 7, evaluation 2, margin 3)
- Max wall-clock: 24 h

## Pseudocode
```
check splits and fingerprint; run G1; reward fixtures; smoke
for step 1..6: generate; extract; majority reward; one update; save rollouts
generate evaluation; grade offline; diagnostic on step-1 batch
load E-0160 frozen rows; mixture; family bootstrap; audit
```
