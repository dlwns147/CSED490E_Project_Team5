# Preregistration — 4k-token confidence abort on stored Euler attempts

**In plain words:** We test whether a model's own log-probabilities after 4,000 tokens show which attempts to abandon. A win means a fresh-problem test is worth running; a kill means fixed token caps remain better or equal.

- Type: poc
- Target claims: C-0284
- Code change: small
- Depends on: none
- Actions: win → preregister a live-cancellation test on fresh problems with the missing early-exit baselines; kill → drop this signal and checkpoint and keep fixed caps
- Retry because: none
- Rival mechanism: low-confidence attempts are also cheap or close to finishing, so lost correct answers per saved token are no lower than for random abandonment; this predicts a difference of zero or below on the same problems.
- Threshold basis: 2 points is the margin used in E-0150. The MDE at 119 problems is about 3.1 points (scaled from the C-0282 interval, a proxy from the 8k checkpoint).
- Size: 119 evaluation problems (3 seeds form one cluster), 51 development problems. Model: gain = λ·S − L, where S is thousands of tokens saved per attempt, L is lost accuracy points and λ (about 4–5 points per thousand tokens) is the cap frontier slope. Abandoning 20% of attempts with 8k tokens left and a 10% chance of being correct predicts about +4.4 points, above the MDE. Gains of 1–2 points will come out imprecise.
- Inputs: host/rloop/experiments/E-0107/results/bank_attempts.jsonl, host/rloop/experiments/E-0107/results/bank_http.jsonl, host/rloop/experiments/E-0107/results/bank_events.jsonl, host/rloop/experiments/E-0107/results/bank_logprobs.jsonl, host/rloop/experiments/E-0107/results/replay.jsonl, host/rloop/experiments/E-0150/results/label_overrides.json, host/rloop/experiments/E-0150/code/e0150_abort.py, host/rloop/experiments/E-0151/code/sim.py
- Start from: host/rloop/experiments/E-0150/code/e0150_abort.py (loading, confidence feature, split, cap hull, bootstrap); add the 4000 checkpoint and pure abandonment
- One-item command: none (new script variant; run it first on one problem)
- Expected fields: per attempt: running at 4000, confidence at 4000, correct and tokens under full, abort and each cap
- Question: does 4k-token confidence beat random abandonment and fixed caps at matched tokens?

## Machine-readable predictions
Accuracy differences are fractions, paired by problem, at matched generated tokens.
```predictions
- {claim: C-0284, role: win, metric: diff_frontier, group: abort_rule, direction: above, threshold: 0.02, p: 0.12, why: "at least 2 points above fixed-cap mixtures"}
- {claim: C-0284, role: win, metric: diff_frontier_ci_low, group: abort_rule, direction: above, threshold: 0.0, p: 0.10, why: "the gain over caps is resolved"}
- {claim: C-0284, role: win, metric: diff_random_ci_low, group: abort_rule, direction: above, threshold: 0.0, p: 0.20, why: "the signal carries information beyond elapsed tokens"}
- {claim: C-0284, role: win, metric: loss_test_p, group: abort_rule, direction: below, threshold: 0.05, p: 0.15, why: "lost-correct rate certified below 5%"}
- {claim: C-0284, role: win, metric: saved_tokens_lower_bound, group: abort_rule, direction: above, threshold: 500, p: 0.25, why: "the saving is certified above 500 tokens per attempt"}
- {claim: C-0284, role: kill, metric: diff_frontier_ci_high, group: abort_rule, direction: below, threshold: 0.02, p: 0.50, why: "a 2-point gain over caps is ruled out"}
- {claim: C-0284, role: kill, metric: diff_random_ci_high, group: abort_rule, direction: below, threshold: 0.02, p: 0.35, why: "a 2-point gain over random abandonment is ruled out"}
```

## Hypotheses and predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0284 | Selected attempts lose fewer correct answers per saved token; both differences are positive | Differences are zero or negative, even if confidence predicts failure |

## Design
- Manipulated: which running attempts are abandoned at 4,000 generated tokens. An abandoned attempt scores incorrect and costs the tokens generated so far.
- Feature: the E-0150 confidence value (lowest 2,048-token window) computed on the first 4,000 tokens only; abandon if at or below θ.
- Split: the E-0150 hash split. θ is frozen on development problems as the largest saving with lost-correct rate at most 2%.
- Loss: marginal over all attempts (full run correct and policy not correct).
- Baselines: upper hull of caps {8k, 12k, 16k, 24k, 38k}, abstain-all, restart-on-no-submission and their mixtures, members chosen on development; random abandonment at 4,000 with matched saving. EAT, ThinkBrake and short-m@k are not measured (stated gap).
- Certificate: seed 151, one attempt per problem, exact binomial at 5% (passes with at most 1 loss at 119); one-sided saving bound as in sim.py. Report joint outcome.
- Supporting output (no claim): for the 24k and 16k caps, loss-only, saving-only (500 tokens) and joint power at 59–170 problems, resampling whole evaluation problems.
- Tokens: generated tokens primary; also with input tokens charged. Cap arms are conditional on C-0167 (replayed cap equals direct cap).
- Gate before evaluation: if no θ gives positive development saving, stop as infeasible. Compute the MDE on development problems, re-fitting θ in each bootstrap resample; if above 4.4 points (the model's predicted effect), stop as imprecise.
- Evaluation first: audit extraction, gold answer and specification on every lost-correct event and 20 other disagreements.
- Traces: report finish reasons, truncation, missing log-probabilities and tokens by arm.
- Known-answer test: a planted feature marking only eventually-wrong attempts gives zero loss and positive saving; a shuffled feature gives a mean difference from random within 0.005 of zero.
- Smoke: one problem first.

## Metrics
- Primary: accuracy difference at matched generated tokens against each baseline.
- Secondary: tokens and accuracy per arm, q (chance correct) and r (tokens left) for selected and unselected attempts.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| All win rows, no kill row | screen passed on seen problems | unchanged until audit and fresh test | A, then fresh test |
| A kill row met | signal does not save enough | refuted for this signal and checkpoint | A |
| Otherwise, or gate stops | imprecise or infeasible, stated which | unchanged | A |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 4 h CPU

## Pseudocode
```
load attempts; confidence and running flag at 4000
dev: freeze theta, hull; gate
eval: arms; bootstrap problems (20,000); certificate; cap planner; audit
```
