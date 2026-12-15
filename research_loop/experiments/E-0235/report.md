status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0235

## Milestones
- [x] code written: `code/spec.py` (runners SIRL / ORLM / LLMOPT / STORM, OptiMind re-execution, wrappers, strict reader), `code/lane.sh`
  (GPU lane), `code/cpu.sh` (OptiMind re-execution, CPU), `code/submit.sh`, `code/build.py` (production scorer, table), `code/download1.sh`;
  `code/e0232/{feedback.py, gen.py}` = unedited copies of E-0232's (strict reader; gpt-oss-120b uses gen.py `free --tarm`);
  `code/e0231/classify.py` = unedited copy (failure categories). results/eval_ids.json = copy of E-0232's.
- [x] sanity test (0) on stored rows: 45 rows, 0 mismatches vs hand-read (results/smoke/smoke.md); smoke-row part pending
- [x] smoke through the production scorer (exec_2, 03:2x KST 12-07), 5 of 6 models: smoke-om / -omexec / -orlm / -storm / -o120 / -sirl ended rc 0
  (jobs.jsonl); build.py on smoke_raw -> results/smoke/{per_unit.jsonl, metrics.json, table_e0235.md}: 25 cells, 100 unit lines; score.py:
  only problem "no predictions block" (descriptive prereg, expected); results/smoke/score.txt. Code hash (no __pycache__)
  b6ca6bdaf47c8cb8373e1afaee09602f4b7e3724a41e3dc137107fc7b9eac40b = the hash at smoke submission (unchanged).
  Smoke-row sanity: code/sanity0.py --smoke -> results/smoke/sanity0_smoke.txt (12 smoke rows read; STORM / o120 bare lines parse to the hand-read number).
  LLMOPT: smoke-llmopt (1743316) failed rc 4: the env archive pyomo_solvers.tgz began with a leaked `du` line ("264M\t/root/envs/solvers\n",
  24 bytes) before the gzip stream. Data fix (no code change): stripped those 24 bytes (gzip -t OK, 9,559 entries; original kept as
  pyomo_solvers.tgz.orig_with_du_line); re-smoke E-0235-smoke-llmopt2 (1743558, n86) rc 0: 3 / 5 correct, solvers ran inside the sandbox
  (the lane's `pyomo []` env line is the check without the sandbox PATH). Rebuilt smoke: 30 cells, 120 unit lines, missing 0; score.py problem
  only "no predictions block". LLMOPT rows: finish = None (not stored by the multi-call pipeline). Details: results/smoke/smoke.md.
- [x] full run launched (exec_2, 03:2x KST, Slurm only), 18 jobs, all PENDING (Priority) at launch: storm s1-3 x h0/h1 1743564-1743569,
  orlm s1-3 1743570-1743572, om-intok 1743573 (+ om-s1..s3 CPU re-exec 1743574-1743576, afterok), o120 s1-3 1743577-1743579,
  sirl s1-3 1743580-1743582 (results/logs/launch_full_1.txt). LLMOPT s1-3 1743659-1743661 launched after its smoke (03:5x KST).
  gpu-server: not used: all 8 GPUs 80-91 GB used at 03:2x KST, and the gpu-server container has no SIRL / LLMOPT / OptiMind weights and no vllm in
  llm_algo_poc; a gpu-server lane (gpu-server_launch.sh etc.) would change code/ and need a re-smoke on gpu-server.
- Full-run state at 05:40 KST (exec_2): PI cancelled before start (jobs.jsonl events, D-048 "small-model focus: large reference models
  parked"): o120 s1-3, sirl s1-3, om-s1..s3. om-intok 1743573 failed rc 1 (vLLM: KV cache too small at 8,192 on its GPU) - OptiMind is parked, not rerun.
  Failed rc 1 on n86 at server start (GPU already held: "Free memory 3.5/44.42 GiB"): storm-s2-h1, storm-s3-h1, orlm-s2, orlm-s3 ->
  resubmitted with n86 excluded as E-0235-full-{storm-s2-h1,storm-s3-h1,orlm-s2,orlm-s3}-r2 (1745863-1745866, supersedes lines).
  Ended rc 0: orlm-s1, storm-s2-h0. Running: storm-s1-h0, storm-s1-h1, storm-s3-h0, llmopt-s1..s3.
  code/finalize.sh changed (parked models left out, build.py --models, POC_DATA default); scorer re-smoked on the smoke rows (15 cells, 60 unit
  lines, missing 0; score.py only "no predictions block"); new code hash 4fd3777efaf1322de2065509da11c6568ea7b8e75770ab07088cd20d3de5cf76.
  The table will cover STORM-4B, ORLM-8B, LLMOPT-14B only.
- 07:35 KST: ended rc 0: orlm-s1, orlm-s2-r2, storm-s1-h0, storm-s1-h1, storm-s2-h0, storm-s3-h0, llmopt-s1..s3. orlm-s3-r2 (n85) failed rc 1 at
  server start with an empty vLLM error after 20 s -> resubmitted as E-0235-full-orlm-s3-r3 (1746257, n85/n86 excluded). Running: storm-s2-h1-r2,
  storm-s3-h1-r2 (n84, since 05:44).
- [x] done (08:55 KST 12-07): all 12 used full-run ids ended rc 0 (results/finalize.done: llmopt s1-3, orlm s1 / s2-r2 / s3-r3, storm s1-3 x h0/h1
  incl. s2-h1-r2, s3-h1-r2). code/finalize.sh -> build.py --models llmopt,orlm,storm: 15 cells, 13,920 unit lines, missing 0
  (results/finalize.log). score.py -> verdict.json: verdict "none", lock_ok true, problem only "no predictions block" (descriptive prereg).
  Table: results/table_e0235.md (per task; no pooled number). Parked by the PI (D-048), not in the table: gpt-oss-120b, SIRL-32B, OptiMind-SFT.

## Results (results/table_e0235.md; mean over seeds 1-3; tokens = in+out per problem, every call charged)
| task (n) | LLMOPT-14B acc / tok | ORLM-8B acc / tok | STORM-4B acc / tok | STORM-4B maj@3 acc / tok |
|---|---|---|---|---|
| optibench (202) | 66.8% / 7,543 | 43.4% / 1,072 | 76.2% / 19,733 | 78.2% / 59,198 |
| mamo (656) | 90.7% / 7,141 | 83.7% / 1,359 | 94.0% / 18,273 | 96.6% / 54,820 |
| bwor (82) | 24.0% / 24,645 | 18.7% / 1,599 | 52.8% / 35,137 | 54.9% / 105,411 |
| logior (92) | 23.6% / 37,215 | 14.9% / 1,693 | 50.4% / 38,565 | 53.3% / 115,694 |
| optc (128) | 12.8% / 51,933 | 9.1% / 2,428 | 58.6% / 44,930 | 65.6% / 134,789 |
Own-line accuracy (no wrapper): LLMOPT 0.0-1.0%, ORLM 0.0% on every task; STORM = its accuracy (boxed answer). Failure categories, per-seed
values, out tokens, tokens per correct, APT and finish reasons per cell are in the table. Facts: LLMOPT rows have finish = None (not stored by
its multi-call pipeline); ORLM's largest failure categories are C (status handling) and X (own-code crash); STORM's are E (wrong value).

## Setup facts (exec_1)
- Slurm model pool (~/SSD/huggingface = /SSD/huggingface in the image) had only OptiMind-SFT and gpt-oss-120b. SIRL / ORLM /
  STORM / LLMOPT weights existed only on gpu-server. Downloaded from the public HF repos into the pool (Slurm CPU jobs E-0235-dl-*; the first two
  login-node attempts E-0235-download / -download2 / -download-b were killed or mis-parsed): chenyitian-shanshu/SIRL-COPT32B (= SIRL-Qwen2.5-32B-COPT
  of the earlier SIRL-B runs), ant-opt/LLMOPT-Qwen2.5-14B, tangzhy/STORM-Qwen3-4B, CardinalOperations/ORLM-LLaMA-3-8B.
- Slurm image sandbox (probe job E-0235-probe2): coptpy, highspy, ortools, cvxpy, scipy present; gurobipy, pyomo, pulp absent; no solver binaries.
- gpu-server: only GPU 0 was free (3 MiB) at 01:57 KST; not used (E-0234 has priority there; the gpu-server container lacks this experiment's files).
  All jobs go to Slurm (brief's fallback).

## Protocol as implemented (wrappers, environment, reuse)
Every program runs in E-0232's sandbox with E-0232's limits (poc/sandbox.run_python: 60 s wall, 4 GiB, CPU 3,600 s on the four free-solver
tasks); the answer = E-0232's strict reader (fix round 1: last non-empty stdout line = one bare number or exactly "No Best Solution");
graded by run_nlopt.correct against the eval keys. Tokens: every call's input + output.

| model | prompt / decode (published) | seeds | wrapper (prints one bare line at exit) | sandbox additions |
|---|---|---|---|---|
| OptiMind-SFT (20B) | model card system prompt, T 0.9, top_p 1.0, 30k tokens (E-0228 gen.main_optimind) | 1-3, stored | gurobipy: Model.optimize hook, last optimal ObjVal, else "No Best Solution" if last status 3/4/5 | gurobipy 14.0.0 (E-0228 wheel) |
| SIRL-32B (COPT) | repo copt_prompt_temp, T 0.5, top_p 0.9, rep 1.02, 16,384 tokens (wp_sirl.run) | 1-3, new | coptpy: Model.solve / solveLP hook, last optimal objval, else NBS if status 2/3/4 | none (coptpy in image) |
| ORLM-8B | README completion template; s1 greedy, s2-3 T 0.7 (run_orlm.py); <= 6,144 tokens (wp_sirl.run_orlm) | 1-3, new | coptpy hook (same as SIRL; replaces ORLM's execute.py labelled print) | none |
| LLMOPT-14B | official prompts, Q2F -> F2C -> run -> self-correction, <= 12 generations, 8,192 tokens/call, T 0.7 (run_llmopt.py) | 1-3, new | Pyomo: SolverFactory(...).solve hook, last optimal active-objective value, else NBS | the 11-21 LLMOPT Pyomo venv + conda-forge scip/glpsol/cbc/ipopt (copied from gpu-server) |
| STORM-4B | repo TIR loop: prompt prefix, no thinking, T 0.6, top_p 0.95, <= 4 tool calls + 1, 32,768/call, 40,960 context | 1-3 = its 3 samples, new | none: its answer is its last \boxed{}; the strict line parser is applied to the boxed content; tool code runs in the E-0232 sandbox | PuLP 3.3.2 (its prompt names pulp) |
| gpt-oss-120b | E-0232 THINK: P_FREE / P_MIP, medium effort, 16,000 tokens, T 0.7 (E-0232 gen.py `free --tarm`) | 1-3, new | none | none |

## Calls
- 2026-12-07 exec_1: wrote code/, downloaded the four specialist checkpoints, env probe, sanity (0) on stored rows, submitted smoke jobs (pending); files changed outside the experiment folder:
  ~/SSD/huggingface/{chenyitian-shanshu/SIRL-COPT32B, ant-opt/LLMOPT-Qwen2.5-14B, tangzhy/STORM-Qwen3-4B,
  CardinalOperations/ORLM-LLaMA-3-8B} (model pool), ~/SJ/POSTECH/nlp_data/rloop_raw/E-0235/ (env tarball, pulp wheel, rows).

- 2026-12-07 exec_2: checked smoke end lines; repaired the LLMOPT env archive (data, outside code/); re-smoked LLMOPT; built + scored the smoke
  (results/smoke/*); launched the full run (21 Slurm jobs); reran 4 n86 failures (-r2) and orlm-s3 (-r3); finalize + score: status done.
  Also: results/{per_unit.jsonl, metrics.json, table_e0235.md, finalize.*, score_full.txt}, verdict.json. Files changed: report.md, jobs.jsonl, results/smoke/*, results/logs/*, results/sbatch/*;
  code/finalize.sh (parked models; re-smoked); outside: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0235/env/pyomo_solvers.tgz (24-byte prefix stripped; original kept as .orig_with_du_line).

## Deviations from the prereg
- LLMOPT: the repository's id_gt answer-extraction call is not made (the Pyomo wrapper prints the objective instead; no tokens for it).
- STORM: the tool calls run in the E-0232 sandbox (60 s, separate process) instead of STORM's in-process executor (30 s).

## Next executor call (continue here)
Nothing remains for the registered small models. If the PI un-parks gpt-oss-120b / SIRL / OptiMind: relaunch with `bash code/launch_full.sh o120 sirl om`
(om-intok needs a GPU with room for the 8,192 KV cache; it failed on n86), then finalize.sh (its parked rule reads jobs.jsonl; new runs would need
supersedes lines over the cancelled ids).

## Problems / what a fix round needs
- Slurm queue saturation: smoke estimated start up to 19:09 KST for STORM; the full run (~10 GPU-h estimated, budget 16) follows the smoke.
- Code hash at smoke submission: b6ca6bdaf47c8cb8373e1afaee09602f4b7e3724a41e3dc137107fc7b9eac40b (code must not change before the smoke runs, else re-smoke).
