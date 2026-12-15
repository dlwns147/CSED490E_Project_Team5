status: done              # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0232

## Milestones
- [x] code written: `code/feedback.py` (answer contract; FEEDBACK / PLAIN / REVISE builders; sandbox introspection), `code/gen.py` (copy of
  E-0230 gen.py: modes free / intok / repair), `code/lane.sh`, `code/wrap.sh`, `code/submit.sh` (GPU / CPU; bad nodes excluded),
  `code/gpu-server_launch.sh`, `code/gpu-server_run.sh`, `code/gpu-server_watch.sh`, `code/gpu-server_pull.sh`, `code/launch_full.sh`, `code/stage_reuse.py`,
  `code/sanity0.py`, `code/contract_check.py`, `code/build.py` (production scorer), `code/finalize.sh`; `code/e0228/` = unedited copy of
  experiments/E-0228/code; `code/e0231/classify.py` = unedited copy of E-0231's
- [x] sanity (0) PASS (Slurm CPU job E-0232-sanity0, 1740195, rc 0; re-run after the library-frame resolution change as E-0232-sanity0b,
  1740225, rc 0, 10 / 10): FEEDBACK on 10 stored E-0231 crashes (first row of each of the 10 most
  frequent crash subtypes): every named symbol resolved or marked unresolved, no code fence in any FEEDBACK text (results/sanity0.json)
- [x] sanity (1) PASS: build.py --selftest 19 / 19 (hull fixture 656 x +4 pt, 504 x -7 pt -> -0.78 pt; +4 pt cell gain kept; free disposal;
  contract: NBS is an answer, two NBS agree; planted OURS / OURS-PLAIN / REVISE / RESAMPLE / AGENT-3 / DIFF / SC-3 token charges)
- [x] smoke (sanity 2) PASS through the production scorer: E-0232-smoke4-oss20-gpu-server (gpt-oss-20b x BWOR, optc x 5 problems x seeds 1-3 x
  every stage, rc 0). Contract fixtures pass: terminal "No Best Solution" = answer; a diagnostic without a terminal answer = visible.
  score.py on results/smoke: every win / kill row has a value, problems [], lock_ok. Smoke code hash
  8ec78fac47862a082237f6db588168896e3c9c5c8f1ade869c6b33fa92f4c137 (results/smoke/smoke.md)
- [x] full run launched 2026-12-06 19:00 KST: 48 shards, on the same code (hash 8ec78fac...)
- [x] fix round 1 (exec_4): full-line contract parser, re-read (850 rows changed), doctest stripping, smoke5 PASS, 16 fix1 units rc 0,
  finalize.sh rc 0, score.py: **kill** (gain_vs_hull -3.77 pt [-4.46, -3.12])
- [x] done (exec_3): all 48 full-run shards ended rc 0; `code/finalize.sh` rc 0 (48 run ids in results/finalize.done; build.py: 0 problems
  with missing rows in all 15 cells, 3,480 units); `scripts/score.py` -> verdict.json: **kill**, problems [], units 3480 / 3480

## Fix round 1 (exec_4; audit_1 blocking: answer contract) — done
- Cause: the reader (run_nlopt.value_of on the last stdout line) took the last numeric substring of the line and accepted "no best solution"
  anywhere in it, for routing, feedback and grading. Fix: one full-line parser in code/feedback.py (`parse_line` / `answer_of`): the last
  non-empty stdout line of a program that ran, whitespace-stripped, must be one bare number (regex `[-+]?(\d+(\.\d*)?|\.\d+)([eE][-+]?\d+)?`,
  no commas, no nan / inf) or exactly `No Best Solution`; anything else is a visible failure. Routing, FEEDBACK and grading all call it; it reads
  the stored stdout, never the stored pred. gen.py's new rows use it for pred / correct; build.py's E-0231 categories read the contract's answer.
- Re-read of every stored terminal line (code/fix1_reread.py; results/fix1/reread.json, changed_rows.md): 36,409 evaluated rows; 850 change from
  answer to visible failure, none change otherwise (the full-line contract accepts a subset of what the old reader accepted). CHEAP: 428
  (148 / 142 / 138 by seed; the audit counted 427). All 850 are Qwen3-8B rows; gpt-oss-20b and Qwen3-32B-AWQ: 0. Typical lines:
  "Optimal objective value: 34.0", "Optimal total cost: 36500.0", "Minimum total cost: 1320.0 thousand yuan", printed expressions.
  Counts per model x task x stage x seed: results/fix1/changed_rows.md.
