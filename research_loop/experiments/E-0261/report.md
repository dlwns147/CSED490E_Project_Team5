status: running

# Report E-0261

## PI side check (descriptive, CPU; D-096 "코드 전체 검사가 실제로 의미가 있을지"): would a whole-program lint pre-empt the next round's error?
- Input: E-0258 FACT runs (Qwen3-4B / 8B, 5 tasks, 3 seeds): every pair (round k program fails, round k+1 fails on a missing
  attribute): 2,982 pairs (q4b 2,558, q8b 424). E-0248 lint.py run on the round-k program in the gpu-server sandbox.
- Round k+1 fails on a NEW symbol (not the one the facts covered): q4b 67%, q8b 90%. Of those, the lint of the round-k
  program had already flagged that symbol: q4b 5%, q8b 6% (= 3% / 6% of all failing pairs). 19% of round-k programs get no
  lint flag at all.
- Reading: the next error is mostly a new invention in the rewritten program, not a later error hiding in the old one; a
  whole-program check of the old program would pre-empt about 3-6% of next-round failures. Side fact: Qwen3-4B fails again on
  the SAME symbol the facts covered in 33% of its failing pairs (q8b 10%).
- Files: results/lintcheck/{pairs.json, res.json, run.py}.

## Milestones
- [x] code written: code/ = copy of E-0258 code (paths E-0261). Changed: facts261.py (FACT-v3 selection `select_v3` in the sandbox
  block; both lists computed; `render_both` renders the old and the new block), gen261.py (arm factv3, records both lists + the
  E-0258-rendered block per round), lane.sh (groups v3 / vsmoke / sanity), gpu-server_launch.sh (staging E-0261), gpu-server_run/pull/watch.sh
  (paths; watcher runs early.sh), analyze261.py (FACT-v3 arms, 30 tests, rows cells_won / tests_not_futile group v3, replacement-use
  secondary), sanity_v3.py, finalize.sh, queue_v3.sh, early.sh. Removed E-0258-only helpers (feeder, fill_gpu-server, queue_base, launch_direct, sanity0).
- [x] sanity (0) (run E-0261-sanity2, gpu-server CPU): on 50 stored E-0258 failures the E-0258 rendering reproduces the stored block 50/50, and
  the FACT and FACT-v3 blocks differ only in replacement lines 50/50; lists changed in 40/50; mean block tokens 161.7 -> 141.5.
  Details results/smoke/smoke.md, results/sanity/sanity_v3.jsonl.
- [x] smoke (E-0261-vsmoke2-q4b, gpu-server GPU 7, rc 0): q4b bwor + optc x 5 problems, seed 1 -> analyze261 -> score.py: win row
  cells_won 0.0, kill row tests_not_futile 1.0, problems [], lock_ok. Code hash 8580c80a4bfe1967e38f696cb66f30c3510f86a1e6b08525512250419a66b084
  (results/smoke/smoke.md, score.txt).
