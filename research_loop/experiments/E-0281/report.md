status: done (verdict of record results/verdict_record.json; audit_2 pass)

# Report E-0281
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/gen281.py, analyze281.py, elig281.py, plan281.py, lane281.sh, submit.sh, slurm_job.sbatch, launch.sh, finalize.sh, smoke.sh, smoke_cpu.py, ref281.py; E-0278 code base)
- [x] sanity test: regrade of stored rounds 1-5 of all 15 cells = stored flags 12853/12853; rebuilt round-5 prompt sha = stored in 25/25 smoke units
- [x] smoke through the production scorer (2 units per cell, 15 cells, Slurm RTX3090 jobs 1787707 / 1787708 / 1787743 EXIT 0; score.py problems []; 12 decision fixtures, known answer, reference match all ok); code hash 35ef2bbfaefe97ebb3bbc0e48e4379ebb4652110e8c9c626476a96ef13d94c28 (results/smoke/smoke.md, manifest.md)
- [x] fix round 1 (launch_1 issues 2-5; issue 1 rejected by PI, issue 6 = prereg Revision 1): CPU smoke re-run, 17 decision fixtures (finalize + score.py asserted), parent FACT-3 / missing-parent fixtures, complete smoke cohort (n_missing 0), THINK provenance 15/15 matched, carried-forward reference rows; code hash 35ef2bbfaefe97ebb3bbc0e48e4379ebb4652110e8c9c626476a96ef13d94c28
- [x] fix round 2 (launch_2 issues 1-3): selected ids recorded before generation (sel281.py; smoke selected.json, full selected_full.json written by launch.sh) and validated in cohort281 / analyze281; incomplete cell = invalid, no per_unit rows, smoke.sh stops before score.py; think_provenance.json with historical config evidence + "stored local variant"; CPU smoke re-run, code hash 18759d3fcb4fe039e83e94a5c0243a5c083c94587c1eb9cd1a7391c69c36f5ae (results/smoke/smoke.md)
- [x] fix round 3 (prereg Revision 2): goss THINK = E-0258 raw_tmed (medium, seed 1); eligibility, think_provenance, CPU smoke re-run; all 15 cells still eligible; code hash 3ad577192b3ca916c53930999063dcf726ea49bf915a25a99f5d304c65907d80 (results/smoke/smoke.md)
- [x] fix round 4 (launch_3 issues 1-3): selection written before submit (smoke.sh submit, launch.sh); validate requires every cell x seed key and checks empty selections; manifest traced to raw_tmed; CPU smoke re-run, code hash 2977308cb980ef132721434a1920353b34387c40d7ff2f27902e0ed2991cca05
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Eligibility (written before generation; results/eligibility.md)
All 15 cells have FACT-5 mean in+out tokens below THINK's and all parents are final (E-0273, E-0278 finalize.done exist): q4b mamo 2547 vs 8109, optibench 3299 vs 8104, bwor 6257 vs 11987, logior 10211 vs 12176, optc 12056 vs 13384; q8b mamo 1725 vs 7950, optibench 2158 vs 8068, bwor 4607 vs 12067, logior 6963 vs 11907, optc 8531 vs 13007; goss (THINK = E-0258 raw_tmed, medium, seed 1 serving every seed column; per-cell mean = mean over problems of the seed-1 in+out tokens) mamo 1036 vs 2306, optibench 1348 vs 2372, bwor 1724 vs 4534, logior 2349 vs 4783, optc 2794 vs 5223 (length-cut rows 3 / 1 / 2 / 6 / 6). Units still visible after round 5 (seeds 1-3 summed, they get rounds 6-7): q4b 187 / 143 / 66 / 137 / 171, q8b 46 / 86 / 47 / 97 / 119, goss 1 / 22 / 0 / 5 / 4 (goss bwor has none: no job, FACT-7 = FACT-5 there). q4b optc is the closest to THINK (12056 vs 13384): rounds 6-7 add tokens, the cell's FACT-7 tokens may pass THINK's, which the rule checks.

- [x] fix round 4 (launch_3 issues 1-3): selection written before submit (smoke.sh submit, launch.sh), validate requires every cell x seed key and checks empty selections, manifest traced to raw_tmed; CPU smoke re-run, code hash 2977308cb980ef132721434a1920353b34387c40d7ff2f27902e0ed2991cca05

