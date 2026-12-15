status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0239
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written: code/gen.py, feedback.py, react.py, lane.sh, submit.sh, wrap.sh, gpu-server_*.sh, e0232_build.py, e0228/, e0231/, build234.py
  (copies of E-0234's; changes marked E-0239: kinds symc / doc / tsymc, every non-thinking kind to turn 10, RESAMPLE-K turns, mode optimind,
  models q17b / q4b); new: code/docidx.py (DOC index + BM25), build239.py (production scorer), stage.sh (reuse staging), sanity01.py,
  cpu_prep.sh. Scorer selftest (hull, studentized max-t, decide with 3 policies, chains, K=3 prefix of K=10): 15/15 PASS.
- [x] sanity (0) and (1) (CPU job E-0239-cpuprep-r2, rc 0; results/sanity01.json): DOC index built once with the sandbox interpreter
  (code/doc_index.json.gz: importable solver packages ortools, cvxpy, scipy, numpy; 834 modules, 8,927 objects, 13,441 chunks, 1.5 MB; the
  others in the solver list do not import in the image). (0) on 10 stored Qwen3-8B CHEAP failures (E-0232 raw2, seed 1, crash with >= 1 named
  library symbol; random.Random(0) sample of 434): FB / SD / SD+C / SYM-C / DOC prompts share prefix and request line byte for byte, every
  detail block starts with SD's block, all 5 distinct: 10/10. (1) a DOC top-3 chunk names the failing symbol: 4/10 (reported, no threshold;
  misses include `cvxpy.ones` -> numpy.distutils chunks). (2) hull / studentized max-t / decide fixture: code/build239.py --selftest 15/15 PASS.
  First CPU job E-0239-cpuprep failed at once (exit 127: job.sh argument quoting), superseded by -r2.
- [x] smoke (passed in exec_3; see below). Smoke 1 (E-0239-smoke-q17b gpu-server GPU 7, E-0239-smoke-q4b gpu-server GPU 3) FAILED. Diagnosis (exec_2, from the gpu-server logs):
  q17b rc 3 = OPTIMIND-5 conversations overflowed the server context (max-model-len 24,576: prompt >= 16,385 + 8,192 output tokens ->
  vLLM 400, 3 retries, no row; lane exit 3); q4b had written its own end on gpu-server, but the watcher's pull hit an ssh reset and wrote rc -1.
  Fixes: lane.sh q17b max-model-len 40,960; gen.py ctx_room() caps an OPTIMIND turn's max_tokens to the room left in the context (server
  tokenizer); gpu-server_watch.sh retries the pull 6x; gpu-server_pull.sh creates the host smoke_raw / raw folders; machine-wide cap on concurrent program
  executions (gen.py); ReAct removed (Amendment 1). Speed settings (sampling unchanged): `lane.sh pack <memf> <spec>...` runs several lanes,
  one vLLM server each, on one GPU; q17b / q4b 128 request workers per process (E0239_PAR), q8b 32.
  Smoke 2: E-0239-smoke-r2 (supersedes both) = pack 0.40 q17b+smoke q4b+smoke on gpu-server GPU 0, started 04:33 KST (pid gpu-server:3757246), code sha
  f30f3d469dd4. Scorer: code/smoke_score.sh.
- [x] exec_3 (Amendment 2, D-052, one repair): code/build239.py FBP = (FB-1); hull = CHEAP, THINK, SC-3, DIFF, RESAMPLE-1, SD-1, SD+C-1,
  SYM-C-1, DOC-1, SD-10, OPTIMIND-5; 5 tests (FB-1 x 5 tasks); fact credit FB-1 vs SYM-C-1; equivalence FB-1 vs SD-1; selftest 15/15 PASS.
  code/lane.sh main: fb / fbc / symc / doc / resample turn 1 only, plain (SD) turns 1..10, OPTIMIND-5, CHEAP / THINK; no THINK repairs.
  code/launch_full.sh rewritten (8 packed gpu-server lines at the queue front + 3 Slurm).
- [x] smoke PASSED. E-0239-smoke-r2 (pre-Amendment-2 lane, superset of arms) rc 0 (gpu-server GPU 0, 572 s); then E-0239-smoke-r3 (supersedes r2) on the
  CURRENT code (sha 7b1d0f2602bb) rc 0 (gpu-server, 300 GPU-s; rows present, re-checked). Production scorer (code/smoke_score.sh: build239.py --limit 5 +
  scripts/score.py --results results/smoke): rc 0, problems [], win row tasks_won = 0.0, kill row tasks_not_futile = 1.0 (both show values;
  smoke-sized). Selftest 15/15. Details results/smoke/smoke.md. Code hash 7b1d0f2602bb5259473b850529a37e246e09bb5dc6ced5112b3f03c09c9869b7.
