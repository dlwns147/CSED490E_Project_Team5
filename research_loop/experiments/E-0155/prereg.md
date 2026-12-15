# Preregistration — Joint-lateness abstention replay

**In plain words:** Three attempts solve each problem in parallel. We test whether cancelling them when none has finished by a checkpoint loses fewer correct answers than random cancellation that saves the same tokens. A win justifies a live pilot; a loss drops the rule.

- Type: poc (pilot tier; Part A; standard no-check setting)
- Target claims: C-0289
- Code change: small
- Depends on: none
- Actions: win → preregister a fresh live pilot on new problems with real cancellation, adding online DeepConf and ESC arms; kill → drop the joint-lateness gate and take thread T14 to a stop decision
- Retry because: none
- Rival mechanism: joint lateness marks long but solvable problems, so the gate loses at least as many correct answers per saved token as random cancellation (capture <= 0), on the same problems.
- Threshold basis: win needs a resolved advantage over random cancellation and over the measured frontier (lower bounds above 0). Kill is capture upper bound below 0.5: a gate removing less than half of random cancellation's loss is too weak to resolve or deploy at this size.
- Size: 170 problems, one triple each (seeds 151-153); the unit is the problem. Run only if n*mean(L) >= 12.25, so that for a lossless gate MDE/maximum effect = 2.8/sqrt(n*mean(L)) <= 0.8. Smaller true effects will likely be imprecise.
- Inputs: `host/rloop/experiments/E-0107/results/bank_attempts.jsonl`, `host/rloop/experiments/E-0107/results/replay.jsonl`, `host/rloop/experiments/E-0107/results/bank_http.jsonl`, `host/rloop/experiments/E-0107/results/bank_events.jsonl`, `host/rloop/experiments/E-0150/results/label_overrides.json`, `host/rloop/experiments/E-0150/code/e0150_abort.py`
- Start from: `host/rloop/experiments/E-0150/code/e0150_abort.py` (reuse loading, label overrides, token accounting, mixture hull and bootstrap; replace the abort rule with problem-level triples and plurality)
- One-item command: none (new script; smoke on 2 problems first)
- Expected fields: per problem: state of each attempt at t (submitted / terminal failure / running), gate flag, continuation and cancel answers and correctness, L, gain, saved generated tokens, input tokens
- Question (one sentence): does joint non-submission by three attempts select cancellations with less lost accuracy per saved token than random cancellation?

## Machine-readable predictions
```predictions
- claim: C-0289
  role: win
  metric: capture_ci_low
  group: joint_gate
  direction: above
  threshold: 0.0
  why: "The gate loses resolvably fewer correct answers per saved token than random cancellation."
  p: 0.18
- claim: C-0289
  role: win
  metric: adv_frontier_ci_low
  group: joint_gate
  direction: above
  threshold: 0.0
  why: "The gate lies above the measured fixed-cap and aggregation mixtures at matched tokens."
  p: 0.07
- claim: C-0289
  role: kill
  metric: capture_ci_high
  group: joint_gate
  direction: below
  threshold: 0.5
  why: "The gate removes less than half of random cancellation's loss."
  p: 0.3
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0289 | capture >= 0.8 | capture near 0 or negative |

## Design
- Manipulated variable: which unfinished attempts are cancelled at checkpoint t: the joint gate (all three running) or random problem-level cancellation of unfinished attempts, with probability p* matching expected saved generated tokens (computed in closed form, refit in each bootstrap replicate).
- Controlled variables: same logged attempts, same checkpoint, same plurality selector with ties to the lowest seed, same grader and E-0150 label overrides. Submissions and terminal-failure final answers obtained by t are kept; a cancelled unfinished attempt casts no vote. Answers are compared with the E-0107 grader's normaliser.
- Checkpoint rule (before any gate outcome is computed): L = continuation correct and cancel-all-unfinished wrong. Use t = 16,000 if sum(L) >= 12.25; else t = 12,000 under the same condition; else stop as infeasible and write no metrics.
- Strongest simple baseline: the mixture frontier of measured arms on the same records: plurality of 3 at caps 8k, 12k, 16k, 24k, 38k; one and two attempts at those caps (averaged over seed subsets); first-finished short-1@3; agreement stop (two matching submissions cancel the third). Online DeepConf and ESC are not included, a stated gap to close in any live pilot.
- Model / data: stored gpt-oss-120b Euler bank; replay is conditional on C-0167. These problems were inspected before, so a win is not confirmatory.
- Seeds / independent items: 170 problems.
- Preflight: confirm the logs separate submission from terminal failure and cover tokens of all requests and retries for all three attempts; if not, stop as infeasible.
- Known-answer / sanity test: (1) a planted gate firing only where L = 0 on running problems returns capture = 1; (2) the mean capture over 200 shuffled gate flags is within 0.1 of 0 among shuffles of token-equal weight, or, if savings differ, the mean token-matched advantage is within 0.5 points of 0.
- Evaluation check: audit grader, gold answer and specification on up to 20 problems where L or the gain is 1.

## Metrics
- Primary: capture = 1 - (sum(g*L)/sum(g*S)) / (sum(L)/sum(S)); adv_frontier = gate accuracy minus frontier accuracy at the same mean generated tokens. Paired problem bootstrap, 95% intervals.
- Secondary: gate frequency; residual tokens of gated and ungated problems; adv against random in accuracy points; gross lost-correct and gains per problem; results with input tokens charged; observed MDE; per-attempt loss, gain and saving at the 16k and 24k caps; finish reasons and failure kinds. No certification claim.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Both win rows, kill not met | pilot signal | stays hypothesized | fresh live pilot |
| Kill row met | gate too weak at this checkpoint | killed | stop decision for T14 |
| Beats random, not the frontier, or intervals wide | imprecise or not useful for deployment | none | A; no live pilot |
| Precision or provenance check fails | infeasible | none | A; stop decision for T14 |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 hours CPU

## Pseudocode
```
load attempts, replay states, usage; apply label overrides
check states and token provenance
for t in [16000, 12000]: compute L, S per problem; if sum(L) >= 12.25: break
else: infeasible
run known-answer tests
g = all three running at t
pstar = sum(g*S)/sum(S); capture, advantage over random
build frontier arms; adv_frontier at gate tokens
bootstrap problems (refit pstar and hull); audit sample; write metrics.json, per_unit.jsonl
```
