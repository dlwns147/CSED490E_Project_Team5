# Preregistration — Joint-lateness gate against the restart-to-voting frontier

**In plain words:** Three attempts solve each problem, and we cancel all of them if none has finished by a checkpoint. We test whether this can beat simply mixing two cheaper-to-run baselines: "retry only after a non-submission" and "vote over three attempts". If it cannot, the rule is not worth running live.

- Type: poc (pilot tier; Part A; standard no-check setting)
- Target claims: C-0289
- Code change: small
- Depends on: none
- Actions: win → measure progressive-hint prompting (PHP) on the same stored base attempts before any live pilot; kill → record C-0289 as killed, design no further cancel gate on three-way voting unless the hindsight ceiling leaves at least 2 points, and take thread T14 to a stop decision
- Retry because: E-0155 stopped before any gate outcome, on a precision gate built for the capture statistic, and its frontier omitted the restart baseline. The new primary contrast (gate against a restart-to-voting chord) includes that baseline, does not need 12.25 loss problems, and directly decides whether to run the rule. This is the second and last run of the idea.
- Rival mechanism: C-0289 says joint lateness picks triples whose cancellation loses less accuracy per saved token than the vote buys over restart (gate minus chord > 0). The rival says those triples save too few tokens, and include long but solvable problems, so on the same 170 problems gate minus chord is zero or negative.
- Threshold basis: 2 accuracy points is the smallest effect of interest used in E-0107 and in the E-0150 kill. The win rows require a resolved positive advantage. Noise is given under Size.
- Size: 170 problems, one triple each (seeds 151–153); the unit is the problem. With k gated losses the loss part of the standard error is about 0.59·sqrt(k) points. The slope s adds about 0.5 points if a3 − aR has a standard error near 2.3 points and the gate saves about a fifth of T3 − TR (both assumed, not measured). At k = 2 the standard error is about 1.0 point and MDE (2.80 × SE) about 2.8 points. The expected distance from the 2-point margin is about 2.7 points, so power is near 80%. A positive effect is bounded near 1 point and is unlikely to be resolved.
- Inputs: `host/rloop/experiments/E-0107/results/bank_attempts.jsonl`, `host/rloop/experiments/E-0107/results/replay.jsonl`, `host/rloop/experiments/E-0107/results/bank_http.jsonl`, `host/rloop/experiments/E-0107/results/bank_logprobs.jsonl`, `host/rloop/experiments/E-0107/results/analysis.json`, `host/rloop/experiments/E-0150/results/label_overrides.json`, `host/rloop/experiments/E-0155/code/e0155_joint.py`, `host/rloop/experiments/E-0155/results/analysis.json`, `poc/run_compute.py`, `~/SJ/POSTECH/nlp_data/compute/euler_dev.json`, `~/SJ/POSTECH/nlp_data/compute/euler_test.json`
- Start from: `host/rloop/experiments/E-0155/code/e0155_joint.py`. Remove the precision-gate exit; add the RESTART, ASC-2 (two-sample adaptive self-consistency) and first-submitted arms, the chord, the ceiling, and a frontier that may always use a cheaper arm.
- One-item command: `python host/rloop/experiments/E-0155/code/e0155_joint.py host/rloop/experiments/E-0107/results host/rloop/experiments/E-0150/results /tmp/e0155_smoke --smoke 2`
- Expected fields: from that command, `analysis.json` with `sum_L_by_t`, `preflight` and `diag`. From the new script, per problem and checkpoint: gate flag, L, G, S, input tokens saved, vote and restart correctness and tokens.
- Question (one sentence): is the joint gate's accuracy above that of a token-matched randomisation between RESTART and three-attempt plurality?

