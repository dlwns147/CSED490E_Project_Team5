# Preregistration — SPLIT-SCREEN: can a judged split beat one long proof attempt by a measurable amount?

- Type: diagnostic
- Target claims: C-0271
- Code change: small
- Depends on: none
- Inputs: `E-0114/results/bank.jsonl`, `E-0114/results/judge.jsonl`, `E-0114/results/sanity.json`, `E-0114/results/manifest.json`, `E-0114/code/pscreen.py`
- Start from: `experiments/E-0114/code/pscreen.py` (reuse `load_all`, `strict`, `comp`, `paired_bound`); new script `split_screen.py` in this experiment's code folder
- One-item command: `python experiments/<this E-id>/code/split_screen.py --bank experiments/E-0114/results --n-problems 1 --out experiments/<this E-id>/results/one_item.json`
- Expected fields: per problem and arm `accuracy_model`, `tokens_charged`, `f_assumed`, `validity_model`
- Question (one sentence): Under judge error rates from favourable to poor, is the model-predicted accuracy gain of a judged split over one uninterrupted attempt at matched tokens large enough for a held-out run of at most 400 problems to detect?

## Machine-readable predictions
No win or kill rows: this is a model-based screen and moves no claim status.
```predictions
- claim: C-0271
  metric: best_split_gain_ub95_points
  group: judged_split
  direction: above
  threshold: 7.0
  why: "Only a predicted gain above about 7 accuracy points could be detected with about 400 problems."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0271 (the model can guide the split) | Some allocation has a predicted gain above 7 points under the calibrated rates, so a held-out test is possible | No allocation reaches 7 points even at the 95% upper bound, so the model's choice cannot be tested at this budget |

- Rival mechanism: validity is fixed by the problem rather than varying between attempts. Then selection among completed proofs adds nothing and any gain comes only from completion. The screen reports both validity models on the same problems.
- Threshold basis: 2.80·0.5/√400 = 7.0 points. The spread 0.5 and the 400-problem size are planning assumptions; the run also reports the replayed spread and the required n.
- Actions: upper bound above 7 points → design the held-out matched-budget comparison with human grading; otherwise → do not run it, leave C-0272 untested, and take the thread to the gate for parking.

## Design
- Manipulated variable: number of attempts n in {1, 2, 3} and per-attempt cap b in {8k, 12k, 16k, 24k, 32k, 48k}.
- Data: rounds 0–3 of the E-0114 bank (30 problems × 4 attempts); the partial round 4 is excluded. A cap b is applied by truncating the stored attempt.
- Submission rule: one judge call per completed proof; uniform choice among accepted proofs; if none is accepted, the lowest-index completed proof; if none completed, a failure.
- Judge rates: (t, f) = (0.85, 0.10) from the 40 human-labelled proofs, plus f in {0.25, 0.50} with t = 0.85, plus a perfect selector (t = 1, f = 0) as a ceiling.
- Validity input: for completed proofs, q = (a − f)/(t − f) clipped to [0, 1], where a is the strict acceptance rate at that cap on the bank. For the perfect-selector ceiling q is the value inferred at the calibrated rates. Two versions: (A) independent across attempts, favourable to selection; (B) one validity draw shared by all completed proofs of a problem.
- Completion: taken per problem from the stored attempts, enumerating ordered tuples of distinct attempts.
- Cost: all generated tokens including truncated attempts, plus judge prompt and output tokens from `judge.jsonl`. Prompt tokens of generation are reported separately.
- Strongest simple baseline: one uninterrupted attempt, with its cap (mixing adjacent caps) set to the split's mean charged tokens. If the split costs more than ONE@48k, that allocation is marked "no cost overlap" and excluded.
- Controlled variables: model, effort, judge prompt and stored seeds are those of E-0114.
- Seeds / independent items: 30 problems; 1,000 problem-clustered bootstrap draws that recompute q in each draw.
- Size: the unit is a problem. This run only evaluates a model; its interval reflects 30 problems and not judge-rate uncertainty, which the f sweep covers.
- Selection: the best allocation is picked and evaluated on the same 30 problems, which is optimistic. This is acceptable for a screen whose only strong conclusion is a low upper bound.
- Known-answer test: with all attempts complete, p = 0.5, t = 0.8, f = 0.2, n = 2 gives S = 13/20 (= 0.65); n = 1 gives S = p; t = 1, f = 0, n = 2 gives S = 0.75 (tolerance 1e-6).

## Metrics
- Primary: the 95% upper bound of the best split-minus-uninterrupted gain (accuracy points) at (0.85, 0.10), validity version A.
- Secondary: the full (accuracy, mean tokens) table per arm with the cap frontier; oracle-minus-long and oracle-minus-selected differences; version B; the f sweep; replayed spread s_D and required n = (2.8·s_D/gain)²; true and false accepts with their denominators.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Known-answer test fails or inputs unreadable | Infeasible | none | D |
| Upper bound ≤ 7 points | The tested allocations offer no detectable gain at this budget, under these assumptions | none | A, then park |
| Upper bound > 7 and point estimate > 7 | A held-out test may be possible | none | D: matched-budget comparison, sized from s_D |
| Upper bound > 7, point estimate ≤ 7 | Imprecise | none | A: decide from the f sweep and required n |
| Gain exceeds 7 only at f = 0.10 | Depends on the unmeasured judge rate on own proofs | none | wait for E-0137 labels |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 h

## Pseudocode
```
run known-answer tests
load bank rounds 0-3 and judge reading 1
for draw in [point] + 1000 problem bootstraps:
  for (t, f), version, cap b: q = clip((accept_rate(b) - f) / (t - f), 0, 1)
  for n, b: accuracy, tokens = exact expectation over attempt tuples, verdicts, validity
  baseline = uninterrupted attempt interpolated to the same tokens
  record best gain
write per_unit.jsonl, metrics.json, trade-off table
```
