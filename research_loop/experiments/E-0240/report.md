status: done

# Report E-0240

## Result (exec_5, 2026-12-07): all 9 lanes complete, finalize + score done
- finalize.sh: 9 run ids ended rc 0 (results/finalize.done), build.py 15 cells (3 models x 5 tasks), 13,920 unit lines, **missing 0**.
- score.py -> verdict.json: verdict `none`, lock_ok true; only problem "no predictions block" (descriptive prereg, by design).
- Full table: results/table_e0240.md (per task, per model; E-0235's trained-OR rows are in experiments/E-0235/results/table_e0235.md). Examples: results/examples.md.
- Raw rows (generated program, stdout, stderr, tokens, finish, status, answer): ~/SJ/POSTECH/nlp_data/rloop_raw/E-0240/raw/<model>_<task>_s<seed>.jsonl. No logprobs recorded (the prereg names none).

### Per task x model (3 seeds; accuracy = mean of per-seed accuracy; tokens per problem, every call charged)
| task (n) | model | accuracy | per seed s1/s2/s3 | own line | out tok | in+out tok | in+out tok per correct | finish |
|---|---|---|---|---|---|---|---|---|
| optibench (202) | SIRL-7B COPT | 54.1% | 54.0 / 55.0 / 53.5 | 0.0% | 842 | 1,477 | 2,729 | stop 606 |
| optibench (202) | OptMATH-7B | 48.8% | 51.0 / 45.0 / 50.5 | 48.3% | 6,720 | 7,048 | 14,430 | length 480, stop 126 |
| optibench (202) | PEARL-4B | 72.8% | 71.8 / 73.8 / 72.8 | 0.0% | 2,490 | 7,139 | 9,810 | length 4, stop 602 |
| mamo (656) | SIRL-7B COPT | 94.9% | 95.3 / 94.8 / 94.7 | 0.0% | 895 | 1,637 | 1,724 | stop 1968 |
| mamo (656) | OptMATH-7B | 82.3% | 83.5 / 81.9 / 81.4 | 79.4% | 5,933 | 6,367 | 7,740 | length 1331, stop 637 |
| mamo (656) | PEARL-4B | 90.1% | 89.9 / 90.1 / 90.2 | 2.0% | 2,126 | 6,189 | 6,869 | length 1, stop 1967 |
| bwor (82) | SIRL-7B COPT | 20.3% | 20.7 / 18.3 / 22.0 | 0.0% | 1,216 | 2,053 | 10,099 | stop 246 |
| bwor (82) | OptMATH-7B | 9.8% | 12.2 / 8.5 / 8.5 | 9.8% | 5,917 | 6,447 | 66,086 | length 164, stop 82 |
| bwor (82) | PEARL-4B | 46.3% | 45.1 / 43.9 / 50.0 | 0.0% | 5,712 | 22,845 | 49,297 | length 3, stop 243 |
| logior (92) | SIRL-7B COPT | 16.7% | 17.4 / 15.2 / 17.4 | 0.0% | 1,377 | 2,254 | 13,521 | stop 276 |
| logior (92) | OptMATH-7B | 9.8% | 12.0 / 7.6 / 9.8 | 9.8% | 6,262 | 6,832 | 69,839 | length 194, stop 82 |
| logior (92) | PEARL-4B | 49.3% | 52.2 / 46.7 / 48.9 | 0.0% | 6,399 | 24,226 | 49,165 | length 16, stop 260 |
| optc (128) | SIRL-7B COPT | 47.4% | 46.9 / 47.7 / 47.7 | 0.0% | 1,727 | 3,154 | 6,655 | stop 384 |
| optc (128) | OptMATH-7B | 25.8% | 26.6 / 24.2 / 26.6 | 25.3% | 4,876 | 5,996 | 23,258 | length 194, stop 190 |
| optc (128) | PEARL-4B | 32.6% | 31.2 / 39.1 / 27.3 | 0.0% | 8,363 | 39,565 | 121,542 | length 16, stop 368 |

## Breakdown and outputs
- Failure categories (E-0231 classifier; row counts over 3 seeds; A API misuse, B env/timeout, C status handling, D no program/answer/format, E wrong value, X own-code crash, F correct):
  - SIRL-7B: optibench C 116, X 81, E 40, D 38; mamo C 50, E 32; bwor C 83, E 66, X 42; logior C 75, E 79, X 74; optc E 87, X 49, D 33, C 31.
  - OptMATH-7B: E and X dominate on every task (optibench E 181 / X 82; mamo E 189 / X 117; bwor X 117 / E 83; logior X 128 / E 88; optc X 172 / E 84). It hits the 8,192-token cap often (finish `length`: 79% of optibench rows, 68% of mamo, 67% of bwor, 70% of logior, 51% of optc).
  - PEARL-4B: optc D 108 (no final program / answer), C 75, A 36; 16 optc rows end at the 16,384-token budget; bwor/logior C and D lead.
- `own line` (strict reader without the wrapper's printed objective) is 0% for SIRL and PEARL on every task (2.0% PEARL mamo): their programs print labelled text (e.g. sirl7 bwor `Total Profit: 11400.0`, pearl mamo `Minimum cost = 10000.0`), not a bare number. OptMATH's own line is within 3 points of the wrapped accuracy.
- PEARL's token cost is mostly input (multi-turn tool loop re-sends the history): optc in+out 39,565 vs out 8,363 per problem.
- Seed spread: PEARL optc 27.3-39.1% (widest); every other cell within ~6 points across seeds.
- Examples (seed 1; results/examples.md):
  - SIRL optc-2 win: gold 1204.0, answer 1204.0, ok, stop, in 931 / out 1,080 tok. SIRL optc-0 loss: status re, `SyntaxError: '(' was never closed`, out 1,765 tok. SIRL bwor-BWOR-001 loss: ran, answer 11400.0 vs gold 5450.0 (wrong value).
  - OptMATH optc-2 win: 1204.0, in 624 / out 588. OptMATH optc-0 loss: `TypeError: __init__() got an unexpected keyword argument 'name'` (A/X). OptMATH bwor-BWOR-001 loss: finish length (8,192 out tokens), answer 11400.0 vs 5450.0.
  - PEARL optc-2 win: 6 calls, in 34,444 / out 7,439, 1204.0. PEARL optc-0 loss: 7 calls, out 16,384 (budget hit), no final program (D). PEARL bwor-BWOR-001 loss: 2 calls, answer 4933.33 vs 5450.0.
- The 6 rows recovered in exec_5 (sirl7 optc-65, optc-128 x seeds 1-3; prompts 4,166 / 4,224 tokens) are all correct (finish stop, out 2,842-3,146 tok).

## Milestones
- [x] code written: `code/spec.py` (= E-0235 spec.py + new runners `run_sirl7`, `run_optmath`, `run_pearl` at the end; wrappers dict extended),
  `code/lane.sh` (GPU lane, models sirl7 / optmath / pearl), `code/submit.sh` (Slurm submitter, E-0235 copy), `code/submit_smoke.sh`,
  `code/launch_full.sh`, `code/build.py` (production scorer + table_e0240.md, E-0235 copy with the 3 models), `code/finalize.sh`,
  `code/sanity0.py` (sanity (0) on smoke rows), `code/download1.sh`; `code/e0232/{feedback.py,gen.py}`, `code/e0231/classify.py` = unedited copies.
  results/eval_ids.json = copy of E-0235's.
- [x] weights: all three models have public HF weights (no model infeasible): chenyitian-shanshu/SIRL-COPT (SIRL-Qwen2.5-7B-COPT),
  Aurora-Gem/OptMATH-Qwen2.5-7B, Aurora-Gem/PEARL-Qwen3-4B-Instruct-2507. Downloads into the Slurm pool ~/SSD/huggingface:
  Slurm CPU jobs E-0240-dl-sirl7 (1743559), -dl-optmath7 (1743560), -dl-pearl4 (1743561), running at 03:2x KST.
- [x] sanity test (0): PASS on smoke rows (results/smoke/smoke.md); local parser checks pass (results/smoke/smoke.md); the strict-reader check on rows waits for the smoke rows (no stored rows exist).
- [x] smoke: PASSED (jobs 1743587/8/9 rc 0; build.py 15 cells, 60 unit lines; score.py only problem = no predictions block, descriptive prereg); was (dependency on the downloads, then the GPU queue: ~384 pending GPU jobs in the 4 partitions at 03:2x KST):
  E-0240-smoke-sirl7 1743587, E-0240-smoke-optmath 1743588, E-0240-smoke-pearl 1743589.
- [x] full run launched 2026-12-07: E-0240-full-{sirl7,optmath,pearl}-s{1,2,3}, Slurm jobs 1746623-1746631 (see jobs.jsonl)
- [x] done (exec_5, 2026-12-07)

Code hash at smoke submission: 5ea40d37970fdc546bf6a0aa2c868673437ed44dc5b0575e7278d1892ac136f6 (do not change code before the smoke runs, else re-smoke).

## Protocol as implemented
Same as E-0235: eval_ids (OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128); every final program runs in E-0232's sandbox (60 s,
4 GiB, CPU 3,600 s on the four free-solver tasks); answer = E-0232 strict reader on the wrapped run's stdout; `own line` = strict reader without the
wrapper's line (both reported); graded by run_nlopt.correct; every call's input + output tokens charged; seeds 1-3 (all three models sample).

| model | prompt / decode (published) | wrapper | sandbox additions |
|---|---|---|---|
| SIRL-Qwen2.5-7B-COPT | model card: repo copt_prompt_temp (system + user), T 0.5, top_p 0.95, repetition_penalty 1.02, max_tokens 8,192; repo extract_code_block(.., "copt") | coptpy hook (E-0235 WRAP_COPT) | none (coptpy in image) |
| OptMATH-Qwen2.5-7B | github optsuite/OptMATH eval/evaluator.py: system "You are an expert in operations research and optimization.", its gurobipy CoT user prompt, T 0.8, max_tokens 8,192; its _extract_code | gurobipy hook (E-0235 WRAP_GRB) | gurobipy 14.0.0 (E-0228 wheel; size-limited licence) |
| PEARL-Qwen3-4B | github AuroraLHL/PEARL core/generate_with_code.py: system_prompt_by_solver["pyomo"] (eval default SOLVER=pyomo), chat template, <= 8 turns, 16,384 response tokens over all turns, T 0.8, top_p 0.7, no stop strings (EOS ends a turn); tool = its safety check + its to_text observation (cut at 2,000 chars); final program = last <answer> '''python''' block | Pyomo hook (E-0235 WRAP_PYOMO) | E-0235's Pyomo venv + conda-forge glpk/cbc/scip/ipopt tarball |

## Calls
- 2026-12-07 exec_1: checked weights (all public), wrote code/, submitted weight downloads and the 3 smoke jobs (pending); files changed outside the
  experiment folder: ~/SSD/huggingface/{chenyitian-shanshu/SIRL-COPT, Aurora-Gem/OptMATH-Qwen2.5-7B, Aurora-Gem/PEARL-Qwen3-4B-Instruct-2507} (model pool).

- 2026-12-07 exec_2: smoke checks + sanity (0) passed (code hash 5ea40d37... unchanged), launched the 9 full jobs. Files changed: results/smoke/{smoke.md,sanity0.txt,per_unit.jsonl,metrics.json,table_e0240.md}, report.md, jobs.jsonl, results/sbatch + logs. None outside the experiment folder.

## Deviations from the prereg
- Sanity (0) "3 stored rows per model": no stored rows of these models exist; run on the smoke rows instead (code/sanity0.py).
- OptMATH: its evaluator's execute_with_fallback (re-running converted programs and keeping the one matching the ground truth) is not used: it reads the label at answer time (site no-check rule).
- PEARL: tool and final programs run in the E-0232 sandbox (60 s) instead of its 600 s subprocess; the safety check is applied to tool calls (what the model sees), not to the final graded program (same sandbox as every other model). Its own grader (value probe of the last ConcreteModel's objective, |diff| <= 1e-3) is replaced by the shared wrapper + strict reader + run_nlopt.correct.
- gpu-server not used: all 8 gpu-server GPUs had 80-95 GB used at 03:2x KST, and the gpu-server container has none of the three checkpoints.

## Next executor call (continue here)
1. When the smoke jobs end (jobs.jsonl end lines): run the three check commands in results/smoke/smoke.md; hand-read 3 rows per model in
   results/smoke/sanity0.txt against the reader's value; record expected / actual in smoke.md.
2. Then `bash code/launch_full.sh` (9 Slurm jobs: sirl7 / optmath / pearl x seeds 1-3, each all 5 tasks), then `bash code/finalize.sh` when all end,
   then `python scripts/score.py experiments/E-0240 --out experiments/E-0240/verdict.json`.
   Estimated ~4-5 GPU-h (budget 6).

## Next after the full jobs end (PI check)
`export POC_DATA=~/SJ/POSTECH/nlp_data OR_CLEAN=1; bash code/finalize.sh` on the login node (build.py needs these env vars outside the image; /NAS is absent there), then `python scripts/score.py experiments/E-0240 --out experiments/E-0240/verdict.json`.
gpu-server not used (GPUs full at last check; Slurm only).

## Problems / what a fix round needs
- Slurm GPU queue saturation (~384 pending jobs); the smoke may wait hours.

## Fix round (2026-12-07, exec_3)
- Diagnosis: sirl7-s1, pearl-s2, pearl-s3 all ran on n85; vLLM engine core died at start (~25 s) with `CUDA error: uncorrectable ECC error` (`cudaErrorECCUncorrectable`; logs `nlp/results/server_vllm_e0240_{sirl7_1_1746623_80,pearl_2_1746630_83,pearl_3_1746631_81}.log`). A bad GPU on n85, not a code, path or seed problem. The code is unchanged, so no re-smoke.
- sirl7-s2/s3 and optmath-s1 had not ended: they are still PENDING. I added n85 to their exclude list (`scontrol update ExcNodeList`).
- Relaunched (supersede the failed runs, n85 excluded): E-0240-full-sirl7-s1-r2 (job 1746649), E-0240-full-pearl-s2-r2 (1746650), E-0240-full-pearl-s3-r2 (1746651). All three are PENDING and have not started, so I could not confirm they write rows.
- Running, not touched: optmath-s2 (n61), optmath-s3 (n43), pearl-s1 (n42). Pending: sirl7-s2, sirl7-s3, optmath-s1.
- finalize.sh must use the -r2 run ids for sirl7 s1 and pearl s2/s3 (the failed ids carry no output).
- Calls: 2026-12-07 exec_3 fix round. Changed: report.md, jobs.jsonl, results/sbatch/sbatch_E-0240-full-{sirl7-s1,pearl-s2,pearl-s3}-r2.sh.

## Speed round (2026-12-07, exec_4): gpu-server launcher
- At the start of this call no E-0240 shard was PENDING any more: optmath-s1/s2/s3, pearl-s1, pearl-s2-r2 had ended `done`; sirl7-s1-r2, sirl7-s2, sirl7-s3 had ended `failed` rc 3; only pearl-s3-r2 (job 1746651) is RUNNING (not touched). So nothing was scancelled and nothing was queued on process/gpu-serverq/queue.txt.
- Added (kept for later use): `code/gpu-server_launch.sh`, `gpu-server_run.sh`, `gpu-server_watch.sh`, `gpu-server_pull.sh` (E-0244 copies, GSHOST-aware, E-0240 paths; the launcher stages the model's weights from the Slurm pool into the container asset folder `nlp_data/rloop_raw/E-0240/weights` and copies existing rows in), `gpu-server_sbx.sh` (sandbox python without PuLP, and without gurobipy except for optmath), `code/gshost_ok`. `code/lane.sh` edited: on gpu-server only (no `$SLURM_JOB_ID`) it uses the sandbox python and falls back to the staged weights when `/SSD/huggingface/$M` is missing; the Slurm path is unchanged. The code hash changed, so any later gpu-server run needs its own smoke (the gpu-server smoke below did not complete).
- gpu-server smoke: launched `E-0240-gpu-server-smoke-pearl` (GPU 1, seed 9, rows in smoke_raw) and a sirl7 twin; I cancelled both when I saw no shard was pending (the sirl7 launch was killed while staging, before any job line; the pearl job was gone when I killed it). No gpu-server smoke result exists. The staged weights were deleted from the container. gpu-server facts found: weights absent there (staging needed: SIRL 15 GB, OptMATH 15 GB, PEARL 7.6 GB), coptpy / gurobipy 14.0.0 / pyomo+scip,glpk,cbc,ipopt present, vllm only at /opt/conda/bin/vllm.
- Failure of sirl7 s1/s2/s3 (rc 3, all 5 tasks generated): per seed 2 `optc` rows (of 128) have no row: `BadRequestError 400: maximum context length is 12288 tokens, you requested 8192 output tokens + prompt` (sirl7 uses `--max-model-len 12288`, lane.sh `MML`). A plain rerun would resume and hit the same 400 on those two problems. Other tasks complete (optibench 202, mamo 656, bwor 82, logior 92 rows per seed; optc 126). A fix needs a decision from the PI (e.g. a larger `MML` for sirl7 for these rows, or recording them as failed rows); I did not change it.
- Calls: 2026-12-07 exec_4 speed round. Changed: code/gpu-server_{launch,run,watch,pull,sbx}.sh, code/gshost_ok, code/lane.sh (gpu-server-only branches), jobs.jsonl (smoke launch + cancel lines), report.md.

## Fix round (2026-12-07, exec_5): SIRL optc context limit, then finalize
- Cause (sirl7 s1-r2 / s2 / s3 rc 3): optc-65 and optc-128 prompts + max_tokens 8,192 exceed vLLM `--max-model-len 12288` (400 BadRequest, 3 retries, no row). Fix: code/lane.sh sirl7 `MML=32768` (the model's max_position_embeddings; published max_tokens 8,192 unchanged).
- Second fix found by the gs smoke: lane.sh pinned vLLM to GPU index 0 on gs (Slurm convention), so on gs11 it started on a GPU busy with another job ("Free memory on device cuda:0 (8.26/47.51 GiB)"). lane.sh now uses the launcher's CUDA_VISIBLE_DEVICES on gs (E-0244's rule); Slurm unchanged.
- Re-smoke on gs11: E-0240-gs-smoke-sirl7-mml32k failed (the GPU bug), -r2 passed (results/smoke/smoke.md). Code hash after fixes 3b25067b5d3d561e0b7d6bad226ab9ba41c86c9e57360bb732e7e64ed47e69d6 (finalize.sh / examples.py added or edited afterwards; neither touches generation).
- Resume lanes on the gs queue (only the 2 missing rows per seed; spec.py skips rows already present): E-0240-full-sirl7-s2-mml32k and -s3-mml32k (gpu-server, rc 0); -s1-mml32k failed (gpu-server GPU 2 taken by another job at vLLM start: server failed), requeued as -s1-mml32k-r2 (gpu-server GPU 6, rc 0). Supersede lines appended to jobs.jsonl (`"event": "supersedes"`); finalize.sh now reads `supersedes` from any jobs line.
- The superseded Slurm sirl7 runs (s1-r2, s2, s3) produced 126 of 128 optc rows and all rows of the other 4 tasks per seed; those rows are used (finalize.done lists the resume run ids only).
- SIRL weights staged into both containers' E-0240 asset folder before the queue lines (avoids parallel staging), deleted after the runs; by the s2/s3/s1-r2 runs gpu-server's pool /SSD/huggingface already had SIRL-COPT, so those lanes read the pool.
- Cleanup: `bash process/gpu-serverq/clean_host.sh E-0240`: gpu-server 3 files and gs11 1 file copied home (nlp_data/rloop_raw/E-0240/host_gpu-server, host_gs11), host copies removed.

## Deviations added in exec_5
- 6 of the 1,920 SIRL rows (optc-65, optc-128 x 3 seeds) were generated on gpu-server (RTX PRO 6000 Blackwell, gs sandbox python e0240_sbx_sirl7, vLLM max-model-len 32768); every other SIRL row was generated on Slurm (max-model-len 12288). Sampling numerics differ across GPU families; no logprob metric is used.

## Calls (continued)
- 2026-12-07 exec_5: diagnosed the sirl7 400s, fixed code/lane.sh (MML, GPUI), re-smoked on gs11, requeued 4 resume lines on process/gpu-serverq/queue.txt (3 succeeded + 1 requeue), ran finalize.sh, score.py, code/examples.py, clean_host.sh. Changed: code/lane.sh, code/finalize.sh, code/examples.py (new), results/smoke/smoke.md, results/{per_unit.jsonl,metrics.json,table_e0240.md,finalize.done,finalize_runs.txt,finalize.log,score.log,examples.md}, verdict.json, jobs.jsonl (appended), report.md. Outside the experiment folder: process/gpu-serverq/queue.txt (5 lines appended, all consumed); gpu-server/gs11 container folder /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0240 (weights staged then deleted; removed by clean_host.sh); nlp_data/rloop_raw/E-0240/host_{gpu-server,gs11} (clean_host copies).