## Machine-readable predictions
```predictions
- claim: C-0289
  role: kill
  metric: d_chord_ci_high
  group: joint_gate
  direction: below
  threshold: 0.02
  why: "At both checkpoints the gate cannot be 2 points above even the weakest relevant baseline mixture."
  p: 0.92
- claim: C-0289
  role: win
  metric: d_chord_ci_low
  group: joint_gate
  direction: above
  threshold: 0.0
  why: "At both checkpoints the gate is resolvably above the restart-to-voting chord."
  p: 0.03
- claim: C-0289
  role: win
  metric: d_front_ci_low
  group: joint_gate
  direction: above
  threshold: 0.0
  why: "At both checkpoints the gate is resolvably above the full measured frontier."
  p: 0.01
- claim: C-0289
  metric: capture_ci_high
  group: joint_gate
  direction: below
  threshold: 0.5
  why: "The originally registered capture falsifier, shown but not used for the verdict because losses are sparse."
  p: 0.25
- claim: C-0289
  metric: ceiling_ci_high
  group: oracle
  direction: below
  threshold: 0.02
  why: "No problem-level cancel-all-unfinished gate at 8k, 12k or 16k could be 2 points above the chord."
  p: 0.15
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0289 (joint-lateness abstention) | gate minus chord > 0 and gate above the full frontier | gate minus chord ≤ 0, or its upper bound below 2 points |

## Design
- Manipulated variable: whether all three attempts are cancelled when all are still running at checkpoint t (16,000 and 12,000 tokens; 8,000 for the ceiling only). A cancelled problem counts as unanswered.
- Controlled variables: same stored attempts, plurality with ties to the lowest seed, the E-0107 answer normaliser, E-0150 label override, generated-token accounting. The bootstrap resamples problems (20,000 replicates) and refits s and the frontier each time.
- Definitions: a3, T3 = plurality of three at the 38k cap. aR, TR = E-0107 termination-triggered RESTART averaged over all ordered seed pairs. s = (a3 − aR)/(T3 − TR). d_chord = mean[g·(s·S − L + G)]. ceiling = mean[max(0, s·S − L + G)] over problem-level cancel-all-unfinished choices.
- Two checkpoints: `d_*_ci_high` is the larger of the two upper bounds and `d_*_ci_low` the smaller of the two lower bounds, so neither verdict depends on choosing a checkpoint. `ceiling_ci_high` is the largest upper bound over the three checkpoints. `capture_ci_high` is the larger over the two gate checkpoints.
- Strongest simple baseline: for `d_front`, the best arm or two-arm mixture costing no more than the gate on average. Arms: no answer; one, two and three attempts at caps 8k–38k; RESTART; ASC-2; first-submitted of three (arXiv:2505.17813); agreement stop.
- Stated gaps: PHP, online DeepConf, early-exit and budget-forcing arms are not measured on this bank. Adding arms can only raise the frontier, so a kill is unaffected and a win is not final. Report P03's PHP point only as unpaired context.
- Model / data: stored gpt-oss-120b Project Euler bank from E-0107. Capped arms are conditional on C-0167 (the assumption that truncating a stored attempt equals running it with that cap). The problems have been inspected before.
- Seeds / independent items: 170 problems, seeds 151–153.
- Known-answer / sanity tests (all must pass):
  1. With stored labels (no override), one attempt gives accuracy 0.5098 at 10.298 ktok and RESTART 0.5392 at 14.173 ktok (tolerance 0.0005 and 0.005 ktok).
  2. With the override, sum(L) for cancel-all-unfinished is 7 at 16k and 11 at 12k.
  3. d_chord equals gate accuracy minus the directly interpolated chord, within 1e-6, for the joint gate and three random flag vectors. The gate's token cost lies between TR and T3.
  4. Planted frontier: arms (14k, 0.50) and (30k, 0.56) with a point at (27k, 0.56) give d = 0.56 − (0.50 + (13/16)·0.06) = 0.01125 exactly (tolerance 1e-6); arms (14k, 0.56) and (30k, 0.54) give a frontier of 0.56 at 27k (tolerance 0.005).
  5. The ceiling is at least d_chord of the joint gate and at least 0.
- Evaluation check: audit grader, gold answer and specification on up to 20 problems where the gate loses an answer or the vote and RESTART disagree.

## Metrics
- Primary (fraction units): `d_chord` and `d_front` for the joint gate, with paired 95% intervals.
- Secondary: a3, T3, s and the accuracy–token point of every arm; gate frequency, losses and tokens saved; capture; ceiling; the same contrasts with input tokens charged; break-even token price range against each arm; finish reasons, failure kinds and logprob summaries of gated attempts.
- `per_unit.jsonl`: one value per problem per metric (no selection/evaluation split).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Kill row met, ceiling upper bound < 0.02 | No cancel gate of this class is worth building | C-0289 killed | A; stop T14's cancellation line |
| Kill row met, ceiling upper bound ≥ 0.02 or imprecise | The joint-lateness signal fails; the class is not closed | C-0289 killed (even if its advantage is positive but under 2 points) | A; stop unless a different signal has a predicted loss per token below s |
| Both win rows met, kill not met | Pilot signal only | stays hypothesized | A; PHP on the same bank |
| Neither | Imprecise | none; park after this second run | A; stop decision |
| A known-answer test fails | Infeasible | none | A; park |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 hours CPU

## Pseudocode
```
load bank, replay states, request usage, logprobs
check KA1 on stored labels; apply override; check KA2
build per-problem arms, including RESTART over all ordered pairs
for t in [8000, 12000, 16000]:
    cancel outcome = plurality of attempts finished by t (none finished -> wrong)
    L, G, S per problem; g = all three running at t
    s from (a3, T3, aR, TR); d_chord; ceiling; capture; d_front
run KA3-KA5
bootstrap problems (refit s and frontier); combine checkpoints as defined
audit sample; write metrics.json, per_unit.jsonl, analysis.json
```