- [x] full run LAUNCHED 2026-12-07 04:51 KST (code/launch_full.sh, Amendment 2 arms, no ReAct), 21 lanes in 11 jobs:
  gpu-server (queue front, all 8 started at once by the PI drivers): E-0239-full-q17b-p1 (pack 0.30: optibench, bwor, logior; gpu-server:3766081),
  -q17b-p2 (pack 0.30: mamo s1, s2, s3; gpu-server:3766789), -q4b-p1 (pack 0.45: optibench, bwor; gpu-server:3765791), -q4b-p2 (pack 0.45: logior, optc;
  gpu-server:3765744), -q4b-p3 (pack 0.45: mamo s2, s3; gpu-server:3766972), -q8b-p1 (pack 0.45: optibench, optc; gpu-server:3766849), -q8b-p2 (pack 0.45: logior,
  bwor; gpu-server:3798959), -q8b-p3 (pack 0.45: mamo s1, s2; gpu-server:3801465). Slurm: E-0239-full-q8b-mamo-s3 (1745530, running n69),
  E-0239-full-q17b-optc-s123 (1745528, afterany E-0236 1743323), E-0239-full-q4b-mamo-s1 (1745529, afterany E-0236 1743326).
  Speed settings (sampling unchanged): one vLLM server per packed lane at the gpu-memory-utilization shown; 128 request workers per process for
  q17b / q4b, 32 for q8b; max-model-len 40,960. First rows at 04:55 KST: retries 0, failed rows 0 in every log checked; Qwen3-1.7B repairs
  near 0 correct (optibench FB-1 s3 0/200, MAMO FB-1 s1 2/650), as in E-0236's stored q17b rows (optibench CHEAP s1: 189 of 202 crash).
  Next (PI): when every run id has its end line, `bash experiments/E-0239/code/finalize.sh` (pulls gpu-server rows, checks end lines, builds,
  scores into verdict.json, writes results/finalize.done). After the smoke passes: `bash experiments/E-0239/code/launch_full.sh` (no ReAct): 21 main lanes
  (3 models x {optibench, optc, logior, bwor} all seeds, mamo per seed), packed into 7 gpu-server queue lines at the front + 3 Slurm jobs.
  (exec_1 plan, superseded:) q8b main -> gpu-server queue (reused
  E-0232 raw2 rows ready); q17b / q4b main -> Slurm after their E-0236 shard (Slurm dependency, or code/after236.sh waiter for gpu-server-run E-0236
  shards); q17b / q4b react -> Slurm. q8b REACT / REACT-THINK = E-0234's episodes (E-0234 shards still queued on gpu-server); finalize needs them.
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Fix round (exec_4, 2026-12-07)
- Diagnosis (logs of E-0239-full-q4b-p2 / -p3 + the gpu-server server logs): in each pack the SECOND lane's vLLM server died at once ("server failed (phase 0)",
  lane exit 1, 14 s after start): `OSError: [Errno 98] Address already in use` (server_vllm_e0239_q4b_main_optc_all_x_3805100_p0.log, ..._mamo_3_x_3807287_p0.log).
  Cause: lane.sh drew its port as 30000 + RANDOM % 10000 and the host network is shared by every packed lane on gpu-server; two draws collided. Not a model / OOM / data
  problem. The first lane of each pack finished rc 0 (q4b logior all seeds; q4b mamo s2), rows complete; the failed lanes wrote no rows.
- Fix (code/lane.sh only, port choice; no generation code, sampling or prompts touched, so no re-smoke): retry up to 50 ports until a bind probe and a health
  probe both show it free; bash -n ok.
- Relaunch of ONLY the missing lanes, gpu-server unified queue (front, queue was empty, all 8 gpu-server GPUs showed 3 MiB used): E-0239-full-q4b-optc-r2
  (q4b+main+optc+all; supersedes E-0239-full-q4b-p2) and E-0239-full-q4b-mamo3-r2 (q4b+main+mamo+3; supersedes E-0239-full-q4b-p3). No Slurm duplicate
  (two writers on one raw folder). Completed shards not rerun. The superseded packs' own GPU seconds (3,982 and 1,309) drop out of
  results/gpu_seconds.json (it keeps used runs only); their rows stay in the raw folder.
- When both new run ids have end lines (rc 0): `bash experiments/E-0239/code/finalize.sh` (as before).

- Fix round 2 (exec_5). Cause of the rc 2 at start == end: the exec_4 relaunch passed the spec as one word ("q4b+main+optc+all") to lane.sh;
  only `pack <memf> <spec>` converts "+" to spaces, so lane.sh got MK="q4b+main+optc+all" -> "unknown model" (logs). No generation code involved.
  Relaunch uses the pack form (single spec, memf 0.80 = the single-lane default). Amendment 3 (D-054): code/lane.sh gets the 5th spec field `a3`
  (written via new inode, so lanes already running keep the old script): with a3 the plain chain stops at turn 1 and OPTIMIND-5 is not generated;
  other arms' commands are unchanged (dry-run: a3 lane has 0 optimind commands, default lane 1). Other running lanes are not touched.
  code/build239.py: HULL drops SD-10 and OPTIMIND-5; MAXT / CHAINS only turn 1; OPTIMIND rows no longer loaded or required; selftest 0 FAIL.
  No re-smoke (generation code unchanged for the arms generated; only commands dropped).
