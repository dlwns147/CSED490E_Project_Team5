# E-0113 exec report — First-reminder restart admission screen

E-0113 replays the existing E-0107 Euler bank (170 problems x 3 logged gpt-oss-120b attempts, seeds 151-153; no model calls) under five fixed stopping policies. Stopping at the first unsubmitted final message and buying a fresh attempt (reminder_restart) has a lower fully charged utility than termination-triggered RESTART: -38.6 U, 95% bootstrap interval [-49.8, -28.3]. The win prediction (> +2 U) fails and the kill prediction (< 0 U) holds. All 9 fixtures, the 10-attempt dry run and the reconstruction cross-checks passed.

## Question
Does aborting at the first submission reminder save enough tokens, without losing accuracy, to beat RESTART by more than 2 utility units under full token charging?

## What was run
- `code/e0113_screen.py` (new; independent of `e0107_analyze.py`). It reads E-0107's `bank_attempts.jsonl`, `bank_http.jsonl`, `bank_events.jsonl` and `detok.jsonl`; source sha256 and the fold assignment are in `results/manifest.json`. It rebuilds each attempt's request sequence and finds the first completed final-channel message without a submission (the reminder boundary). That boundary is checked against the logged reminder tokenize event. It also records the prefix cost (prompt + completion tokens of the requests up to the boundary) and the prefix fallback text, using tir_submit's end rule on the prefix only. Fallback text is graded with the original Euler grader.
- Arms: one, restart, reminder_restart, length_restart, reminder_replace (as frozen in the prereg). Estimator: 6 ordered distinct pairs per problem, problems weighted equally. Bootstrap: 2,000 problem resamples (seed 0). The length threshold q is refitted inside every resample on 5 folds (sorted ids, cyclic), label-free, by matching purchase rate; ties go to the larger q.
- `code/e0113_fig.py`: accuracy-cost figure.
- Commands (from `host/rloop`; each one went through `rloop job --exp E-0113 --gpus 0 -- srun -J nlp_e0113_<x> -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=16G ~/venvs/bfcl/bin/python`):
  `experiments/E-0113/code/e0113_screen.py experiments/E-0113/results {fixtures|dry|full}`, then the figure script with the geo venv.
- Environment: Slurm CPU nodes; bfcl venv (numpy, poc graders); 0 GPU-h. Measured CPU wall time 0.98 + 4.38 + 22.69 s plus the figure job (`results/jobs.jsonl`).

## Sanity / known-answer
- `results/fixtures.json`: all 9 pass: abort before the reminder request; a later correct submission is unavailable to the aborted arm; a never-submitting first attempt is charged a second attempt under both policies; an empty second answer falls back to the prefix only; submission wins over length at the same boundary; failed requests are counted and excluded; the cost identity C_method - C_restart = H*(S1*K2 - tail) holds; a planted +3.000 U is recovered; bootstrap copies stay in one fold.
- `results/dry_recon_checks.json` (10 deterministic attempts) and `results/recon_checks.json` (all 510): 0 mismatches against the bank on submitted flag, output tokens, prefill tokens or regrade, and 0 boundaries without a logged reminder. There were 0 failed requests and 0 whole-solver retries. 434 of 510 attempts reach the boundary; 309 of those later submitted.

## Results (`results/analysis.json`; 170 problems, 3 seeds, 1,020 ordered pairs)
| arm | accuracy | input tok | output tok | U_all | U_gen | purchase rate |
|---|---|---|---|---|---|---|
| one | 0.5098 | 201,081 | 10,298 | -54.71 | 45.83 | 0 |
| restart (baseline) | 0.5392 | 282,772 | 14,173 | -94.55 | 46.83 | 0.245 |
| reminder_restart | 0.5127 | 349,545 | 19,339 | -133.17 | 41.60 | 0.851 |
| length_restart | 0.5098 | 203,542 | 12,880 | -57.23 | 44.54 | 0.849 |
| reminder_replace (descriptive) | 0.5412 | 398,992 | 20,221 | -155.49 | 44.01 | 0.851 |

