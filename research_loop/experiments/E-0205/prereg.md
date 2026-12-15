# Preregistration — Screened plurality vs plain plurality and the first-survivor frontier (E-0177 draw replay)

**In plain words:** Qwen3-4B already wrote many Lean translations of each synthetic bipartite-graph theorem. We replay those stored draws under three selection rules: plain plurality, plurality after dropping translations refuted by a small-graph counterexample, and the first survivor. The result tells builders whether a seconds-scale counterexample filter before voting beats both plain voting and the cheaper first-survivor rule.

- Type: discriminative
- Target claims: C-0355, C-0364
- Code change: small
- Depends on: none
- Actions: win → ticket the C-0356 stopping replay on the same draws and recommend screened voting; kill → submit the first survivor, drop voting for this family and C-0356.
- Retry because: E-0186 ended in an environment failure and was never read; this run fixes its inputs (the E-0177 draw bank, not E-0170's 64 theorems), adds the matched-token frontier and moves the precision gate onto development clusters.
- Rival mechanism: wrong meanings rarely repeat, so plain plurality is already faithful and screening adds about 0, with the first survivor equal to screened plurality. The tested mechanism predicts gains only on theorems where the leading plain-plurality class is wrong and refutable.
- Threshold basis: 5 points is the smallest gain that would make a builder add voting over the first survivor. The gate is 2.80·s_D/√n_eval ≤ 0.05, with s_D from development clusters.
- Size: 111 theorems in 31 clusters; 8 clusters (hash order) are development, the rest (about 80 theorems) are evaluation. Each contrast needs its own s_D (80% upper bound) on development; a failed gate means "imprecise", never a verdict.
- Units per arm: 75
- Inputs: E-0177/results/{answer_time_classes.json, processed_stage1.json, per_theorem.json}, ~/SJ/POSTECH/nlp_data/rloop_raw/E-0177/s1_0of4.jsonl … s1_3of4.jsonl (the raw shards are symlinks into nlp_data/rloop_raw/E-0177/, to be opened and counted in stage 0), E-0170/code/ (wit.py, fl.py, analyze.py)
- Start from: E-0170 code (witness search, guards, analyze.py) plus E-0177 analyze177.py (classes); add the replay at caps 1–32.
- One-item command: none (stage 0 runs one theorem end to end first)
- Expected fields: per theorem and arm: chosen draw, class, vetoed draws, faithful flag, charged tokens, CPU seconds.
- Question: Does screened plurality at eight draws beat plain plurality and the matched-token first-survivor frontier by at least 5 points?

```predictions
- claim: C-0355
  role: win
  metric: gain_vs_plain_point
  group: screened_plurality
  direction: above
  threshold: 0.05
  why: "At least 5 points over plain 8-draw plurality on the same draws."
  p: 0.35
- claim: C-0355
  role: win
  metric: gain_vs_plain_lcb
  group: screened_plurality
  direction: above
  threshold: 0.0
  why: "The cluster-bootstrap 95% lower bound excludes no gain."
  p: 0.3
- claim: C-0355
  role: kill
  metric: gain_vs_plain_ucb
  group: screened_plurality
  direction: below
  threshold: 0.05
  why: "The upper bound excludes a 5-point gain, so screening adds nothing worth its cost."
  p: 0.4
- claim: C-0364
  role: win
  metric: gain_vs_frontier_lcb
  group: screened_plurality
  direction: above
  threshold: 0.0
  why: "Voting beats the best first-survivor mixture at the same charged tokens, bounds recomputed in each replicate."
  p: 0.12
- claim: C-0364
  role: kill
  metric: gain_vs_frontier_ucb
  group: screened_plurality
  direction: below
  threshold: 0.05
  why: "The first-survivor frontier already matches voting within 5 points."
  p: 0.6
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0355 screening helps voting | gain ≥ +0.05 over plain, LCB > 0 | UCB < +0.05 |
| C-0364 voting beats first survivor | LCB > 0 against the frontier | UCB < +0.05 |

## Design
- Manipulated: selection rule on identical draws (plain plurality, screened plurality, first survivor at caps 1–32, and their matched-token upper-hull mixtures with the zero-token policy).
- Controlled: classes, ties (earliest draw), guard failures (never a survivor), and no-survivor fallback (plain choice; first survivor falls back to the earliest guard-valid draw). 200 random 8-draw subsets per theorem; token charge is all generated tokens of the draws consumed.
- Witnesses: one frozen 5-CPU-second candidate-only search per draw, no retries, validated by an independent finite evaluator.
- Grade: the E-0188 exact comparator, with changed selections audited blind to arm; unresolved grades go in the unfavourable direction for the lower bound and the favourable direction for the upper bound.
- Sanity: a planted wrong class that is refutable must flip plain plurality and not the screened rule.

## Metrics
- Primary: gain_vs_plain, gain_vs_frontier (point, lower and upper bounds).
- Secondary: charged tokens and CPU seconds per arm, share of theorems where the lead class is wrong and refuted.

## Decision rule
| Outcome | Interpretation | Status | Next |
|---|---|---|---|
| both wins met | screened voting is worth it | C-0355, C-0364 promote | C-0356 stopping replay |
| plain win met, frontier kill met | screening helps voting but the first survivor matches it | C-0355 supported, C-0364 killed | use first survivor |
| plain kill met | screening adds nothing | C-0355 killed | stop voting |
| development gate fails | imprecise | unchanged | more clusters |

## Budget
- Max GPU-hours: 0 (CPU only, about 6 CPU-hours). Max wall-clock: 4 hours.

## Pseudocode
```
build units and dev/eval cluster split; run witness search per draw
for subset, theorem: apply each rule; charge tokens; look up faithful label
bootstrap clusters; recompute frontier hull each replicate
```
