# Preregistration — Prefix vs terminal confidence within problems on the E-0107 Euler bank (exploratory)

- Type: discriminative pilot (CPU only; no status changes)
- Target claims: C-0053, C-0207; informs C-0100
- Code change: small (new analysis script reusing the E-0107 grader and the E-0115 problem-clustered bootstrap)
- Depends on: none
- Decision this informs: whether a confidence-triggered restart deserves a fresh-generation test against RESTART, or whether confidence evidence should be dropped. A pair rate of at least 0.60 is the planning assumption for a decision-relevant effect.
- Inputs (executor confirms the raw logs, symlinked into nlp_data, are readable):
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_attempts.jsonl` (510 attempts)
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_events.jsonl`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_logprobs.jsonl`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/detok.jsonl`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/code/e0107_bank.py`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0115/code/e0115_restartk.py`
- Start from: `E-0117/code/e0117_printfb.py` (bank load, event join) plus the `e0115_restartk.py` bootstrap. New: logprob join, tail and prefix confidence, pair construction.
- One-item command: `python <engine-assigned experiment dir>/code/e0xxx_modes.py ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results <new results dir> onecheck` (problem pe153)
- Expected fields: per attempt `key`, `submitted`, `correct`, `correct_numeric`, `calls`, `stage`, `conf_term`, `conf_prefix2048`, `active_at_2048`, `out_tokens`, `prefill_tokens`, `finish`.
- Question: Within a problem, does prefix confidence (first 2,048 tokens, all attempts still active) separate right from wrong attempts as well as terminal confidence does, and which direction do calls and reminders point?

## Machine-readable predictions
```predictions
- claim: C-0207
  role: win
  metric: r_stage_lo_adj
  group: submitted_pairs
  direction: above
  threshold: 0.70
  why: "the fewer-reminder rate is at least 0.70 as the late-struggle model assumes"
- claim: C-0207
  role: win
  metric: r_conf_prefix_lo_adj
  group: landmark_pairs
  direction: above
  threshold: 0.60
  why: "prefix confidence identifies the correct member with rate at least 0.60, so a confidence trigger has a usable early signal"
- claim: C-0207
  role: kill
  metric: r_stage_hi_adj
  group: submitted_pairs
  direction: below
  threshold: 0.60
  why: "the planning assumption of a fewer-reminder rate of at least 0.70 is contradicted"
- claim: C-0053
  role: win
  metric: r_calls_lo_adj
  group: submitted_pairs
  direction: above
  threshold: 0.5
  why: "more tool calls identify the correct member, as the shortcut mode predicts (confidence below 0.5 must also hold)"
- claim: C-0053
  role: kill
  metric: r_conf_prefix_lo_adj
  group: landmark_pairs
  direction: above
  threshold: 0.5
  why: "higher prefix confidence marks the correct member, so confidence is not anti-informative"
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Alternative reading |
|---|---|---|
| C-0053 shortcut | r_calls > 0.5 and r_conf < 0.5 (both required) | Either fails |
| C-0207 late struggle | r_stage ≥ 0.70, r_conf ≥ 0.60, r_calls ≤ 0.45, each tested separately | Any restriction missed |
| Terminal-only confidence | Terminal r_conf informative, prefix r_conf interval covers 0.5 | Prefix r_conf precisely above 0.5 |
| Difficulty only | All intervals cover 0.5 | Reported as imprecise, not as a null |
| Length/context artifact | r_conf falls to about 0.5 after matching on output-token tertile | r_conf unchanged |
| Grader artifact | Numeric regrade flips more than 2 discordant pairs | 2 or fewer flip |

## Design
- **Observational.** Contrast: signals of right vs wrong attempts within a problem. Controlled: problem, model, runner, 38,000-token cap.
- **Pair sets.** (a) `submitted_pairs`: both submitted, one correct and one wrong; used for reminders, calls and terminal confidence (descriptive). (b) `landmark_pairs`: one correct and one wrong attempt, both still active at 2,048 generated tokens, regardless of later submission; used for prefix confidence. Report how many attempts and problems survive each set.
- **Signals frozen before labels are read.** `conf_prefix2048` = DeepConf token confidence −(1/5)Σ_top5 log p averaged over the first 2,048 generated tokens; `conf_term` = same over the last min(2,048, n) tokens before submission; `calls`; `stage` = reminders before submission.
- **Weighting.** Problem-weighted, ties count 0.5, r_stage uses only pairs with differing reminder counts (count reported).
- **Precision first.** The executor computes endpoint-specific clustered precision on the actual eligible sets, with Bonferroni across the three signals, and compares each detectable effect (≈ 2.80 × bootstrap standard deviation) with the decision-relevant effect. If a detectable effect exceeds it, that endpoint is exploratory only and is reported as imprecise. The within-problem permutation describes precision under no association; it is not outcome-free.
- **Sanity tests.** (a) Planted labels with β set so r_conf = 0.70 are recovered inside the interval in at least 90% of 200 simulations; (b) β = 0 covers 0.5 in at least 90%; (c) logprob join reproduces `out_tokens` for 10 random attempts; (d) ONE accuracy reproduces 50.98%.
- **Baselines.** Descriptive accuracy and U for ONE (50.98%, 10.3 thousand tokens) and RESTART (54.12%, 14.2 thousand tokens), from E-0115, with input tokens reported separately.

## Metrics
- **Primary:** r_stage, r_conf_prefix, r_calls with Bonferroni-adjusted problem-clustered intervals (10,000 resamples); terminal r_conf as descriptive comparison.
- **Secondary:** length-tertile-matched r_conf; numeric-regrade flips; stage × finish × output-kind table (rule 13); the trigger fire rate and, if both are measured, ΔU = 100·E[F(Y_R − Y_C)] − 0.5·E[F(K_R − K_C)] as a descriptive sketch only.

## Decision rule (outcome → next action)
All outcomes are exploratory; no status changes.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Detectable effect too large for a decision endpoint | Imprecise | None | P: add a fully logged MathConstruct or OR bank |
| Prefix r_conf lower bound ≥ 0.60 and r_stage lower bound ≥ 0.70 | Direction and magnitude support late struggle with an early signal | None | P: fresh-generation PoC of a confidence-triggered restart vs RESTART and online DeepConf, input tokens charged |
| Prefix r_conf interval covers 0.5 while terminal r_conf is informative | Terminal-only confidence | None | P: drop confidence triggers on Euler |
| r_calls above 0.5 and r_conf below 0.5 (both precisely) | Shortcut direction on both signals | None | P: drop confidence triggers; DeepConf rival weak there |
| Otherwise | Mixed or imprecise | None | A |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 h CPU

## Pseudocode
```
A = load(bank_attempts); E = events_by_key; LP = logprobs_by_key
assert ONE accuracy == 0.5098; check 10 joins vs out_tokens
for a in A: stage, calls from E; conf_prefix2048 and conf_term from LP[a]; active_at_2048 = out_tokens >= 2048
submitted_pairs, landmark_pairs = within-problem pairs with one correct, one wrong
rates = problem_weighted_rate(pairs, signal, ties=0.5)
CI = cluster_bootstrap(problems, 10000), Bonferroni 3
precision = endpoint-specific detectable effect vs decision effect
write metrics.json {group, r_*_lo_adj, r_*_hi_adj, n_problems, n_pairs, n_active_at_2048}
```
