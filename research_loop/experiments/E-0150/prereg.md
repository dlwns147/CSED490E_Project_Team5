# Preregistration — abort-only stopping by correct answers per remaining token (Euler replay)

- Type: poc
- Target claims: C-0273
- Code change: small
- Depends on: none
- Inputs: host/rloop/experiments/E-0107/results/bank_attempts.jsonl, host/rloop/experiments/E-0107/results/bank_http.jsonl, host/rloop/experiments/E-0107/results/bank_events.jsonl, host/rloop/experiments/E-0107/results/replay.jsonl, host/rloop/experiments/E-0107/code/e0107_bank.py, host/rloop/experiments/E-0107/code/e0107_analyze.py, poc/e0103_core.py
- Start from: `host/rloop/experiments/E-0107/code/e0107_analyze.py` (loading and problem-clustered bootstrap); add per-request reminder state and the abort policies
- One-item command: none (the new script must first run on one problem)
- Size: 119 evaluation problems are the independent units; the 3 seeds of a problem form one cluster. The paired problem-bootstrap CI half-width is 2.80·s_D/√119, which is at most 2.0 points only if the per-problem SD of the rule-minus-rival difference is at most about 7.8 points. The power gate checks this on the 51 development problems before evaluation. The 2-point threshold is resolved only when the gate passes; otherwise the result is reported as imprecise.
- Expected fields: per attempt and checkpoint: running flag, reminder flag, correct and tokens under full and capped runs
- Question: does a reminder-based abort rule beat random abortion and fixed-cap mixtures at matched tokens on held-out Euler problems?

## Machine-readable predictions
Accuracy is a fraction. `*_ci_low` / `*_ci_high` are the paired 95% problem-bootstrap bounds of (rule minus rival) accuracy at matched generated tokens.
```predictions
- {claim: C-0273, role: win, metric: diff_frontier, group: abort_rule, direction: above, threshold: 0.02, p: 0.12, why: "at least 2 points above the fixed-cap mixtures"}
- {claim: C-0273, role: win, metric: diff_frontier_ci_low, group: abort_rule, direction: above, threshold: 0.0, p: 0.10, why: "the gain over caps is resolved"}
- {claim: C-0273, role: win, metric: diff_random_ci_low, group: abort_rule, direction: above, threshold: 0.0, p: 0.18, why: "the feature carries the ordering"}
- {claim: C-0273, role: win, metric: loss_test_p, group: abort_rule, direction: below, threshold: 0.05, p: 0.15, why: "lost-correct rate certified below 5%"}
- {claim: C-0273, role: win, metric: diff_frontier_with_prefill, group: abort_rule, direction: above, threshold: 0.0, p: 0.15, why: "the gain survives charging input tokens"}
- {claim: C-0273, role: kill, metric: diff_random_ci_high, group: abort_rule, direction: below, threshold: 0.02, p: 0.35, why: "a useful ordering is ruled out"}
- {claim: C-0273, role: kill, metric: diff_frontier_ci_high, group: abort_rule, direction: below, threshold: 0.02, p: 0.50, why: "fixed caps remain the default"}
```

## Hypotheses and predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0273 | q/r differs by reminder state; the rule beats both rivals | q/r is about equal (matches random), or caps do as well |

- Rival mechanism: elapsed tokens alone carry the information. It predicts no difference from random abortion at the same checkpoint and no gain over caps.
- Threshold basis: 2 points is the project's non-inferiority scale (CHARTER-era contrasts). E-0107's cut-and-restart contrast had a minimum detectable effect of 1.67 points at 170 problems and 3 seeds; scaled to 119 problems this is about 2.0. That is a proxy from a different contrast, hence the gate below.
- Actions: win → replicate on a fresh eligible low-finish panel with live cancellation; kill → keep fixed caps and do not pursue this feature.

## Design
- Split: by a fixed hash of problem id, 51 development and 119 evaluation problems; all seeds of a problem stay together.
- Manipulated variable: which running attempts are cancelled at checkpoint t (generated tokens).
- Feature: whether a reminder had been issued before t. Nothing observed after t is used.
- Frozen on development problems: t in {8k, 12k, 16k}; the group with lower q/r; its abort probability. Choose the largest development saving with lost-correct rate at most 2% per attempt. Aborted attempts score incorrect.
- Replay: an abort at t is the stored hard-cap-t state for that attempt; others keep the full 38k run. Label results "conditional on C-0167" (the claim that capped replay matches a direct capped run).
- Strongest simple baseline: upper hull of fixed caps {8k, 12k, 16k, 24k, 38k}, the abstain-all point, restart-on-no-submission (RESTART), and their randomized mixtures; hull members chosen on development problems. Mechanism control: random abortion at t with the same expected saving.
- Tokens: all generated tokens; a second analysis adds prefill (input) tokens.
- Size and items: 119 problems × 3 seeds. The loss test uses seed 151 only (one attempt per problem), with a frozen random draw; at 119 problems it passes only with at most 1 loss.
- Power gate: estimate the paired per-problem SD s_D on development problems and compute 2.80·s_D/√119 before touching evaluation results. Above 2.0 points, report "imprecise: not run to a verdict" and stop. Also stop as infeasible if no policy with positive saving exists.
- Evaluation first: audit extraction, gold answer and problem specification on every lost-correct event and a random sample of 20 other disagreements.
- Known-answer test: with a planted feature that marks only eventually-wrong running attempts, the rule must show zero loss and a positive saving; with a shuffled feature, its difference from random abortion must have an interval containing 0 (average over 200 shuffles within 0.005).

## Metrics
- Primary: accuracy difference at matched generated tokens against each rival.
- Secondary: accuracy and tokens per arm, q and r per feature value and checkpoint, finish reasons, losses, prefill-inclusive points.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| All win rows met | certified gain on Euler only | stays hypothesized until audit and replication | A, then low-finish panel |
| A kill row met | feature or rule adds nothing useful | refuted for this feature and checkpoint grid | A |
| Frontier gain but loss test fails | possible effect, no deployment certificate | unchanged | A: size a larger panel |
| Gate fails or wide intervals | imprecise | unchanged | A |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 4 h CPU

## Pseudocode
```
rows = per-request cumulative tokens and reminder state; join replay
dev: for t: q[x], r[x] among running; pick t, group, abort probability; hull
gate on s_D
eval: arms; bootstrap problems (20,000); exact binomial test; audit
```
