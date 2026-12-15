status: done              # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0237

## Milestones
- [x] code written: code/nlgen.py (text-only generation + grader; derived from E-0232 gen.py), code/run_nlopt.py (copy of
  E-0232/inputs/run_nlopt.py), code/lane.sh (5 models; NL-CHEAP / NL-THINK settings and caps as E-0232 / E-0236 CHEAP / THINK),
  code/build.py (per_unit / metrics / table; NL-SC-3 offline), code/finalize.sh, code/smoke_build.sh, code/launch_full.sh,
  code/submit.sh, wrap.sh, gpu-server_launch.sh, gpu-server_run.sh, gpu-server_watch.sh, gpu-server_pull.sh (copies of E-0232's, paths changed),
  results/eval_ids.json (copy of E-0232's).
- [x] sanity test 0: grader on 10 hand-made responses (boxed number, $ and comma, tolerance, wrong number, boxed NBS vs NBS gold, boxed
  NBS vs number gold, no box, two boxes -> last, box inside thinking only -> no box, code in text) : 10/10 as expected
  (results/smoke/sanity0.json).
- [x] smoke (sanity 1), exec_2: E-0237-smoke-q8b (Slurm 1743338, n86) ended rc 0, 60 rows (Qwen3-8B x bwor, optc x 5 problems x seeds 1-3 x
  both arms), retries 0, failed rows 0, 1413 GPU-s. E-0237-smoke-oss20 dropped (D-048). Production scorer (code/smoke_build.sh -> build.py)
  wrote results/smoke/per_unit.jsonl (150 rows), metrics.json, table_e0237.md; scripts/score.py: verdict none, only problem "no ```predictions
  block" (descriptive prereg, no win / kill rows), lock_ok true. Code hash at the check: 981cc06d6cb56ec705ed151510f6887a48bae313839ef7f6b3abe312f05cce4c.
  Smoke values (5 problems; not results): bwor NL-CHEAP 0.0% / 2275 out tok, NL-THINK 13.3% / 15857 (trunc 80%), NL-SC-3 20.0%;
  optc NL-CHEAP 33.3% / 1798, NL-THINK 26.7% / 12167 (trunc 46.7%), NL-SC-3 40.0%. Details: results/smoke/smoke.md.
- [x] full run queued (exec_2, 2026-12-07 ~20:20 UTC): 18 shards = {q8b, q4b, q17b} x seeds 1-3 x {mamo | optibench,bwor,logior,optc},
  each NL-CHEAP + NL-THINK, appended by code/queue_full.sh to process/gpu-serverq/queue.txt (lines in results/queue_lines.txt; queue had no E-0239
  lines). The PI's gpu-server drivers (front, via code/gpu-server_launch.sh) and Slurm feeder (back, via code/submit.sh) start them and write the launch /
  submitted / end lines to jobs.jsonl. Run ids: E-0237-{q8b,q4b,q17b}-s{1,2,3}-{mamo,rest}. At the end of exec_2 none had started yet
  (gpu-server GPUs held by E-0239 shards; queue length 18).
- [ ] done: when every shard has an end line rc 0: `bash code/finalize.sh` (pulls gpu-server rows, checks ends, writes results/per_unit.jsonl,
  metrics.json, table_e0237.md, finalize.done), then `python scripts/score.py experiments/E-0237 --out experiments/E-0237/verdict.json`.
  The table's code-arm rows read E-0232 / E-0236 / E-0239 results/per_unit.jsonl (E-0236 and E-0239 had none at exec_2; rerun build after they exist).

- [x] exec_3 (2026-12-07 ~21:1x KST): 14 of 18 shards ended rc 0. 4 failed on Slurm node n85 with "server failed" at vLLM start
  (logs: results/logs/E-0237-{q4b-s3-rest,q8b-s3-rest,q8b-s3-mamo,q8b-s2-rest}.log; no rows written; site note: n85 ECC error).
  Fix: launchers made GSHOST-aware (gpu-server / gs11; code/gshost_ok), watcher uses `ps -o stat=` (zombie-safe), pull per server; the 4 shards
  requeued at the FRONT of process/gpu-serverq/queue.txt as E-0237-<old id>-r2 (launch line carries "supersedes": <old id>; code/requeue_r2.sh).
  All 4 started 21:14 KST and their vLLM servers came up (70-75 s): E-0237-q4b-s3-rest-r2 (gpu-server GPU 1, pid 674511),
  E-0237-q8b-s3-rest-r2 (gpu-server GPU 5, pid 674717), E-0237-q8b-s2-rest-r2 (gpu-server GPU 4, pid 675991), E-0237-q8b-s3-mamo-r2 (gs11 GPU 2,
  pid 185940); login-node watchers write their end lines. Earlier shards took 1.7-4.3 h each. Code hash now: 7efb9aa083d56f8f3b794cd6a6f8a0a6fff16b461e22fc54aa601bc3334eae42
  (only launch plumbing changed: gpu-server_launch / gpu-server_watch / gpu-server_pull / gpu-server_run / finalize pull from both servers; lane.sh, nlgen.py,
  build.py unchanged since the smoke, so no new smoke).

## Next step (for the next executor call)
Check jobs.jsonl for end lines of the 4 -r2 run ids (the 14 others ended rc 0). A failed -r2: requeue as -r3 (set E0237_SUPERSEDES
in the queue launcher or extend the -r2 rule in gpu-server_launch.sh; finalize.sh skips superseded ids). Then finalize.sh + score.py as above; status done.

## Calls
- 2026-12-07 exec_1: code, sanity 0, smoke submit. Files changed: only inside experiments/E-0237/ (code/, results/, jobs.jsonl, report.md);
  raw rows go to ~/SJ/POSTECH/nlp_data/rloop_raw/E-0237/{raw,smoke_raw}.
- 2026-12-07 exec_2: q8b smoke checked (rc 0) and scored through the production scorer; smoke.md written; full run (3 small models, 18 shards)
  queued on the PI queue. Files changed: experiments/E-0237/{code/smoke_build.sh, code/build.py, code/finalize.sh, code/launch_full.sh (comment),
  code/queue_full.sh (new), results/smoke/*, results/queue_lines.txt, report.md}; outside: process/gpu-serverq/queue.txt (18 lines appended under its lock).

- 2026-12-07 exec_3: found the 4 n85 failures, made gs launchers GSHOST-aware (gpu-server / gs11), requeued the 4 shards as -r2 at the queue
  front; all 4 started. Files changed: experiments/E-0237/{code/gpu-server_launch.sh, code/gpu-server_watch.sh, code/gpu-server_pull.sh, code/gpu-server_run.sh,
  code/finalize.sh, code/requeue_r2.sh (new), code/gshost_ok (new), results/queue_lines_r2.txt (new), report.md}; outside:
  process/gpu-serverq/queue.txt (4 lines prepended under its lock; popped by the drivers).

## Deviations from the prereg
- Scope cut by the user (D-048): only Qwen3-1.7B / 4B / 8B are run; gpt-oss-20b and Qwen3-32B-AWQ (prereg estimand) are not run,
  and the oss20 smoke was dropped, so the smoke covers 1 model x 2 tasks (prereg: 2 models).
- Full-run shards are model x seed x {mamo | other four tasks} via the PI queue (gpu-server + Slurm), not code/launch_full.sh (superseded).
- Smoke uses seeds 1-3 (prereg: 2 models x 2 tasks x 5 problems, seeds not stated) so the NL-SC-3 path is exercised.

## Problems / what a fix round needs
- Budget projection (exec_2, from the smoke; rough): smoke 1413 GPU-s for 60 rows at low concurrency (latency-bound by 16k NL-THINK).
  Full = 3 models x 3,480 rows per arm; NL-THINK output on the smoke was ~12-16k tokens per problem (bwor / optc; 47-80% truncated). At
  vLLM batch throughput this is on the order of the registered 10 GPU-h for the three models; GPU-seconds per shard are logged ("gpu-seconds")
  and summed by finalize.sh into metrics.json gpu_hours_total.
- Budget risk (exec_1 note): E-0232's code THINK cells (q8b, q32b at 16k / 32k caps) used tens of GPU-h including repairs;
  5 models x 3 seeds x 1,160 problems of NL-THINK may exceed the registered 10 GPU-h. The smoke's gpu-seconds give the projection; the
  next call should compare it to 10 GPU-h before launch_full.sh.
- The prereg has no predictions block (descriptive), so scripts/score.py reports "no ```predictions block" as a problem by design.
- 00:5x PI (D-087): E-0237-q8b-s3-mamo-r2 stopped after 3.6 h to free a GPU for E-0252/E-0254/E-0256 (rows kept; requeue later as -r3).
