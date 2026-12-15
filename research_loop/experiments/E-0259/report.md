status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0259
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written: code/gen259.py (pause-and-continue THINK-INJ / THINK-NOINJ via vLLM /v1/completions), lane.sh, gpu-server_launch/run/watch/pull.sh (E-0258 copies, E-0259 paths); harness copied from E-0258/code (gen.py, feedback*.py, facts258.py, module_index, e0232_build, e0228/build.py, gpu-server_sbx.sh)
- [x] sanity test: scorer on synthetic rows (THINK rows copied as INJ / NOINJ): NOINJ-THINK 0.000, gain 0.000, FUTILE (expected; results/smoke/smoke.md). Prereg sanity (0) (NOINJ within 3 pt of THINK per cell) is read from the full run.
- [x] smoke: first try E-0259-smoke-q4b/-q8b (05:48) stopped at 05:51 (exact pids): a final program followed by EOS never met the stop string, so the final block was never checked; fixed (end-of-stream after a closed block = pause). Rerun E-0259-smoke2-q4b / -q8b (gpu-server GPUs 0 / 1, 05:52).
- [x] smoke through the production scorer: E-0259-smoke2-q4b / -q8b EXIT 0 (40 rows: bwor + optc x 5 x s1 x 2 arms x 2 models);
  analyze259 -> results/smoke/{per_unit.jsonl, metrics.json, tests.md, secondary.json, outputs.jsonl}; score.py: problems [], lock_ok,
  cells_won and tests_not_futile rows show values (results/smoke/score.txt, smoke.md). Code hash at smoke
  86887ee7ba4bd8d738fa3ac43ffa41f45eb5c02ec29a69496106df8773bd64a7; after it only non-generation files were added / changed
  (code/early_loop.sh new, finalize.sh + clean_host line): hash now e045ef9fc6a3c20fe27a7ea60bf2987c6a2e80203f31bd0034250e8f37f835b5
  (gen259.py, lane.sh, analyze259.py unchanged since the smoke).