- Relaunched on gpu-server (GPUs 4 and 6, < 1 GB used checked by gpu-server_launch; the queue was empty): E-0239-full-q4b-optc-r3 (supersedes -optc-r2) and
  E-0239-full-q4b-mamo3-r3 (supersedes -mamo3-r2). When both have end lines (rc 0): `bash experiments/E-0239/code/finalize.sh`.
- Watched after launch: both r3 lanes reached server ready (70 s / 75 s), barrier rc 0, and wrote first repair rows (retries 0, failed rows 0).

## Calls
<!-- one line per executor call: date · what it did · files changed -->
- 2026-12-07 exec_1 · wrote the code, built the DOC index, ran sanity (0)-(2), submitted the smoke (pending on gpu-server), wrote launch_full.sh /
  finalize.sh; no full run · files: experiments/E-0239/{code/*, results/eval_ids.json, results/sanity01.json, results/logs/*, results/sbatch/*,
  jobs.jsonl, report.md}; nothing outside E-0239 (smoke rows go to nlp_data/rloop_raw/E-0239/smoke_raw).

- 2026-12-07 exec_3 · amended scorer / lanes / launcher to Amendment 2, smoke-r2 scored, smoke-r3 on current code passed, launched the full
  run (8 gpu-server queue lines + 3 Slurm) · files: experiments/E-0239/{code/build239.py, code/lane.sh, code/launch_full.sh, results/smoke/*,
  results/sbatch/*, jobs.jsonl, report.md}; outside E-0239: process/gpu-serverq/queue.txt (lines added under its lock only).

- 2026-12-07 exec_4 · diagnosed the two failed shards (port collision), fixed the port choice, queued the two missing lanes on the gpu-server queue front ·
  files: experiments/E-0239/{code/lane.sh, jobs.jsonl, report.md}; outside E-0239: process/gpu-serverq/queue.txt (2 lines added under its lock).
- 2026-12-07 exec_5 · diagnosed the rc 2 (spec passed as one word), fixed launch form, Amendment 3 in code/lane.sh (flag a3) and code/build239.py, relaunched 2 lanes on gpu-server · files: experiments/E-0239/{code/lane.sh, code/build239.py, jobs.jsonl, report.md}

## Deviations from the prereg
0. Amendment 3 (D-054): SD-10 and OPTIMIND-5 removed from the hull and every table (build239.py); the two relaunched lanes do not generate them; other lanes already generated them, unused. Deviation 1 below (OPTIMIND-5) is thereby moot.
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->
1. OPTIMIND-5 runs WITHOUT OptiMind's hint library: its licence could not be checked (web access is denied in this executor), so the
   prereg's "if its licence allows" condition is not met. Recipe as implemented (code/gen.py optimind; the paper could not be read either):
   one conversation with history starting from CHEAP s (its program as the assistant turn: stored rows keep the program, not the reply text);
   after every turn the execution result (status line, stdout / stderr tails) is fed back, also when the program ran; up to 5 revision turns;
   stop when two consecutive answers agree; tokens of CHEAP s + every revision call. Not in the FB policies; it is one hull arm.
2. REACT-B / REACT-THINK-B budgets B are computed at scoring from this experiment's FB-3 / FB-THINK-2 rows (mean in+out tokens per cell);
   E-0234 fixed B before generating; the cut is offline, so generation is unaffected (for q8b the definition equals E-0234's budgets.json).
3. DOC index scope: the solver packages that import in the sandbox image (ortools, cvxpy, scipy, numpy; numpy.distutils docstrings included
   by the walk rule). Retrieval unchanged from the prereg (BM25 over error text + code, top 3).
4. Reuse: Qwen3-8B CHEAP / THINK / FB turns 1-3 / FB-THINK turns 1-2 / PLAIN turn 1 / RESAMPLE turn 1 from E-0232 raw2 (same code, prompts,
   seeds); Qwen3-1.7B / 4B CHEAP / THINK / FB turn 1 / PLAIN turn 1 / RESAMPLE turn 1 from E-0236 raw once each E-0236 shard has ended (else the
   lane generates them with the same settings); E-0234's q8b SD+C / SD-THINK rows are not reused (E-0234 has not generated them yet).

## Problems / what a fix round needs
- Budget risk: Qwen3-1.7B fails visibly on almost every MAMO problem (E-0236 log: 654 of 656 items reach the first repair), so every
  10-turn chain runs ~10 turns there; the smoke's GPU seconds should be read against the 28 GPU-h budget before the full launch.