- Non-blocking (worked examples in FEEDBACK): `strip_examples` drops doctest lines (">>>" and their output / continuation lines up to the next
  blank line) and "Example" / "Examples" / "Example(s)" sections from each introspected docstring before the 600-character cut (same function
  in the sandbox introspection and the fixtures). Stored FEEDBACK prompts whose docs it changes: 1 (gpt-oss-20b, OptiBench, FB1, seed 2: the
  math.hypot doctest the audit found); that row was dropped and is regenerated (no later turn existed). Fixtures added (build.py --selftest
  24 / 24; contract_check.py `labelled_value`, `doctest stripped`).
- raw2 (~/SJ/POSTECH/nlp_data/rloop_raw/E-0232/raw2) = raw with shard files merged and the dropped row removed (raw is unchanged).
  Units with newly reached rows (code/fix1_need.py -> results/fix1/need.json, first level only; later turns follow in the job): 16 = Qwen3-8B
  x 5 tasks x 3 seeds + gpt-oss-20b OptiBench s2. Each reruns the unchanged lane unit command on raw2; gen.py's write_all skips every row
  already present, so only the newly reached FEEDBACK 1-3, PLAIN, REVISE, RESAMPLE and thinking-FEEDBACK 1-2 rows are generated (THINK
  fallbacks need no generation: THINK s exists for every problem). No shard is replaced (no "supersedes").
- Smoke (results/smoke/smoke.md): E-0232-smoke5-q8b-gpu-server (gpu-server GPU 0, rc 0) + build on smoke rows + score.py: every win / kill row has a value,
  problems []. Smoke code hash 700c420f0d85...; fix1 launch hash 44e5e08adf50... (only finalize.sh / fix1_launch.sh / fix1_hashes.sh differ);
  generation / scoring subset hash b8fc030a9598... for both (old subset: 722d5cdc75d9..., results/fix1/code_hashes.md: per file, old and new).
  The old generation files (mtime <= 18:53) predate the 19:00 full launch and equal the gpu-server copy, so all 48 old shards + s1g ran the old subset.
- Launched 2026-12-06 23:37 KST (results/fix1/launch.log): E-0232-fix1-q8b-mamo-s1 (gpu-server GPU 0, < 1 GB at start; GPU 7 had 90 GB used by
  another user: not used), Slurm (--exclude=n46,n62,n63,n64): E-0232-fix1-q8b-mamo-s3 (1742245), -q8b-mamo-s2 (1742246), -q8b-optibench-s1..s3
  (1742247-49), -q8b-bwor-s2, s3 (1742250, 51), -q8b-logior-s2 (1742252), -q8b-bwor-s1 (1742253), -q8b-optc-s2 (1742254), -q8b-logior-s1, s3
  (1742255, 56), -q8b-optc-s3 (1742257), -q8b-optc-s1 (1742259), -oss20-optibench-s2 (1742261).
- E-0232-fix1-q8b-mamo-s1 (gpu-server GPU 0) failed at vLLM start, rc 1, no rows: another experiment's server (e0233, gpu-server gpu_choice.log)
  started on GPU 0 in the same minute; CUDA OOM at engine init. Resubmitted as E-0232-fix1-q8b-mamo-s1b (Slurm 1742411, "supersedes"); it stayed PENDING (Priority) after the other 15 ended, so it was
  cancelled before start and launched as E-0232-fix1-q8b-mamo-s1c on gpu-server GPU 7 (3 MiB used at the check; pid gpu-server:3550728; "supersedes" s1b).
- All 16 in-use fix1 units ended rc 0 (E-0232-fix1-q8b-mamo-s1c on gpu-server; the other 15 on Slurm). New rows generated: 2,025 = FEEDBACK 1 / 2 / 3:
  428 / 150 / 112, PLAIN 428, REVISE 428, RESAMPLE 428, thinking FEEDBACK 1 / 2: 21 / 29, + 1 regenerated FEEDBACK 1 row (the doctest one).
  After them, code/fix1_need.py finds 0 missing rows (results/fix1/need_after.log). GPU: 2.17 GPU-h for the 16 units (+ 0.33 GPU-h smoke5);
  total over all in-use shards 50.75 GPU-h (budget 40).
