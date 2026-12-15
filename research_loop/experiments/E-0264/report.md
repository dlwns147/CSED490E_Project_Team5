status: done

# Report E-0264
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written: code/make_units.py, split_units.py, run_job.sh, launch.sh, finalize.sh, analyze.py, ref_match.py, decision_cases.py (frozen method/frame_one.py unchanged)
- [x] sanity test: smoke FACT-1 vs E-0258 stored round 1, inside the stored 95% interval in 4 / 4 cells (12 units each; the registered check runs on the full units in cells.md)
- [x] smoke through the production scorer: results/smoke/ (per_unit.jsonl 31,152 lines, metrics.json, score_out.txt: no problems), smoke.md, manifest.md
- [x] call 2 fixes (launch_1 issues 1-4): per-model prediction rows, Holm step-down, SD-1 join, ref_config.md, finalize.sh runs analyze + score + reconcile; synthetic decision cases re-run (smoke.md section 6)
- [x] full run launched 2026-12-13 10:00 KST after launch_6 ok_to_launch (code b2850075); 4 shards rc 0, ended 10:19
- [x] done: finalize ok, score.py lock_ok / problems none, reconcile AGREE, audit_1 pass

**Status ready.** Code hash (inside experiments/E-0264, `find code -type f | sort | xargs sha256sum | sha256sum`): b2850075818190f9eff92205ff79e32b83ea4a5cd57af9c0debb8ac4efc5e91f (call 6; call 5 was 8c6a01d8...).
Launch: `bash experiments/E-0264/code/launch.sh` = 4 detached jobs on gs07 (q4b: GPUs 4, 5; q8b: GPUs 6, 7; each = one server + 6 frame_one processes for MAMO / OptiBench x seeds 1-3, FACT / FRAME / FRESH, units = all 3,095 CHEAP visible failures = 9,285 calls, split in two shards by crc32(id) % 2). Run ids E-0264-full-{q4b,q8b}-sh{0,1}; their end lines are not written into jobs.jsonl by the job (gs07 cannot see the project folder): read the EXIT line in the log (results/logs after finalize, or /SSD/sj_nlp/e264/logs/E-0264-full-*.log) and append them. Expected ~30-60 min (p1). Then `bash experiments/E-0264/code/finalize.sh` (fetches rows home, checks row counts, strict unit check, analyze.py (Holm step-down, SD-1 join), ref_config.py, scripts/score.py (per-model rows) and reconcile.py; removes the gs07 copy; writes results/finalize.done only if all 3 arms are complete). The one authoritative result is results/actions.md / actions.json (from decisions.json, per model); score.py's pooled verdict is recorded and ignored. NOTE for the PI: the folder has no prereg.lock for the current prereg.md (sha eb3ba65f...; prereg.r4.lock holds 134a10cf... of the earlier text), so score.py reports `invalid` (problem: lock) until the lock is rewritten; I did not create it (rule 1).

**Call 5 (launch_4 fixes):** (1) reconcile.py prints EXPECTED DIFFERENCE: boundary, decisions.json governs at exact equality, not AGREE; (2) cfg_capture.py / run_job.sh require HTTP 200 on /health and /v1/models, a successful sandbox import probe, and embed run_id, shard, host, GPU, start time; ref_config.py validates them against the shard rows (negative tests fail as intended); live smoke of the production path on gs07 GPUs 4-7 ran (4 jobs EXIT 0), finalize and analysis re-run, q4b HOLD / q8b HOLD / cross HOLD; (3) hint attribution both directions: smoke's one case (q4b OptiBench optibench-27) = clause on the historical side, verified 1, other 0. Details: results/smoke/smoke.md section 7. Full run not launched.

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->
No published value registered (audit `published: []`). SD-1 is the stored local Self-Debugging round 1 (E-0239 repplain1, Chen et al. arXiv:2304.05128 prompt style, other runtime); on 4B MAMO mechanism units FACT-1 trails it by -3.6 pt [-7.0, -0.2] at ~66% of its tokens per unit; on 8B MAMO FACT-1 leads by +30.5 [+24.7, +36.2]. No reproduction claim.

