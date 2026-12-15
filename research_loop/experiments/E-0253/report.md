status: running

# Report E-0253

## Milestones
- [x] code written (code/gen253.py, lane.sh, gpu-server_launch.sh, gpu-server_run.sh, gpu-server_watch.sh, gpu-server_pull.sh, gpu-server_sbx.sh, copy_weights.sh; copies: spec.py + e0232/ (E-0235), fb/ (E-0246 fresh.py, E-0247 feedback_v1/v2 via E-0252), e0231/classify.py)
- [x] sanity (0) PASS: stored FULL rows reproduce E-0235's per-task accuracy (overall + per seed) and mean out / in+out tokens exactly (results/sanity0.txt)
- [x] sanity (1): render PASS (10/10 smoke NT prompts end with the empty think block); "no think content" FAIL: 4/10 rows close a think of their own (6.7-8.0k think tokens), the other 6 hit the 8,192 cap with no `</think>` (results/smoke/sanity1.txt). The arm runs as registered (see Facts); the full run re-checks the first 20 NT rows.
- [x] smoke 2 through the production scorer (5 problems x optibench, bwor, seed 1; run ids E-0253-smoke2-nt, E-0253-smoke2-full, gpu-server, rc 0): per_unit.jsonl + metrics.json written, score.py: both rows have values (tasks_passed 0, tests_not_failed 3; smoke only), problems [] , lock ok. Code hash 786ddc2168219fa2050509b7e574509de34271264d9e420d84c398e9e22479c4 (results/smoke/smoke.md)
- [x] full run QUEUED (2026-12-07 ~21:55 KST) in process/gpu-serverq/queue.txt behind E-0250's 28 lines (order kept; D-066), drivers on gpu-server (8) and
  gs11 (4) pop them; each launch writes its jobs.jsonl lines (gpu-server_launch.sh) and a watcher appends its end line.
  Run ids: E-0253-nt-s1, -nt-s2, -nt-s3 (NT + NT+R, all 5 tasks per seed); E-0253-full-s{1,2,3}-q{0,1,2,3} (FULL-I, shard i/4 of every task).
  None had started when this call ended. After all 15 end rc 0: `bash experiments/E-0253/code/finalize.sh`, then
  `python scripts/score.py experiments/E-0253 --out experiments/E-0253/verdict.json`, then `bash process/gpu-serverq/clean_host.sh E-0253`.
- [x] exec_2 (Revision 2 + Review 2): code for BUDGET-1k/2k/4k and NOTHINK-P (+ its FRESH+FB repair) written (gen253.py loop_one / run_loop:
  E-0235 tool loop, instrumented, per-call sampled-token log-probs, D-070); analyze.py rewritten to the revised rule (25 tests; hull of
  {FULL, BUDGET-1k/2k/4k, NOTHINK-P, NOTHINK-P-SC3, MAJ@3, NT} + null; multinomial finite-sample accuracy bounds; third FAIL condition).
  Smoke 3 (E-0253-smoke3-rev2) stopped by its own pids to add the log-probs (rows deleted). Smoke 4 (E-0253-smoke4-rev2, gs11 GPU 0, rc 0):
  sanity2 PASS (forcing exactly at B own tokens in 29/30 budget rows, 1 row finished below B; NP prefill 10/10; log-probs 40/40 rows),
  analyze.py + score.py on the smoke: both rows have values (tasks_passed 0, tests_not_failed 6; smoke only), problems [], lock ok.
  Code hash 0a933b85a9a47c60092d06e8370cec3670da2bc42bfbce53a939ed9c2c97f02d (results/smoke/smoke.md).
- [x] Revision-2 lanes QUEUED at the FRONT of process/gpu-serverq/queue.txt (2026-12-07 ~22:3x KST; code/queue_rev2.sh), 48 lanes, run ids
  E-0253-rev2-{np,b1024,b2048,b4096}-s{1,2,3}-q{0,1,2,3} (mode x seed x shard i/4 of all 5 tasks; np lanes include the NP+R repair).
  The exec_1 lanes stay queued behind them (2 of the 15 had been popped by drivers when this call queued). finalize.sh now requires
  every E-0253-nt-*, E-0253-full-* and E-0253-rev2-* run to end rc 0.
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Facts found before the run
- Stored E-0235 STORM rows hold, per row: total in / out tokens, number of calls, `progs` = ordered list of tool executions with status and
  the LAST 300 characters of each (truncated) tool output, the final \boxed answer and the last 600 characters of the generation. They do
  NOT hold per-call input / output token counts or the generated text. Per Review 1 issue 1, FULL-ES therefore needs instrumented FULL
  traces: they are regenerated (FULL-I: E-0235's run_storm unchanged, plus per-call tokens, texts and full tool stdout recorded).
  This also supplies (A)'s reasoning / code / prose split, which the stored rows cannot give (no text).
- E-0235 already ran STORM with the Qwen3 template's thinking disabled (empty `<think>\n\n</think>` block, as STORM's repo does). So NT
  differs from FULL by the frame (one program, CHEAP prompt, 8,192-token cap, no tool loop), not by the thinking switch.
