status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0251

## Milestones
- [x] (A) code written: code/build243.py (copy of E-0243's, unchanged), code/build251a.py (NBS trigger, primary test), code/sanity_A.py, code/nbs_counts.py, code/probe_nbs.py, code/probe_gold.py
- [x] (A) sanity: selftest 6/6 PASS (results/selftest_A.txt); replay of the old arms equals E-0243 metrics.json for 4B/8B, expected 0, max abs diff 1.3e-14, tol 1e-9, PASS (results/sanity_A.txt)
- [x] (A) smoke (--limit 5 --boot 50 -> results/smoke/): score.py runs, both rows have a value, problems [] 
- [x] (A) full run (CPU, foreground, 8 s): results/A/ (metrics.json, table_A.md, rows.jsonl, per_unit.jsonl, nbs_counts.md)
- [x] (B) code: code/gen251.py (CHEAP request of E-0239 + logprobs=True, top_logprobs=5), code/gen.py + feedback.py + gpu-server_sbx.sh (E-0239 copies; gen.py only its default rows folder -> E-0251/raw), code/lane.sh, gpu-server_launch.sh / gpu-server_run.sh / gpu-server_watch.sh / gpu-server_pull.sh (from E-0246, paths E-0251), code/build251b.py (features, cross-fit, routing, gate), code/sanity_B.py, code/fixture_B.py, code/finalize.sh
- [x] (B) sanity + smoke: results/smoke/smoke.md (all PASS; code hash 4770620cf3ba5e6204a0500c47ef841e1a32ef500beadfd38c4ecd53183dd2a7); smoke lanes E-0251-smoke-q8b (gs11 GPU 3, rc 0, 148 s), E-0251-smoke-q4b (gpu-server GPU 6, rc 0, 101 s); `score.py --results results/smoke`: both rows have values, problems []
- [x] (B) full run queued (process/gpu-serverq/queue.txt, front; 6 lanes): E-0251-full-q8b-mamo, -q8b-optibench, -q8b-bwor-logior-optc, -q4b-mamo, -q4b-optibench, -q4b-bwor-logior-optc (each: one vLLM server, seeds 1-3 concurrent, CHEAP with log-probs then the FB-1 repair of its visible failures). At 21:23 KST the three q8b lanes had started on gpu-server (GPUs 0, 2, 7; pids 680353, 680550, 680880; START stamps in their logs); the three q4b lanes were still in the queue for the next free GPU
- [ ] (B) finalize: `bash code/finalize.sh` (pulls both servers, checks the 6 end lines, rebuilds A and B, merges per_unit.jsonl, gzips raw rows, writes finalize.done), then `python scripts/score.py experiments/E-0251 --out experiments/E-0251/verdict.json`, then report the B tables, then `bash process/gpu-serverq/clean_host.sh E-0251`
- [ ] done (verdict.json)

## (A) NBS escalation — result

Primary (review 1 issue 1): hull(E-0243 set + CHEAP>T+N + FB-1>T+N) minus hull(E-0243 set), both at FB-1>T+N's mean in+out
tokens, paired bootstrap 2,000 draws seed 0, hulls rebuilt per draw, studentized max-t over 10 cells (c_lo 5.13, c_hi 2.39).
**cells_won_A = 0, cells_not_futile_A = 4 (8B OptiBench, 4B MAMO, 8B MAMO, 8B optc) -> HOLD.**

Tokens = mean input+output per problem (seeds averaged), every stage charged. gain/lcb/ucb are simultaneous (max-t); the
two "P - ..." columns are paired percentile 95% (P = FB-1>T+N).

| model | task | n | gold NBS | FB-1>T acc / tok | FB-1>T+N acc / tok | CHEAP>T+N acc / tok | THINK acc / tok | old hull at P | gain pt [lcb, ucb] | win | futile | P - THINK pt [95%] | P - CHEAP>T+N pt [95%] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B | optibench | 202 | 0 | 38.9% / 5924 | 39.8% / 6276 | 35.6% / 7104 | 33.2% / 8104 | 40.3% | +0.00 [-1.36, +0.64] | False | True | +6.6 [+2.6, +10.6] | +4.1 [+1.8, +6.6] |
| Qwen3-8B | optibench | 202 | 0 | 54.3% / 4476 | 56.3% / 4957 | 54.0% / 6116 | 54.8% / 8068 | 54.6% | +1.72 [-1.50, +3.22] | False | False | +1.5 [-2.5, +5.4] | +2.3 [-0.2, +4.8] |
| Qwen3-4B | mamo | 656 | 0 | 61.6% / 4503 | 63.2% / 5107 | 49.8% / 6800 | 40.5% / 8109 | 61.9% | +1.23 [-0.26, +1.93] | False | False | +22.7 [+19.9, +25.4] | +13.3 [+11.2, +15.3] |
| Qwen3-8B | mamo | 656 | 0 | 81.3% / 3038 | 83.0% / 3511 | 80.5% / 4919 | 78.5% / 7950 | 81.4% | +1.63 [-0.35, +2.55] | False | False | +4.6 [+2.5, +6.7] | +2.5 [+1.4, +3.6] |
| Qwen3-4B | bwor | 82 | 2 | 18.3% / 11525 | 19.9% / 12725 | 22.0% / 12198 | 24.0% / 11987 | 24.4% | +0.00 [-0.13, +0.06] | False | True | -4.1 [-8.1, +0.0] | -2.0 [-4.5, +0.4] |
| Qwen3-8B | bwor | 82 | 2 | 28.5% / 8849 | 30.5% / 10077 | 30.5% / 10588 | 37.8% / 12067 | 33.0% | +0.00 [-0.96, +0.45] | False | True | -7.3 [-12.6, -2.0] | -0.0 [-2.4, +2.4] |
| Qwen3-4B | logior | 92 | 0 | 16.7% / 14471 | 18.1% / 15284 | 18.1% / 13311 | 18.1% / 12176 | 20.2% | +0.00 [-0.52, +0.24] | False | True | +0.0 [-2.9, +2.9] | +0.0 [-2.5, +2.2] |
| Qwen3-8B | logior | 92 | 0 | 26.8% / 12324 | 30.8% / 13109 | 33.3% / 11831 | 34.8% / 11907 | 35.4% | +0.00 [-2.12, +0.99] | False | True | -4.0 [-8.0, -0.4] | -2.5 [-5.1, -0.4] |
| Qwen3-4B | optc | 128 | 0 | 8.6% / 16970 | 9.6% / 18291 | 8.9% / 15536 | 8.6% / 13384 | 10.7% | +0.00 [-0.28, +0.13] | False | True | +1.0 [-0.3, +2.6] | +0.8 [+0.0, +1.8] |
| Qwen3-8B | optc | 128 | 0 | 24.5% / 12145 | 29.9% / 14188 | 29.4% / 13179 | 28.9% / 13007 | 29.5% | +0.44 [-4.41, +2.70] | False | False | +1.0 [-2.3, +4.4] | +0.5 [-1.3, +2.6] |

NBS answers in the stored rows (seed rows, results/A/nbs_counts.md). Gold infeasible: BWOR only, 2 of 82 (BWOR-037, -054);
every other task 0.

| model | task | seed rows | CHEAP = NBS (right) | THINK right on those | repair = NBS | FB-1>T -> +N: wrong->right | right->wrong |
|---|---|---|---|---|---|---|---|
| q4b | optibench | 606 | 17 (0) | 5 | 10 | 5 | 0 |
| q8b | optibench | 606 | 14 (0) | 8 | 15 | 12 | 0 |
| q4b | mamo | 1968 | 72 (0) | 17 | 39 | 30 | 0 |
| q8b | mamo | 1968 | 67 (0) | 29 | 15 | 34 | 0 |
| q4b | bwor | 246 | 16 (2) | 3 | 9 | 7 | 3 |
| q8b | bwor | 246 | 16 (1) | 6 | 9 | 7 | 2 |
| q4b | logior | 276 | 10 (0) | 2 | 9 | 4 | 0 |
| q8b | logior | 276 | 14 (0) | 7 | 7 | 11 | 0 |
| q4b | optc | 384 | 25 (0) | 3 | 16 | 4 | 0 |
| q8b | optc | 384 | 28 (0) | 11 | 34 | 21 | 0 |

Facts: every right->wrong flip (5) is on the two gold-infeasible BWOR problems (4B: BWOR-054 s1-s3; 8B: BWOR-037 s2,
BWOR-054 s3). The NBS trigger adds +1.0 to +5.4 pt over FB-1>T in every cell at +350 to +2,040 tokens; in 7 of 10 cells the
old hull (mostly mixtures toward THINK / CHEAP>T) is already at or above FB-1>T+N at its tokens. On 8B BWOR and 8B LogiOR,
FB-1>T+N stays below THINK (-7.3 [-12.6, -2.0], -4.0 [-8.0, -0.4]) at ~1,000-2,000 fewer tokens.
Repair value once NBS escalates (FB-1>T+N vs CHEAP>T+N): positive on 4B OptiBench, 4B MAMO, 8B MAMO (lcb > 0); negative on
8B LogiOR (lcb < 0); interval contains 0 elsewhere.

## Calls
- 2026-12-07 exec_1: Part A run in full (CPU replay, HOLD); Part B code, sanity, smoke (both lanes rc 0), 6 full lanes queued; ended with status running (rule 8: no waiting). Files: everything under experiments/E-0251/ (code/, results/, report.md, jobs.jsonl). No file outside changed.

## Breakdown and outputs
(A) above. (B) pending.

## Deviations from the prereg
- (A) FB-1>T+N when the CHEAP answer itself is "No Best Solution": E-0239 stored FB repairs only for visible failures (0 of
  the 279 NBS CHEAP rows of 4B/8B have a repair row; results/probe_nbs.txt), so the replay sends an NBS CHEAP answer
  straight to THINK (no repair, no repair tokens). A repair NBS answer escalates to THINK as registered. Affects only those
  rows (1-4% of seed rows per cell); the old hull and the decision rule are unchanged.
- (A) "both at the registered policy costs": evaluated at FB-1>T+N's mean in+out tokens (the registered policy of the
  original decision line). The gain at CHEAP>T+N's tokens is in results/A/metrics.json (gain_at_CHEAP>T+N).

- (B) the FB-1 repair in the router policies is a FRESH repair of the fresh CHEAP row (gen.py repair --kind fb --turn 1, E-0239 code), not
  E-0239's stored repair: the fresh CHEAP rows need not equal the stored ones (vLLM batching), so a stored repair would repair a different
  program. Same prompt / seed formula / cap as E-0239's FB-1. THINK is the stored E-0239 THINK s row (as registered).
- (B) router features: "execution signals (NBS, status)" are constant on accepted rows (NBS escalates; accepted = status ok + a number), so
  they are not model inputs; output tokens and code tokens are. tau ties in accuracy -> fewer tokens. The bootstrap keeps the fitted model
  and tau fixed (only problems are resampled).
- (B) CHEAP sampling is E-0239's; logprobs are vLLM's default raw log-probs (before temperature / top-p).

## Problems / what a fix round needs
- None so far. Next call: when the 6 lanes have end lines, run the finalize step listed under Milestones.
- 23:5x PI: lanes had ended (watchers stuck on gs11 zombies); PI pulled end lines, ran finalize.sh + score.py -> verdict hold; B gate unresolved (results/B/metrics.json). Audit pending.
