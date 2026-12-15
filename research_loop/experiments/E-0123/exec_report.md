# E-0123 exec report: prefix vs terminal confidence within problems (E-0107 Euler bank)

E-0123 re-analysed the logged E-0107 Euler bank (gpt-oss-120b, 170 problems x seeds 151-153 = 510 attempts, 38,000-token cap, no-check) on CPU only. All four sanity tests passed. Within-problem pair rates are imprecise: every adjusted interval is wider than the effect the decision needs, and none of the five prediction rows (two wins on stage and prefix confidence, one win on calls, two kills) is met.

## Question
Within a problem, does prefix confidence (first 2,048 generated tokens) separate correct from wrong attempts as well as terminal confidence, and which way do reminders (stage) and tool calls point?

## What was run
`code/e0123_modes.py` (reuses E-0115 grader and loader; new: logprob join, DeepConf confidence = mean of -(1/5) sum top-5 logprobs, pair construction, 10,000-resample problem-clustered bootstrap, seed 0, Bonferroni over 3 signals). `code/e0123_fig.py` draws the figure. Commands (repo root `host/rloop`, via `rloop job --exp E-0123 --gpus 0`, srun on cpu-max partitions, `POC_DATA=~/SJ/POSTECH/nlp_data`): `... e0123_modes.py experiments/E-0107/results experiments/E-0123/results/onecheck onecheck` (problem pe153) then the same without `onecheck`. 0 GPU-h (jobs.jsonl: 6.1 s and 20.6 s).
Definitions: stage = unsubmitted_messages (reminders); calls = attempt `calls`; rates are problem-weighted (pairs averaged within problem, then across problems), ties 0.5, r_stage uses only pairs with different reminder counts. Landmark pairs: both attempts have out_tokens >= 2048.

## Sanity
- Logprob join reproduces out_tokens for all 510 attempts (and the 10 random ones).
- ONE accuracy 50.98% (260/510), mean 10.30 thousand output tokens, U = 45.83, mean prefill 201.1 thousand tokens per attempt.
- Planted r_conf = 0.70 (landmark structure): interval covers in 99% of 200 sims; beta = 0: covers 0.5 in 98%.
- One-item check (pe153): all expected fields present.

## Results (analysis.json)
| Signal (set) | Rate | Adjusted 95% CI | Problems / pairs | Prediction |
|---|---|---|---|---|
| r_stage, fewer reminders (submitted_pairs) | 0.846 | [0.538, 1.000] | 13 / 16 differing pairs of 36 | win lo > 0.70: not met; kill hi < 0.60: not met |
| r_calls, more calls (submitted_pairs) | 0.4375 | [0.2375, 0.650] | 20 / 36 | win lo > 0.5: not met |
| r_conf_term (submitted_pairs, descriptive) | 0.650 | [0.425, 0.850] | 20 / 36 | - |
| r_conf_term (landmark_pairs) | 0.726 | [0.548, 0.871] | 31 / 62 | - |
| r_conf_prefix (landmark_pairs) | 0.419 | [0.274, 0.581] | 31 / 62 (93 attempts of 430 active at 2,048) | win lo > 0.60: not met; kill lo > 0.5: not met |
| r_conf_prefix (submitted and active pairs) | 0.444 | [0.222, 0.667] | 18 / 32 | - |
Precision (detectable effect = 2.80 x bootstrap SD vs decision effect): r_stage 0.283 vs 0.20; r_conf_prefix 0.182 vs 0.10; r_calls 0.237 vs 0.10 (decision effects taken as distance of the 0.70 / 0.60 / 0.60 planning rates from 0.5; calls 0.10 by analogy). All three imprecise.
Length-tertile matched: prefix 0.412 [0.176, 0.676] (17 problems); terminal (submitted) 0.792 [0.542, 0.958] (12 problems).
Numeric regrade: 1 attempt flips to correct; discordant-pair set changes 2 (submitted) and 2 (landmark), not more than 2.
Mean confidence (descriptive): terminal correct 10.95 vs wrong 9.43; prefix correct 7.91 vs wrong 7.19 (attempt level, not within problem).
Stage x finish x output kind table: results/analysis.json `table_stage_finish_kind` (e.g. stage 4, finish stop: 124 attempts, 0 correct; stage 0: 76 attempts, 71 correct).
Baselines quoted from the prereg, not recomputed here: RESTART 54.12% / 14.2 thousand tokens (E-0115). Trigger fire rate and Delta U were not computed (no trigger defined in the prereg design).

## Audit fix (round 0)
The first run averaged all stored logprobs per token. Raw token lists have 6 entries for 58,320 of 5,252,168 tokens (the chosen token appended) and fewer than 5 for 11,031 tokens (0.21%). Confidence now uses the five largest finite values per token (all available values for the 11,031 short lists, a deviation since 5 do not exist). Known-answer fixtures (six-entry, unsorted, two-token, four-entry) pass. Everything confidence-derived was regenerated; the figure was redrawn. All pair rates and intervals are unchanged to three decimals (r_conf_prefix landmark 0.419 [0.274, 0.581]); only the attempt-level mean confidences moved in the second decimal. Sanity values in the first sanity section are from the rerun.

## Deviations
- Tokens with fewer than 5 stored logprobs (0.21%) use all available entries.
- Interval-based precision uses decision effects set by me (0.20 / 0.10 / 0.10); the prereg gives only the 0.60 planning rate.
- r_calls "decision effect" has no prereg value; 0.10 assumed.
- Tertile-matched and extra pair sets (submitted_active_pairs) are additional descriptive cuts.
- Planted-label sims use 1,500 bootstrap resamples (not 10,000) for speed.
- The signal window concatenates generated tokens of all requests (all in solver try 0).

Files: results/analysis.json, rows.jsonl (per attempt), metrics.json, figures/pair_rates.png, onecheck/, logs_txt/, jobs.jsonl.
