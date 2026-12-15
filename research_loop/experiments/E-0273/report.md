status: done

# Report {id}
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/gen273.py, analyze273.py, lane273.sh, submit.sh, slurm_job.sbatch, launch.sh, finalize.sh, smoke.sh, smoke_cpu.py; copies of E-0258 gen.py, facts258.py, feedback*.py, e0232_build.py, analyze258.py, e0228/build.py, module_index.json.gz)
- [x] sanity test: stored rounds 1-3 regrade 5649/5649 = stored flags
- [x] smoke through the production scorer (results/smoke/, score.py runs, no problems); code hash 672b79b998ef9f16459dd6e10081fcf91c3ad70781ad8a4fa0516846dc326cdf (fix round 8; fix round 7 was 4ebf4bb2e083d19ff5ce138858efe63d0d296ef88a5171dc37e5d89f5aed4582; fix round 6 was 9df68362...; fix round 5 was ca09fc4199a510680745b0fab10aa279524edb8cad0f93adc962c7cce220cabd; fix round 4 was ca45041f...; fix round 3 was 8a6372b3...; previous 9c612d68... superseded)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-15 · exec_1: wrote code, smoke on Slurm RTX3090 (q4b, q8b; 2 failed attempts then pass), status ready · files: only experiments/E-0273/ (code/, results/smoke/, results/logs/, jobs.jsonl, report.md); rows outside the project: nlp_data/rloop_raw/E-0273/ (smoke_raw, removed)
- 2026-12-15 · exec_2 (fix round): fixed launch_1 issues 1-3, 5, 6 in code; re-ran the smoke on Slurm (E-0273-smoke3-q4b/-q8b, both EXIT 0) and the CPU checks; status ready · files changed: code/gen273.py, analyze273.py, finalize.sh, smoke.sh, smoke_cpu.py, lane273.sh; new code/ref273.py, results/ref_source_hashes.json; results/smoke/* regenerated (manifest.md, smoke.md, fixtures/, ref_rows_*.json, fact45 rows); jobs.jsonl (2 smoke3 jobs); no file outside experiments/E-0273/ (smoke rows in nlp_data/rloop_raw/E-0273/smoke_raw kept for the audit)
- 2026-12-15 · exec_3 (fix round 2 after launch_2): fail_cat requires invalid-API evidence (DCPError and modeling-rule errors -> runtime_failure, extraction failure -> unclassified); rows of rounds 4-5 carry local_variant true; CPU smoke re-run only (no GPU), manifest.md and smoke.md updated · files changed: code/gen273.py, code/analyze273.py, results/smoke/{outputs.jsonl,per_unit.jsonl,metrics.json,tables.md,verdict_record.json,cpu_checks.json,cpu_stdout.txt,score_stdout.txt,manifest.md,smoke.md}, report.md
- 2026-12-15 · exec_5 (fix round 4 after launch_4, CPU only): verdict_record.json carries the four per-cell decisions (gain, CI, n, `verdict_of_record` = analyze273, >= +2.0 boundary), score.py pooled labelled non-decisive; five decision fixtures through finalize.sh incl. exact +2.0, CI touching zero, four mixed cells; failure_types.jsonl by task x model x seed x round; per-cell estimand entries in the manifest; q8b kept 20480 / 0.85 (deviation) · files changed: code/analyze273.py, code/smoke_cpu.py; results/smoke/{smoke.md,manifest.md,cpu_checks.json,cpu_stdout.txt,failure_types.jsonl,fixtures/*,tables.md,metrics.json,per_unit.jsonl,outputs.jsonl,verdict_record.json,score_stdout.txt}; report.md
- 2026-12-15 · exec_6 (fix round 5 after launch_5, CPU only): context_overflow row in gen273.py (chat_guard, overflow_row, parse_overflow), category in analyze273.py, E0273_MAXLEN in lane273.sh, test hook in finalize.sh, new code/smoke_overflow.py (+ line in smoke.sh); over-limit fixture through finalize.sh · files changed: code/{gen273.py,analyze273.py,lane273.sh,finalize.sh,smoke.sh,smoke_overflow.py}; results/smoke/{smoke.md,manifest.md,overflow_checks.json,overflow_stdout.txt,cpu_checks.json,cpu_stdout.txt,score_stdout.txt,tables.md,metrics.json,per_unit.jsonl,outputs.jsonl,failure_types.jsonl,verdict_record.json,fixtures/*}; report.md
- 2026-12-15 · exec_7 (fix round 6 after launch_6, CPU only): chat_guard emits context_overflow only on input-over-limit evidence, fitting prompts re-asked with the remaining context, unparsable/persistent refusal -> serve_error no-output row; analyzer reports inclusive no_output + context_overflow subtotal; new fixtures · files changed: code/gen273.py, code/analyze273.py, code/smoke_overflow.py; results/smoke/{smoke.md,manifest.md,overflow_checks.json,overflow_stdout.txt,cpu_checks.json,cpu_stdout.txt,score_stdout.txt,tables.md,metrics.json,per_unit.jsonl,outputs.jsonl,failure_types.jsonl,verdict_record.json,fixtures/*}; report.md
- 2026-12-15 · exec_9 (fix round 8 after launch_8, CPU only): full-stderr sandbox wrapper, required-round validation in cell_units, OptiBench FREE-prompt reference rows; issue 3 (score.py float at +2 pt) noted, not changed · files changed: code/{sandbox_full273.py (new),gen273.py,fullerr273.py,analyze273.py,ref273.py,smoke.sh,smoke_fix8.py (new),smoke_fix8_stderr.py (new),fix8_cpu_jobs.sh (new)}; results/smoke/*; jobs.jsonl; nothing outside experiments/E-0273
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Fix round 7 (exec_8, CPU only): launch_7 issues
1. gen273.py main.one: an unconfirmed refusal in a round is recorded as a serve_error row and the loop continues to round 5 (code / err stay those of the last real attempt); only a confirmed input overflow (P > limit) synthesizes the round-5 overflow. Fixture: round-4 serve_error + successful round 5 through finalize.sh + analyzer: ok (round 5 reached 3, unit's round 5 answered_wrong).
2. gen273.py chat_guard: `reduced` flag; a second context refusal after the one reduced-cap retry ends the call (serve_error, or overflow if P > limit), no more retries; smoke asserts 2 requests (max_tokens 8192, 5472): ok.
- smoke.sh finish re-run: all checks ok, score.py problems [], finalize rc 4 without full jobs. Code hash (fix round 7): 4ebf4bb2e083d19ff5ce138858efe63d0d296ef88a5171dc37e5d89f5aed4582

## Fix round 8 (exec_9, CPU only): launch_8 issues
1. Full stderr: code/sandbox_full273.py (same sandbox settings, untruncated stderr) used by gen273.py and fullerr273.py via run_task_code; facts of the next round still from the last 2,000 chars (E-0258 behaviour). Fixture with the identifying line outside the last 2,000 chars: full -> api_invention, 2,000-char tail -> runtime_failure (control). ok.
2. analyze273.cell_units validates round numbers; round 5 required after a visible round 4 (overflow / serve_error rows count as rounds); a violation makes the cell invalid (finalize rc 3, no finalize.done). Finalize fixtures ok (complete valid; round 5 missing invalid; round 5 only invalid).
3. NOT fixed as instructed (scripts/score.py is a kit file): pooled diagnostic at exactly +2 pt reports promote because of float rounding (0.020000000000000018); noted in smoke.md; the per-cell verdict of record is unaffected.
4. ref273.py: OptiBench FREE-prompt reference rows for q4b and q8b merged into ref_rows_*.json (prompt sha 10/10 match, stored in_tokens, regrade 6/6, local_variant on rounds 4-5). Server prompt tokens for OptiBench not queried (no GPU).
- smoke.sh finish re-run: all checks ok, score.py problems [], finalize rc 4 without full jobs. Code hash (fix round 8): 672b79b998ef9f16459dd6e10081fcf91c3ad70781ad8a4fa0516846dc326cdf

## Deviations from the prereg
- Reference match: no token-id list (no transformers on login); identical prompt sha to the stored round-3 prompt (12/12) and server prompt_tokens recorded instead. Does not change win / kill rows.
- Round-3 full stderr (needed for round-4 facts) is re-obtained by re-running the stored round-3 program (as E-0258 did in-loop for CHEAP); if the rerun status differs, the stored 300-char stderr is used; count logged as rerun_status_changed (0 in smoke).
- q4b runs on RTX3090 (24 GB, max-model-len 40960, memfrac 0.80), q8b per brief (0.85, 20480); E-0258 ran on other GPUs (numerics of sampled calls may differ).
- Reference match: identity of the E-0258-time weight files is by path convention only (/SSD/huggingface/<org>/<name>, E-0258 lane.sh:49); the loaded files equal the Hugging Face source hashes. Token ids not listed; server prompt_tokens equals stored in_tokens for FACT-1..3.
- Smoke analysis drops visible-after-round-3 units it did not sample (10 'missing', smoke only).
- Analysis cells carry visible-failure rule exactly as E-0258 (a wrong-answer round ends the loop; rounds 4-5 only for units whose round 3 is still a visible failure): q4b 521 units, q8b 209 units (counts from stored rows).
- q8b config (fix round 4, item 3): E-0258 source is max-model-len 40960 / memory fraction 0.92 (E-0258 lane.sh:43); launch keeps 20480 / 0.85. Not verifiable without a GPU; config-only estimate: Qwen3-8B weights ~15.3 GiB + KV 144 KiB/token x 40960 = ~5.6 GiB exceeds what 0.92 of a 24 GB RTX3090 leaves, so vLLM would likely refuse to start. Effect: q8b rounds 4-5 prompts longer than 20480 tokens would fail; the prompts so far (smoke input tokens 590-609) are far below. PI may register it. Rounds 1-3 stored rows came from the 40960 config; rows 4-5 are labelled local_variant.
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Audit findings
<!-- - Audit N finding k: rerun | corrected estimate <old -> new> | scope narrowed <how> | caveat | rejected — why -->

## Problems / what a fix round needs
- Next step: PI re-checks the code against the revised prereg and runs code/launch.sh (2 Slurm jobs nlp_E-0273-full-q4b / -q8b, RTX3090), then code/finalize.sh; the verdict of record is results/verdict_record.json (analyze273.py:decide per cell; score.py = pooled, non-decisive).
- Open for the PI, not mine to change: launch_1 issue 7 (prereg `Reviewed` / `Fix-checked` markers still none; prereg.lock must match the revised prereg).
- Fix round vs launch_1 issues: (1) verdict_record.json per cell from analyze273.py:decide (>= +2 with ties counting, lb > 0), manifest documents it, score.py pooled = diagnostic; (2) six fixtures through finalize.sh incl. exactly +2 and a missing arm, all as expected (smoke.md); (3) per-task limits in gen273.py:run_task_code (mamo 60 s CPU, optibench 3600 s), `sandbox` and `cpu_limit_s` in every row; (4) prereg wording already corrected by Revision 1 (code emits the E-0258 seed formula, row field seed_used); (5) reference rows FACT-1..5 with weight-file sha256 vs Hugging Face LFS sha256 (identical for q4b and q8b), prompt sha, server input tokens, precision, runtime; (6) four failure categories per round 1-5 incl. the last (own_n_named from each round's full stderr).

- exec_4 (2026-12-15, fix round 3 after launch_3): API-invention classification from the full stderr (see smoke.md Fix round 3). Changed: code/gen273.py, code/analyze273.py, code/finalize.sh, code/smoke.sh, new code/fullerr273.py; results/smoke/{full_err.jsonl,outputs.jsonl,per_unit.jsonl,metrics.json,tables.md,verdict_record.json,cpu_checks.json,score_stdout.txt,smoke.md,manifest.md}; jobs.jsonl (CPU job E-0273-fullerr-smoke). Nothing outside the experiment folder. Smoke recount: api_invention 10 (incl. 4 overload mismatches and SetInteger()), runtime_failure 4 (DCP/DGP).

- exec_8 (2026-12-15, fix round 7 after launch_7): changed code/gen273.py, code/smoke_overflow.py; regenerated results/smoke/{overflow_checks.json,overflow_stdout.txt,cpu_*,per_unit.jsonl,metrics.json,tables.md,verdict_record.json,score_stdout.txt,smoke_finish_stdout.txt,fixtures/context_overflow}, smoke.md, manifest.md. Nothing outside the experiment folder.

## Cleanup
- exec_9: deleted code/__pycache__ and code/e0228/__pycache__ and the scratchpad ref_rows backups; left results/smoke/{fix8_stderr.json,fix8_rounds.json,fix8_rounds_stdout.txt,fixtures/{rounds_complete,round5_missing,round_only_5}} (fixture evidence), results/logs/E-0273-fix8-*.log, E-0273-fullerr-smoke2.log.
- exec_8: deleted code/__pycache__ and code/e0228/__pycache__; left results/smoke/smoke_finish_stdout.txt (smoke.sh finish output) and results/smoke/fixtures/context_overflow (regenerated fixture evidence).
- exec_7: deleted code/__pycache__ and code/e0228/__pycache__; left results/smoke/fixtures/context_overflow (fixture evidence).
- exec_6: deleted code/__pycache__; left results/smoke/fixtures/context_overflow (fixture evidence).
- deleted (fix round): results/smoke/old decision/ dir, old smoke fact45 copies, server logs and ref_match.json (replaced), code/__pycache__; no remote copies. left: results/smoke (new), nlp_data/rloop_raw/E-0273/smoke_raw (rows for the audit).
- deleted (exec_1): nlp_data/rloop_raw/E-0273/smoke_raw (copied into results/smoke/), 4 smoke server logs in nlp/results/server_vllm_e0273_* (2 copied to results/smoke/), code/__pycache__.
- left: results/logs (smoke jobs), results/smoke, jobs.jsonl (smoke jobs incl. 2 failed attempts).
- exec_4: deleted code/__pycache__ (both); left results/logs/E-0273-fullerr-smoke.log (job log), results/smoke/full_err.jsonl (classification evidence).
- exec_5: deleted code/__pycache__ and code/e0228/__pycache__; left scratchpad dt.md only (outside project).
- exec_3: deleted code/__pycache__; nothing else created. Existing smoke fact45 raw rows predate the local_variant field (writer not re-run on GPU).
<!-- deleted (paths, size); left on purpose (path, why) -->

- exec_10 (2026-12-15, fix round 9 after launch_9): live reference check incl. OptiBench on Slurm GPU (E-0273-ref9-q4b job 1785368, -q8b job 1785369, RTX3090, both rc 0): server prompt tokens = stored in_tokens for all OptiBench and MAMO FACT-1..5 rows, both models (20/20 tokens_match true, sha match true). Changed: code/lane273.sh (mode refsmoke), code/ref273.py (default tasks mamo,optibench), code/smoke.sh (comment), results/smoke/{ref_rows_q4b.json,ref_rows_q8b.json,smoke.md,manifest.md}, results/logs/E-0273-ref9-*.log, jobs.jsonl. Code hash 672b79b998ef9f16459dd6e10081fcf91c3ad70781ad8a4fa0516846dc326cdf. Nothing outside the experiment folder.
- exec_10 cleanup: deleted code/__pycache__; no remote copies (lane removed HF/vLLM caches); left results/logs/E-0273-ref9-*.log (job logs); scratchpad backups of old ref_rows outside project.

## Audit answers
- Audit 1 (pass: true, verdict hold; cells as recorded): finding "Job exit reconciliation" — rejected: jobs.jsonl has done end lines rc 0 for E-0273-full-q4b and -q8b (written by finalize); the smoke exit-1 attempts are earlier failed smoke starts, recorded in report history. Finding "Smoke and sanity evidence" — rejected: the PI excluded results/smoke from the audit packet; results/smoke/smoke.md holds the 5649/5649 stored-round regrade, code hash and reference match (launch_10 verified them). Could-not-check items: caveat (gold keys external; GPU/CPU cost not compared, tokens only).