- finalize.sh rc 0 (64 in-use run ids = 48 full-run + 16 fix1, all rc 0; results/finalize.done); build from raw2: 0 problems with missing
  rows, 3,480 units; `scripts/score.py` -> verdict.json: **kill**, problems [].

### Before / after (pooled, problem-weighted, 3,480 problems; before = results/fix1/before/, after = results/)
| arm | accuracy before | accuracy after | Δ pt | in+out tok before | after | out tok before | after | correct (of 3480) before | after |
|---|---|---|---|---|---|---|---|---|---|
| CHEAP | 57.39% | 54.55% | -2.84 | 1039 | 1039 | 570 | 570 | 1997 | 1898 |
| THINK | 66.59% | 66.46% | -0.13 | 6656 | 6656 | 6189 | 6189 | 2317 | 2313 |
| SC-3 | 76.95% | 76.84% | -0.11 | 19967 | 19967 | 18568 | 18568 | 2678 | 2674 |
| DIFF | 71.54% | 71.42% | -0.12 | 5925 | 6194 | 4734 | 4988 | 2490 | 2485 |
| AGENT-3 | 68.18% | 67.99% | -0.19 | 2171 | 2288 | 934 | 974 | 2373 | 2366 |
| AGENT-THINK-2 | 78.30% | 78.11% | -0.19 | 8356 | 8409 | 7531 | 7577 | 2725 | 2718 |
| RESAMPLE | 72.86% | 72.63% | -0.23 | 5865 | 6205 | 4438 | 4731 | 2536 | 2528 |
| REVISE | 72.04% | 71.90% | -0.14 | 6701 | 7107 | 4895 | 5209 | 2507 | 2502 |
| OURS | 72.81% | 72.95% | +0.14 | 6286 | 6531 | 4343 | 4496 | 2534 | 2539 |
| OURS-PLAIN | 72.47% | 72.23% | -0.24 | 6361 | 6920 | 4492 | 4952 | 2522 | 2514 |

| decision row | before | after |
|---|---|---|
| gain_vs_hull (in+out, decision) | -3.91 pt | **-3.77 pt** |
| paired bootstrap 95% [gain_lcb, gain_ucb] | [-4.62, -3.31] | **[-4.46, -3.12]** |
| verdict (WIN iff >= +0.01 and lcb > 0; KILL iff ucb < 0) | kill | **kill** |
| output-tokens-only hull (reported) | -2.36 pt [-3.03, -1.92] | -2.12 pt [-2.77, -1.61] |
| OURS-PLAIN vs the same hull (in+out) | -4.35 pt | -5.05 pt |
| per model (in+out): Qwen3-8B / gpt-oss-20b / Qwen3-32B-AWQ | -3.62 / -1.90 / -6.20 | -3.22 / -1.90 / -6.20 |