- [x] full run launched 06:01 KST: 30 lines appended to process/gpu-serverq/queue.txt (code/queue_main.sh; seed 1 first, q8b then q4b, MAMO first);
  the PI drivers launch them via code/gpu-server_launch.sh on gpu-server / gs11 / gpu-server-2 (each launch appends its running / submitted / watcher lines to
  jobs.jsonl; the watcher pulls rows and appends the end line). Run ids E-0259-main-<q8b|q4b>-<task>-s<1..3> (each = INJ + NOINJ on one
  server). At 06:05: q8b mamo / optibench s1 generating on gpu-server, q8b optc / logior s1 launched on gs11.
  Early reads (D-079): helper E-0259/early (kit.sh bg, pid 3870413, ends by 12-09 02:01; log process/helpers/E-0259-early.log) rebuilds
  results/early/s1, s2, s3 (per seed) and results/early/all (seeds 1-3) per model x task when a main lane ends.
  Finish: `bash code/finalize.sh` (pull all hosts, analyze259 full -> results/, finalize.done, score.py -> verdict.json, clean_host.sh E-0259).
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Calls
<!-- one line per executor call: date · what it did · files changed -->
- 2026-12-08 exec_1 (05:4x-06:0x KST): built the pause-and-continue harness, scorer, launch / queue / early-read scripts; smoke (one fix
  round); queued the 30 full lanes; ended with status running. Files (all in experiments/E-0259/): code/{gen259.py, lane.sh, gpu-server_launch.sh,
  gpu-server_run.sh, gpu-server_watch.sh, gpu-server_pull.sh, analyze259.py, examples.py, smoke_score.sh, queue_main.sh, finalize.sh, early.sh, early_loop.sh}
  (new); copied unchanged from E-0258/code: gen.py, feedback.py, feedback_v1.py, feedback_v2.py, facts258.py, module_index.json.gz,
  gpu-server_sbx.sh, e0232_build.py, e0228/build.py, analyze258.py, gshost_ok; results/eval_ids.json (copy of E-0258's); results/smoke/*;
  report.md; jobs.jsonl (appended). Outside: process/gpu-serverq/queue.txt (30 lines appended), process/helpers.txt (+ helper line, by kit.sh).

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->
Full-run tables: pending (results/tests.md after finalize; early: results/early/*/tests.md). SMOKE ONLY below (5 problems per cell, seed 1;
not evidence):

| model | task | THINK acc / tok | NOINJ acc / tok | INJ acc / tok | notes per problem | inside:after | runtime-error share T / N / I |
|---|---|---|---|---|---|---|---|
| q4b | bwor | 0.0 / 13,508 | 0.0 / 13,428 | 0.0 / 21,791 | 0.6 | 0:3 | 0.6 / 0.4 / 0.2 |
| q4b | optc | 0.0 / 13,518 | 0.0 / 19,853 | 0.2 / 34,146 | 1.4 | 0:7 | 1.0 / 1.0 / 0.6 |
| q8b | bwor | 0.2 / 14,296 | 0.2 / 13,337 | 0.2 / 13,337 | 0.0 | 0:0 | 0.2 / 0.0 / 0.0 |
| q8b | optc | 0.6 / 12,715 | 0.4 / 12,494 | 0.6 / 16,676 | 0.4 | 0:2 | 0.0 / 0.4 / 0.2 |

Tokens: in = every call's prompt (re-reads the whole stream), so one note at the end roughly doubles in-tokens; the narrower accounting
(base prompt + note tokens re-read + out) is 14,299 / 14,707 / 12,786 for INJ in the q4b bwor / q4b optc / q8b optc cells (secondary.json).

What the smoke streams show (facts, 40 rows):
- Pause position: every pause was after thinking - 32 python pauses at end of stream, 4 python + 2 non-python mid-answer; NO ```python
  block was closed inside thinking (Qwen3 writes code in <think> without fences). If this holds in the full run, "inside thinking" is
  empty and the arm is "same-stream repair right after the answer" (Review 1 issue 3 scope).
- The model often continues the note's bullet list itself (invents more "member (function): signature ..." / "constant" lines) before
  rewriting; one q8b optc row answered the note with "- no error in code structure ... The code is correct" and stopped (wrong).
- Examples (results/smoke/examples.txt):
  - INJ win, q4b optc-2: final program failed `AttributeError: type object 'Solver' has no attribute 'CreateSolver'`; note "Solver.CreateSolver:
    does not exist (ortools.constraint_solver.pywrapcp.Solver ...). Real members to use instead: IsGreaterCstVar ... Cover ... Solve ...";
    continuation (lp_head64 -0.77): "- The correct way to create the solver is to use pywrapcp.Solver() directly ..." -> final 1204.0, correct
    (NOINJ and THINK: runtime error). in 23,604 / out 11,067.
  - INJ win, q8b optc-4: `'CpModel' object has no attribute 'NewRealVar'`; note lists new_interval_var ...; continuation (lp_head64 -0.02)
    first copies more signatures ("new_int_var (function): signature ..."), then a working program -> 18640.0 correct (NOINJ: runtime error).
  - INJ no effect, q4b bwor-005: 3 notes (Solver.INFINITY -> Infinity / infinity; then Solver.SolutionStatus); after note 3 ("as above") the
    model wrote "- Solver.Infinity: as above ... So, the final code is as above." and kept the failing program (runtime error). in 38,930.
  - INJ loss vs NOINJ: none in the smoke.

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->
- Harness: vLLM 0.22 raw /v1/completions with the server-rendered chat template (+ the stream so far) instead of the chat endpoint
  (equivalent text; the PI brief allows either). The continuation re-tokenizes the generated text, so a token boundary at a pause can differ
  from the sampled tokens (both new arms alike). Pause = stop string "\n```\n" (closing fence) incl. in the output; a fence that opens a
  non-python block also pauses (recorded as kind not_python; nothing run). After 3 visible failures or 24 pauses no stop is sent.
- Seeds: call c of a stream uses E-0239 THINK seed (s*1000 + crc(id)) + c (PI brief: seed formula + call index).
- Tokens: in = sum of every call's prompt tokens (PI brief: count every continuation's prompt), out = generated; the prereg's narrower
  reading (base prompt + notes re-read) is recorded per row (in_base, note_tokens, in_note_reread) and reported as tokens_alt_noreread.
  Cap 16,000 = generated + injected tokens over the whole stream.
- Note body = facts258.render_attempt lines without the "Attempt k:" header (the stream has no attempt numbering); symbols already shown
  in an earlier note render "as above" (E-0258 rule). A failure with no named library symbol injects "- no library symbol is named in this
  failure" (the E-0258 rendering) - so the note can be a bare failure notice (relevant to the Review-1 issue-2 scope statement).
- Hull = {THINK, THINK-NOINJ, SD-1..3, FACT-1..3} + null (Review 1 issue 1); E-0258 FACT rows are read from rloop_raw/E-0258/raw.

## Problems / what a fix round needs
- None blocking. Watch: (1) INJ lanes take ~1.3-2.6x the calls of NOINJ and long MAMO lanes (656 problems x 2 arms) may run ~2 h on one GPU;
  (2) if the full run also shows no inside-thinking pause, the inside-only subset is empty (descriptive row only, no decision effect).

## Cleanup
<!-- deleted (paths, size); left on purpose (path, why) -->
- Deleted: first-smoke rows (gpu-server container rloop_raw/E-0259/smoke_raw/*.jsonl, old code, < 1 MB); scratch sanity folder
  /tmp/claude-9112/s/493807644499/scratchpad/san (12 copied THINK row files, ~3 MB); code/__pycache__.
- Left on purpose: results/smoke/ (cited by smoke.md / audit); rloop_raw/E-0259/smoke_raw (40 smoke rows, host + gpu-server copies; cited);
  results/logs/ (launch / watch logs); the early helper (running, needed for D-079 early reads); gpu-server / gs11 / gpu-server-2 container copies of
  code and rows (running lanes use them; finalize.sh runs clean_host.sh E-0259 at the end). Login watchers of the smoke runs end by themselves.
- 07:3x PI (D-097): 3 not-yet-started lanes parked (process/gpu-serverq/parked_E-0259.txt: q4b optc / logior / bwor s3); running lanes continue; analysis will use the cells that complete (deviation noted at close).
- 07:4x PI (user: 후보개선한거를 제일 먼저): stopped the 15 running seed-2 / seed-3 lanes (resume lines in process/gpu-serverq/parked_E-0259.txt); seed-1 lanes continue.
- 08:1x PI (user '진행해봐'): resumed with the original FACT block: every main lane without an rc-0 end line requeued as -r3 (seed 1 first); rows resume (done ids skipped).

- 2026-12-08 22:3x PI: closed (D-100); server copies cleaned.
