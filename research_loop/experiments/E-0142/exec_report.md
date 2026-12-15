# E-0142 (STAGE0-GATE-ABORT) exec report

E-0142 tested whether a completion-risk early-abort rule for gpt-oss-120b proof attempts, selected on the 30 stored E-0114 problems (120 attempts), can save tokens without aborting attempts that would have produced a usable submission. The Stage-0 CPU screen ran (0 GPU-h) and failed the registered gate: the best in-sample guarantee L is 0.53 U against the 2.0 U requirement, and the static cap finds no saving at all. Stage 1 (fresh generation) was therefore not run, and all four predicted metrics are not measured (null). The known-answer tests and preparation checks passed.

## What was run
All through `rloop job --gpus 0` on Slurm CPU, job names nlp_e0142_one_item, _prep, _tests, _screen, _per_unit (about 2 s each, 0 GPU-h). Script: `code/abort_replay.py` (subcommands prep, one-item, tests, screen); `code/write_per_unit.py`. Outputs in `results/`: `one_item.json`, `prep.json`, `tests.json`, `screen.json`, `policy.json` (sha256 6da9c336...004f4e), `metrics.json`, `per_unit.jsonl`.
- Definitions: abort at tau in {8k,16k,24k} only if the attempt is still generating and the thinking channel is open (think is None or think >= tau); an aborted attempt is charged tau tokens. Signals on the last 2,000 tokens before tau: mean sampled-token logprob (abort if <= theta) and 8-gram repeat rate (1 - unique 8-grams / 8-grams; abort if >= theta). C' = COMPLETED, or TRUNCATED with nonempty final text. L per attempt = 0.5 x saved ktok - 100 x [aborted and C'].
- Selection (registered): largest training mean L subject to at most 2 aborted C' among 120; ties to later tau then signal order; abstain if no candidate L > 0. Static cap from {8,12,16,20,24,28,32,40,48}k by maximum training saved tokens under the same constraint.