Per task (in+out; same paired bootstrap on that task's 3 cells, code/pertask_ci.sh on raw2; reported only; before in results/fix1/before/pertask):

| task | n | before in+out [95%] | after in+out [95%] | after out-only [95%] |
|---|---|---|---|---|
| optibench | 606 | -2.52 [-4.33, -1.12] | -2.81 [-4.54, -1.19] | -0.85 [-2.48, +0.65] |
| mamo | 1968 | -0.64 [-1.24, -0.18] | -0.43 [-0.98, +0.07] | +0.04 [-0.49, +0.51] |
| bwor | 246 | -9.31 [-13.51, -5.84] | -8.91 [-12.98, -5.54] | -5.73 [-9.23, -3.11] |
| logior | 276 | -12.39 [-15.86, -9.22] | -12.38 [-15.79, -9.21] | -8.15 [-10.87, -5.90] |
| optc | 384 | -13.26 [-16.67, -9.92] | -12.95 [-16.19, -9.76] | -8.56 [-11.41, -6.04] |

Gate acceptance after (per seed row): DIFF 49.6% accepted, 10.3% wrong among accepted; OURS 64.3% / 11.7%; OURS-PLAIN 58.8% / 12.1%;
RESAMPLE 60.8% / 12.1%; REVISE 54.3% / 11.2%.

Mechanism after (same columns as the exec_3 table below; full counts: metrics.json "mechanism"):
| category | rows | visible | FEEDBACK fix | PLAIN fix | REVISE fix | RESAMPLE fix | THINK correct | FEEDBACK in+out tok | THINK in+out tok | FEEDBACK answers that are wrong |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 2098 | 2098 | 31% | 23% | 12% | 24% | 53% | 2189 | 8821 | 38% |
| B | 180 | 180 | 35% | 28% | 7% | 28% | 40% | 2035 | 8217 | 44% |
| C | 457 | 0 | - | - | - | - | 37% | - | 8233 | - |
| D | 499 | 497 | 60% | 16% | 12% | 32% | 67% | 1576 | 7609 | 22% |
| E | 1180 | 0 | - | - | - | - | 36% | - | 7409 | - |
| F | 5695 | 0 | - | - | - | - | 83% | - | 5204 | - |
| X | 331 | 331 | 19% | 21% | 16% | 20% | 41% | 3312 | 10757 | 55% |

The per-cell tables (all arms, accuracy, out / in+out tokens, APT, correct, tokens per correct, GPU-s per shard) are in results/table_e0232.md.
The "Results (exec_3)" section below is the pre-fix reading, kept for the record; the after values above supersede it.

## Full run (exec_1-3; ended)
One shard = one model x task x seed. CHEAP s runs first, then its FEEDBACK turns 1-3, PLAIN, REVISE and RESAMPLE. Concurrently, THINK s runs,
then its thinking-FEEDBACK turns 1-2. The seed-1 shard also measures the base prompts' input tokens. Qwen3-32B-AWQ x MAMO splits THINK and its
repairs into halves per seed; CHEAP and the cheap repairs run in half 0.
- gpu-server (GPU < 1 GB used checked right before each start; matched sandbox): E-0232-q32b-mamo-s1-h0 (GPU 0) and E-0232-q32b-mamo-s2-h0
  (GPU 7). Both vLLM servers came up; reuse of the stored CHEAP s1 rows was confirmed (30 of 656 visible failures sent to the repair arms).
  Each has a login-node watcher (code/gpu-server_watch.sh; pids in jobs.jsonl) that pulls rows and logs and appends the end line.
- Slurm: the other 46 shards (-p RTX6000ADA,L40S,A6000,RTXPro6000, --exclude=n46,n62,n63). At launch all 46 were PENDING (Priority).
- Run ids (job id or gpu-server pid): E-0232-q32b-mamo-s1-h0 (gpu-server:3486247), E-0232-q32b-mamo-s2-h0 (gpu-server:3486502), E-0232-q32b-mamo-s3-h0 (1740429), E-0232-q32b-mamo-s1-h1 (1740430), E-0232-q32b-mamo-s2-h1 (1740431), E-0232-q32b-mamo-s3-h1 (1740432), E-0232-q32b-optibench-s1 (1740433), E-0232-q32b-optibench-s2 (1740434), E-0232-q32b-optibench-s3 (1740435), E-0232-q32b-bwor-s1 (1740436), E-0232-q32b-bwor-s2 (1740437), E-0232-q32b-bwor-s3 (1740438), E-0232-q32b-logior-s1 (1740439), E-0232-q32b-logior-s2 (1740440), E-0232-q32b-logior-s3 (1740441), E-0232-q32b-optc-s1 (1740442), E-0232-q32b-optc-s2 (1740443), E-0232-q32b-optc-s3 (1740444), E-0232-q8b-optibench-s1 (1740445), E-0232-q8b-optibench-s2 (1740446), E-0232-q8b-optibench-s3 (1740447), E-0232-q8b-mamo-s1 (1740448), E-0232-q8b-mamo-s2 (1740449), E-0232-q8b-mamo-s3 (1740450), E-0232-q8b-bwor-s1 (1740451), E-0232-q8b-bwor-s2 (1740452), E-0232-q8b-bwor-s3 (1740453), E-0232-q8b-logior-s1 (1740454), E-0232-q8b-logior-s2 (1740455), E-0232-q8b-logior-s3 (1740456), E-0232-q8b-optc-s1 (1740457), E-0232-q8b-optc-s2 (1740458), E-0232-q8b-optc-s3 (1740459), E-0232-oss20-optibench-s1 (1740460), E-0232-oss20-optibench-s2 (1740461), E-0232-oss20-optibench-s3 (1740462), E-0232-oss20-mamo-s1 (1740463), E-0232-oss20-mamo-s2 (1740464), E-0232-oss20-mamo-s3 (1740465), E-0232-oss20-bwor-s1 (1740466), E-0232-oss20-bwor-s2 (1740467), E-0232-oss20-bwor-s3 (1740468), E-0232-oss20-logior-s1 (1740469), E-0232-oss20-logior-s2 (1740470), E-0232-oss20-logior-s3 (1740471), E-0232-oss20-optc-s1 (1740472), E-0232-oss20-optc-s2 (1740473), E-0232-oss20-optc-s3 (1740474)
- Raw rows: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0232/raw. Smoke rows: .../E-0232/smoke_raw2.
- GPU seconds per shard come from each lane's "gpu-seconds" line (server start to lane end). finalize.sh collects them into
  results/gpu_seconds.json and the table.

## Results (exec_3; PRE-FIX reader, superseded by fix round 1 above; files now in results/fix1/before/)
Tokens are per problem, every call charged, 3 seeds averaged. APT = active parameters x in+out tokens (B x ktok; q8b 8.2, oss20 3.6,
q32b 32.8). Hull (decision) = CHEAP, THINK, SC-3, DIFF, AGENT-3, AGENT-THINK-2, RESAMPLE, REVISE (+ null point).

### Pooled (problem-weighted over the 15 cells, 3 models x 5 tasks; 3,480 problems)
| arm | accuracy | out tok | in+out tok | APT in+out | correct (of 3480) | in+out tok per correct |
|---|---|---|---|---|---|---|
| CHEAP | 57.39% | 570 | 1039 | 14.6 | 1997 | 1810 |
| THINK | 66.59% | 6189 | 6656 | 113.5 | 2317 | 9995 |
| SC-3 | 76.95% | 18568 | 19967 | 340.6 | 2678 | 25946 |
| DIFF | 71.54% | 4734 | 5925 | 87.9 | 2490 | 8282 |
| AGENT-3 | 68.18% | 934 | 2171 | 30.5 | 2373 | 3184 |
| AGENT-THINK-2 | 78.30% | 7531 | 8356 | 140.0 | 2725 | 10671 |
| RESAMPLE | 72.86% | 4438 | 5865 | 87.7 | 2536 | 8049 |
| REVISE | 72.04% | 4895 | 6701 | 98.7 | 2507 | 9302 |
| OURS | 72.81% | 4343 | 6286 | 93.8 | 2534 | 8634 |
| OURS-PLAIN | 72.47% | 4492 | 6361 | 94.5 | 2522 | 8777 |

Per-cell tables (all arms, same columns, and GPU-s per shard): results/table_e0232.md.

### Decision (registered rule: WIN iff gain_vs_hull >= +0.01 and gain_lcb > 0; KILL iff gain_ucb < 0)
- In+out tokens (decision): gain_vs_hull **-3.91 pt**, paired bootstrap 95% [lcb -4.62, ucb -3.31] (2,000 draws) -> **kill**.
- Output-only hull (reported): -2.36 pt [-3.03, -1.92].
- OURS-PLAIN vs the same hull (in+out): -4.35 pt.
- Per task (in+out; CI = same paired bootstrap on that task's 3 cells, code/pertask_ci.sh, results/pertask/<task>/; reported only):

| task | n (problems x models) | gain in+out [95%] | gain out-only [95%] |
|---|---|---|---|
| optibench | 606 | -2.52 [-4.33, -1.12] | -0.75 [-2.41, +0.55] |
| mamo | 1968 | -0.64 [-1.24, -0.18] | -0.31 [-0.90, +0.07] |
| bwor | 246 | -9.31 [-13.51, -5.84] | -6.16 [-9.76, -3.42] |
| logior | 276 | -12.39 [-15.86, -9.22] | -8.12 [-10.91, -5.88] |
| optc | 384 | -13.26 [-16.67, -9.92] | -8.84 [-11.73, -6.14] |

- Per model (in+out, point): Qwen3-8B -3.62 pt; gpt-oss-20b -1.90 pt; Qwen3-32B-AWQ -6.20 pt.

### OURS vs the repair / gate comparators (pooled, from the table above)
| vs | Δacc (OURS − arm) | Δ in+out tok | Δ out tok |
|---|---|---|---|
| RESAMPLE | -0.05 pt | +421 | -95 |
| REVISE | +0.77 pt | -415 | -552 |
| OURS-PLAIN | +0.34 pt | -75 | -149 |
| AGENT-3 | +4.63 pt | +4115 | +3409 |
| DIFF | +1.27 pt | +361 | -391 |

Gate acceptance (per seed row): DIFF accepted 53.2%, wrong among accepted 10.9%; OURS accepted 65.7%, wrong among accepted 12.2%; OURS-PLAIN
64.4% / 12.4%; RESAMPLE 64.2% / 12.2%; REVISE 58.1% / 11.7%.

### Mechanism (pooled over cells; one row per CHEAP-s row by E-0231 category; fix = first repair turn correct; THINK on the same rows)
| category | rows | visible | FEEDBACK fix | PLAIN fix | REVISE fix | RESAMPLE fix | THINK correct | FEEDBACK in+out tok | THINK in+out tok | FEEDBACK answers that are wrong |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 2098 | 2098 | 33% | 30% | 13% | 27% | 53% | 2189 | 8821 | 37% |
| B | 180 | 180 | 35% | 28% | 7% | 28% | 40% | 2035 | 8217 | 44% |
| C | 457 | 0 | - | - | - | - | 38% | - | 8233 | - |
| D | 72 | 69 | 49% | 52% | 52% | 48% | 67% | 1664 | 4903 | 29% |
| E | 1310 | 0 | - | - | - | - | 36% | - | 7608 | - |
| F | 5992 | 0 | - | - | - | - | 82% | - | 5316 | - |
| X | 331 | 331 | 20% | 21% | 17% | 20% | 41% | 3312 | 10757 | 55% |

"FEEDBACK answers that are wrong" = share of FEEDBACK repairs that produced an answer (not visible) whose answer is wrong (repaired-but-wrong).
THINK correct for C / E / F is over all rows of the category (none routed to repair). Full counts: metrics.json "mechanism".

### Cost
Total GPU-h over the 48 full-run shards: 48.16 (server start to lane end, results/gpu_seconds.json); + 0.10 GPU-h for the two gpu-server smoke runs.

## E-0230 container failures: cause and fix
Every failed E-0230 Slurm shard (the "No such container: user_nlp_<jobid>_..." logs) ran on node n46 or n62. On both, job.sh's
`docker run --gpus` fails at once: "failed to create the automatic CDI modifier ... error getting MIG mode: GPU requires reset". The
"No such container" lines are only job.sh's cleanup after that failed start. Every E-0230 shard on another node started normally.
Fix in this copy: `code/submit.sh` adds `--exclude=n46,n62,n63`. Every Slurm shard writes its own end line (sbatch body, outside docker).
gpu-server shards write their end line inside the container (results/jobs_gpu-server.jsonl). A login-node watcher (`code/gpu-server_watch.sh`, one ssh poll
every 5 min) copies the line to jobs.jsonl when the pid is gone.

## gpu-server sandbox = Slurm sandbox
The gpu-server container's venv has two packages that the Slurm image lacks: PuLP and gurobipy. Every other package and version is identical
(results/env_diff.txt; Slurm list from CPU job E-0232-piplist). The stored rows were made without PuLP: E-0231 counts 94 "library absent
(pulp)" crashes. The first gpu-server smoke (E-0232-smoke3-oss20-gpu-server) failed its contract fixture "absent_library" for this reason, rc 1, before
any generation. On gpu-server, lane.sh therefore runs programs with /root/venvs/e0232_sbx/bin/python (code/gpu-server_sbx.sh). This is a venv on the same
base python whose site-packages symlinks every llm_algo_poc entry except pulp and gurobipy. `import pulp` fails with the same traceback as on
Slurm, and cvxpy.installed_solvers() no longer lists GUROBI. The vLLM server and the client are unchanged.

## Reused stored rows (results/reuse.json, code/stage_reuse.py; 46 files, each covers every evaluated id)
- CHEAP: the 28 files E-0230 staged. These are x3 `free` s1-3 for q8b and oss20 x optibench / bwor / logior, and for q32b x optibench; x3
  `mip` s1 for the 3 models x MAMO; E-0228 raw `free` s1-2 for q8b and oss20 x optc. Settings match gen.py `free`, as E-0230 documented.
- THINK: x3 `thinkfree` s1-3 for q8b and oss20 x optibench / bwor / logior (18 files). These use run_nlopt.py `thinkfree` = P_FREE with the same
  seed formula and sandbox. Every truncated row stops at exactly 16,000 tokens, which is gen.py THINK's cap. The rows were written 10-20 / 10-22,
  after the 10-19 sandbox BLAS fix (0 cvxpy timeouts) and the 10-14 truncated-think fix.
- Not reused: E-0230's 4 N shards that are still running (q8b-bwor, q32b-optibench / optc / mamo). Their rows stay on the nodes' local stage
  until each job ends. q8b-bwor needs nothing from them (CHEAP and THINK are in x3). The q32b rows are generated here.
- Stored rows carry no input-token count. Each base prompt's input tokens come from gen.py `intok` (one max_tokens = 1 call per problem and
  template, run in the seed-1 shard; a measurement, not charged as output).

## Calls
- 2026-12-06 exec_1: wrote code/; found and fixed the E-0230 container-failure cause (n46 / n62 GPU reset; excluded); staged 46 reusable stored
  files; sanity (0) x2, (1), contract fixtures and the smoke (all pass after fixes: repair turn-3 chain bug, gpu-server PuLP / gurobipy sandbox); launched the
  48 full-run shards. Files changed: experiments/E-0232/{report.md, jobs.jsonl, code/*, results/{eval_ids.json (copy of E-0230's), reuse.json,
  sanity0.json, env_diff.txt, slurm_pip.txt, launch_full.log, smoke/*, logs/*, sbatch/*, jobs_gpu-server.jsonl}}. Outside the project root:
  ~/SJ/POSTECH/nlp_data/rloop_raw/E-0232/{raw (staged reuse copies + generated rows), smoke_raw2}. On gpu-server (container sj_nlp):
  /NAS/SJ/POSTECH/nlp/host/rloop/experiments/E-0232/{code, results}, /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0232/{raw, smoke_raw2} and
  /root/venvs/e0232_sbx (symlink venv). Nothing changed in poc/, E-0228, E-0230, E-0231, the kit, prereg.md or prereg.lock.

- 2026-12-06 exec_2: checked end lines (47 / 48 rc 0); re-launched E-0232-q8b-optibench-s1 as E-0232-q8b-optibench-s1g (gpu-server GPU 7); added
  smoke end lines; fixed launch-line detection in finalize.sh; gpu-server_launch.sh supersedes option. Files changed: experiments/E-0232/{report.md,
  jobs.jsonl, code/finalize.sh, code/gpu-server_launch.sh}. The launcher copied code/ to gpu-server (container sj_nlp, /NAS/SJ/POSTECH/nlp/host/rloop/experiments/E-0232).
- 2026-12-06 exec_3: verified E-0232-q8b-optibench-s1g rows (all 10 stage files complete, 0 failed rows) and 48 / 48 shards rc 0; ran
  finalize.sh and score.py (kill); added code/pertask_ci.sh (per-task bootstrap CIs via build.py --tasks; reported only, not the decision).
  Files changed: experiments/E-0232/{report.md, verdict.json, code/pertask_ci.sh, results/{per_unit.jsonl, metrics.json, table_e0232.md,
  build.log, gpu_seconds.json, finalize_runs.json, finalize.done, finalize.log, score.log, pertask/*, logs/* and jobs_gpu-server.jsonl (gpu-server pull)}}.

- 2026-12-06 exec_4 (audit_1 fix round): full-line answer parser; re-read of all stored rows; docstring example stripping; smoke5; launched 16
  fix1 units (all rc 0; one gpu-server start collision resubmitted); finalize.sh, pertask_ci.sh, score.py (kill). Files changed:
  experiments/E-0232/{report.md, jobs.jsonl, verdict.json, code/{feedback.py, gen.py, build.py, contract_check.py, lane.sh, gpu-server_launch.sh,
  gpu-server_pull.sh, finalize.sh, pertask_ci.sh, fix1_reread.py, fix1_need.py, fix1_launch.sh, fix1_hashes.sh}, results/{fix1/*, smoke/* (exec_1
  smoke files moved to smoke/exec1/), logs/*, sbatch/*, jobs_gpu-server.jsonl, per_unit.jsonl, metrics.json, table_e0232.md, build.log, score.log,
  finalize.log, finalize.done, finalize_runs.json, gpu_seconds.json, pertask/*}}. Code hash at the end: 0f70e285d54527683311b16b47039a0519523c2d9ed9bca776da0f70c7bd407a. Outside the project root: rloop_raw/E-0232/{raw2 (new), smoke_raw5
  (new)}; gpu-server container sj_nlp: E-0232 code/ copy, /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0232/{raw2, smoke_raw5}.

## Deviations from the prereg
- Repair prompts are single-turn: the original prompt + the latest failed program + [detail] + the fixed request "The program above did not
  produce a valid answer. Revise it." FEEDBACK and PLAIN add their detail before that sentence; REVISE adds none. So the three differ only in
  the detail. A failed program is re-executed (60 s / 4 GiB) to recover its full stderr, because stored rows keep only 300 characters. If the
  re-run's status differs from the stored one, the stored stdout / stderr are used instead.
- The FEEDBACK symbol lines also cover a symbol that does not exist (AttributeError / ImportError). Such a symbol is listed as "does not exist"
  with its parent's public names (dir(), first 600 characters), read by introspection. A symbol named by a library frame is resolved by the
  traceback's line number.
- E-0231 category C ("No Best Solution" printed) is an answer under the registered contract, so it is silent, not visible. The contract decides
  routing; the E-0231 categories are used only for the mechanism rows.

- E-0230's 4 running N shards were not reused. Their rows are staged on node-local disk until each job ends, so they were not readable at launch.
  The rows they would have supplied (q32b CHEAP / THINK on optc, mamo s2-3; q32b THINK on optibench) are generated here.
- Smoke on gpu-server (Slurm smoke pending on priority). gpu-server uses the matched sandbox; Slurm shards use the image's own python. Both have the same
  package set and versions (results/env_diff.txt).

## Problems / what a fix round needs
- E-0232-q32b-optibench-s3 (Slurm 1740435) failed at server start on n64, rc 1, no rows. Its allocated GPU already had 45 GB used, and vLLM
  refused to start (2.99 of 47.4 GiB free). n64 also hosts E-0230's running N-q32b-optibench. The shard was resubmitted as
  E-0232-q32b-optibench-s3b (Slurm 1740488, "supersedes" in its launch line, --exclude=n46,n62,n63,n64). The exclude list of the other
  pending jobs cannot be changed (scontrol: "Update of this parameter is not supported"). Any other shard that lands on that GPU will fail the
  same way within a minute, with no rows, and should be resubmitted like this one: `E0232_SUPERSEDES=<old id> E0232_EXCLUDE=n46,n62,n63,n64
  bash code/submit.sh <old id>b gpu "<lane args from its launch line>"`. code/submit.sh gained that E0232_SUPERSEDES option after the launch
  (launch plumbing only), and code/finalize.sh now skips the piplist helper job. Neither file is part of the smoked generation or scoring
  path. The code hash is now different from 8ec78fac...: only submit.sh and finalize.sh differ.
- A second shard, E-0232-q32b-optc-s3 (1740444), failed on n64 the same way. All 30 still-pending shards were then cancelled before start
  ("cancelled_before_start" lines) and resubmitted with n64 excluded under the run id + "r". Each new launch line names the run id it
  supersedes; E-0232-q32b-optc-s3 became E-0232-q32b-optc-s3r. Active set after this: 15 running, 31 pending (29 "r" ids, q32b-optc-s3r,
  q32b-optibench-s3b), plus the 2 gpu-server shards. finalize.sh uses every launched id that no later line supersedes.
- exec_2 check (2026-12-06 22:48 KST): 47 of the 48 full-run shards in use (no later line supersedes them) have an end line with rc 0.
  E-0232-q8b-optibench-s1 (Slurm 1740445) failed on n64 like the other two (rc 1; vLLM: 2.99 / 47.4 GiB free at start; no rows) and had not
  been resubmitted. It was re-launched as **E-0232-q8b-optibench-s1g** on gpu-server GPU 7 (pid gpu-server:3499070; login watcher 89059; "supersedes"
  in its launch line). GPU 0 had 3 MiB used at the first look but 8,563 MiB at the launcher's check, so it was not used. Its START stamp is
  in the gpu-server log. Smoke ids E-0232-smoke-oss20 (cancelled; log START + slurmstepd CANCELLED) and E-0232-smoke2-oss20 (cancelled before
  start, no log) got end lines with rc null.
- Launch-plumbing changes in exec_2, outside the smoked generation / scoring path: (a) code/gpu-server_launch.sh accepts E0232_SUPERSEDES, as
  submit.sh does. (b) code/finalize.sh found launch lines by status "running". The PI's reconcile rewrote those lines to done / failed,
  so it saw only 11 ids. It now takes every line with "cmd". Code hash now 42a1fa00c88296025fada18243cebc566293bc85cf18bd3fea213803582222d9.
- exec_3: E-0232-q8b-optibench-s1g ended rc 0 (gpu-server, 794 GPU-s); every stage file has its wanted rows and 0 failed rows (log). All 48 in-use shards rc 0. Finalized; nothing pending.