## Calls
- 2026-12-13 call 5: launch_4 fixes + live smoke (above); changed code/{reconcile.py,cfg_capture.py,run_job.sh,ref_config.py}, results/smoke/{smoke.md,finalize_call5.log,ref_config.md,reconcile.md,actions.*,decisions.json,per_unit.jsonl,metrics.json,cells.md,score.*,decision_cases.*,logs,fetch.ok,finalize.done}, jobs.jsonl (4 smoke launch + 4 end lines); outside the folder: nlp_data/rloop_raw/E-0264/raw_smoke (new rows + real config records), raw_smoke_call4 (old post-hoc smoke rows).
- 2026-12-13 call 4: launch_3 fixes: exact Fraction thresholds (analyze.py, reconcile.py), config capture at generation (new code/cfg_capture.py; run_job.sh, launch.sh, finalize.sh, ref_config.py read only config_record.json), hint attribution via normalized-prompt sha (ref_config.py), decision_cases.py +3 boundary cases; smoke re-analysed (no GPU); changed results/smoke/{manifest.md,smoke.md,decision_cases.*,finalize_call4.log,reconcile.md,actions.*,ref_config.md,score.*,decisions.json,per_unit.jsonl,metrics.json,cells.md}; created post-hoc config_record.json in the smoke raw dirs under nlp_data/rloop_raw/E-0264/raw_smoke/*/. Nothing outside experiments/E-0264 in the repo changed.
- 2026-12-13 call 3: launch_2 fixes (analyze.py, reconcile.py, finalize.sh, ref_config.py, decision_cases.py; results/smoke/{manifest.md,smoke.md,decision_cases.*,reconcile.md,ref_config.md,score.json,score_out.txt,actions.*,decisions.json,cells.md,finalize_call3.log} regenerated); no GPU, nothing outside experiments/E-0264.
2026-12-13 · call 1: read prereg / p1 / p2; wrote the full-run code, ran a live smoke (4 jobs, 1 min, GPUs 4-7) and the synthetic decision cases; handed over ready, full run not launched · files: experiments/E-0264/{report.md, jobs.jsonl, code/{make_units,split_units,analyze,ref_match,decision_cases}.py, code/{run_job,launch,finalize}.sh, results/smoke/*}; outside the experiment folder: rows nlp_data/rloop_raw/E-0264/raw_smoke (648 KB), gs07 /SSD/sj_nlp/e264/code/run_job.sh (copy of code/run_job.sh)

## Breakdown and outputs
FULL RUN (decides; results/cells.md, actions.md, audit_1.md). Conditional repair on CHEAP visible failures, FACT-1 / FRAME-1 / FRESH-1, FACT-FRAME [cluster 95%]:
- q4b MAMO mechanism (1211 units / 574 problems): 35.3 / 17.4 / 16.7, +17.9 [+14.5, +21.4], Holm [+14.10, +21.82] -> WIN. FRAME-FRESH +0.7 [-2.0, +3.6]. Missing-member failures carry 216 of 217 net repairs; FACT turns 300 crashes into 213 repairs + 87 valid-wrong.
- q8b MAMO mechanism (532 / 364): 54.9 / 48.9 / 39.8, +6.0 [+0.9, +11.2] (Holm step 2 same) -> HOLD (misses 7.0 by 0.98 pt). FRAME-FRESH +9.0 [+3.5, +14.6]; empty-fact units FRAME-FRESH +17.3.
- q4b OptiBench mechanism (378): 12.2 / 7.7 / 6.3, +4.5 [+0.8, +8.4] (descriptive).
- q8b OptiBench mechanism (294): 16.3 / 24.8 / 11.9, -8.5 [-14.3, -2.9] (descriptive; FACT adds 46 new crashes, loses 32 repairs; historical sanity FAILS: FACT 18.3% vs E-0258 26.6% [21.2, 32.2] with 372/372 prompt sha equal).
- Whole-task accuracy CHEAP / FACT / FRAME / FRESH (tokens in+out per problem x seed): q4b MAMO 21.0 / 43.5 / 32.7 / 31.9 (810 / 1520 / 1432 / 1379); q4b OptiBench 12.9 / 21.5 / 19.0 / 17.5; q8b MAMO 43.4 / 67.9 / 66.3 / 60.6; q8b OptiBench 21.3 / 32.5 / 37.8 / 30.0.
- Logprobs not recorded (deviation 1). Two verified hint deviations + one unexplained prompt mismatch (q4b optibench s3:optibench-444, <= 0.23 pt).
- Audit 1 finding 1: scope narrowed - the 4B gain is attributed to the supplied diagnostic block (header + attempt description + checked API facts) on missing-member failures; the truth of the facts alone is not isolated.
- Audit 1 finding 2: caveat - q8b OptiBench is a current-runtime adverse descriptive result (FACT-FRAME -8.6 all failures [-14.4, -3.2]) with failed historical sanity; MAMO decisions unchanged.
Smoke notes below are superseded.
Call 2 live smoke (12 units per cell, decides nothing): actions.md q4b HOLD (est +0.0), q8b HOLD (est +33.3, Holm lcb +0.0 not > 0), cross-model HOLD. SD-1 joined 100% of units (cells.md; e.g. q8b MAMO mechanism: SD-1 0.0, FACT-1 66.7, FRAME-1 33.3, FRESH-1 44.4 %; tokens per unit SD-1 1118, FACT-1 748). Reference record: results/smoke/ref_config.md (hint-deviation share in the smoke: q4b OptiBench FACT 1 / 12, others 0%). Earlier call-1 text follows.
No result yet (full run not launched). The smoke (results/smoke/cells.md, examples.md) has 12 units per cell and decides nothing: q4b MAMO mechanism FACT-FRAME +0.0 pt (11 units), q8b MAMO +33.3 pt (9 units), both HOLD. Smoke facts: 0 failed calls, 0 grader / flag disagreements, FACT prompt sha = stored E-0258 on 47 / 48 (one OptiBench unit differs by a hint clause), FRESH 48 / 48, FRAME = FACT minus block 48 / 48. The decision-case table (WIN, KILL, HOLD, mixed, missing and partial arm) is in smoke.md section 5.

## Deviations from the prereg
1. Logprobs: registered `Recorded` includes logprobs; the frozen frame_one.py requests them but stores no logprob field in the rows, so outputs.jsonl says "not recorded". Changing it would void the p1 sha checks; the win / kill rows do not use logprobs.
2. Holm interval (changed in call 2): Holm step-down over the 2 MAMO cells with percentile bounds of the 10,000-draw cluster bootstrap: larger est / SE cell at one-sided 1.25% (1.25 / 98.75), the other at 2.5% (2.5 / 97.5) only if the first rejects; the prereg's `1.96 x cluster SE` wording is an approximation of the second step.
3. FACT prompt vs stored E-0258: 1 of 48 smoke FACT prompts differs by an extra module hint (gs07 sandbox library set); the full run reports the per-cell share. Does not change what the rows compare unless the share is large.
4. Unit count: 9,285 calls (p1), not the prereg budget line's ~6.5k; `Units per arm` is not set in the prereg, so score.py has no minimum.
5. (changed in call 2) The prediction rows are per model; score.py checks estimate thresholds only (no interval gate); the interval-gated decision is analyze.py's, and reconcile.py publishes it as the action.

## Problems / what a fix round needs
prereg.lock for the current prereg.md is absent (see Status); everything else open in launch_1 issues 1-4 is fixed. Note for the check: end lines of the 4 full jobs must be appended to jobs.jsonl by hand (rule 6 exception); smoke end lines were appended from the logs (`by: executor`).

2026-12-13 · call 2: fixed launch_1 issues 1-4 (no new generation; smoke rows re-analyzed): analyze.py (per-model metric repair_rate_mech_mamo, Holm step-down, SD-1 join), new code/ref_config.py and code/reconcile.py, finalize.sh (runs ref_config, score.py, reconcile), decision_cases.py (+ both-HOLD, Holm second-step and converse cases); re-ran finalize on the smoke rows and the synthetic cases · files: experiments/E-0264/{report.md, code/{analyze.py,ref_config.py,reconcile.py,finalize.sh,decision_cases.py}, results/smoke/{manifest.md,smoke.md,ref_config.md,ref_env.txt,actions.md,actions.json,score.json,score_out.txt,cells.md,decisions.json,metrics.json,per_unit.jsonl,outputs.jsonl,examples.md,decision_cases.txt,decision_cases.json}}; nothing outside the experiment folder

## Call 3 (launch_2 fixes)
- Fixed: (1) analyze.py Holm order (est / SE, SE 0 -> +inf if est != 0 else 0, q4b first on ties) and step rule (first cell decided at step 1; step 2 for the other cell only if the first is WIN or KILL); (2) finalize.sh fresh score.py under the current lock (fails loudly), reconcile.py compares status and estimate per model (1e-9) and writes results/reconcile.md; (3) ref_config.py bound to run ids / row sha / ran_on, fails if collection fails, separate "no historical row" / hint-line deviation (diff-verified) / "other mismatch".
- Evidence: results/smoke/smoke.md "Call 3", decision_cases.txt (14 cases, 4 new, all as expected), reconcile.md (AGREE both models), ref_config.md, manifest.md updated. Smoke score under current lock: problems none.
- Code hash (find code -type f | sort | xargs sha256sum | sha256sum): 2a00ef2f1859ccca65ffdb07173c24047437aca6b85c6ae75b949ac524c2aea5
- status: ready. Not launched.

## Cleanup
Call 5: deleted scratchpad neg/ dc/ dc.txt (synthetic and negative-test copies, ~30 MB), code/__pycache__, gs07 smoke copy (by finalize.sh after row counts verified), x.json none written. Servers stopped by their pids (job trap); GPUs 4-7 at 1 MiB. Left: nlp_data/rloop_raw/E-0264/raw_smoke_call4 (648 KB, call-1 smoke rows referenced by earlier smoke.md sections).
Deleted (call 4: scratchpad dc/ and dc.txt, synthetic boundary cases, ~30 MB; call 3 and earlier: ) scratch synthetic cases (scratchpad dc/, ~25 MB), gs07 smoke copy (/SSD/sj_nlp/e264/raw_smoke, logs *smoke*, slots_e264_smoke_*, units/smoke_*; copied home first, row counts verified), __pycache__ in code/. Servers: all 4 stopped by their pids; GPUs 4-7 at 1 MiB, no api_server / frame_one process of ours.
Left on purpose: results/smoke/ (7 MB, audit), nlp_data/rloop_raw/E-0264/raw_smoke (648 KB, smoke rows), gs07 /SSD/sj_nlp/e264/{cheap,e258,code} and p1 leftovers /SSD/sj_nlp/probe_e264_p1 (the full run reads cheap/ and code/; 15 MB total).

Call 2: deleted scratchpad dc/ and dc.out (synthetic cases, ~25 MB), code/__pycache__. Left: results/smoke/ref_env.txt (cached gs07 environment read, used by ref_config.py when ssh is not needed).

- Call 3: removed scratch dir copies of the synthetic cases (scratchpad, small) and code/__pycache__; nothing else created.

## Call 6 (launch_5 fixes)
- Fixed: (1) code/cfg_capture.py parses /v1/models JSON (root of `local`) and the serving process's `--model`; both and the model dir must equal the checkpoint registered for the shard (q4b -> /SSD/huggingface/Qwen/Qwen3-4B, q8b -> .../Qwen3-8B), else exit 1 -> run_job.sh exit 7; records `served_root`, `server_model_arg`. code/ref_config.py fails on any mismatch (model_dir, /v1/models root, server --model; derived from existing fields for older records). (2) results/smoke/manifest.md and smoke.md headers: current code hash, call 5 generation-time records, no "post hoc", no ref_env.txt.
- Test (no GPU run): ref_config.py on the four call-5 live smoke records: passes (no served-model mismatch). Doctored copies: /v1/models root swapped (q4b_sh0) fails; `--model` swapped (q8b_sh1) fails. cfg_capture.py was only compile-checked; its new branch was not run live.
- Code hash: b2850075818190f9eff92205ff79e32b83ea4a5cd57af9c0debb8ac4efc5e91f
- Files changed: code/cfg_capture.py, code/ref_config.py, results/smoke/manifest.md, results/smoke/smoke.md, report.md. Not launched. Cleanup: deleted scratch test copies and code/__pycache__.
- status: ready
