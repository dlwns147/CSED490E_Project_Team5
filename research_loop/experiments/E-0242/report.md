status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0242

## Milestones
- [x] code written (exec_1, 2026-12-07): copies of E-0239's gen.py (only the default rows folder changed), feedback.py, e0232_build.py,
  build234.py, budgets.py, e0228/, e0231/, gpu-server_*.sh, submit.sh, wrap.sh (paths E-0242; gpu-server_launch.sh without reuse staging). Changed:
  code/lane.sh (three model keys; arms CHEAP, THINK only where the template has a reasoning switch, FB-1, SD-1, SD+C-1, SYM-C-1,
  RESAMPLE-1; groups main / smoke / probe / pack; model dir falls back to this experiment's gpu-server weight copy). New: code/probe.py
  (sanity 0), code/sanity1.py (sanity 1), code/build242.py (production scorer: per-cell hull incl. SYM-C-1 and THINK where run,
  studentized max-t over the cells that ran, models_generalizing, cells_not_futile, task transfer, mechanism strata vs Qwen3-8B E-0239
  rows, Qwen3 reference cells), smoke_score.sh, finalize.sh, launch_full.sh. Scorer selftest 11/11 PASS.
- [x] sanity (0): granite8b and nemo4b servers start in the site vLLM image and a CHEAP row parses; nemo4b thinking on/off both answer.
  **gemma4e4b cannot start** (see "Models"): NOT RUN. Sanity (1) byte check: granite8b 5/5, nemo4b 5/5 (sandbox temp folder name masked;
  see Deviations 3). Details results/smoke/smoke.md.
- [x] smoke PASSED: E-0242-smoke-granite8b (gpu-server, rc 0, 170 GPU-s), E-0242-smoke-nemo4b (gpu-server, rc 0, 266 GPU-s): 2 models x bwor, optc x
  5 problems x seeds 1-3 x every arm; retries 0, failed rows 0. `bash code/smoke_score.sh` -> scripts/score.py on results/smoke: problems [],
  lock_ok true, win row models_generalizing = 0.0, kill row cells_not_futile = 1.0 (both show values; smoke-sized). Code hash
  d60914e1e867ca36deda9aa845d9b3d8d95251bc292189e9ad804e94bba9f79b (= the full run's code_rev d60914e1e867).
- [x] full run LAUNCHED 2026-12-07 10:05 KST (`bash code/launch_full.sh`): 2 models x 5 tasks x seeds 1..3 = 14 lanes in 8 jobs.
  gpu-server (unified queue; all started 10:05-10:09 KST): E-0242-full-nemo4b-p1 (pack 0.45: mamo s1, bwor; GPU 1, gpu-server:4160805),
  -granite8b-p1 (mamo s1, bwor; GPU 5, gpu-server:4161108), -nemo4b-p2 (mamo s2, optc; GPU 3, gpu-server:4162336), -granite8b-p2 (mamo s2, logior;
  GPU 2, gpu-server:4164849), -nemo4b-p3 (mamo s3, logior; GPU 7, gpu-server:4166341), -granite8b-p3 (mamo s3, optc; GPU 6, gpu-server:4171951).
  Slurm: E-0242-full-granite8b-optibench (job 1746662, running on n85), E-0242-full-nemo4b-optibench (job 1746668, PENDING (Priority);
  the PI's Slurm feeder moved this queue line to Slurm). Checked at 10:12 KST: all 6 gpu-server pids alive, first rows written, retries 0,
  failed rows 0 (granite8b MAMO CHEAP s1 359/656, s2 363/656).
  **Finalize (PI, when all 8 run ids have rc 0 end lines): `bash experiments/E-0242/code/finalize.sh`** (pulls gpu-server rows, checks end lines,
  builds per_unit.jsonl / metrics.json / table_e0242.md with --models granite8b,nemo4b, scores into verdict.json, writes
  results/finalize.done, removes the gpu-server weight copy).
- [ ] done

## Models and THINK arm
- gemma4e4b = google/gemma-4-E4B-it: **NOT RUN.** The vLLM server fails at start in the site image: `Value error, The checkpoint you are
  trying to load has model type gemma4 but Transformers does not recognize this architecture` (image Transformers 4.57.6; the checkpoint
  was written with 5.5.0.dev0). Same error on gpu-server (E-0242-probe-gemma4e4b, E-0242-smoke-gemma4e4b, rc 1) and on the Slurm image on 2026-10-23
  (PREREG_HON.md HO-N2, job 1233792). Serving it needs a newer Transformers in the image (an environment change), so it is not run.
  Per the prereg the decision uses the models that ran: granite8b and nemo4b (2 ran, so feasible); WIN needs both to have a winning cell.
- granite8b = ibm-granite/granite-4.1-8b: no reasoning switch in its chat template -> THINK omitted (its hull has no THINK point).
- nemo4b = nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16: `enable_thinking` in the template (default TRUE; every non-thinking call sends false;
  probe: 4 output tokens, no think). `</think>` is a normal token; llm.chat splits on it as for Qwen3. Server flags from the model card:
  `--trust-remote-code --mamba-ssm-cache-dtype float32`.
- Sampling as E-0239: temperature 0.7, top_p 0.95 (llm.chat), CHEAP / repairs 8,192 output cap non-thinking, THINK 16,000 cap; max-model-len
  40,960; other sampling fields are vLLM's defaults from each model's generation_config (as for Qwen3 in E-0239).
- Weights: gpu-server's model pool has granite only. A byte copy of the Slurm pool's Nemotron folder (and, before the gemma check, Gemma's; deleted
  10:12 KST) was put in this experiment's asset folder inside the gpu-server container (/NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0242/weights, tmpfs,
  7.5 GB now); finalize.sh deletes it.

## Calls
- 2026-12-07 exec_1 · wrote the harness copy + scorer, ran probes (sanity 0), smoke (2 models; gemma not startable), sanity 1, smoke scoring,
  launched the full run (6 gpu-server packs + 2 Slurm) · files: experiments/E-0242/{code/*, results/eval_ids.json (copy of E-0239's),
  results/smoke/*, results/logs/*, results/sbatch/*, jobs.jsonl, report.md}; outside E-0242: process/gpu-serverq/queue.txt (lines appended, and
  the queued gemma smoke line removed, under its lock); gpu-server container asset folder nlp_data/rloop_raw/E-0242/{weights,raw,smoke_raw};
  rows in ~/SJ/POSTECH/nlp_data/rloop_raw/E-0242/{raw,smoke_raw}.

## Deviations from the prereg
1. gemma4e4b not run (server cannot start in the site image); the prereg's rule for this case is applied (decision on the 2 models that ran).
2. Bootstrap: one problem-index draw per task (numpy default_rng(0), 2,000 draws), shared by that task's cells; each cell is still
   resampled over its own problems. Max-t over the cells that ran (up to 10).
3. Sanity (1): each repair kind re-executes the failed program for its own stderr, so the sandbox's random temp folder (/tmp/sbx_XXXXXXXX/)
   differs between the kinds' prompts; the byte check passes with that folder name masked (raw bytes differ only there). Fixtures = CHEAP
   visible failures with >= 1 library symbol named in the traceback (as E-0239's sanity; without one, FB = SD+C = SYM-C by design).
4. Mechanism decision details the prereg leaves open: failure key for type A = E-0231 classify_re's API key (or subtype if none) + the
   exception class of the last exception line; type D = the E-0231 contract subtype. Rows = CHEAP s visible failures (problem x seed) of type
   A or D; fix = the turn-1 repair's answer is correct. Intervals are 95% percentile intervals of the same problem bootstrap (per family, not
   simultaneous); stratum weights = pooled row counts recomputed in each draw; a stratum with no row for one model in a draw is dropped in that
   draw. "Comparable magnitude" = the 95% interval of (family - Qwen3-8B) inside [-0.05, +0.05].
5. Qwen3 reference cells are rebuilt from E-0239's raw rows (read-only) with the same scorer; any E-0239 cell still incomplete at finalize is
   listed in metrics.json `qwen3_reference_problems` (at smoke time: Qwen3-4B optc has no complete problem; E-0239's relaunch of that
   shard ended rc 2). The mechanism decision needs only Qwen3-8B, whose CHEAP / FB-1 / SYM-C-1 rows were complete at the check.

## Problems / what a fix round needs
- E-0242-full-nemo4b-optibench waits in the Slurm queue (Priority). If it waits long, the PI may cancel it and put the same lane on a free gpu-server
  GPU (supersedes line; no rows exist yet for nemo4b optibench, so no double writer).
- The PI's gpu-server driver logged "E-0242-full-granite8b-p3 ended (pid 4171951 gone)" one minute after start while the pid was alive (checked);
  the experiment's own watcher (login pid 2458488) still polls it. The driver may treat GPU 6 as free; gpu-server_launch's < 1 GB check protects it.