## Preparation checks (`results/prep.json`)
- Alignment: all 125 attempts with a final state (COMPLETED or TRUNCATED, rounds 0-4) have T == n_ids == len(token_ids) == len(logprobs); no None logprobs. The 120 clean attempts (j <= 3, 30 problems x 4) pass.
- Full bank vs subset: 180 issued rows = 125 with a final state (72+1 completed, 48+4 truncated) + 55 BUDGET_CENSORED (rounds 4-5, excluded). The replay subset is the 120 rows with j <= 3: 72 completed, 48 truncated (the prereg's "52 of 125 truncated" counts the j = 4 rows too).
- Final-channel parsing (no proof regraded): all 72 completed have the `<|channel|>final` boundary in their ids at the stored index (median 22.7k, range 3.0k to 44.9k tokens) and nonempty final text; all 48 truncated have finish_reason length, no final-channel token in the ids and no final text. Hence C' equals COMPLETED on the replay subset: nonempty truncated final text occurs 0 times, so the "possibly usable truncated" clause never fires here.
- Cost reconciliation: `E-0114/results/jobs.jsonl` sums to 2.5931 GPU-h (failed rc-127 job 0.0006 + dry-run lane 0.1895 + main lane 2.4031), matching the report's 2.59. That covers 180 issued attempts (55 cancelled), judging, server start and image load: 0.0207 GPU-h per attempt over 125 final-state attempts (the registered planning number, conservative), 0.0144 per issued attempt. Generation phase alone was 7,731 s. The planning value 0.0207 was used for the gate.

## Known-answer tests (`results/tests.json`) all passed
1. Never-abort replay: 4,055,761 tokens replayed = stored total; 52 truncated of 125 (48 of 120); alignment clean.
2. Planted d' = 2.2 at 16k (120,000-attempt synthetic bank, constraint scaled to the same 2/120 rate): pipeline L 3.41 vs analytic 3.44 (difference 0.04, within 1.0). At n = 120 the in-sample L is optimistic: mean 4.19 vs 3.44.
3. d' = 0: the Stage-0 gate (best in-sample L below 2.0) abstains in 200 of 200 banks. The literal abstain (no candidate with L > 0) happens in only 36.5% of banks, because aborting a single truncated attempt gives L > 0; the test is read as the gate-level abstention (deviation 1).
4. Policy hashed before any generation (no generation happened): sha256 6da9c33684c23f3c9802b0b5c3427d17e7d3b082f30ad80e35ab666d79004f4e.
5. Clopper-Pearson upper bound for 0 events in 441 trials: 0.006770 = 1 - 0.05^(1/441). Also: 2 of 120 gives 0.0515 and 0 of 120 gives 0.0247.

## Results (`results/screen.json`)
One item (BMOSL_2021_9, j = 0): TRUNCATED, T = 48,000, C' false; logprob at 8k/16k/24k -0.62/-0.68/-0.92; 8-gram repeat 0.067/0.077/0.017; the test threshold aborted it at 16k (saved 32.0 ktok, L 16.0).

Tokens: never-abort mean 33.80 ktok per attempt (truncated 48.0, completed 24.33; completed quartiles 24.4/32.8/40.8k at median/75%/90%, max 47.95k).

Among attempts still open at tau (truncated vs completed; descriptive; AUC of the registered "looks truncated" direction: low mean logprob, high repeat rate):
| Signal at tau | open attempts (trunc/compl) | AUC | within-problem AUC |
|---|---|---|---|
| tail logprob 8k | 113 (48/65) | 0.623 | 0.364 |
| 8-gram repeat 8k | 113 (48/65) | 0.396 | 0.625 |
| tail logprob 16k | 95 (48/47) | 0.571 | 0.523 |
| 8-gram repeat 16k | 95 (48/47) | 0.420 | 0.591 |
| tail logprob 24k | 79 (48/31) | 0.552 | 0.667 |
| 8-gram repeat 24k | 79 (48/31) | 0.476 | 0.417 |
The repeat-rate AUCs are below 0.5: truncated attempts repeat 8-grams less than completed ones, opposite to the registered direction. The logprob signal separates truncated from completed attempts only weakly (0.55 to 0.62), and its within-problem AUC is 0.36 to 0.67 (no consistent direction), and most completed attempts are still open at 24k (31 of 72), which is why the loss constraint bites.

Oracle ceilings (abort every truncated attempt at tau): 8.0 U (8k), 6.4 U (16k), 4.8 U (24k) per attempt on the 120 (prereg quotes 8.3/6.7/5.0 using 52 of 125).

Selected rule: tail logprob at 16k, abort if mean logprob <= -1.109: 4 attempts aborted, 0 of them C', training saved 1.07 ktok per attempt, in-sample L = 0.533. Best per signal and tau (<= 2 aborted C'): tail logprob 8k 0.50, 16k 0.53, 24k 0.20; repeat rate 16k 0.27, 24k 0.10, 8k none positive. Gate: best L 0.53 < 2.0 -> fail. Attempt-level SD of L = 2.88 (N would be 17, fits the pool and cap, but the L gate fails). Selected static cap: 48k (no cap below 48k keeps aborted C' at 2 or fewer: the loss constraint forces zero savings), L = 0.

| Predicted metric | Registered threshold | Observed |
|---|---|---|
| guarantee_L_lower95 (signal_rule) | above 2.0 | not measured (Stage 1 not run), null |
| completion_loss_upper95 | below 0.02 | not measured, null |
| saved_ktok_per_attempt_paired vs static_cap | above 2.0 | not measured, null |
| guarantee_L_upper95 (kill) | below 2.0 | not measured, null |
Descriptive in-sample (not a predicted metric): mean training L 0.533 (rule) vs 0.0 (cap); in `per_unit.jsonl` as `stage0_train_L_per_attempt` (240 rows, 120 attempts per arm).

## Decision row
"Stage 0 in-sample best L below 2.0: resource screen only; stop spending on this configuration; population performance unresolved; park C-0247; next P: new idea." No GPU used.

## Deviations
1. Test 3 read as gate-level abstention (see above); the literal "no candidate with L > 0" rule abstains in 36.5% only.
2. The coordinator's brief asked for a training bound of at most 0.02; the registered selection constraint is at most 2 aborted C' among 120 (certified upper bound 0.0515), and a 0.02 bound is not certifiable on 120 attempts (0 of 120 gives 0.0247). I followed the prereg; the 0.02 certification belongs to Stage 1.
3. `heldout_pool.json` holds 560 problems, the prereg says 520; N = 17 fits either, so this had no effect.
4. `per_unit.jsonl` holds descriptive Stage-0 units because the engine check rejects an absent or empty file even when every predicted metric is null.
5. Changed files outside the experiment: none.