| contrast (reminder_restart minus ...) | point | 95% CI | prediction |
|---|---|---|---|
| U_all vs restart | -38.62 U | [-49.84, -28.30] | win > +2.0: not met; kill < 0: met |
| accuracy vs restart | -2.65 pp | [-4.12, -1.27] | |
| total tokens vs restart | +71,939 | [+52,144, +94,071] | |
| U_gen vs restart (sensitivity) | -5.23 U | [-6.82, -3.79] | |
| U_all vs length_restart | -75.94 U | [-91.11, -61.46] | |
| U_all vs one | -78.46 U | [-93.76, -64.22] | |

- s_D = 71.48 U, so MDE_U = 2.80 x 71.48 / sqrt(170) = 15.35 U.
- Length q by fold: 1,825-2,141 generated tokens; purchase-rate mismatch on training problems is at most 0.0025.
- Pairs stopped at the boundary: 868. Mean saved tail: 59,143 tokens. Mean extra acquisition per stopped pair (second-attempt tokens restart would not have bought; 0 when the first attempt never submits): 143,680 tokens.
- Against restart: 34 rescues and 61 harms over 1,020 pairs.
- Fallback sources are in analysis.json. Under reminder_restart: a2_sub 618, a2_last 248, a1_sub 152, a1_last 2.
- The ONE-RESTART chord is not reported, because reminder_restart's cost lies outside [ONE, RESTART].
- Active-parameter-token proxy (5.1 B active x mean tokens; B-param x ktok): one 1,078; restart 1,514; reminder_restart 1,881; length 1,104.
- Finish reasons in the bank: 385 submitted, 124 stop (4th unsubmitted message), 1 length. Top-5 logprobs are logged in E-0107's `bank_logprobs.jsonl` but are not used by these policies.
- Historical bank generation (not policy cost): 102.6 M input and 5.25 M output tokens. This ticket: CPU only.

## Audit round 0 repair (pe776 exponent sign)
The audit found that the strict grade rejected a '+' exponent sign that the pe776 statement does not forbid. Corrected grading now accepts `e+NN` as `eNN`. It applies to every graded text: full-attempt finals and all boundary and length prefixes. The switch is `E0113_GRADE=corrected` in `code/e0113_screen.py`, with output in `results/corrected/`. 2 of 510 bank finals carry a '+' exponent, and 1 changes grade (pe776, wrong to right). Fixtures, the strict run and the corrected run were rerun (jobs `*_r1`).

| contrast (reminder_restart minus restart) | strict | corrected |
|---|---|---|
| U_all | -38.62 [-49.84, -28.30] | -38.72 [-49.84, -28.46] |
| accuracy | -2.65 pp [-4.12, -1.27] | -2.75 pp [-4.31, -1.37] |
| U_all vs length_restart | -75.94 [-91.11, -61.46] | -76.04 [-91.23, -61.65] |
| restart / reminder_restart accuracy | 0.5392 / 0.5127 | 0.5412 / 0.5137 |
| rescues / harms (1,020 pairs) | 34 / 61 | 32 / 60 |
| MDE_U | 15.35 | 15.34 |

The primary metrics.json keeps the strict grade; the corrected run's metrics are in results/corrected/.

## Evaluation validity
I reviewed 30 of the 99 pair disagreements (`results/disagreements_review30.jsonl`, `results/disagreement_adjudication.json`). Gold is independently confirmed for 170/170 (E-0107 gold_provenance). Extraction is correct in 30/30. pe776 answers written as `e+33` are graded wrong under the stated format (strict grade kept). The audit's correction is reported above.

## Deviations
- U uses tokens per problem: U = 100*acc - 0.5*(input+output)/1000, as in the prereg. Costs come from the HTTP usage of every completion request, which matches the bank's prefill and output fields exactly.
- The disagreement review covers 30 of 99 disagreements, as the prereg caps it ("up to 30").
- Raw outputs: `results/attempts_recon.jsonl`, `problem_units.jsonl`, `disagreements_all.jsonl`. Figure: `results/figures/acc_cost.png`.
