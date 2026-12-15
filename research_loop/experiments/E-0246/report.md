status: done           # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0246

## Milestones
- [x] code written (files below; final code sha 74c7b7a96d30 = `find code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum | sha256sum`)
- [x] sanity (0)-(2) + E-0243 replay check: all PASS (below)
- [x] smoke through the production scorer: PASS on the final code (74c7b7a96d30): runs E-0246-smoke-<model>-r4 (8 models; gpu-server GPUs 1-7, gs11 GPU 0), all EXIT 0; 621 rows, 0 failed rows, 0 retries; `python scripts/score.py experiments/E-0246 --results results/smoke` -> both rows valued (models_winning 0.0, cells_not_futile 15.0, n 80), problems [], lock_ok true. Details: results/smoke/smoke.md. r1-r3 superseded (see Problems).
- [x] full run launched 2026-12-07 17:42 KST: 41 lines in process/gpu-serverq/queue.txt (code/launch_full.sh); at the end of this call 11 were running on gpu-server / gs11, 3 submitted to Slurm (pending), 27 still queued. Run ids: E-0246-full-llama8b-mamos1, E-0246-full-llama8b-mamos2, E-0246-full-llama8b-mamos3, E-0246-full-llama8b-optibench, E-0246-full-llama8b-bwor, E-0246-full-llama8b-logior, E-0246-full-llama8b-optc, E-0246-full-phi4mini-p1, E-0246-full-phi4mini-p2, E-0246-full-phi4mini-p3, E-0246-full-phi4mini-optibench, E-0246-full-nemo4b-p1, E-0246-full-nemo4b-p2, E-0246-full-nemo4b-p3, E-0246-full-nemo4b-optibench, E-0246-full-q8b-mamos1, E-0246-full-q8b-mamos2, E-0246-full-q8b-mamos3, E-0246-full-q8b-optibench, E-0246-full-q8b-bwor, E-0246-full-q8b-logior, E-0246-full-q8b-optc, E-0246-full-granite8b-mamos1, E-0246-full-granite8b-mamos2, E-0246-full-granite8b-mamos3, E-0246-full-granite8b-optibench, E-0246-full-granite8b-bwor, E-0246-full-granite8b-logior, E-0246-full-granite8b-optc, E-0246-full-q4b-p1, E-0246-full-q4b-p2, E-0246-full-q4b-p3, E-0246-full-q4b-optibench, E-0246-full-gemma3b-p1, E-0246-full-gemma3b-p2, E-0246-full-gemma3b-p3, E-0246-full-gemma3b-optibench, E-0246-full-q17b-p1, E-0246-full-q17b-p2, E-0246-full-q17b-p3, E-0246-full-q17b-optibench.
  Each gs line records its own end (gpu-server_run.sh end line + login-node watcher); Slurm lines append their end line to jobs.jsonl.
  **Finalize command** (after every run id has an rc 0 end line): `bash experiments/E-0246/code/finalize.sh` (pulls rows from gpu-server / gs11, checks end lines, runs build246.py -> results/per_unit.jsonl, metrics.json, table_e0246.md, outputs.jsonl, then `python3 scripts/score.py experiments/E-0246 --out experiments/E-0246/verdict.json`, writes results/finalize.done, removes the container copies of weights / staged rows).