## Calls
<!-- one line per executor call: date · what it did · files changed -->
- 2026-12-15 · exec_1: copied E-0278 code to E-0281, wrote gen281 (rounds 6-7 from stored round-5 state), analyze281 (FACT-1..7 + THINK, FACT-7 vs FACT-5 rule with the THINK-token condition), elig281 / plan281 (eligibility first; launch.sh refuses E-0278-parent cells before E-0278 finalize.done), smoke on Slurm RTX3090 (q4b smoke 1 failed on node n21 docker start, rerun q4b-r2 with n21 excluded) + CPU checks, status ready · files changed: only experiments/E-0281/ (code/, results/, jobs.jsonl, report.md); rows outside the project: nlp_data/rloop_raw/E-0281/smoke_raw (kept for the audit)

- 2026-12-15 · exec_2 (fix round 1): analyze281.py (hard error on missing / invalid parent decision, resolved before any output; --cohort; score.py scope label), smoke_cpu.py (17 fixtures, parent files, score.py asserted, float-boundary case), smoke.sh, new cohort281.py and think281.py; re-ran `smoke.sh finish` (CPU only; generation code unchanged, no Slurm); updated results/smoke/{smoke.md,manifest.md,cohort.json,think_provenance.json,...} and this report · files changed: only experiments/E-0281/
- 2026-12-15 · exec_3 (fix round 2): new code/sel281.py; changed cohort281.py, analyze281.py (--selected, invalid incomplete cells, no rows for them), smoke.sh, smoke_cpu.py (completeness fixtures), finalize.sh, launch.sh, think281.py; re-ran `smoke.sh finish` (CPU only, nothing launched); updated results/smoke/*, this report · files changed: only experiments/E-0281/

- 2026-12-15 · exec_5 (fix round 4, launch_3): sel281.py (validate requires every cell x seed key and compares empty selections; record --retro, provenance), analyze281.py (passes cells / seeds to validate), smoke.sh (submit records selection before sbatch; finish refuses without it), smoke_cpu.py (4 new fixtures), results/smoke/selected.json relabelled retrospective; re-ran `smoke.sh finish` (CPU only, nothing launched); updated manifest.md, smoke.md, this report · files changed: only experiments/E-0281/
- 2026-12-15 · exec_4 (fix round 3, prereg Revision 2): switched goss THINK to raw_tmed in analyze281.py and think281.py; re-ran elig281 and `smoke.sh finish` (CPU only, nothing launched); updated results/eligibility.*, results/smoke/*, this report · files changed: only experiments/E-0281/

## Breakdown and outputs
No full run yet (status ready). Smoke only (2 units per cell, seed 1; not results): results/smoke/tables.md per cell and round; 47 round-6/7 rows: finish stop 46, length 1; round 6 api_invention 16, runtime_failure 5, answered_wrong 2, no_output 1, answered_correct 1; round 7 api_invention 11, runtime_failure 10, answered_correct 1. Pooled score.py on the smoke rows: FACT-7 - FACT-5 = +0.95 pt (diagnostic only). Units to run are the counts above (q4b 704, q8b 395, goss 32 units over seeds 1-3, 1131 in all; 14 cells with units, run as 11 jobs).

## Deviations from the prereg
- Smoke job for q4b failed on node n21 (docker CDI error before any code ran); rerun as E-0281-smoke-q4b-r2 with n21 excluded in submit.sh (also applies to the full jobs). No effect on what is compared.
- Reference match without a token-id list (no tokenizer on the login node): prompt sha + server prompt_tokens = stored in_tokens used, as E-0273 / E-0278.
- launch.sh was not run before the pre-launch check (kit guard); its plan is tested through code/plan281.py (results/smoke/cpu_checks.json plan.*).
- goss weights match the Hugging Face LFS hashes; E-0258-time file identity is by path only (as E-0278). Rounds 6-7 rows are `local_variant`.
- Decision rule implemented: FACT-7 - FACT-5 >= +2 pt, lower bound > 0 AND FACT-7 mean tokens < THINK mean tokens -> FACT-7, else the parent's verdict (FACT-3 or FACT-5); the prereg Decision table states the token condition as `provided`.

## Audit findings
<!-- - Audit N finding k: rerun | corrected estimate <old -> new> | scope narrowed <how> | caveat | rejected — why -->

## Problems / what a fix round needs
- Resolved in fix round 3: goss THINK = raw_tmed (medium). Still true: model revision, dtype, engine version, stored bytes of the stored THINK runs were not recorded (stored local variant).
- Next step: PI checks the code against the prereg and runs `bash experiments/E-0281/code/launch.sh` (11 detached Slurm jobs on RTX3090, ETA 90 min after launch; env E0281_ETA overrides), then `bash experiments/E-0281/code/finalize.sh` (CPU only, no full-stderr step: the rows of rounds 4-7 carry err_full, rounds 1-3 use the parents' full_err.jsonl sidecars); verdict of record = results/verdict_record.json. Not launched by me (rule 9).
- Unregistered but noted: goss cells have 0-22 units after round 5 (goss bwor 0, no job), so their FACT-7 vs FACT-5 rests on few units; q8b prompts over 20480 tokens become counted context_overflow rows (none among rounds 4-5 stored rows).

## Cleanup
<!-- deleted (paths, size); left on purpose (path, why) -->

## Cleanup
- fix round 4: deleted code/__pycache__ and code/e0228/__pycache__ and results/smoke/fixtures/_complete (by smoke_cpu.py); nothing launched, no background processes.
- fix round 3: deleted code/__pycache__ and code/e0228/__pycache__; nothing launched, no background processes.
- fix round 2: deleted code/__pycache__ and code/e0228/__pycache__ and the temporary damaged-row copies (results/smoke/fixtures/_complete, removed by smoke_cpu.py). Nothing launched, no background processes.
- fix round 1: deleted code/__pycache__ again; old fixture dirs are regenerated by smoke_cpu.py. Left: results/smoke/cohort.json, think_provenance.json (evidence).
- deleted: code/__pycache__ and code/e0228/__pycache__; E-0278-only helper scripts not used here (smoke_fix8*, smoke_overflow, fix8_cpu_jobs.sh, count_units.py, fullerr273.py, runids.txt) were not carried over.
- no remote copies, no background processes (the lane removes its HF / vLLM caches).
- left on purpose: results/smoke (evidence, incl. fixtures), results/logs (smoke job logs), results/eligibility.{json,md}, results/eval_ids.json, results/ref_source_hashes.json, jobs.jsonl, nlp_data/rloop_raw/E-0281/smoke_raw (smoke rows for the audit).

## Fix round 4 status
Code hash (inside experiments/E-0281, find code -type f | sort | xargs sha256sum | sha256sum): 2977308cb980ef132721434a1920353b34387c40d7ff2f27902e0ed2991cca05. Smoke on this code: results/smoke/smoke.md (reused GPU smoke = retrospectively checked). Nothing launched.

## Close (PI, 12-15 15:5x)
- Breakdown and outputs: FACT-7 - FACT-5 per cell (pt): q4b mamo +1.58 [+1.02,+2.18] (FACT-5 kept), optibench +2.48 [+1.32,+3.80] -> FACT-7, bwor 0, logior +0.72, optc +1.30 (FACT-7 tokens 14,821 > THINK 13,384); q8b mamo +0.30, optibench +0.17, bwor 0, logior +0.72, optc +1.56 (FACT-5 kept); goss 0..+0.50. Rounds 6-7 rows: see results/tables.md per round and failure type.
- Against published work: none registered (audit_1/2).
- Audit 1 finding (coverage FAIL): rerun of the audit with the unit rows as .gz (over the 20 MB packet limit) -> audit_2 coverage PASS.
- Audit 1/2 finding (smoke-to-full generation source identity unverified): caveat — executors' change lists show only CPU-side files changed after the GPU smoke; audit_2: a difference altering 3 of the 15 q4b OptiBench recoveries would move +2.48 to +1.98 (FACT-5 kept). Not resolvable from retained files.
- Deviation: two full jobs (q4b mamo, optibench) failed on node n13 before code ran; retried as -r2 (supersedes); finalize on results/jobs_view.jsonl.
