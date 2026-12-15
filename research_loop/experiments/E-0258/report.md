status: running

# Report E-0258
- 03:1x PI: copying weights myself (do NOT start another copy): openai/gpt-oss-20b gpu-server -> gs11, nvidia/Llama-3.1-Nemotron-Nano-8B-v1 gs11 -> gpu-server. Done when jobs.jsonl has E-0258-weights-* lines rc 0 (or PI note below).
- 03:2x PI: my duplicate copies stopped (the executor's copies E-0258-weights-* are the ones that count; its size check decides).

## Milestones
- [x] code written (exec_3): lane.sh groups cheap / think / csmoke / main / msmoke / fsmoke for 4 models (q4b, q8b, goss = gpt-oss-20b,
  nemo8b = Llama-3.1-Nemotron-Nano-8B-v1); gen.py sends E0258_SYS as the system message (Nemotron "detailed thinking off/on") and records
  sampled-token log-prob summaries; gen258.py = FACT-1..3 + DAG++ for any model; analyze258.py = production scorer; feeder.sh; finalize.sh.
- [x] sanity (0): stored Qwen3-4B / 8B CHEAP + THINK rows read by the scorer reproduce all 20 E-0239 cells (results/sanity0_stored.txt).
  (1) facts258.py sha unchanged (frozen). Details: results/smoke/smoke.md.
- [x] CHEAP smoke goss / nemo8b (2 problems x bwor, optc; both rc 0): rows, finish, log-probs, sandbox OK.
- [x] FACT / DAG++ smoke on stored q4b CHEAP rows (bwor + optc x 5; rc 0) + production scorer + score.py: rows show values, problems [].
- [x] msmoke (main lane, new paths), both EXIT 0 on gpu-server: E-0258-msmoke-q4b-optc-s1 (SD-2/3 generated for the q4b cells E-0239 lacks:
  5 + 4 rows), E-0258-msmoke-goss-bwor-s1 (new-model FACT + DAG++ + SD-1..3; FACT fixed the cvxpy.FEASIBLE failure in round 1). The feeder
  queues the held lanes once the watchers log these end lines. Code hash after this call: 67f295f904e8d50a8e1d823ec1f532f3e1bc4d15b55e05555e88eb4b8e25cc2d.
- [x] queued / launched: CHEAP s1-3 + THINK s1 for goss and nemo8b (40 lanes); main (FACT + DAG++) for q8b all 15 cells and q4b 11 cells
  (seed 1 first). Held until msmoke-q4b: q4b optc s1-3, mamo s3. New-model main lanes: queued by the feeder when their CHEAP rows land.
- [ ] done (finalize.sh -> per_unit.jsonl, verdict.json)

Run ids: E-0258-cheap-<mk>-<task>-s<s>, E-0258-think-<mk>-<task>-s1, E-0258-main-<mk>-<task>-s<s> (mk q4b q8b goss nemo8b) in jobs.jsonl.
Helper: E-0258/feeder (kit.sh bg, pid 2753496, ends by 12-08 17:16; log process/helpers/E-0258-feeder.log). Early reads (D-079):
results/early/ (analyze258 --allow_missing, rebuilt by the feeder when new FACT / DAG rows land).
Finish: `bash code/finalize.sh` (pulls all hosts, analyze258 full, finalize.done, score.py -> verdict.json), then clean_host.sh E-0258.

## Calls
- 12-08 exec_1/exec_2: facts258.py, dag258.py, docidx.py, gen258.py draft, lane.sh, launchers; FACT/FRESH q4b smoke E-0258-smoke done rc 0
  on gpu-server (Revision-1 arms; superseded by Revision 2).
- 12-08 exec_3 (03:0x-03:3x): new-model CHEAP/THINK path, smokes, scorer, queue. Files changed (all in experiments/E-0258/): code/lane.sh,
  code/gen.py, code/gen258.py, code/gpu-server_launch.sh, code/gpu-server_pull.sh, code/gshost_ok (new), code/queue_base.sh, code/queue_main.sh,
  code/launch_direct.sh, code/analyze258.py, code/sanity0.py, code/feeder.sh, code/finalize.sh, results/smoke/*, results/sanity0_stored.txt,
  report.md, jobs.jsonl (appended). Outside: process/gpu-serverq/skip_gs11.txt (+ line "-goss-": gs11 lacks gpt-oss-20b until its copy ends),
  process/gpu-serverq/queue.txt (lines appended). ~/.ssh/cm/* removed (site-note default: ssh to gpu-server / gs11 hung on the shared ControlMaster).
  Direct launches (code/launch_direct.sh, logs results/logs/launch_direct_gs1{1,4,5}.log): 14 base lanes at 03:08 (3 later stopped, race),
  msmokes + 3 lanes at 03:15, q8b main mamo / optibench / optc s1 on gpu-server GPUs 0, 1, 4 at 03:19. Feeder helper started (kit.sh bg).
  Ended at 03:2x with status running (rule 8): base / main lanes running or queued; the PI's check / a later call runs code/finalize.sh.

## Breakdown and outputs
(pending: per model x task tables from analyze258 tests.md; early reads in results/early/)

## Deviations from the prereg
- THINK caps: 16,000 tokens for all models (E-0239 harness). gpt-oss-20b THINK = reasoning effort high (no enable_thinking; reasoning is
  a separate channel), Nemotron THINK = system "detailed thinking on" (unclosed reasoning at the cap = no answer, the Qwen rule).
- Sampling for gpt-oss / Nemotron = the harness's (T 0.7, top-p 0.95), not the model cards' recommendations (same harness for all, Rev 2).
- Stored q4b SD-2 / SD-3 do not exist for optc s1-3 and mamo s3 (E-0239 Amendment 3): generated here (E-0239 kind plain, same seeds
  formula) in rloop_raw/E-0258/sdq (Rev 2: "everything else is generated").
- The win row (metric tasks_won, threshold 1.5) carries Revision 2's models_improved (>= 2 models incl. >= 1 non-Qwen); value =
  models_improved if a non-Qwen model is among them, else min(models_improved, 1).
- Sparse-cell rule implemented as: a cell where FACT-k and the best hull vertex at <= its tokens differ on < 10 problems wins only if the
  finite-sample (multinomial) lower bound of their mean paired accuracy difference (alpha 0.05 / n_tests) is > 0.
- Grading: every row (stored and new) graded by E-0239's grader (run_nlopt.correct(feedback.answer_of(row)) against OR_CLEAN golds); the
  old q8b CHEAP rows' own "correct" fields are stale and not used; their missing in_tokens come from E-0239 intok files (E-0239 rule).

## Problems / what a fix round needs
- Weight copies E-0258-weights-* (login pids 2623121, 2623122; not restarted per brief): stalled at ~3 MB after 10 min (03:1x), likely on
  the dead ssh ControlMaster. Lanes route around it (goss: gpu-server + gpu-server-2; nemo8b: gs11 + gpu-server-2), but gs11 cannot take goss lines and gpu-server
  cannot take nemo8b lines until a copy lands (gpu-server launcher exits 5 -> driver re-queues the line at the head).
- **GPUs will idle without a fix (03:20): 46 E-0258 lines queued; only the gpu-server-2 drivers are popping lines.** PI drivers on gpu-server
  (driver_p.sh 0-7) and gs11 (driver_h.sh 0-3) were still stuck at 03:20 (23 min) in ssh calls opened on the dead ControlMaster. Earlier note: they were stuck > 18 min in ssh calls opened on the dead ControlMaster
  (03:1x; e.g. ssh pids 2622872, 2625927, 2632608). Not touched (not mine). Killing those exact ssh pids would free the drivers. Meanwhile
  I launched lanes directly on idle gpu-server / gs11 GPUs (code/launch_direct.sh; same pop / re-queue protocol).
- 03:08 race: gpu-server-2 drivers and my direct launch put two lanes on gpu-server-2 GPUs 4, 6, 7; I stopped my three (exact pids, before their servers
  loaded) and re-queued them; their failed lines (rc 143, note) are in jobs.jsonl.

## Cleanup
- Deleted: ~/.ssh/cm/* (stale ControlMaster sockets, 0 bytes; site-note default for hung ssh; recreated on the next ssh). Pull temp dirs
  /tmp/e0258_pull* are removed by gpu-server_pull.sh itself.
- Left on purpose: results/smoke/ (smoke.md, per_unit.jsonl, metrics.json, tests.md, outputs.jsonl, score.txt: cited by the audit);
  rloop_raw/E-0258/{smoke_raw, smoke2_raw, smoke3_raw} (smoke rows cited in smoke.md; smoke3_raw also holds the q4b optc s1 SD-2/3
  smoke rows); results/logs/launch_direct_*.log (who launched what); the feeder helper (running; needed for the held / new-model lanes and
  early reads); the gs hosts' container copies of code and rows (running lanes use them; clean_host.sh E-0258 after the experiment closes).
- exec_2's old Revision-1 smoke rows (smoke_raw/opt_q4b_*_frs_s1.jsonl, *_fact_s1.jsonl) not touched (not created by this call).
- 05:2x PI: think32k lanes queued for goss (5 tasks, seed 1); prereg deviation note added. Pull raw_t32k by hand (gpu-server_pull.sh reads raw/ only).
- 05:2x PI: requeued 4 failed main lanes as -r2 (resume): nemo8b logior s1, nemo8b mamo s3, q8b logior s3, q8b mamo s1.
- 06:2x PI: nemo8b main logior-s1, mamo-s2, mamo-s3 failed rc 3 because they started before the CHEAP rows of those cells were on that server (CHEAP lanes finished later on another host; home rows are now complete). Requeued as -r3 at the front (staging copies home rows).
- 07:5x PI (user: 나중에 측정 가능하면 다 멈추고 후보개선부터): stopped E-0258-main-nemo8b-mamo-s1 (rows kept; resume line in process/gpu-serverq/parked_E-0258.txt).
- 08:0x PI: verdict HOLD (tasks_won 0 by the registered row: no model with wins in >= 2 tasks incl. a hard one); WIN cells Qwen3-4B / 8B MAMO. Nemotron MAMO s1 missing (user stop). Audit pending.
- 09:2x PI: 7 FRESH lanes failed (CHEAP src rows of q8b / q4b were not staged on that server); staged E-0239 q4b / q8b CHEAP rows into rloop_raw/E-0258/src on all three servers; requeued -r2.
- 10:4x PI: gpu-server container sj_nlp no longer exists (removed outside our session); gpu-server drivers stopped. Last 2 FRESH cells requeued (-r3) for gs11 / gpu-server-2.
