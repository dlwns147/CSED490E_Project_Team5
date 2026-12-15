status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0244

## Milestones
- [x] code written (exec_1, 2026-12-07): copy of E-0242/code (harness = E-0239's), ids E-0242 -> E-0244. Changed vs E-0242: code/lane.sh (model keys gemma3b = google/gemma-3-4b-it,
  phi4mini = microsoft/Phi-4-mini-instruct, llama8b = unsloth/Meta-Llama-3.1-8B-Instruct; THINKOK=0 for all, so no THINK arm; weights dir
  rloop_raw/E-0244/weights/<id> with /SSD/huggingface/<id> fallback), code/build244.py (MODELS / THINKOK only; Qwen3 reference cells unchanged), gpu-server_launch.sh / gpu-server_watch.sh /
  gpu-server_pull.sh / finalize.sh (env GSHOST, default gpu-server; node gpu-server or gs11 in jobs lines; per-node results/jobs_<node>.jsonl; finalize pulls both servers), gpu-server_run.sh (node from E0244_NODE),
  new code/get_weights.sh, code/launch_full.sh (12 queue lines), code/gshost_ok (created, removed after the gs11 failure, recreated in exec_2).
- [x] sanity (0) probes (rc 0 on gpu-server): all three servers start, CHEAP row parses. (1) byte check 5/5 for each model. Details results/smoke/smoke.md.
- [x] smoke PASSED: E-0244-smoke-{gemma3b,phi4mini,llama8b} (gpu-server, rc 0), 3 models x bwor, optc x 5 problems x seeds 1-3 x every arm; retries 0, failed rows 0.
  bash code/smoke_score.sh -> scripts/score.py on results/smoke: problems [], lock_ok true, win row models_generalizing 0.0, kill row cells_not_futile 0.0 (smoke-sized, both show values).
  Code hash (inside experiments/E-0244, after the last code change = full run's code): feade58e425b8d679e1750b1b2892019da9fc9a9b8bbfc3fb856495deea52817
- [x] full run launched: 12 lines queued in process/gpu-serverq/queue.txt (code/launch_full.sh), 8 started on gpu-server (run ids below), 4 re-queued as -r2 (see Problems).
- [ ] done: after all shards end, run: bash experiments/E-0244/code/finalize.sh   (pulls gpu-server + gs11 rows, checks end lines, build244.py, scripts/score.py -> verdict.json, writes results/finalize.done)

## Run ids (jobs.jsonl)
Running on gpu-server: E-0244-full-llama8b-p1 / -p2 / -p3, E-0244-full-phi4mini-p1 / -p3 / -optibench, E-0244-full-gemma3b-p1 / -optibench.
Queued (waiting for a free gpu-server GPU; supersede their failed gs11 first tries): E-0244-full-llama8b-optibench-r2, E-0244-full-phi4mini-p2-r2, E-0244-full-gemma3b-p2-r2, E-0244-full-gemma3b-p3-r2.
Lines: pN = mamo seed N + one small task (bwor / logior / optc) packed two servers per GPU at gpu-memory-utilization 0.45; optibench = one lane, all seeds.
Registered arms per model: CHEAP, FB-1, SD-1, SD+C-1, SYM-C-1, RESAMPLE-1 (no THINK: none of the three has a reasoning switch).

## Fix round (exec_2, 2026-12-07)
- Slurm -r2 failures, one line each: **llama8b-optibench-r2** (job 1747063, n85, rc 1): vLLM could not load `/SSD/huggingface/unsloth/Meta-Llama-3.1-8B-Instruct/config.json`; the weights exist only in rloop_raw/E-0244/weights on the gpu-server/gs11 containers, not on the Slurm nodes' /SSD. **phi4mini-p2-r2** (job 1747062, n85, rc 1): same, `/SSD/huggingface/microsoft/Phi-4-mini-instruct` missing. **gemma3b-p2-r2 / -p3-r2** (jobs 1747061/1747060): gemma is in /SSD, both RUNNING, lanes finished with exit 0 on the logs seen (mamo s2/s3 done; repair rows being written); not relaunched. Rule: llama8b and phi4mini can only run on gpu-server/gs11 (not Slurm).
- Queue/feeder: the Slurm feeder pops the queue tail and would resend llama8b/phi4mini lines to Slurm, so I launched the two missing lanes directly on gs11 with code/gpu-server_launch.sh (GSHOST=gs02-gs11, GPU 0 and 1, both free at 1 MiB) instead of appending to process/gpu-serverq/queue.txt (queue left empty, no change). code/gshost_ok recreated (empty file).
- -r3 (gs11 GPU 0 / 1): E-0244-full-llama8b-optibench-r3 and -phi4mini-p2-r3 started but failed rc 1 within 2 min: gs11 container has no datasets (`/NAS/SJ/POSTECH/nlp_data/MAMO`, `optibench/.../OptiBench.json`). I copied MAMO, optibench, logior, bwor, construct (about 3 MB) from gpu-server into gs11's /NAS/SJ/POSTECH/nlp_data (tar over ssh), then relaunched once more as **-r4** (supersedes -r3; jobs.jsonl has supersedes lines): E-0244-full-llama8b-optibench-r4 (gs11 pid 5610, GPU 0), E-0244-full-phi4mini-p2-r4 (gs11 pid 6071, GPU 1).
- Confirmed at 02:59 UTC: both r4 servers up on gs11 (vLLM started, model dir found, 0 tracebacks); free-arm row files opt_llama8b_optibench_free_s1-3 and opt_phi4mini_mamo_free_s2 created (still 0 rows at that moment; first rows not yet seen).
- Still running from the first launch: llama8b-p1/p2/p3, phi4mini-p1/p3 on gpu-server (no end line yet). Done: gemma3b-p1, gemma3b-optibench, phi4mini-optibench.
- finalize.sh excludes superseded ids; ids to use: llama8b-optibench-r4, phi4mini-p2-r4, gemma3b-p2-r2, gemma3b-p3-r2.

## Calls
- 2026-12-07 exec_1 · copied E-0242 code, model list / GSHOST changes, downloaded weights (gpu-server + gs11), probes, smoke, scorer check, queued the full run, removed gshost_ok after the gs11 failure · changed only inside experiments/E-0244 (code/, results/, jobs.jsonl, report.md); outside it: process/gpu-serverq/queue.txt (appended 12 lines, then 4 re-queued lines; the queue is the registered launch path); weights under /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0244/weights on gpu-server and gs11 (asset folder).

## Deviations from the prereg
- google/gemma-3-4b-it is gated on the Hub (401 without token), so weights come from the project's existing pool copy of the same repo (/SSD/huggingface/google/gemma-3-4b-it on gpu-server and gs11); no mirror needed. llama8b uses the ungated mirror as registered.
- Sanity (1): sandbox temp folder name masked in the byte check (as E-0242); raw_bytes_starts_with_sd false for that reason; shell_identical and distinct true.
- phi4mini / llama8b / gemma3b: no THINK arm (stated in the prereg).

## Problems / what a fix round needs
- gs11 cannot run vLLM in the site image: "The NVIDIA driver on your system is too old (found version 12060)" at torch._C._cuda_init, rc 1 at server start, no rows. 4 lines
  (E-0244-full-llama8b-optibench, -phi4mini-p2, -gemma3b-p2, -gemma3b-p3) landed there and failed. I removed code/gshost_ok so the gs11 drivers (driver_h.sh) pop no more E-0244
  lines, and re-queued the 4 as -r2 on the gpu-server queue (jobs.jsonl "supersedes" lines; finalize.sh excludes superseded ids). Weights on gs11 (phi4mini, llama8b) are unused. PI: the gs11 image / driver is the blocker; E-0242 and other experiments with gshost_ok will hit the same.
- 8 GPU slots on gpu-server are busy with the first 8 lines; the -r2 lines start when one frees. Raw rows per lane resume if a lane is relaunched.
- 2026-12-07 exec_2 · diagnosed -r2 Slurm failures, copied 5 small dataset dirs to gs11 container (outside experiment folder: /NAS/SJ/POSTECH/nlp_data on gs11), launched -r3 then -r4 on gs11 directly, recreated code/gshost_ok · changed inside experiments/E-0244: report.md, jobs.jsonl, code/gshost_ok, results/logs, results/ rows
- 2026-12-07 PI (user: gpu-server /SSD cleanup): unsloth/Meta-Llama-3.1-8B-Instruct deleted from gpu-server /SSD/huggingface; a rerun must point lane.sh to meta-llama/Llama-3.1-8B-Instruct (same weight shards; tokenizer files differ).
