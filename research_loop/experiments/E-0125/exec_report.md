# E-0125 exec report: PCASC, token cost of the gpt-oss-20b to gpt-oss-120b completion-gated cascade

**Question.** Does running a gpt-oss-20b attempt capped at b_s tokens before a gpt-oss-120b attempt cut charged tokens relative to one 48k 120b attempt on 30 proof problems?

**Summary.** The cascade charged more tokens than one 120b attempt at every cap, so the kill row is met and both win rows fail. gpt-oss-20b (high effort, 24k cap) finished only 11 of 60 attempts (18.3%), 7 of 60 (11.7%) by 16k, below the 40% the token model needs. All CPU and GPU sanity checks passed. The accuracy part is not powered at n = 30 (pilot tier).

## What ran
- 20b leg: 30 problems x 2 attempts (seed crc32("pid|30+j")), 24k cap, high effort, streamed, same prompt as E-0114. Replay at b_s = 8k/16k/24k by truncation.
- 120b leg: stored E-0114 bank, rounds 0-3 (120 attempts, 48k cap), strict-judge validity (results/large_legs.json).
- Cascade replayed as the exact expectation over the 2 x 4 pairs per problem (`cascade_perm`); baseline one 120b attempt at 48k. Problem-clustered bootstrap, 2000 draws, one-sided 95% bounds. 20b proofs judged by gpt-oss-120b (medium effort, strict VALID and 7/7), reading 1.
- Code: `code/pcasc.py` (copied from E-0114 `pscreen.py`), `code/e0125_lane.sh`. Commands (from host/rloop): `rloop job --exp E-0125 --gpus 0 -- srun ... pcasc.py prep|tests|replay|figs results`; GPU: `rloop job --exp E-0125 -- bash ../../poc/slurm/job.sh host/rloop/experiments/E-0125/code/e0125_lane.sh` (RTXPro6000, node n95; lane: 20b server, one-item, dry run, projection, 60 attempts, 120b server, judge sanity, judging).
- Sources of numbers: results/replay.json, results/metrics.json, results/tests.json, results/sanity.json, results/one.json, results/dry.json, results/projection.json.

## Checks
- CPU tests 1-4 pass (results/tests.json): accounting by hand; planted effects (win fires 0.815 >= 0.8 when planted, kill fires 1.0 when planted; kill never fires on the win plant); fork-free identity (cascade 51.9 ktok > one@48k 33.8 ktok on the 120b bank, 18 problems strictly); feasibility stop (exit 5, only 4k dry requests issued).
- Judge sanity: strict balanced accuracy 0.875 on 40 labelled proofs (>= 0.75).
- One item (putnam_1965_b3, j 0): T = 18,969, COMPLETED, judge score 7, VALID. Dry run: 3 x 4k, 156 tok/s per stream; projection feasible (1.56 ks of 3.6 ks).

## Results (30 problems, 2 x 4 pairs per problem, no seeds beyond the fixed attempts)
Token change = cascade minus one 120b @48k (33.80 ktok per problem, accuracy 35.8%, U = 18.9).

| b_s | 20b completes by b_s | cascade ktok (20b + 120b) | token change ktok [lb95, ub95] | U change [lb95, ub95] | accuracy change pts [lb95, ub95] |
|---|---|---|---|---|---|
| 8k | 1.7% (1/60) | 41.69 (8.0 + 33.7) | +7.89 [7.68, 8.00] | -3.95 [-4.00, -3.84] | 0.0 [0.0, 0.0] |
| 16k (primary) | 11.7% (7/60) | 48.15 (15.5 + 32.6) | +14.35 [13.02, 15.64] | -9.68 [-12.53, -7.46] | -2.5 [-5.83, 0.0] |
| 24k | 18.3% (11/60) | 53.10 (22.3 + 30.8) | +19.30 [16.82, 21.84] | -8.40 [-13.10, -3.41] | +1.25 [-3.33, +5.83] |

| Prediction | Predicted | Observed |
|---|---|---|
| token_change_ub95_ktok, cascade_b16 | below 0 | +15.64 (fail) |
| cascade_gain_U_point, cascade_b16 | above 0 | -9.68 (fail) |
| token_change_lb95_ktok_min_over_caps, cascade (kill) | above 0 | +7.68 (kill row met) |
| small_completion_rate_b16, oss20b | above 0.40 | 0.117 (fail) |

Secondary: 20b valid rate among completed attempts at 24k 0.818 (9/11) vs 120b 0.597 (43/72), ratio 1.37 (the "below 0.5" rule not triggered). Active-parameter tokens at b16: 222.3e12 vs 172.4e12 for one 120b. 20b outcomes: 11 COMPLETED, 49 TRUNCATED, no errors or cancellations; 20b generated 1.34 M tokens.

## Deviations
1. Planted-effect test (test 2): the prereg does not fix the large model's cost level. Run 1 (large cost U(40k,48k), small at 0.25x, random validity) fired 0.745; run 2 (0.25x, random validity) 0.725; final plant uses large cost U(44k,48k), small at 0.3x, validity a problem-level property shared by both models. All earlier outputs are kept (results/tests_run*.json). The plant is a coverage check of the rule only, and was fixed before the GPU run.
2. First GPU job failed after 162 s of lane time (a dropped `BASE` definition in pcasc.py at the one-item step, no generation); fixed and rerun as a second job. Both are counted in GPU-h.
3. The one-item attempt (same seed, prompt, 24k cap) was reused as the real attempt (putnam_1965_b3, j 0), flagged `reused_one_item`.
4. The second GPU job's wrapper was detached and died, so its measured row is missing from results/jobs.jsonl; its GPU time is estimated from the Slurm log (17:38:18 to 17:54:28 UTC lane exit, about 1,010 s with cleanup).
5. Validity of the 120b legs comes from E-0114 judge reading 1 (same judge settings).

## GPU-hours
Measured job 1: 0.172 (618 s). Job 2 estimated 0.28 (about 1,010 s). Total about 0.45 of the 1.2 ceiling. Hard stop was 3,600 s from job start; not reached (lane 970 s).

## Files
results/figures/cascade_tokens.png (listed in figures.yaml); results/small.jsonl, small_fulltext.jsonl (20b raw), judge20.jsonl, sanity.json.

## Audit round 0 repair
The engine-drawn prediction chart and page showed the utility win row as "no data" with a reversed direction. The cause: the predictions compare `cascade_b16` against the rival group `one120_48`, but `metrics.json` stores the paired differences directly and had no `one120_48` group. The rival group is now entered as 0.0 for the two difference metrics, so the engine's comparison equals the stored difference. The frozen directions are unchanged:
- token change upper bound below 0 (observed +15.64: win not met);
- utility change above 0 (observed −9.68: win not met).

No GPU run was needed.