- [x] exec_2 reconcile (2026-12-07 18:45-18:50 KST): pulled gpu-server / gs11 rows and logs (gpu-server_pull.sh, both GSHOSTs). Row check `code/check_complete.py` (rows in E-0246/raw vs visible failures of the stored CHEAP s, per model x task x seed x arm; results/completeness_exec2.txt): every lane complete except nemo4b-p3 (2,508 of 2,550 rows missing), gemma3b-p2-g (666 of 1,311: logior s1-3 all missing; mamo s2 complete), gemma3b-p3-g (930 of 1,575: optc s1-3 all missing; mamo s3 complete).
  - gs11 lanes with no end line: end lines written from the copied logs' START / EXIT stamps ("reconciled by exec_2"): llama8b-mamos1 rc 0 (1,734 / 1,734 rows), llama8b-mamos2 rc 0 (1,746 / 1,746), phi4mini-optibench rc 0 (1,626 / 1,626), q8b-logior rc 0 (648 / 648), q4b-p2 rc 0 (2,106 / 2,106), nemo4b-p3 rc 1 (failed).
  - Slurm gemma3b-p1/p2/p3 (cancelled by the PI before start): end lines status cancelled, rc null, superseded by the -g lines.
  - Causes. gemma3b-p2-g / p3-g (gpu-server): in the pack, the mamo lane finished and freed 15 GB while the second server (logior / optc) was in vLLM memory profiling -> `AssertionError: Error in memory profiling. Initial free memory 51.07 GiB, current free memory 85.26 GiB` (server logs on gpu-server: results/server_vllm_e0246_gemma3b_main_{logior,optc}_all_x_*.log). nemo4b-p3 (gs11, 48 GB): two Nemotron servers at 0.45 -> `ValueError: ... 4.38 GiB KV cache is needed, which is larger than the available KV cache memory (1.74 / 4.29 GiB)` at max-model-len 40960.
  - Fix: the missing parts requeued as SINGLE lanes (one server per GPU at the source lane's default gpu-memory-utilization 0.85; no packing, so no co-resident server can free memory during profiling and the KV cache fits). Sampling, caps, seeds and code unchanged (lane.sh / gen.py untouched; gen.py skips rows already written). New run ids (front of process/gpu-serverq/queue.txt, each with a `supersedes` line): E-0246-full-gemma3b-logior-r (supersedes gemma3b-p2-g), E-0246-full-gemma3b-optc-r (supersedes gemma3b-p3-g), E-0246-full-nemo4b-mamos3-r and E-0246-full-nemo4b-optc-r (both supersede nemo4b-p3). All four started on gpu-server 18:47 KST (GPUs 4, 5, 0, 3; pids gpu-server:370468, 370664, 371420, 371712).
  - code/ gained check_complete.py and reconcile_exec2.sh (analysis / bookkeeping only; the code sha in the requeued launch lines therefore differs from 74c7b7a96d30; no generation file changed).
- [x] done (2026-12-07 19:05 KST): all four requeued lanes ended rc 0 on gpu-server (gemma3b-logior-r, gemma3b-optc-r, nemo4b-mamos3-r, nemo4b-optc-r; logs show 0 failed rows, 0 retries); cell-level row check: 0 of 120 (model, task, seed, arm) cells incomplete (results/completeness_exec2_after.txt). `bash code/finalize.sh` rc 0: 42 shards ended rc 0 (results/finalize.done), GPU-h 9.09; build246.py: 40 cells, missing 0; `python scripts/score.py experiments/E-0246 --out experiments/E-0246/verdict.json`: **verdict hold**, problems [].
  - **Verdict line**: models_winning = 1 (q4b; win cell q4b x MAMO: FRESH+FB 42.1% at 1,494 tok vs hull 37.5%, gain +4.53 pt, simultaneous lcb +1.92) -> win row not met (threshold 1.5); non-Qwen winner: none. cells_not_futile = 31 of 40 -> kill row not met. Call (metrics.json decision.call) = hold; score.py and metrics.json agree.

## Code (experiments/E-0246/code)
- `fresh.py` (new): the three prompt builders. FRESH+FB = CHEAP prompt + "\n\n" + "Facts from the installed libraries about calls that failed in an earlier attempt:" + "\n" + the stored FB-1 row's fact lines (symbol block re-rendered from fb_meta.symbols with feedback.symbol_text, the solver-package line taken from the stored FB-1 prompt, the contract line); asserts the stored FB-1 prompt ends with exactly these lines + the revision request. FRESH+SYM = same header + "Library symbols named in the error: <labels>" (omitted when none, as SYM-C) + solver line + contract. FRESH+FB+CODE = FRESH+FB + "\n\n" + "Program from the earlier attempt:" + the failed CHEAP program in a python block. Informative-fact rule copied from E-0245 analyze.py (named / noargs / nonexist+names).
- `gen.py` (copy of E-0244's): new mode `fresh --kind ffb|fsym|ffbcode`; items = visible failures of the STORED CHEAP s (source raw folder, read-only); seed = RESAMPLE-1's (100+s)*1000+crc; non-thinking, 8,192 cap, temperature 0.7 (as CHEAP); also records sampled-token log-prob summaries (mean, min, 5th pct, share < -1) per row.
- `lane.sh`: 8 models with their source lane's server settings (E-0239 / E-0242 / E-0244: weights repo, max-model-len 40960, gpu-memory-utilization, server flags, workers); weights from /SSD/huggingface, else a download of the same repo into the container's tmpfs (gpu-server / gs11) or container /tmp (Slurm).
- `build246.py`: production scorer (per-cell arms incl. replayed E-0243 policies, primary hull gain + studentized max-t over 40 cells, boundary rule, >T family of 20, fact-use / code-anchoring / descriptive contrasts on triggered attempts, mechanism table, outputs.jsonl).
- `sanity12.py`: sanity (1), (2), SYM labels vs stored SYM-C-1, E-0243 replay check, triggered counts.
- `gpu-server_launch.sh` (stages stored CHEAP + FB-1 rows into the container), `gpu-server_run/watch/pull.sh`, `submit.sh` (excludes n46,n62,n63,n64,n85), `wrap.sh`, `smoke_score.sh`, `launch_full.sh`, `finalize.sh`; copied unchanged: feedback.py, e0232_build.py, build234.py, e0228/, e0231/; `gshost_ok`.

## Sanity
- (0) stored rows reproduce the source per-cell numbers: 40/40 cells, n and CHEAP / FB-1 / RESAMPLE-1 accuracy equal to E-0239 / E-0242 / E-0244 metrics.json to 1e-12 and in+out tokens to 1e-6 (results/smoke/sanity0.json). PASS.
- (1) byte check, 5 stored failures per model (40): every prompt = CHEAP prompt + "\n\n" + header; FRESH+FB+CODE = FRESH+FB + code block; no revision request, stderr, traceback or status line in any block; no program in FRESH+FB / FRESH+SYM. Also: CHEAP prompt + stored FB-1 detail hashes to the stored FB-1 prompt_sha on every triggered row (the CHEAP prompt is the source's). PASS (results/smoke/sanity12.json).
- (2) the FRESH+FB fact block equals the stored FB-1 fact lines (string equality) on all 20,792 triggered rows (q17b 3,457; q4b 2,617; q8b 1,951; granite8b 1,947; nemo4b 2,918; gemma3b 1,720; phi4mini 3,180; llama8b 3,002). FRESH+SYM labels equal the stored SYM-C-1 labels on all 20,792. PASS.
- E-0243 replay: CHEAP>T, X-1>T, X-1-AGREE (X = FB, SD, SD+C, SYM-C, RESAMPLE) recomputed from stored rows equal E-0243 metrics on all 15 Qwen3 cells (acc 1e-12, tokens 1e-6). Nemotron has no E-0243 reference (replayed with the same code).
- Generation size: 20,792 triggered (problem, seed) pairs x 3 arms = 62,376 calls.

## Calls
- 2026-12-07 exec_1: wrote code/ (all files above), report.md, jobs.jsonl, results/eval_ids.json (copy of E-0244's), results/smoke/* (sanity0.json, sanity12.json, smoke.md, per_unit.jsonl, metrics.json, table_e0246.md, outputs.jsonl, build.log, score_out.json); ran smoke r1-r4; queued the full run. Outside experiments/E-0246: process/gpu-serverq/queue.txt (41 lines appended); rows under nlp_data/rloop_raw/E-0246/{raw,smoke_raw}; container-side only (gpu-server / gs11 sj_nlp, tmpfs): rloop_raw/E-0246/{weights,src,raw,smoke_raw} and, on gs11, nlp_data/optmath_train/optiguide_dl/optimind/data/optimind_cleaned_classified_*.csv (byte copies of the host files; the container lacked them).

- 2026-12-07 exec_2: reconciled the full run (end lines for 6 gs11 lanes and 3 cancelled Slurm lanes, supersede lines), found the causes of gemma3b-p2-g / p3-g / nemo4b-p3, requeued 4 single lanes. After the 4 lanes ended rc 0: finalize.sh, score.py (verdict hold), report filled. Files: code/check_complete.py, code/reconcile_exec2.sh, code/examples_exec2.py (new), results/{per_unit.jsonl, metrics.json, table_e0246.md, outputs.jsonl, build.log, score.log, gpu_seconds.json, finalize_runs.json, finalize.done, finalize.log, failure_types.md, examples.md, completeness_exec2_after.txt}, verdict.json, jobs.jsonl (appended), results/completeness.json, results/completeness_exec2.txt, results/logs/* and results/jobs_gs11.jsonl / jobs_gpu-server.jsonl (pulled), report.md. Outside: process/gpu-serverq/queue.txt (4 lines at the front); rows pulled into nlp_data/rloop_raw/E-0246/raw.

## Breakdown and outputs
score.py per-level table (verdict.json `by`): the two decision metrics are experiment-level counts, so every model / task level reads the same value (models_winning 1.0, cells_not_futile 31.0; n fresh_fb 1,160 per model, 656 / 1,616 / 5,248 / 736 / 1,024 for bwor / optibench / mamo / logior / optc). The per-cell numbers below (results/table_e0246.md) are the breakdown.

Note (mechanics, from exec_1's smoke observation): llama8b x logior is FUTILE with a constant bootstrap gain (FRESH+FB 0.4% = hull 0.4%, gain +0.00, lcb = ucb = 0.00); it is not all-zero, so the registered boundary rule does not apply. Same in the >T family for q17b x logior. Either way the call is HOLD (KILL needs all 40 FUTILE; 31 are not).

### Primary decision cells (studentized max-t)

c_lo 2.779, c_hi 3.552

| model | task | FRESH+FB acc | in+out tok | hull | gain (pt) | lcb | ucb | win | futile | boundary |
|---|---|---|---|---|---|---|---|---|---|---|
| q17b | optibench | 0.8% | 1933 | 2.8% | -1.93 | -3.04 | -0.51 | False | True | False |
| q4b | optibench | 20.8% | 1522 | 22.8% | -2.03 | -6.19 | +3.30 | False | False | False |
| q8b | optibench | 36.0% | 1297 | 38.7% | -2.77 | -7.10 | +2.76 | False | False | False |
| granite8b | optibench | 26.9% | 1410 | 23.7% | +3.23 | -0.93 | +8.54 | False | False | False |
| nemo4b | optibench | 9.6% | 2022 | 10.3% | -0.69 | -3.94 | +3.47 | False | False | False |
| gemma3b | optibench | 18.8% | 1317 | 22.9% | -4.13 | -7.07 | -0.36 | False | True | False |
| phi4mini | optibench | 5.0% | 1501 | 4.6% | +0.33 | -1.73 | +2.96 | False | False | False |
| llama8b | optibench | 7.9% | 1582 | 8.7% | -0.83 | -3.11 | +2.09 | False | False | False |
| q17b | mamo | 0.4% | 1972 | 0.4% | -0.06 | -0.58 | +0.59 | False | True | False |
| q4b | mamo | 42.1% | 1494 | 37.5% | +4.53 | +1.92 | +7.86 | True | False | False |
| q8b | mamo | 66.0% | 1309 | 65.0% | +1.01 | -1.15 | +3.78 | False | False | False |
| granite8b | mamo | 72.6% | 1127 | 71.4% | +1.17 | -0.91 | +3.83 | False | False | False |
| nemo4b | mamo | 22.8% | 1446 | 23.4% | -0.63 | -3.02 | +2.41 | False | False | False |
| gemma3b | mamo | 48.1% | 1149 | 49.1% | -1.02 | -2.32 | +0.66 | False | True | False |
| phi4mini | mamo | 33.5% | 1578 | 32.6% | +0.86 | -1.48 | +3.86 | False | False | False |
| llama8b | mamo | 8.0% | 1874 | 7.1% | +0.94 | -0.66 | +2.97 | False | False | False |
| q17b | bwor | 0.4% | 3615 | 1.3% | -0.86 | -2.27 | +0.93 | False | True | False |
| q4b | bwor | 8.5% | 2805 | 7.5% | +1.04 | -3.17 | +6.42 | False | False | False |
| q8b | bwor | 13.0% | 2398 | 14.3% | -1.30 | -5.58 | +4.17 | False | False | False |
| granite8b | bwor | 14.2% | 2126 | 13.5% | +0.77 | -3.49 | +6.22 | False | False | False |
| nemo4b | bwor | 2.8% | 3526 | 4.4% | -1.52 | -5.06 | +3.02 | False | False | False |
| gemma3b | bwor | 3.3% | 1996 | 2.8% | +0.41 | -1.81 | +3.24 | False | False | False |
| phi4mini | bwor | 0.0% | 2423 | 0.4% | -0.41 | -1.52 | +1.02 | False | False | False |
| llama8b | bwor | 2.4% | 2359 | 2.5% | -0.03 | -1.57 | +1.95 | False | False | False |
| q17b | logior | 0.0% | 4657 | 1.4% | -1.36 | -2.83 | +0.50 | False | True | False |
| q4b | logior | 4.0% | 3718 | 5.7% | -1.71 | -5.08 | +2.58 | False | False | False |
| q8b | logior | 13.0% | 3000 | 11.9% | +1.16 | -3.29 | +6.85 | False | False | False |
| granite8b | logior | 6.5% | 2443 | 6.6% | -0.05 | -2.78 | +3.44 | False | False | False |
| nemo4b | logior | 1.8% | 4020 | 4.6% | -2.81 | -6.61 | +2.05 | False | False | False |
| gemma3b | logior | 0.7% | 2554 | 2.2% | -1.45 | -3.41 | +1.06 | False | False | False |
| phi4mini | logior | 0.7% | 2886 | 0.6% | +0.17 | -1.29 | +2.04 | False | False | False |
| llama8b | logior | 0.4% | 2987 | 0.4% | +0.00 | +0.00 | +0.00 | False | True | False |
| q17b | optc | 0.3% | 6975 | 1.2% | -0.94 | -2.66 | +1.26 | False | False | False |
| q4b | optc | 3.4% | 4905 | 3.8% | -0.38 | -3.21 | +3.24 | False | False | False |
| q8b | optc | 11.2% | 4060 | 10.7% | +0.53 | -3.04 | +5.10 | False | False | False |
| granite8b | optc | 11.5% | 3594 | 12.5% | -1.04 | -4.83 | +3.80 | False | False | False |
| nemo4b | optc | 4.4% | 5971 | 5.7% | -1.30 | -3.56 | +1.58 | False | False | False |
| gemma3b | optc | 3.9% | 4038 | 4.2% | -0.26 | -1.11 | +0.83 | False | True | False |
| phi4mini | optc | 0.0% | 4500 | 0.5% | -0.52 | -1.51 | +0.74 | False | True | False |
| llama8b | optc | 0.5% | 4266 | 0.3% | +0.26 | -0.59 | +1.35 | False | False | False |

models_winning 1 ['q4b'] (non-Qwen winner: False); cells_not_futile 31 of 40 -> hold


### >T family (FRESH+FB>T vs hull of single-pass, one-repair, E-0243 >T / AGREE, FRESH+SYM>T, FRESH+FB)

| model | task | FRESH+FB>T acc | in+out tok | hull | gain | lcb | ucb | win | futile |
|---|---|---|---|---|---|---|---|---|---|
| q17b | optibench | 10.6% | 9821 | 11.9% | -1.32 | -2.77 | +0.51 | False | True |
| q4b | optibench | 36.6% | 6170 | 40.1% | -3.47 | -6.95 | +0.95 | False | True |
| q8b | optibench | 51.5% | 4305 | 53.9% | -2.43 | -5.77 | +1.80 | False | False |
| nemo4b | optibench | 15.3% | 3429 | 16.4% | -1.09 | -4.85 | +3.66 | False | False |
| q17b | mamo | 1.6% | 9906 | 1.6% | -0.04 | -0.54 | +0.60 | False | True |
| q4b | mamo | 58.0% | 4706 | 61.6% | -3.61 | -6.08 | -0.49 | False | True |
| q8b | mamo | 79.7% | 2795 | 79.2% | +0.50 | -1.72 | +3.31 | False | False |
| nemo4b | mamo | 32.1% | 2713 | 31.8% | +0.25 | -1.68 | +2.69 | False | False |
| q17b | bwor | 4.1% | 16050 | 4.5% | -0.41 | -1.75 | +1.29 | False | False |
| q4b | bwor | 22.0% | 10657 | 21.9% | +0.06 | -4.90 | +6.33 | False | False |
| q8b | bwor | 25.2% | 8206 | 28.4% | -3.22 | -7.62 | +2.34 | False | False |
| nemo4b | bwor | 4.5% | 5514 | 4.8% | -0.30 | -3.26 | +3.44 | False | False |
| q17b | logior | 4.0% | 18090 | 4.0% | +0.00 | +0.00 | +0.00 | False | True |
| q4b | logior | 15.9% | 13636 | 18.5% | -2.57 | -5.25 | +0.81 | False | True |
| q8b | logior | 27.9% | 10727 | 31.9% | -4.00 | -10.25 | +3.89 | False | False |
| nemo4b | logior | 4.0% | 6359 | 5.3% | -1.31 | -3.77 | +1.79 | False | False |
| q17b | optc | 2.9% | 21967 | 2.6% | +0.26 | -0.39 | +1.08 | False | False |
| q4b | optc | 8.9% | 15223 | 9.3% | -0.44 | -3.00 | +2.79 | False | False |
| q8b | optc | 25.0% | 11641 | 26.2% | -1.22 | -5.48 | +4.17 | False | False |
| nemo4b | optc | 6.0% | 8796 | 7.8% | -1.82 | -4.21 | +1.20 | False | False |


### Triggered attempts (CHEAP s visible failures): fix rates and paired contrasts (pt, 95% problem-clustered bootstrap)

| cell | triggered | informative | fix FB-1 | fix RESAMPLE-1 | fix FRESH+FB | fix FRESH+SYM | fix FRESH+FB+CODE | fact use (informative) | reading | fact use (all) | code anchoring | reading | FRESH+FB - FB-1 | RESAMPLE-1 - FB-1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q17b|optibench | 601 | 215 | 0.2% | 0.0% | 0.8% | 0.7% | 0.0% | +0.0 [-1.4, +1.4] (n 215) | no detectable fact use | +0.2 [-0.3, +0.8] (n 601) | -0.8 [-1.7, -0.2] (n 601) | seeing the failed code hurts | +0.7 [+0.0, +1.5] (n 601) | -0.2 [-0.5, +0.0] (n 601) |
| q4b|optibench | 435 | 344 | 21.1% | 7.1% | 11.0% | 8.5% | 17.9% | +3.2 [-0.9, +7.3] (n 344) | unresolved | +2.5 [-0.9, +5.9] (n 435) | +6.9 [+2.0, +11.7] (n 435) | seeing the failed code helps | -10.1 [-15.1, -5.1] (n 435) | -14.0 [-19.4, -8.7] (n 435) |
| q8b|optibench | 372 | 243 | 30.1% | 14.8% | 23.9% | 27.7% | 26.1% | -5.3 [-12.6, +2.1] (n 243) | no detectable fact use | -3.8 [-8.9, +1.5] (n 372) | +2.2 [-3.6, +7.8] (n 372) | unresolved | -6.2 [-12.1, -0.3] (n 372) | -15.3 [-20.9, -10.0] (n 372) |
| granite8b|optibench | 503 | 465 | 24.9% | 9.5% | 22.5% | 15.7% | 18.5% | +7.1 [+2.8, +11.5] (n 465) | facts used | +6.8 [+2.8, +10.9] (n 503) | -4.0 [-8.1, +0.4] (n 503) | unresolved | -2.4 [-6.4, +1.6] (n 503) | -15.3 [-19.7, -10.9] (n 503) |
| nemo4b|optibench | 585 | 69 | 8.2% | 1.2% | 8.2% | 8.2% | 10.1% | +1.4 [-6.1, +9.1] (n 69) | unresolved | +0.0 [-2.4, +2.4] (n 585) | +1.9 [-0.7, +4.5] (n 585) | unresolved | +0.0 [-3.2, +2.9] (n 585) | -7.0 [-9.8, -4.3] (n 585) |
| gemma3b|optibench | 385 | 270 | 1.0% | 10.4% | 3.9% | 9.4% | 1.8% | -4.8 [-8.1, -1.9] (n 270) | no detectable fact use | -5.5 [-8.6, -2.6] (n 385) | -2.1 [-4.8, +0.5] (n 385) | unresolved | +2.9 [+0.3, +5.7] (n 385) | +9.4 [+5.9, +13.1] (n 385) |
| phi4mini|optibench | 542 | 322 | 0.2% | 2.4% | 4.1% | 3.7% | 0.2% | -0.3 [-1.5, +0.7] (n 322) | no detectable fact use | +0.4 [-1.1, +2.1] (n 542) | -3.9 [-5.9, -2.0] (n 542) | seeing the failed code hurts | +3.9 [+2.2, +5.8] (n 542) | +2.2 [+0.9, +3.7] (n 542) |
| llama8b|optibench | 438 | 211 | 1.6% | 2.3% | 4.8% | 5.9% | 1.8% | -1.4 [-5.0, +2.0] (n 211) | no detectable fact use | -1.1 [-3.4, +1.2] (n 438) | -3.0 [-5.4, -0.5] (n 438) | seeing the failed code hurts | +3.2 [+1.1, +5.5] (n 438) | +0.7 [-0.9, +2.3] (n 438) |
| q17b|mamo | 1954 | 1546 | 0.1% | 0.0% | 0.4% | 0.4% | 0.1% | -0.1 [-0.6, +0.4] (n 1546) | no detectable fact use | -0.1 [-0.5, +0.4] (n 1954) | -0.3 [-0.6, -0.1] (n 1954) | seeing the failed code hurts | +0.3 [-0.1, +0.6] (n 1954) | -0.1 [-0.3, +0.0] (n 1954) |
| q4b|mamo | 1380 | 1209 | 40.8% | 16.4% | 30.1% | 14.4% | 28.3% | +17.5 [+14.1, +20.6] (n 1209) | facts used | +15.7 [+12.7, +18.5] (n 1380) | -1.8 [-4.6, +1.1] (n 1380) | unresolved | -10.7 [-13.7, -7.6] (n 1380) | -24.4 [-27.8, -21.2] (n 1380) |
| q8b|mamo | 908 | 369 | 55.0% | 36.9% | 49.0% | 46.4% | 51.8% | +11.4 [+5.8, +17.3] (n 369) | facts used | +2.6 [-0.5, +6.0] (n 908) | +2.8 [-1.7, +6.8] (n 908) | unresolved | -5.9 [-10.0, -1.9] (n 908) | -18.1 [-22.1, -14.1] (n 908) |
| granite8b|mamo | 753 | 666 | 39.3% | 42.9% | 45.9% | 42.1% | 32.1% | +4.2 [-0.2, +8.6] (n 666) | unresolved | +3.9 [-0.1, +7.8] (n 753) | -13.8 [-18.6, -8.9] (n 753) | seeing the failed code hurts | +6.6 [+1.7, +11.3] (n 753) | +3.6 [-1.1, +8.3] (n 753) |
| nemo4b|mamo | 1516 | 1123 | 12.9% | 11.8% | 12.5% | 10.1% | 10.9% | +2.8 [+0.4, +5.2] (n 1123) | facts used | +2.4 [+0.5, +4.2] (n 1516) | -1.6 [-3.9, +0.7] (n 1516) | unresolved | -0.4 [-2.7, +1.9] (n 1516) | -1.1 [-3.5, +1.2] (n 1516) |
| gemma3b|mamo | 639 | 202 | 8.1% | 14.7% | 14.9% | 18.0% | 1.9% | -2.5 [-8.6, +3.0] (n 202) | no detectable fact use | -3.1 [-5.8, -0.3] (n 639) | -13.0 [-16.4, -9.5] (n 639) | seeing the failed code hurts | +6.7 [+2.5, +10.6] (n 639) | +6.6 [+2.1, +11.0] (n 639) |
| phi4mini|mamo | 1751 | 325 | 1.8% | 5.5% | 30.2% | 29.2% | 0.9% | -4.3 [-8.6, +0.3] (n 325) | no detectable fact use | +1.0 [-0.9, +2.8] (n 1751) | -29.3 [-31.8, -26.8] (n 1751) | seeing the failed code hurts | +28.4 [+26.0, +31.0] (n 1751) | +3.8 [+2.6, +5.0] (n 1751) |
| llama8b|mamo | 1757 | 849 | 5.9% | 2.7% | 6.0% | 4.8% | 3.4% | +2.7 [+0.6, +4.7] (n 849) | facts used | +1.1 [-0.2, +2.4] (n 1757) | -2.6 [-4.0, -1.3] (n 1757) | seeing the failed code hurts | +0.1 [-1.4, +1.7] (n 1757) | -3.2 [-4.6, -1.8] (n 1757) |
| q17b|bwor | 244 | 85 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] (n 85) | unresolved | +0.0 [+0.0, +0.0] (n 244) | +0.0 [+0.0, +0.0] (n 244) | unresolved | +0.0 [+0.0, +0.0] (n 244) | +0.0 [+0.0, +0.0] (n 244) |
| q4b|bwor | 201 | 119 | 4.0% | 3.5% | 5.0% | 3.5% | 4.0% | +0.8 [-2.6, +4.7] (n 119) | no detectable fact use | +1.5 [-1.4, +4.5] (n 201) | -1.0 [-5.2, +3.3] (n 201) | unresolved | +1.0 [-4.0, +5.4] (n 201) | -0.5 [-5.3, +3.4] (n 201) |
| q8b|bwor | 162 | 63 | 9.9% | 8.6% | 6.8% | 7.4% | 10.5% | +7.9 [+0.0, +17.6] (n 63) | unresolved | -0.6 [-6.2, +4.8] (n 162) | +3.7 [-2.0, +9.6] (n 162) | unresolved | -3.1 [-8.6, +2.4] (n 162) | -1.2 [-4.9, +2.5] (n 162) |
| granite8b|bwor | 186 | 120 | 2.7% | 3.8% | 7.5% | 6.5% | 2.2% | +1.7 [-3.2, +7.1] (n 120) | unresolved | +1.1 [-2.8, +5.6] (n 186) | -5.4 [-10.6, -1.0] (n 186) | seeing the failed code hurts | +4.8 [-0.5, +10.7] (n 186) | +1.1 [-2.6, +5.1] (n 186) |
| nemo4b|bwor | 227 | 11 | 2.6% | 0.9% | 2.2% | 1.3% | 4.0% | +0.0 [+0.0, +0.0] (n 11) | unresolved | +0.9 [-0.9, +2.7] (n 227) | +1.8 [-1.3, +4.9] (n 227) | unresolved | -0.4 [-3.1, +2.2] (n 227) | -1.8 [-4.1, +0.0] (n 227) |
| gemma3b|bwor | 164 | 75 | 0.0% | 1.2% | 1.8% | 1.2% | 0.0% | +1.3 [+0.0, +4.9] (n 75) | unresolved | +0.6 [-1.3, +2.9] (n 164) | -1.8 [-4.2, +0.0] (n 164) | unresolved | +1.8 [+0.0, +4.2] (n 164) | +1.2 [+0.0, +3.2] (n 164) |
| phi4mini|bwor | 245 | 175 | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | +0.0 [+0.0, +0.0] (n 175) | no detectable fact use | -0.4 [-1.2, +0.0] (n 245) | +0.0 [+0.0, +0.0] (n 245) | unresolved | +0.0 [+0.0, +0.0] (n 245) | +0.0 [+0.0, +0.0] (n 245) |
| llama8b|bwor | 201 | 94 | 0.5% | 1.0% | 1.5% | 1.5% | 0.5% | -1.1 [-3.4, +0.0] (n 94) | unresolved | +0.0 [-1.5, +1.5] (n 201) | -1.0 [-3.0, +1.0] (n 201) | unresolved | +1.0 [+0.0, +2.5] (n 201) | +0.5 [-1.0, +2.4] (n 201) |
| q17b|logior | 275 | 70 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] (n 70) | unresolved | +0.0 [+0.0, +0.0] (n 275) | +0.0 [+0.0, +0.0] (n 275) | unresolved | +0.0 [+0.0, +0.0] (n 275) | +0.0 [+0.0, +0.0] (n 275) |
| q4b|logior | 250 | 114 | 4.8% | 1.2% | 3.2% | 3.6% | 6.4% | -0.9 [-4.9, +2.8] (n 114) | no detectable fact use | -0.4 [-2.4, +1.6] (n 250) | +3.2 [-0.4, +7.2] (n 250) | unresolved | -1.6 [-4.9, +1.2] (n 250) | -3.6 [-7.5, +0.0] (n 250) |
| q8b|logior | 216 | 76 | 3.7% | 4.6% | 7.9% | 6.5% | 5.1% | +6.6 [+0.0, +14.1] (n 76) | unresolved | +1.4 [-2.3, +5.2] (n 216) | -2.8 [-7.5, +2.1] (n 216) | unresolved | +4.2 [-0.5, +8.9] (n 216) | +0.9 [-2.7, +5.1] (n 216) |
| granite8b|logior | 225 | 133 | 5.3% | 2.2% | 3.1% | 2.7% | 1.3% | +0.0 [-3.0, +3.0] (n 133) | no detectable fact use | +0.4 [-1.4, +2.3] (n 225) | -1.8 [-4.9, +0.9] (n 225) | unresolved | -2.2 [-5.3, +0.9] (n 225) | -3.1 [-6.6, +0.0] (n 225) |
| nemo4b|logior | 243 | 16 | 0.8% | 0.8% | 1.2% | 1.6% | 0.8% | +0.0 [+0.0, +0.0] (n 16) | unresolved | -0.4 [-1.9, +0.8] (n 243) | -0.4 [-2.1, +1.3] (n 243) | unresolved | +0.4 [-1.3, +2.2] (n 243) | +0.0 [-1.6, +1.7] (n 243) |
| gemma3b|logior | 222 | 70 | 0.0% | 1.8% | 0.0% | 0.5% | 0.5% | -1.4 [-4.8, +0.0] (n 70) | unresolved | -0.5 [-1.4, +0.0] (n 222) | +0.5 [+0.0, +1.4] (n 222) | unresolved | +0.0 [+0.0, +0.0] (n 222) | +1.8 [+0.4, +3.7] (n 222) |
| phi4mini|logior | 270 | 155 | 0.4% | 0.0% | 0.7% | 0.4% | 0.0% | +0.6 [+0.0, +2.1] (n 155) | no detectable fact use | +0.4 [+0.0, +1.1] (n 270) | -0.7 [-1.9, +0.0] (n 270) | unresolved | +0.4 [-0.7, +1.8] (n 270) | -0.4 [-1.1, +0.0] (n 270) |
| llama8b|logior | 248 | 133 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] (n 133) | no detectable fact use | +0.0 [+0.0, +0.0] (n 248) | +0.0 [+0.0, +0.0] (n 248) | unresolved | +0.0 [+0.0, +0.0] (n 248) | +0.0 [+0.0, +0.0] (n 248) |
| q17b|optc | 383 | 107 | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | +0.9 [+0.0, +3.0] (n 107) | no detectable fact use | +0.3 [+0.0, +0.8] (n 383) | -0.3 [-0.8, +0.0] (n 383) | unresolved | +0.3 [+0.0, +0.8] (n 383) | +0.0 [+0.0, +0.0] (n 383) |
| q4b|optc | 351 | 93 | 1.7% | 1.1% | 3.1% | 2.3% | 4.3% | +1.1 [-2.5, +4.9] (n 93) | unresolved | +0.9 [-0.9, +2.7] (n 351) | +1.1 [-1.4, +3.6] (n 351) | unresolved | +1.4 [-0.6, +3.5] (n 351) | -0.6 [-2.3, +1.1] (n 351) |
| q8b|optc | 293 | 130 | 7.8% | 4.8% | 6.8% | 4.4% | 4.1% | +0.8 [-4.2, +5.8] (n 130) | unresolved | +2.4 [-0.7, +5.8] (n 293) | -2.7 [-6.8, +0.7] (n 293) | unresolved | -1.0 [-4.8, +3.4] (n 293) | -3.1 [-7.0, +0.7] (n 293) |
| granite8b|optc | 280 | 116 | 7.9% | 5.0% | 6.8% | 8.2% | 1.4% | -8.6 [-15.8, -1.9] (n 116) | no detectable fact use | -1.4 [-5.2, +2.4] (n 280) | -5.4 [-8.6, -2.2] (n 280) | seeing the failed code hurts | -1.1 [-5.2, +2.8] (n 280) | -2.9 [-7.1, +1.0] (n 280) |
| nemo4b|optc | 347 | 55 | 1.2% | 0.6% | 2.6% | 4.0% | 1.7% | -3.6 [-9.4, +0.0] (n 55) | unresolved | -1.4 [-3.4, +0.3] (n 347) | -0.9 [-2.6, +0.9] (n 347) | unresolved | +1.4 [+0.0, +3.2] (n 347) | -0.6 [-2.0, +0.9] (n 347) |
| gemma3b|optc | 310 | 69 | 0.0% | 1.0% | 1.0% | 1.3% | 0.0% | +0.0 [+0.0, +0.0] (n 69) | unresolved | -0.3 [-1.0, +0.0] (n 310) | -1.0 [-2.3, +0.0] (n 310) | unresolved | +1.0 [+0.0, +2.3] (n 310) | +1.0 [+0.0, +2.3] (n 310) |
| phi4mini|optc | 372 | 202 | 0.0% | 0.5% | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] (n 202) | no detectable fact use | +0.0 [+0.0, +0.0] (n 372) | +0.0 [+0.0, +0.0] (n 372) | unresolved | +0.0 [+0.0, +0.0] (n 372) | +0.5 [+0.0, +1.3] (n 372) |
| llama8b|optc | 358 | 119 | 0.0% | 0.0% | 0.6% | 0.3% | 0.0% | +0.8 [+0.0, +2.8] (n 119) | no detectable fact use | +0.3 [+0.0, +0.9] (n 358) | -0.6 [-1.4, +0.0] (n 358) | unresolved | +0.6 [+0.0, +1.4] (n 358) | +0.0 [+0.0, +0.0] (n 358) |


### Mechanism: FRESH+FB fix rate per CHEAP failure category (E-0231 A API, B env, C status, D contract, E runs-but-wrong, X own code)

| cell | A | A informative | A uninformative | B | C | D | E | X |
|---|---|---|---|---|---|---|---|---|
| q17b|optibench | 0% (512) | 0% (208) | 0% (304) | 0% (11) | - | 5% (39) | - | 3% (39) |
| q4b|optibench | 10% (374) | 11% (342) | 3% (32) | 14% (7) | - | 12% (41) | - | 23% (13) |
| q8b|optibench | 20% (306) | 20% (243) | 17% (63) | 50% (2) | - | 46% (54) | - | 30% (10) |
| granite8b|optibench | 24% (479) | 24% (456) | 13% (23) | 0% (2) | - | 0% (2) | - | 0% (20) |
| nemo4b|optibench | 9% (512) | 8% (64) | 9% (448) | 7% (45) | - | 0% (1) | - | 4% (27) |
| gemma3b|optibench | 4% (338) | 3% (259) | 5% (79) | 10% (20) | - | 0% (1) | - | 0% (26) |
| phi4mini|optibench | 1% (347) | 1% (320) | 0% (27) | 29% (7) | - | 14% (122) | - | 2% (66) |
| llama8b|optibench | 5% (283) | 4% (200) | 5% (83) | 0% (4) | - | 6% (99) | - | 4% (52) |
| q17b|mamo | 0% (1709) | 0% (1543) | 0% (166) | 0% (2) | - | 0% (19) | - | 0% (224) |
| q4b|mamo | 32% (1247) | 32% (1209) | 8% (38) | - | - | 13% (83) | - | 18% (50) |
| q8b|mamo | 49% (555) | 55% (368) | 38% (187) | - | - | 50% (323) | - | 27% (30) |
| granite8b|mamo | 47% (703) | 48% (656) | 28% (47) | - | - | - | - | 30% (50) |
| nemo4b|mamo | 13% (1358) | 14% (1117) | 11% (241) | - | - | 0% (5) | - | 7% (153) |
| gemma3b|mamo | 18% (364) | 20% (202) | 14% (162) | - | - | - | - | 11% (275) |
| phi4mini|mamo | 22% (486) | 17% (323) | 33% (163) | 0% (1) | - | 37% (978) | - | 23% (286) |
| llama8b|mamo | 6% (1333) | 7% (832) | 5% (501) | 10% (30) | - | 5% (280) | - | 4% (114) |
| q17b|bwor | 0% (193) | 0% (82) | 0% (111) | 0% (5) | - | 0% (13) | - | 0% (33) |
| q4b|bwor | 6% (144) | 5% (117) | 7% (27) | 0% (2) | - | 0% (24) | - | 6% (31) |
| q8b|bwor | 8% (106) | 13% (61) | 2% (45) | 0% (4) | - | 8% (26) | - | 0% (26) |
| granite8b|bwor | 8% (152) | 10% (114) | 3% (38) | - | - | 0% (2) | - | 6% (32) |
| nemo4b|bwor | 1% (153) | 0% (10) | 1% (143) | 2% (42) | - | 0% (1) | - | 6% (31) |
| gemma3b|bwor | 2% (121) | 3% (71) | 0% (50) | 0% (17) | - | 0% (2) | - | 4% (24) |
| phi4mini|bwor | 0% (181) | 0% (175) | 0% (6) | 0% (4) | - | 0% (11) | - | 0% (49) |
| llama8b|bwor | 2% (130) | 1% (88) | 2% (42) | - | - | 2% (40) | - | 0% (31) |
| q17b|logior | 0% (215) | 0% (70) | 0% (145) | 0% (1) | - | 0% (13) | - | 0% (46) |
| q4b|logior | 2% (184) | 3% (114) | 1% (70) | 0% (1) | - | 7% (29) | - | 6% (36) |
| q8b|logior | 7% (168) | 9% (74) | 5% (94) | 100% (1) | - | 17% (23) | - | 0% (24) |
| granite8b|logior | 3% (173) | 4% (124) | 2% (49) | - | - | - | - | 2% (52) |
| nemo4b|logior | 1% (180) | 0% (15) | 1% (165) | 0% (23) | - | 0% (1) | - | 3% (39) |
| gemma3b|logior | 0% (119) | 0% (64) | 0% (55) | 0% (53) | - | - | - | 0% (50) |
| phi4mini|logior | 1% (165) | 1% (152) | 0% (13) | 0% (1) | - | 8% (12) | - | 0% (92) |
| llama8b|logior | 0% (170) | 0% (118) | 0% (52) | 0% (2) | - | 0% (20) | - | 0% (56) |
| q17b|optc | 0% (238) | 0% (106) | 0% (132) | 0% (4) | - | 0% (20) | - | 1% (121) |
| q4b|optc | 2% (257) | 2% (92) | 2% (165) | 0% (4) | - | 8% (24) | - | 5% (66) |
| q8b|optc | 5% (211) | 5% (129) | 5% (82) | 0% (1) | - | 6% (16) | - | 14% (65) |
| granite8b|optc | 5% (185) | 4% (113) | 6% (72) | 0% (1) | - | 0% (1) | - | 11% (93) |
| nemo4b|optc | 2% (268) | 0% (52) | 2% (216) | 0% (9) | - | 17% (6) | - | 5% (64) |
| gemma3b|optc | 0% (144) | 0% (65) | 0% (79) | 0% (105) | - | - | - | 5% (61) |
| phi4mini|optc | 0% (217) | 0% (200) | 0% (17) | 0% (1) | - | 0% (11) | - | 0% (143) |
| llama8b|optc | 0% (213) | 1% (116) | 0% (97) | 0% (4) | - | 0% (30) | - | 1% (111) |

### Failure types in the generated rows (results/failure_types.md; code/examples_exec2.py)
Type = execution status + last exception class (re = runtime error), "ran, wrong value" = status ok but not correct, "truncated" = finish length. Last column: mean of the per-row mean sampled-token log-prob.

| model | arm | rows | correct | top failure types | mean lp_mean correct / wrong |
|---|---|---|---|---|---|
| q17b | FRESH+FB | 3457 | 13 | re:AttributeError 1403, re:TypeError 1088, re:other 188, re:ModuleNotFoundError 174, ran | -0.059 / -0.065 |
| q17b | FRESH+SYM | 3457 | 12 | re:AttributeError 1756, re:TypeError 812, re:ModuleNotFoundError 235, re:other 139, truncated 86 | -0.061 / -0.066 |
| q17b | FRESH+FB+CODE | 3457 | 1 | re:AttributeError 1454, re:TypeError 1084, re:other 280, re:ModuleNotFoundError 106, ran | -0.007 / -0.008 |
| q4b | FRESH+FB | 2617 | 492 | re:AttributeError 1242, ran, wrong value 344, re:TypeError 169, re:ModuleNotFoundError 134 | -0.039 / -0.056 |
| q4b | FRESH+SYM | 2617 | 260 | re:AttributeError 1464, ran, wrong value 296, re:ModuleNotFoundError 181, re:TypeError 169 | -0.042 / -0.055 |
| q4b | FRESH+FB+CODE | 2617 | 507 | re:AttributeError 1198, ran, wrong value 342, re:TypeError 164, re:ModuleNotFoundError 148 | -0.003 / -0.007 |
| q8b | FRESH+FB | 1951 | 582 | re:other 350, ran, wrong value 330, re:AttributeError 276, re:TypeError 178 | -0.047 / -0.072 |
| q8b | FRESH+SYM | 1951 | 563 | ran, wrong value 338, re:AttributeError 329, re:other 299, re:TypeError 164 | -0.046 / -0.069 |
| q8b | FRESH+FB+CODE | 1951 | 607 | re:other 343, re:AttributeError 294, ran, wrong value 278, re:TypeError 165 | -0.006 / -0.011 |
| granite8b | FRESH+FB | 1947 | 499 | re:AttributeError 526, ran, wrong value 261, re:TypeError 218, re:other 189 | -0.059 / -0.065 |
| granite8b | FRESH+SYM | 1947 | 437 | re:AttributeError 681, ran, wrong value 201, re:TypeError 198, re:other 194 | -0.055 / -0.065 |
| granite8b | FRESH+FB+CODE | 1947 | 346 | re:AttributeError 704, re:TypeError 273, re:other 218, ran, wrong value 152 | -0.016 / -0.014 |
| nemo4b | FRESH+FB | 2918 | 254 | re:AttributeError 990, re:TypeError 743, ran, wrong value 318, re:ModuleNotFoundError 144 | -0.105 / -0.156 |
| nemo4b | FRESH+SYM | 2918 | 222 | re:AttributeError 1118, re:TypeError 620, ran, wrong value 304, re:ModuleNotFoundError 245 | -0.105 / -0.150 |
| nemo4b | FRESH+FB+CODE | 2918 | 241 | re:AttributeError 1363, re:TypeError 570, ran, wrong value 236, re:other 157 | -0.049 / -0.076 |
| gemma3b | FRESH+FB | 1720 | 116 | re:AttributeError 737, re:TypeError 257, ran, wrong value 251, re:other 116 | -0.025 / -0.034 |
| gemma3b | FRESH+SYM | 1720 | 158 | re:AttributeError 650, ran, wrong value 291, re:TypeError 272, re:other 98 | -0.027 / -0.035 |
| gemma3b | FRESH+FB+CODE | 1720 | 20 | re:AttributeError 439, re:TypeError 406, re:ModuleNotFoundError 219, re:other 213, ran | -0.004 / -0.018 |
| phi4mini | FRESH+FB | 3180 | 553 | re:other 1284, re:SyntaxError 355, ran, wrong value 301, re:TypeError 231 | -0.144 / -0.170 |
| phi4mini | FRESH+SYM | 3180 | 534 | re:other 1300, re:SyntaxError 383, ran, wrong value 329, re:AttributeError 194 | -0.147 / -0.166 |
| phi4mini | FRESH+FB+CODE | 3180 | 17 | ran, wrong value 1166, re:other 921, re:SyntaxError 367, re:TypeError 234 | -0.168 / -0.066 |
| llama8b | FRESH+FB | 3002 | 131 | re:TypeError 1070, re:AttributeError 728, ran, wrong value 590, re:other 168 | -0.156 / -0.149 |
| llama8b | FRESH+SYM | 3002 | 115 | re:TypeError 1049, re:AttributeError 807, ran, wrong value 558, re:other 168 | -0.159 / -0.151 |
| llama8b | FRESH+FB+CODE | 3002 | 68 | re:TypeError 1032, ran, wrong value 628, re:AttributeError 599, re:other 186 | -0.117 / -0.109 |

Observed in the signals: FRESH+FB+CODE rows have per-row lp_mean near 0 on every model (q4b -0.003 / -0.007 correct / wrong vs FRESH+FB -0.039 / -0.056; gemma3b -0.004 / -0.018; q17b -0.007 / -0.008), i.e. lower-entropy outputs when the failed program is in the prompt; phi4mini FRESH+FB+CODE is the exception (-0.168 / -0.066) and its dominant failure type changes to "ran, wrong value" (1,166 of 3,180 rows, vs 301 for FRESH+FB).

### Examples (results/examples.md; same problem and seed across the three arms)
### phi4mini x mamo, mamo_complex-100 seed 2: FRESH+FB right, FRESH+FB+CODE wrong

- FRESH+FB: correct True, status ok, finish stop, answer 96.0 (gold 96.0), out tokens 1108, lp_mean -0.115, lp_min -4.27, share lp<-1 0.034; fact informative True; CHEAP status re; error tail: ``
- FRESH+SYM: correct False, status re, finish stop, answer None (gold 96.0), out tokens 1107, lp_mean -0.120, lp_min -5.43, share lp<-1 0.037; fact informative True; CHEAP status re; error tail: `SyntaxError: closing parenthesis ')' does not match opening parenthesis '['`
- FRESH+FB+CODE: correct False, status re, finish stop, answer None (gold 96.0), out tokens 1071, lp_mean -0.004, lp_min -1.63, share lp<-1 0.001; fact informative True; CHEAP status re; error tail: `AttributeError: 'Objective' object has no attribute 'Solve'`

### q4b x mamo, mamo_complex-142 seed 2: FRESH+FB right, FRESH+SYM wrong

- FRESH+FB: correct True, status ok, finish stop, answer 394338.00000000006 (gold 394338.0), out tokens 863, lp_mean -0.031, lp_min -1.68, share lp<-1 0.007; fact informative False; CHEAP status ok; error tail: ``
- FRESH+SYM: correct False, status ok, finish stop, answer NBS (gold 394338.0), out tokens 921, lp_mean -0.039, lp_min -2.09, share lp<-1 0.009; fact informative False; CHEAP status ok; error tail: `[cons_linear.c:17812] ERROR: coefficient of variable <x_1> in constraint <auto_c_000000015> is infinite, consider adjusting the infinity threshold`
- FRESH+FB+CODE: correct False, status ok, finish stop, answer 378586.83 (gold 394338.0), out tokens 849, lp_mean -0.001, lp_min -0.58, share lp<-1 0.000; fact informative False; CHEAP status ok; error tail: ``

### q8b x optibench, optibench-0 seed 1: FRESH+FB wrong, FRESH+SYM right

- FRESH+FB: correct False, status re, finish stop, answer None (gold 3600.0), out tokens 517, lp_mean -0.147, lp_min -2.43, share lp<-1 0.052; fact informative False; CHEAP status re; error tail: `AttributeError: module 'cvxpy' has no attribute 'Equality'`
- FRESH+SYM: correct True, status ok, finish stop, answer 3600.0 (gold 3600.0), out tokens 440, lp_mean -0.173, lp_min -2.43, share lp<-1 0.052; fact informative False; CHEAP status re; error tail: ``
- FRESH+FB+CODE: correct False, status re, finish stop, answer None (gold 3600.0), out tokens 382, lp_mean -0.012, lp_min -1.95, share lp<-1 0.003; fact informative False; CHEAP status re; error tail: `TypeError: list indices must be integers or slices, not Variable`

### gemma3b x mamo, mamo_complex-0 seed 1: all wrong (FRESH+FB, FRESH+FB+CODE)

- FRESH+FB: correct False, status re, finish stop, answer None (gold 57.0), out tokens 742, lp_mean -0.013, lp_min -1.95, share lp<-1 0.001; fact informative False; CHEAP status re; error tail: `TypeError: Solver.Objective() takes 1 positional argument but 3 were given`
- FRESH+SYM: correct False, status re, finish stop, answer None (gold 57.0), out tokens 742, lp_mean -0.014, lp_min -2.18, share lp<-1 0.003; fact informative False; CHEAP status re; error tail: `TypeError: Solver.Objective() takes 1 positional argument but 3 were given`
- FRESH+FB+CODE: correct False, status re, finish stop, answer None (gold 57.0), out tokens 647, lp_mean -0.000, lp_min -0.00, share lp<-1 0.000; fact informative False; CHEAP status re; error tail: `TypeError: Objective.SetMinimization() takes 1 positional argument but 2 were given`


## Deviations from the prereg
- FRESH+FB+CODE on a CHEAP row with no program block: the code block reads "(the earlier reply contained no program block)" (the prereg does not cover this case).
- Smoke ran all three new arms (prereg sanity (3) says "both new arms", written before FRESH+FB+CODE was added).
- >T family hull: "all single-pass, one-repair and >T policies of E-0243" read as CHEAP, THINK, FB-1, SD-1, SD+C-1, SYM-C-1, RESAMPLE-1, CHEAP>T, X-1>T, X-1-AGREE (E-0243's SC-3 / DIFF / DOC-1 not included: they exist for Qwen3 only, not for Nemotron); + FRESH+SYM>T + FRESH+FB.
- score.py's win row reads models_winning >= 2 only; the prereg's extra condition (>= 1 non-Qwen winner) is applied in metrics.json decision.call. If they differ, metrics.json is the registered call.
- Rows also store sampled-token log-prob summaries (logprobs=True; sampling unchanged) and the last 4,000 characters of the reply text.
- Weights: Qwen3, granite, gemma from each server's /SSD/huggingface pool; Phi-4-mini, Nemotron-3-Nano-4B, unsloth Llama-3.1-8B downloaded from the same HF repos into the container tmpfs where the pool lacks them (gpu-server has no Phi / Nemotron / unsloth Llama; gs11 no granite / Nemotron / unsloth Llama). Phi-4-mini therefore loads from gs11's pool copy on gs11 and from the download on gpu-server (E-0244 also mixed both). Slurm lines download into container /tmp if the node pool lacks the model.
- 8B models (Qwen3-8B, granite, Llama) run one server per GPU (7 lines each) instead of packed pairs; small models packed two per GPU at 0.45 as in the sources. Sampling, caps and seeds unchanged.

## Problems / what a fix round needs
- Smoke r1: the client venv has no huggingface_hub (download failed for Phi / Nemotron / Llama); 5 other lanes stopped by me (exact PIDs: lane.sh TERM, then the orphaned gen.py clients) to re-smoke on fixed code. r2: gs11's container lacked the optc task CSV (gemma optc failed). r3: passed, then launch_full.sh changed (8B unpacked) -> r4 on the final code. All superseded rows were wiped; superseding launch lines carry `supersedes`.
- Slurm lines for models missing from a node's /SSD pool download weights into container /tmp at start (~15 GB for Llama; ~15 min observed on gpu-server); a failed download exits 9 and the line needs a requeue. Queue order puts Phi / Nemotron / Llama at the gs end and pool models (Qwen3, gemma, granite) at the Slurm end.
- Raw rows will total ~550 MB uncompressed in nlp_data/rloop_raw/E-0246/raw (62,376 rows x ~8.8 KB); build246.py reads .jsonl, so compress only after the verdict.
- Smoke observation (mechanics only): a cell whose bootstrap gain is constant (se = 0) but not all-zero gets lcb = ucb = gain from maxt_band (smoke: granite8b x bwor, 5 problems, FUTILE). The registered boundary rule covers only all-zero cells; the full run should be checked for any se = 0 cell.
- exec_2 bookkeeping: gpu-server_pull.sh renames the pulled container file to results/jobs_<node>.jsonl, but on the gs11 pull it overwrote the gpu-server copy (the container-side name is the same on both servers), so results/jobs_gpu-server.jsonl is gone locally; every end line it carried is already in jobs.jsonl. Login-node watchers of the six gs11 lanes and four smoke lanes (gpu-server_watch.sh, started by exec_1; pids 1944732, 1977560, 2232774, 2295928, 2334190, 2338688, 2354727, 2410788, 2510919, 2573644) were still polling at the end of exec_2 because `kill -0` succeeds on the zombie container pids; not killed by me. If one ends it appends a duplicate end line ("watcher"); finalize reads the last line per run id.
- finalize.sh removed the container-side weights / staged source rows on gpu-server and gs11. Raw rows (~550 MB) remain uncompressed in nlp_data/rloop_raw/E-0246/raw (compress after the PI's check).
- 2026-12-07 PI (user: gpu-server /SSD cleanup): unsloth/Meta-Llama-3.1-8B-Instruct deleted from gpu-server /SSD/huggingface; a rerun must point lane.sh to meta-llama/Llama-3.1-8B-Instruct (same weight shards; tokenizer files differ).