- [x] full run queued 06:38 KST: 30 lanes `E-0261-v3-<q4b|q8b>-<mamo|optibench|bwor|logior|optc>-s<1..3>` (group v3, seed 1 first)
  appended to process/gpu-serverq/queue.txt; the gpu-server / gs11 / gpu-server-2 drivers launch them via code/gpu-server_launch.sh (run line + pid +
  watcher in jobs.jsonl; the watcher pulls rows and writes the end line, then early.sh rebuilds results/early/{s1,all}).
  Finish: `bash code/finalize.sh` (pull all hosts, analyze261 full, finalize.done, score.py -> verdict.json), then
  `bash process/gpu-serverq/clean_host.sh E-0261`.
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Calls
<!-- one line per executor call: date · what it did · files changed -->
- 2026-12-08 exec_1 (06:2x-06:4x KST): code (copy of E-0258 + FACT-v3 selector), sanity (0) x2, smoke, queued the 30 lanes. Files: all
  of experiments/E-0261/code/ (new), results/{eval_ids.json (copy of E-0258's), sanity/, smoke/, logs/, jobs_gpu-server.jsonl}, jobs.jsonl,
  report.md. Outside: process/gpu-serverq/queue.txt (2 smoke lines at the front, both popped; 30 E-0261 lines appended);
  rloop_raw/E-0261/{smoke_raw} (smoke rows); gpu-server container copies of code / rows under the same paths.

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->
(pending: full-run tables per model x task from results/tests.md after finalize; early reads in results/early/.)
Sanity lists (stored failures, old -> v3), e.g.: q8b mamo_easy-27 SumArray.Value: [solution_value, AddSelfToCoeffMapOrStack,
OVERRIDDEN_OPERATOR_METHODS] -> [solution_value, AddSelfToCoeffMapOrStack, GetCoeffs]; q4b bwor-BWOR-039 (objective role):
[SetOffset, SetCoefficient, GetCoefficient, SetOptimizationDirection, SetMaximization] -> [SetMaximization, SetMinimization,
maximization]; q4b logior-prob_025: [Infinity, infinity, INFEASIBLE] -> [infinity, Infinity, IntVar]; q8b optibench-90 (no role
word): [PIQP, GLPK_MI, OPTIMAL] -> [exp, min, pos]; q8b optc-35: [UNBOUNDED, AT_LOWER_BOUND, AT_UPPER_BOUND] -> [nodes,
EnableOutput, NextSolution] (the last two: the ALL-CAPS drop removes constants when the failing name itself is a constant without a
role word).

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->
- FACT-v3 rule details the prereg leaves open (fixed in code/facts261.py `select_v3` before any FACT-v3 row; the same for every cell):
  (1) ALL-CAPS constants are dropped UNLESS the name carries the failing call's role word (e.g. INFINITY for a missing `Infinity`,
  OPTIMAL / MINIMIZE in GRB-style constant namespaces); a strict drop would remove every member of such namespaces, against the prereg's
  own "infinity" / "optimal" role words. (2) "non-callable internal" = submodules and plain values that are neither a property /
  descriptor nor a bool / int / float / str constant. (3) role-word match = a word piece of the name and a role word share a prefix of
  length >= min(len(piece), len(word), 6) (val~value, obj~objective, maximization~maximize; optimization does not match optimal).
  (4) "fill with the owner's documented public methods" applies when fewer than 3 members survive the drops.
  (5) FACT-v3 renders at most 3 replacements (E-0258 FACT up to 5: 3 similar + 2 role).
  These define the FACT-v3 arm; they do not change what the win / kill rows compare.
- Early reads (D-079) use 200 bootstrap draws (results/early/s1 = seed 1 only; results/early/all = complete cells); the decision uses 2,000.

## Problems / what a fix round needs
- At the end of exec_1 (06:4x KST) no E-0261-v3 lane had started yet: the 30 lines sit behind 18 earlier queue lines
  (E-0259 / E-0260; site rule: append after existing lines). No blocker; the drivers start them as GPUs free.
- Sanity: 8/50 sampled blocks have an empty list in both selectors (missing members without replacements), so they do not differ.

## Cleanup
<!-- deleted (paths, size); left on purpose (path, why) -->
- Deleted: scratch scorer test (scratchpad v3fake, ~0.5 MB copies of E-0258 rows), code/__pycache__ (local analyzer run).
- Left on purpose: results/smoke/*, results/sanity/* (cited by smoke.md); rloop_raw/E-0261/smoke_raw (smoke rows); gpu-server container
  copies under /NAS/.../E-0261 and rloop_raw/E-0261/{src,e258fact,smoke_raw} (the queued lanes stage into and resume from them;
  clean_host.sh E-0261 after the experiment closes); the per-lane watchers started by gpu-server_launch.sh (they record the end lines).
- 07:5x PI: 3 lanes failed at vLLM start (Engine core initialization failed; GPU not free at start); requeued -r2 at the front.
- 08:1x PI: stopped by the user (D-098); keep FACT. Lanes stopped, queue lines removed.