- STORM's harness has no system message (its instruction is a user-message prefix written for the tool loop). NT keeps "STORM's system
  prompt" = none; the CHEAP user prompt (E-0239 base prompt) is used alone.

- Smoke 1 (code before the think-token fields; 5 problems x optibench, bwor, seed 1): every NT prompt ends with the empty think block
  (`<think>\n\n</think>\n\n`), yet STORM writes 13-17k characters of think-style reasoning and closes it with its own `</think>` before
  the answer (e.g. optibench-9: "... So the code should output 29. I think this is correct.\n</think>\n\nTo solve this problem, ...").
  NT: optibench 1/5 correct, 4 visible failures, mean 7,223 out tokens; bwor 0/5, all 5 hit the 8,192-token cap (finish length).
  Sanity (1)'s "no <think> content" therefore FAILS on the model's output, while the template switch is applied exactly as registered.
  Decision (D-062: no fix keeps the registered arm; banning the tag or lowering the cap would change NT): NT runs as registered; every
  NT / NT+R row records think_tokens (tokens up to the model's own `</think>`) and its full text, and the report counts them per task.

- Smoke 2 FULL-I (frozen FULL-ES rule): STORM's tool programs mostly print LABELLED lines, so the last stdout line is rarely a bare
  number: optibench 2/5 rows trigger ("1250.00000000000", "3600.0"), bwor 0/5 (e.g. "Total carts: 29.0", "x5: 25.641026",
  "Total profit: 776283.8809399992", "Rear Volume: 1500.0"). Under Review 1's frozen rule FULL-ES falls back to the FULL-I trace on
  every untriggered row, so its token ratio stays near 1 where triggers are rare (smoke: optibench 0.81, bwor 0.85 of stored FULL).
- Smoke NT cost: NT is not cheap for STORM: 7.2-8.2k output tokens per call (optibench 3/5, bwor 5/5 rows hit the 8,192 cap).
  Smoke ratios NT>F 1.27-1.51 and NT+R>F 1.52-1.54 of FULL (5 problems; not a result).
- (A) smoke (FULL-I): think tokens 0 (the tool-loop prompt yields no `</think>`); output = prose 96-97%, code 2-3% (chars within calls);
  re-sent input in calls 2+ = 6.8k (optibench) / 12.9k (bwor) tokens per row, 90-93% of all input tokens.

## Calls
- 2026-12-07 exec_2 · Revision 2 + Review 2: gen253.py (loop_one / run_loop: BUDGET-B, NOTHINK-P, NP+R; log-probs), lane.sh (mode lists,
  prep for np), analyze.py (revised rule), finalize.sh (rev2 run ids), smoke_check.sh (gs11 pull, sanity2), new sanity2.py, queue_rev2.sh;
  smoke 3 (stopped) + smoke 4 (rc 0); 48 lanes queued at the front · files: experiments/E-0253/* only; process/gpu-serverq/queue.txt (48 lines
  prepended); gs11 container smoke_raw rows of smoke 3 deleted
- 2026-12-07 exec_1 · code, sanity (0), smoke 1 + smoke 2 (final code), STORM weights copied to gs11's pool (E-0253-weights-gs11, rc 0, sizes verified), 15 full lanes queued · files: experiments/E-0253/* only; gs11 /SSD/huggingface/tangzhy/STORM-Qwen3-4B (D-060 pool copy); process/gpu-serverq/queue.txt (15 lines appended)

## Breakdown and outputs
(pending)

## Deviations from the prereg
- Budget: the prereg budgets ~3 GPU-h (NT + repair only, FULL reused). Review 1's fix (instrumented FULL traces when the stored rows lack
  per-turn counts, "counted in the budget") applies, so FULL is regenerated for 5 tasks x 3 seeds: E-0235's STORM lanes took ~3 h per
  seed-half on Slurm, i.e. roughly 15-20 GPU-h more. Estimand unchanged; FULL (the comparator of NT>F, NT+R>F and the primary tests) stays
  the stored E-0235 rows as registered; FULL-ES is scored on FULL-I traces.

- Choices where the prereg is silent (fixed before any full-run data; code/analyze.py docstring):
  NT / repair decode = STORM's own (T 0.6, top_p 0.95; E-0235), cap 8,192 output tokens (E-0239 CHEAP cap), seed s x 1000 + crc
  (repair (100 + s) x 1000 + crc, as E-0252); no system message (STORM has none). Simultaneous intervals are two-sided 95% over the 20
  tests (difference: studentized max-t, per-draw se, a draw with se 0 uses the full-sample se; ratio: max-|t| standardized by each
  ratio's bootstrap sd). FULL-ES is scored on FULL-I traces; its comparator in the primary test stays the stored FULL (as registered);
  FULL-I vs stored FULL and FULL-ES vs FULL-I are reported beside it. Sandbox = gpu-server / gs11 llm_algo_poc without gurobipy (= the Slurm
  image E-0235 used, PuLP 3.3.2), the same for NT, repair and FULL-I.
- Sanity (1) "no <think> content" fails on the model's output (see Facts); NT keeps the registered definition (template switch).

- Revision-2 choices where the prereg is silent (exec_2, before any full-run data; gen253.py loop_one / run_loop and analyze.py docstrings):
  BUDGET-B counts the model's own generated tokens over all calls (tool outputs excluded; FULL's template with the empty think block, as
  FULL); at B the call stops, the registered FORCE text is appended once, the same epoch continues (extra call, seed + 104729) and no budget
  applies after forcing (the tool loop runs to its answer under FULL's caps). NOTHINK-P = Qwen3 assistant turn "<think>\nOkay, I think I
  have finished thinking.\n</think>\n\n" (prefill counted as input), then FULL's tool loop. NP visible failure = no \boxed number or NBS.
  NP+R = one FRESH+FB repair (facts of the last executed program, as NT+R) in NOTHINK-P mode, full tool loop, seed base (100 + s) x 1000 +
  crc. NOTHINK-P-SC3 = majority (E-0235 build.majority) of the three seeds' NOTHINK-P rows, tokens summed (no new samples); MAJ@3 likewise
  over the stored FULL rows. Same seed formula as FULL for all new arms.
- Revised scorer choices: accuracy bounds = the multinomial test inverted via exact Clopper-Pearson bounds on the six cumulative
  probabilities P(d >= -1 + j/3) (Bonferroni alpha / 6), alpha = 0.05 / 25 per side (lower limit for PASS, upper for FAIL); gain over the
  hull and the token ratio: bootstrap (2,000, seed 0), simultaneous 95% two-sided by max |x_b - x| / sd_x over the 25 tests, the hull
  (baseline points + null, upper concave monotone frontier) recomputed in every draw. Finite-sample note: see Problems (the
  accuracy half cannot pass on any task with this implementation, whatever the data).
- Smoke 4 facts (5 problems x 2 tasks, seed 1; not a result): NOTHINK-P optibench 4/5 at 0.76 of FULL's tokens (mean in+out 10.5k vs 13.8k),
  bwor 0/5 at 0.94; BUDGET-1k/2k/4k optibench 4/5 each at 0.81 / 0.72 / 1.30 of FULL, bwor 0/5 at 0.88-1.05 (after forcing, STORM keeps
  running its tool loop: bwor b1024 rows end at 2.1-22.7k own tokens).

## Problems / what a fix round needs
- **PI decision needed (verdict rule, Review 2 issue 2; found before any full-run data; lanes left running per D-062).** With the
  registered alpha = 0.05 / 25 per side, the finite-sample lower bound on the mean paired difference for a cell with ZERO losses (every
  problem tied) is, computed with code/analyze.py mean_bounds (inner Bonferroni alpha / 6) vs the bound that any valid finite-sample method
  must allow (mass 1 - alpha^(1/n) at d = -1):
  optibench (202) -3.89 / -3.03 pt; mamo (656) -1.21 / -0.94 pt; bwor (82) -9.30 / -7.30 pt; logior (92) -8.33 / -6.53 pt; optc (128)
  -6.06 / -4.74 pt. The margin is -1.0 pt. So no test can PASS on 4 of 5 tasks under ANY valid finite-sample bound (n < ~620), and with the
  implemented bound not on MAMO either: tasks_passed = 0 for any data, WIN (>= 3 tasks) is unreachable, and the accuracy half can only
  FAIL or stay unresolved. Options (PI's choice; the executor did not change the rule): a larger margin, a per-task alpha (5 tests per task),
  pooling seeds as units (n x 3 rows, but rows within a problem are not independent), or a tighter inversion on MAMO only (-0.94 pt would
  pass MAMO with zero losses). The cost and hull halves are unaffected; tests_not_failed (KILL row) remains informative.
- /home1 hit its 500 GB quota for a few minutes during this call ("Disk quota exceeded" on ssh known_hosts and a test write); it cleared on
  its own (not caused by E-0253: its rows are < 1 MB so far). A recurrence during the full run would break jsonl appends and pulls.
- (A) for E-0240's three models is not done in this call (prereg: "when their rows are complete"); STORM first.
- Next call: after the 48 rev2 lanes and the 15 exec_1 lanes end, run finalize.sh, score.py, write the per-task tables for (A) and (B), the NT think-token counts,
  failure categories and quoted examples, then clean_host.sh.
- 00:4x PI (D-079): 60 queued lanes parked in process/gpu-serverq/parked_E-0253.txt (running nt-s1 / nt-s2 continue). Resume only after a cheaper re-scope is agreed.
- 00:5x PI (D-087): E-0253-nt-s1 / nt-s2 stopped (E-0253 parked; rows kept for resume).
