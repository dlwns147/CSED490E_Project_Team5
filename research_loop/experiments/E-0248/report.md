status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0248 · facts as decoding constraints (M1) and a whole-program API check before running (M2)

**Result (exec_5, 21:0x KST): verdict HOLD (score.py: problems []). WIN not met: models_winning = 1 (threshold >= 2 incl. a non-Qwen). KILL not met: 65/80 tests not futile.**
- M1 wins in 1 cell: q4b MAMO, gain +0.025 [+0.005, +0.057] at the same tokens as FRESH+FB (0.445 vs 0.421; 1,490 vs 1,494 tokens).
  M1 wins no other model x task cell. M2 wins no cell. Futile: M1 5/40 cells, M2 10/40 (marked F in the table below).
- Mechanism contrasts, M1 - M1-RANDOM on rows with banned texts:
  - Positive CI only in q4b MAMO (+0.057 [+0.036, +0.079]) and q8b MAMO (+0.082 [+0.021, +0.142]).
  - q8b bwor (+0.077 [0.000, +0.162]) touches 0.
  - Elsewhere the CI spans 0, or the cell is 0 / 0.
- M2 - M2-FIRST: positive in q8b MAMO (+0.171 [+0.070, +0.268]). Negative in gemma3b optibench (-0.088 [-0.155, -0.026]) and nemo4b MAMO (-0.034).
- M1 - FRESH+FB (same prompt; M1 adds the grammar and ban):
  - Positive: q4b MAMO +0.035 [+0.015, +0.056], q4b optibench +0.023 [0.000, +0.050], granite8b logior +0.036 [+0.014, +0.061].
  - Negative: llama8b MAMO -0.013 [-0.024, -0.002].
  - Other cells span 0.
- Leaks: 0 in M1 and 0 in M1-RANDOM in every cell. Static-pass validity (lint precision / recall on A/B/D): precision 0.92-1.00. Recall varies widely, from 0.28 (phi4mini MAMO, q8b optc) to 0.99.
- 114 run ids ended rc 0 (results/finalize.done). GPU-h 11.51. Row audit: 480/480 raw files complete.
- The scorer ran in the gpu-server container via code/remote_build.sh: the login node killed it at ~1.4 GB, and Slurm CPU is draining. It used the same code and copies of the same input files.
- clean_host.sh E-0248 run after this (see Calls).

**exec_5 repair (before the result):**
- Failure causes (from the lane logs):
  - (a) **Packed lanes:** in every failed pack, the SECOND vLLM server died at start with `Engine core initialization failed`. Its MAMO half finished rc 0.
    This hit full1-gemma3b-p2/p3, full1-q17b-p1, full2-nemo4b-p1/p2/p3, full2-phi4mini-p2 and full2-q17b-p3.
  - (b) **Rows lost by staging (rc 3):** full1-gemma3b-p1 (bwor) and full1-q4b-p3 (optc) wrote every row, yet the files now hold fewer.
    For example, gemma3b bwor m1 s1 was logged as 56/56 and now has 37 rows.
    The cause is code/gpu-server_launch.sh. At each lane start it tarred the host copy of all `opt_<model>_<task>_*.jsonl` files into the container.
    That overwrote files a running lane of the same model x task was still appending to, using an older, shorter host pull. The gpu-server raw folder is tmpfs, so the overwritten rows are gone.
    **Fixed:** a host file is staged only if the container lacks it or has fewer lines.
  - (c) **Stale smoke rows:** 29 M1 / M1-RANDOM files (granite8b and nemo4b bwor / optc, q17b bwor) held 1-5 rows from the old-grammar smoke (meta.grammar missing). The full lanes had resumed over them.
    New code/purge_stale.py dropped every row that does not match the current request.
    For M1 that means grammar blockgram+textban and the current ban list; for M2 it means the current fact block. No M2 row was stale.
    Backups are in rloop_raw/E-0248/stale_backup/; the purged files are listed in results/exec5/purged_files.txt. The container copies of those 29 files were deleted on gpu-server and gs11.
- Row audit (code/audit_rows.py; expected count = the lane's own `N items of` log line): 397/480 files are complete.
  42 (model, arm group, task, seed) units are incomplete (results/exec5/row_audit_2.txt). Each is requeued as one unpacked line, `E-0248-full{1,2}-<m>-<task>-s<seed>-x5` (code/requeue5.py).
  gen248 resumes, so only the missing ids are generated, with the same per-item seeds. The 10 failed packed run ids are marked superseded in jobs.jsonl.
- All 42 x5 lanes ended rc 0, with 0 failed rows and 0 retries in their logs.

**Previous state (exec_4, fix round 2, prereg Revision 3): the full run for all four new arms is launched (queue). Sanity (0) for M1 now PASSES.**
- **M2 + M2-FIRST**: 41 lanes (`E-0248-full2-*`), queued at 19:2x KST at the FRONT of process/gpu-serverq/queue.txt (gpu-server / gs11 drivers pop the front, the Slurm feeder the tail).
  - Their smoke (smoke3) passed. gen248.py's m2 / m2f branch is unchanged since then. Launched on the brief's item 1.
  - By 19:46 KST, 30 had started on gpu-server / gs11 and 27 had ended (driver logs; end lines are reconciled at finalize).
    The ones read so far ended rc 0 in 4-5 min, with 0 retries and 0 failed rows: llama8b mamos1 / bwor / logior / optc, phi4mini optibench.
  - Example rates: llama8b mamo s1 M2 32/396 correct, M2-FIRST 13/177. llama8b bwor M2 0/93 over 3 seeds.
- **M1 + M1-RANDOM**: 41 lanes (`E-0248-full1-*`), queued at 19:45 KST at the queue FRONT (ahead of the 11 remaining full2 lines).
  They were launched after the re-smoke passed sanity (0) on the current code. Code hash: bb43944be48b0ea3539eedea36f28550cd56a7850a7c7aab7b051527f9fffd2b.
  Every M1 lane runs the structured-output probe after the server starts and exits 9 if the grammar is not enforced.
- **Why M1 needed more than Revision 3's grammar** (found in this round; details in Sanity (0) below):
  - (i) The plain Revision 3 EBNF still let gemma3b / phi4mini / llama8b / nemo4b stop INSIDE the block. Their extra stop tokens (`<end_of_turn>`, `<|end|>`, `<|eom_id|>`, `</s>`, ...) are unknown to xgrammar, which accepts them as literal text.
  - (ii) vLLM bad_words is a token-sequence ban, and phi4mini wrote the banned texts through another token split: 8/20 checked rows leaked.
  - New code/blockgram.py: the same block structure as a character-level grammar. Stop strings and the row's banned texts never occur; a stop string is allowed only after the closed block.
    The bad_words are still sent. **This is a deviation for the PI to confirm (below): it adds the banned texts to the grammar, which Revision 3 limits to block structure.**
- Re-smoke smoke6 (gemma3b, phi4mini, llama8b; bwor + optc x 5 problems x seeds 1-3; gpu-server / gs11): **sanity (0) PASS**.
  20 checked rows: 0 leaks, 20/20 closed blocks. All 125 rows: 0 leaks, finish=length 2. Correct 0/125 (failure types below).
- Watcher login:2690961 (smoke3-q4b, polling a zombie): its args were checked, and that exact PID was killed.
- Next call: when all 82 full lanes have end lines, run `bash experiments/E-0248/code/finalize.sh` (E-0246's finalize.done exists). Then fill in "Breakdown and outputs" from build248's tables.
  An M1 lane that lands on Slurm and fails the probe exits 9. Re-queue such a line to gs (the Slurm feeder does not retry finished jobs).

**Previous state (exec_3; superseded by exec_4 above): the smoke failed registered sanity (0); the full run was not launched.**
- All 8 smoke3 jobs ended rc 0 (q4b's end line reconciled from the gs11 container's own line; see Calls).
- Sanity (0), constraint plumbing: FAIL. Of 207 M1 rows, 156 hit the 8,192-token cap (finish=length). The 20 checked rows have 0 leaks, but the answer grammar holds on only 4 of them.
  Across all 113 M1 rows with banned texts, 6 contain a banned text in the output.
  M1 and M1-RANDOM have 0 correct in every model. M2 / M2-FIRST rows finish normally.
- Cause (from the outputs): the grammar lets the ```python block close only right after a `print(...)` line.
  The models end their programs with a call such as `main()`, so the closing fence is masked and they keep writing comments / prose inside the block until the cap.
  On the Slurm image (gemma3b, phi4mini, llama8b), some rows stop without a closing fence and with a non-print last line: the grammar was not enforced there.
- The smoke build also refuses on E-0246's own smoke rows: phi4mini optc fsym2 is missing for optc-0/1/2. That is an E-0246 file, which I did not touch.
- PI decision needed (a change to M1's registered constraint, so not an executor fix). Options, smallest first:
  - (a) Keep bad_words, and grammar-constrain only the block structure (one closed ```python block), with no last-line rule. The print contract is then checked after generation (parser acceptance is recorded anyway).
  - (b) Keep the print rule but allow the block to close after any line, then append a forced `print(<expr>)` turn. This is a new method.
  - (c) Drop M1 and run M2 / M2-FIRST only.
  Whichever is chosen, the Slurm-image grammar enforcement must be probed first: check the vLLM version there and the structured_outputs key.

Previous state (exec_2, fix round 1): I extended the static pass as prereg Revision 2 says. Lint self-test: 15/15. Sanity (3): PASS. **Sanity (1) now PASSES: 12,384 / 13,122 = 94.4%** (registered >= 90%).
Under a stricter matching rule it is 92.8% (below).
The first smoke (code 756939c07b9d) was cancelled before it wrote any row: it ran the old code and prep.
**Smoke on the current code (hash 4a822cdb...): 8 Slurm jobs E-0248-smoke2-{q8b,q4b,q17b,granite8b,nemo4b,gemma3b,phi4mini,llama8b} (job ids 1749962-1749969), PENDING (Priority).**
The full run is NOT launched: PROCESS rule 7 forbids it before the smoke passes on the current code.
Next call:
1. After the smoke jobs end, run `bash experiments/E-0248/code/smoke_score.sh` (sanity 0 + build248 + score.py).
2. If it passes, run `bash experiments/E-0248/code/launch_full.sh`. It adds 41 queue lines after E-0246's.
3. Then run `bash experiments/E-0248/code/finalize.sh`. It waits for E-0246's finalize.done.

## Milestones
- [x] code written. New: code/lint.py (static pass), lint_selftest.py, prep.py, prep.sh, cpu.sbatch (CPU prep), gen248.py (M1 / M1-RANDOM / M2 / M2-FIRST), build248.py (scorer), sanity01.py, smoke_score.sh, launch_full.sh, finalize.sh.
  Retargeted copies of E-0246's scripts: lane.sh (calls gen248.py; reuses E-0246's gs-host weight copy), gpu-server_launch.sh (also stages results/prep/*.gz), gpu-server_run/watch/pull.sh, submit.sh, wrap.sh. gshost_ok is present.
  Copied unchanged: build246.py, build234.py, e0232_build.py, fresh.py, gen.py, feedback.py (= v1), feedback_v1.py / feedback_v2.py (E-0247), e0228/, e0231/.
  Code hash at smoke launch: 756939c07b9d. After it, launch_full.sh and finalize.sh were added (not on the smoke path); the hash is now 6ce8378be062e4a1047018b93aa547ba2e79296a138d7faacf1fdd6f543256e7.
- [x] vLLM probe (gpu-server container, vLLM 0.22.0): the chat API accepts `bad_words` (token-sequence ban; vLLM also adds the leading-space variant) and `structured_outputs.grammar` (xgrammar EBNF).
  The answer-line grammar compiled with xgrammar on the Qwen3 tokenizer. It accepts a reply whose ```python block ends with `print(x)` / `print(f(a, b)[0])`. It rejects `print('a', x)`, a print followed by more code, and a block ending in `main()`.
- [x] CPU prep (results/prep/prep_stats.json): 27,840 CHEAP s programs linted, 12,837 flagged (8,776 with 1 flag, 2,225 with 2, 1,001 with 3, 835 with 4 or more).
  973 programs do not parse (they get no flag). 20,792 visible failures; 15,609 of them are in E-0247's A/B rows; 10,391 have >= 1 banned text for M1.
  The flagged rows hold 3,259 distinct v2 introspection lists.
  Flag kinds: attr 15,129, import 3,477, arity 1,777, print 151. Of these, 114 attr / 8 arity / 5 import flags are on programs that ran with a valid answer.
- [x] sanity (3) PASS; lint self-test 9/9; sanity (1) FAIL (85.7%). Recorded in results/smoke/smoke.md.
- [x] fix round 1 (prereg Revision 2): extended code/lint.py. CPU prep re-run as E-0248-prep4 (rc 0); the old outputs moved to results/prep_r1/.
  Lint self-test 15/15 (6 new cases). Sanity (3) PASS. Sanity (1) PASS (94.4%; strict 92.8%).
  prep4 counts:
  - 27,840 CHEAP s programs linted; 14,356 flagged (was 12,837); 4,030 distinct v2 introspection lists (was 3,259).
  - Flag kinds: attr 16,412, type 4,781, import 3,477, arity 1,783, unpack 341, print 151.
  - Flags on programs that ran with a valid answer: attr 156 (was 114), arity 8, import 5, type 1, unpack 0.
- [x] smoke rows: E-0248-smoke3-* all rc 0 (smoke2-* cancelled before start by the PI)
- [ ] smoke through the production scorer: FAILED at sanity (0) and at build248 (E-0246 smoke rows missing); score.py not reached
- [x] exec_4: M1 / M1-RANDOM re-smoke (smoke4 FAIL, smoke5 FAIL, smoke6 PASS sanity (0)); code/blockgram.py, sanity0_r3.py
- [x] full run launched: M2 / M2-FIRST (`E-0248-full2-*`, 41 lanes) and M1 / M1-RANDOM (`E-0248-full1-*`, 41 lanes), queue front
- [ ] done

## Sanity
- (3) review issue 3, pre-lock two-error program on the receiver path (`s = pywraplp.Solver.CreateSolver('GLOP')`; `s.AddConstraintX(...)`; `s.MaximiseObjective(...)`): lint flags both calls in source order.
  The sandbox run fails at AddConstraintX. With the first call corrected (`s.Add`), the run fails at MaximiseObjective, and the re-lint flags only that call. PASS (results/prep/sanity3.json).
- (1), first pass (exec_1, before Revision 2): the pass named the stored failing call on 10,008 / 11,683 = 85.7% of the flagged stored A failures. FAIL.
  The misses were mostly argument-type errors:
  - `Solver_NumVar` / `Solver_IntVar` / `Solver_CreateSolver` TypeErrors;
  - `MPSolver::MakeRowConstraint` signature errors;
  - unpacking a single Variable;
  - attribute errors on SumArray / VariableExpr expression objects.
- **Revision 2 extension** (code/lint.py; pywraplp is the supported solver):
  - (i) type. The pass covers SWIG-wrapped pywraplp calls: callables whose source calls `_pywraplp.*`, e.g. Solver.NumVar / IntVar / CreateSolver / Constraint, Objective.SetCoefficient, the Solver(...) constructor.
    If every argument has a statically known value, the call is probed on a library-built witness receiver, with arguments of those types. The arguments covered are literals, None, f-strings, lists / tuples of known values, `solver.infinity()`, `float('inf')`, library constants, and typed solver variables / expressions.
    A TypeError / SystemError raised by the library becomes the flag. Its message is the library's own text, incl. the dispatcher's C/C++ prototypes. Calls with any unknown argument are not checked.
  - (ii) expression receivers. A binary operation (+ - * /) or a single comparison (<= >= ==) with known operands is evaluated on witnesses. At least one operand must be a solver object.
    The result type (SumArray, ProductCst, LinearConstraint, ...) types the target name. Also: Solver.Sum -> SumArray, Solver.Add -> Constraint.
  - (iii) unpack. `a, b = <one known library object>` is flagged when iter() on the witness raises TypeError.
- (1) on the extended pass: **12,384 / 13,122 = 94.4%. PASS.**
  More programs are flagged now (13,122 flagged A failures, was 11,683), so the denominators differ from the first pass.
  The registered matching rule takes the last identifier of the stored key's call part. For keys like `TypeError: cannot unpack ...: TypeError` that identifier is `TypeError`.
  The new type / unpack flags carry the exception class in their label, so such keys can match through that token alone.
  Stricter rule (a match only through an exception-class token such as TypeError / SystemError / Invoked does not count): **12,180 / 13,122 = 92.8%**. That also clears 90%.
  Remaining misses (top), by stored key:
  - `Solver_IntVar: TypeError` 161: mostly bounds with an unknown value, e.g. a name bound to a loop or data value, which the pass does not type.
  - `Solver_NumVar: TypeError` 37.
  - MakeRowConstraint 35.
  - cp_model `CpModelProto` 29.
  - `Objective_SetCoefficient: SystemError` 28.
  - division / power of a decision expression 25.
  - non-subscriptable 23.
  Full list: results/smoke/sanity1_r2.json.
- Flags on programs that ran with a valid answer (precision cost):
  - 42 programs gained a new attr flag although they ran with a valid answer.
  - These flags name methods that do not exist on SumArray expressions (`total_cost.Value()`, `.ToDouble()`, `.Evaluate()`) in a print that did not run.
  - Example: q17b mamo_easy-92 s3, `total_cost = 10 * x + 15 * y` ... `print(f"...{total_cost.Value():.2f}")`.
  - Type flags on valid runs: 1.
- Lint validity per task x model, extended pass. Columns:
  - "r1" = sanity (1) share of the first pass.
  - precision = flagged CHEAP s programs that are stored visible failures.
  - recall A = flagged share of the stored A failures.
  - last column = type + unpack flags / those on valid runs.
  - Recall B / D and resolved first / additional calls: results/smoke/sanity1.json per_cell.

| task | model | sanity (1) r1 | sanity (1) now | strict | flagged CHEAP s | precision | recall A | new-kind flags / on valid runs |
|---|---|---|---|---|---|---|---|---|
| optibench | q17b | 405/476 = 0.85 | 453/481 = 0.94 | 0.94 | 513 | 1.00 | 0.94 | 115 / 0 |
| optibench | q4b | 239/256 = 0.93 | 278/293 = 0.95 | 0.95 | 304 | 1.00 | 0.78 | 16 / 0 |
| optibench | q8b | 143/164 = 0.87 | 191/199 = 0.96 | 0.96 | 210 | 0.99 | 0.65 | 139 / 0 |
| optibench | granite8b | 343/353 = 0.97 | 359/365 = 0.98 | 0.98 | 370 | 1.00 | 0.76 | 94 / 0 |
| optibench | nemo4b | 466/475 = 0.98 | 471/478 = 0.99 | 0.98 | 529 | 1.00 | 0.93 | 8 / 0 |
| optibench | gemma3b | 193/209 = 0.92 | 239/251 = 0.95 | 0.95 | 280 | 1.00 | 0.74 | 138 / 0 |
| optibench | phi4mini | 312/317 = 0.98 | 320/324 = 0.99 | 0.99 | 330 | 1.00 | 0.93 | 12 / 0 |
| optibench | llama8b | 99/133 = 0.74 | 143/171 = 0.84 | 0.83 | 181 | 0.99 | 0.6 | 117 / 0 |
| mamo | q17b | 1104/1678 = 0.66 | 1627/1701 = 0.96 | 0.96 | 1860 | 1.00 | 1.0 | 1521 / 0 |
| mamo | q4b | 991/1003 = 0.99 | 1187/1200 = 0.99 | 0.99 | 1220 | 1.00 | 0.96 | 7 / 0 |
| mamo | q8b | 192/238 = 0.81 | 473/489 = 0.97 | 0.97 | 498 | 0.99 | 0.88 | 409 / 0 |
| mamo | granite8b | 537/561 = 0.96 | 648/654 = 0.99 | 0.99 | 662 | 1.00 | 0.93 | 221 / 0 |
| mamo | nemo4b | 785/1033 = 0.76 | 1260/1297 = 0.97 | 0.82 | 1410 | 0.96 | 0.96 | 853 / 1 |
| mamo | gemma3b | 141/156 = 0.90 | 325/329 = 0.99 | 0.99 | 360 | 0.94 | 0.9 | 480 / 0 |
| mamo | phi4mini | 326/346 = 0.94 | 398/412 = 0.97 | 0.97 | 435 | 1.00 | 0.85 | 148 / 0 |
| mamo | llama8b | 880/1075 = 0.82 | 953/1121 = 0.85 | 0.85 | 1192 | 0.99 | 0.84 | 223 / 0 |
| bwor | q17b | 159/189 = 0.84 | 179/189 = 0.95 | 0.95 | 209 | 1.00 | 0.98 | 44 / 0 |
| bwor | q4b | 94/96 = 0.98 | 112/115 = 0.97 | 0.97 | 125 | 0.98 | 0.8 | 5 / 0 |
| bwor | q8b | 26/38 = 0.68 | 45/56 = 0.80 | 0.80 | 63 | 1.00 | 0.53 | 96 / 0 |
| bwor | granite8b | 95/104 = 0.91 | 98/107 = 0.92 | 0.92 | 115 | 0.97 | 0.7 | 4 / 0 |
| bwor | nemo4b | 146/146 = 1.00 | 148/148 = 1.00 | 1.00 | 193 | 1.00 | 0.97 | 3 / 0 |
| bwor | gemma3b | 75/79 = 0.95 | 97/99 = 0.98 | 0.98 | 123 | 1.00 | 0.82 | 96 / 0 |
| bwor | phi4mini | 174/177 = 0.98 | 175/178 = 0.98 | 0.98 | 184 | 1.00 | 0.98 | 2 / 0 |
| bwor | llama8b | 58/70 = 0.83 | 66/76 = 0.87 | 0.87 | 93 | 0.92 | 0.58 | 15 / 0 |
| logior | q17b | 162/206 = 0.79 | 185/207 = 0.89 | 0.89 | 235 | 1.00 | 0.96 | 51 / 0 |
| logior | q4b | 132/140 = 0.94 | 146/155 = 0.94 | 0.94 | 167 | 0.98 | 0.84 | 12 / 0 |
| logior | q8b | 64/77 = 0.83 | 84/95 = 0.88 | 0.88 | 104 | 1.00 | 0.57 | 45 / 0 |
| logior | granite8b | 94/105 = 0.90 | 99/111 = 0.89 | 0.89 | 128 | 0.99 | 0.64 | 45 / 0 |
| logior | nemo4b | 167/171 = 0.98 | 168/171 = 0.98 | 0.98 | 204 | 0.99 | 0.95 | 3 / 0 |
| logior | gemma3b | 70/74 = 0.95 | 77/82 = 0.94 | 0.94 | 139 | 1.00 | 0.69 | 44 / 0 |
| logior | phi4mini | 147/150 = 0.98 | 152/153 = 0.99 | 0.99 | 156 | 1.00 | 0.93 | 8 / 0 |
| logior | llama8b | 69/100 = 0.69 | 78/105 = 0.74 | 0.74 | 124 | 0.98 | 0.62 | 26 / 0 |
| optc | q17b | 174/223 = 0.78 | 177/224 = 0.79 | 0.79 | 303 | 1.00 | 0.94 | 5 / 0 |
| optc | q4b | 214/224 = 0.96 | 214/224 = 0.96 | 0.96 | 237 | 0.99 | 0.87 | 2 / 0 |
| optc | q8b | 46/58 = 0.79 | 47/61 = 0.77 | 0.77 | 80 | 0.95 | 0.29 | 11 / 0 |
| optc | granite8b | 86/95 = 0.91 | 87/96 = 0.91 | 0.91 | 114 | 0.97 | 0.52 | 0 / 0 |
| optc | nemo4b | 235/246 = 0.96 | 239/246 = 0.97 | 0.97 | 272 | 1.00 | 0.92 | 15 / 0 |
| optc | gemma3b | 95/101 = 0.94 | 104/108 = 0.96 | 0.96 | 216 | 1.00 | 0.75 | 64 / 0 |
| optc | phi4mini | 191/201 = 0.95 | 198/207 = 0.96 | 0.96 | 219 | 1.00 | 0.95 | 19 / 0 |
| optc | llama8b | 79/140 = 0.56 | 84/144 = 0.58 | 0.58 | 199 | 0.97 | 0.68 | 6 / 0 |

- (0) constraint plumbing (code/sanity01.py s0 on the smoke3 rows; results/smoke/sanity0.json): **FAIL**.
  - The 20 checked M1 rows with banned texts (gemma3b first by file order, plus 1 granite8b) have 0 leaks. The grammar holds on 4/20.
  - All M1 rows: 207; 156 have finish=length. 6 of the 113 rows with banned texts leak a banned text.
  - Across M1 + M1-RANDOM, leaking rows by model: phi4mini 8, q4b 3, nemo4b 2, q17b 2, gemma3b 1, granite8b 1, q8b 1.
    Examples: phi4mini `LpProblem`; q4b `solver.INF`; q8b `solver.ContinuousVar`.

- (0) under Revision 3 (exec_4; code/sanity0_r3.py; rule: 20 M1 rows with banned texts have 0 leaks and a closed python block, and finish=length in < 50% of all M1 / M1-RANDOM rows):

| re-smoke | grammar | models | checked leaks | checked closed | all rows | finish=length | verdict |
|---|---|---|---|---|---|---|---|
| smoke4 | Revision 3 EBNF + bad_words | q8b, phi4mini (gemma3b exit 9 at probe) | 8/20 | 20/20 | 79 | 1 | FAIL |
| smoke5 | blockgram, stop strings forbidden everywhere | gemma3b, phi4mini, llama8b | 0/20 | 1/20 | 125 | 90 | FAIL |
| smoke6 | blockgram, stop string only after the closed block | gemma3b, phi4mini, llama8b | 0/20 | 20/20 | 125 | 2 | **PASS** |

  - smoke4 leaks: all phi4mini, e.g. `from ortools.linear_solver.pywraplp import LpProblem, LpMaximize` with `LpProblem` banned, and `from ortools.linear_solver.pywraplp import pywraplp` with `pywraplp` banned.
    The q8b substring hits (`solver.ContinuousVariable` with `solver.ContinuousVar` banned) are not word-boundary leaks.
  - xgrammar check on each tokenizer (gpu-server container, CPU):
    - Plain Revision 3 EBNF, tokens accepted inside the block: gemma `<end_of_turn>`; phi `<|end|>`; llama `<|end_of_text|>` and `<|eom_id|>`; Qwen `<|endoftext|>`. The tokenizer's own eos was rejected in every case.
    - blockgram: all stop tokens are rejected inside the block and accepted after the closed block, for gemma3b, phi4mini, llama8b, Qwen3, nemo4b and granite8b.
    - With 8 banned texts the grammar has 155 rules. Compile time 1.4-2.7 s; mask time about 0.003 ms/token over a 10-12k token reply.
  - Probe on each smoke6 lane: 3/3 `PROBE-OK-<dd>` replies, and 3/3 replies that are one closed block without the banned `print(x)`.

## Calls
- 2026-12-07 exec_5 (fix round 3):
  - Read the failed-lane logs and found the three causes listed at the top.
  - Fixed code/gpu-server_launch.sh: a host row file is staged into the container only if the container lacks it or has fewer lines.
  - New scripts: code/audit_rows.py, code/purge_stale.py, code/requeue5.py.
  - Purged 29 raw files and backed them up to rloop_raw/E-0248/stale_backup/. Deleted their container copies on gpu-server / gs11.
  - Queued 42 unpacked lines at the front of process/gpu-serverq/queue.txt, and appended queued / supersedes event lines to jobs.jsonl.
  - All 42 x5 lanes ended rc 0, and audit_rows.py showed 480/480.
  - New code/remote_build.sh runs build248.py in the gpu-server container. The login node kills processes above ~1.2 GB (user RSS cap), and Slurm CPU is draining. It stages input copies under container /NAS/SJ/POSTECH/e0248_build and removes them afterwards.
  - finalize.sh now runs the row audit, then remote_build.sh instead of a local build248. It finished rc 0: 114 run ids.
  - score.py wrote verdict.json: **hold**, problems [].
  - New code/exec5_outputs.py wrote results/exec5/failure_types.md and examples.json.
  - Ran `bash process/gpu-serverq/clean_host.sh E-0248` (rc 0): gpu-server 556, gs11 316, gpu-server-2 688 files copied home to rloop_raw/E-0248/host_*, and the host copies were removed.
  - Code hash at the final build: 370f63262c09c0586292cccfabd82563a4ca50640ce266387bece710e9d1f6e2 (before exec5_outputs.py was added).
  - Files changed outside experiments/E-0248:
    - process/gpu-serverq/queue.txt: 42 lines added at the front, all consumed.
    - nlp_data/rloop_raw/E-0248/raw: 29 files purged (backups in stale_backup/).
    - gpu-server / gs11 / gpu-server-2 containers: E-0248 copies removed by clean_host.sh.
- 2026-12-07 exec_1: read the prereg, review_1 and E-0246 / E-0247 code. Probed vLLM 0.22 and xgrammar on gpu-server. Wrote code/ (files above).
  CPU prep: E-0248-prep1 (rc 127, wrong job.sh call), prep2 (rc 0, superseded: lint state leaked between programs of one process and gave false import flags), prep3 (rc 0; each program is now linted in its own forked process).
  Ran sanity (1) (results/smoke/sanity1.json) and wrote results/smoke/smoke.md. The 8 smoke lanes were first queued in process/gpu-serverq/queue.txt, then removed (18 E-0246 lines were ahead) and submitted to Slurm.
  Files changed outside experiments/E-0248: process/gpu-serverq/queue.txt (8 E-0248 smoke lines appended, then removed; E-0246 lines untouched). Rows go to nlp_data/rloop_raw/E-0248/.

- 2026-12-07 exec_2 (fix round 1, prereg Revision 2):
  - Code: extended code/lint.py (type probes, expression receivers, unpack). Added 6 cases to code/lint_selftest.py.
  - New scripts: code/miss_dump.py (dumps the sanity (1) misses) and code/sanity1_r2.py (strict share, flag kinds, per-cell table).
  - Ran a dev self-test on the gpu-server container's sandbox interpreter: copied to /tmp/e0248p inside sj_nlp; not a job.
  - Moved results/prep to results/prep_r1 and re-ran prep as E-0248-prep4 (Slurm CPU, rc 0).
  - Re-ran sanity (1): results/smoke/sanity1.json, sanity1_r2.json.
  - Cancelled smoke jobs 1749833-1749840 (old code; no rows written). Submitted E-0248-smoke2-* (1749962-1749969).
  - Updated results/smoke/smoke.md and this report. No file changed outside experiments/E-0248.

- 2026-12-07 exec_3:
  - Pulled gpu-server / gs11 rows and logs (smoke_score.sh does this).
  - smoke3-q4b: the gs11 container's own end line (rc 0, start 1796635602, end 1796636067) and the log's `EXIT 0` were present. Its watcher was stuck: pid gs11:63740 is a zombie (Z), and `kill -0` succeeds on zombies.
    Appended the q4b end line to jobs.jsonl ("reconciled by exec_3").
  - Fixed code/gpu-server_watch.sh: liveness now reads `ps -o stat=` (empty or Z = gone). Tested on gs11: zombie 63740 -> gone, pid 1 -> alive, missing pid -> gone.
    gpu-server_launch.sh starts this watcher for queue-driver launches, so full runs on gs11 will write end lines.
  - Ran code/smoke_score.sh (results/smoke/smoke_score.out): sanity (0) FAIL, and build248 refused (E-0246 rows missing). Diagnosis is in results/smoke/m1_diag.txt.
  - Full run NOT launched; queue.txt not touched.
  - Code hash now 5efe544a634b842cbcc45584808f036d75615bc99e28a657d98c4a4b7def1a25 (only gpu-server_watch.sh changed; smoke ran 4a822cdb).
  - Files changed: jobs.jsonl (1 appended line), code/gpu-server_watch.sh, results/smoke/{smoke.md, smoke_score.out, sanity0.json, m1_diag.txt}, report.md.
    Rows pulled to nlp_data/rloop_raw/E-0248/smoke_raw. Nothing changed outside experiments/E-0248.

- 2026-12-07 exec_4 (fix round 2, prereg Revision 3):
  - Killed the stuck watcher login:2690961 after checking its args.
  - lane.sh: added groups main1 / main2 / smoke1 (M1 + M1-RANDOM or M2 + M2-FIRST only) and the structured-output probe for M1 lanes (exit 9).
  - gen248.py: M1 grammar = blockgram.build(banned texts); added `probe`. The old EBNF is kept as ANSWER_GRAMMAR / _R2 for the record.
  - New code/blockgram.py (with a self-test) and code/sanity0_r3.py.
  - gpu-server_launch.sh / gpu-server_pull.sh: smoke1 rows go to smoke4_raw. launch_full.sh takes main1 | main2 and writes to the queue FRONT.
  - Re-smokes: E-0248-smoke4-{q8b, gemma3b, phi4mini} were launched directly on gpu-server GPUs 5-7. smoke5-* and smoke6-{gemma3b, phi4mini, llama8b} went through the queue front.
    Earlier rows were moved to smoke4_raw_bwonly and smoke5_raw_noend (host and containers).
  - Queued 41 full2 and 41 full1 lines.
  - Files changed outside experiments/E-0248: process/gpu-serverq/queue.txt (E-0248 lines added at the front; other lines untouched).
    Also /tmp/e0248bg in the gpu-server container (test copies).
  - Inside experiments/E-0248: code/{lane.sh, gen248.py, blockgram.py, sanity0_r3.py, gpu-server_launch.sh, gpu-server_pull.sh, launch_full.sh}, jobs.jsonl (appended), results/smoke/{smoke.md, sanity0_r3.json, sanity0_r3_smoke4_bwonly.json}, report.md.

## Breakdown and outputs
### Full run (exec_5; results/table_e0248.md, from build248.py)
Columns: n = problems; acc/tok = accuracy and mean in+out tokens per problem (every reached call charged, 3 seeds averaged); gain = acc - hull at the method's tokens [max-t band]; W = win; F = futile.

| task | model | n | CHEAP acc/tok | FRESH+FB acc/tok | M1 acc/tok | M1-R acc/tok | M1 gain [lcb, ucb] | M2 acc/tok | M2-F acc/tok | M2 gain [lcb, ucb] | lint prec / recall ABD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| optibench | q17b | 202 | 0.000 / 968 | 0.008 / 1933 | 0.010 / 1949 | 0.007 / 1940 | -0.018 [-0.030, +0.002] F | 0.005 / 1901 | 0.003 / 1834 | -0.022 [-0.035, -0.001] F | 1.00 / 0.89 |
| optibench | q4b | 202 | 0.129 / 808 | 0.208 / 1522 | 0.224 / 1534 | 0.218 / 1541 | -0.005 [-0.041, +0.051] | 0.200 / 1284 | 0.193 / 1259 | +0.003 [-0.019, +0.039] | 1.00 / 0.72 |
| optibench | q8b | 202 | 0.213 / 705 | 0.360 / 1297 | 0.347 / 1339 | 0.356 / 1314 | -0.043 [-0.082, +0.019] | 0.328 / 1085 | 0.320 / 1028 | -0.016 [-0.059, +0.051] | 0.99 / 0.56 |
| optibench | granite8b | 202 | 0.083 / 674 | 0.269 / 1410 | 0.244 / 1423 | 0.254 / 1408 | -0.026 [-0.061, +0.030] | 0.236 / 1204 | 0.243 / 1171 | -0.010 [-0.032, +0.024] | 1.00 / 0.76 |
| optibench | nemo4b | 202 | 0.017 / 1073 | 0.096 / 2022 | 0.089 / 2097 | 0.084 / 2096 | -0.017 [-0.050, +0.035] | 0.092 / 2003 | 0.096 / 2028 | -0.009 [-0.043, +0.044] | 1.00 / 0.94 |
| optibench | gemma3b | 202 | 0.163 / 721 | 0.188 / 1317 | 0.191 / 1319 | 0.190 / 1315 | -0.038 [-0.067, +0.009] F | 0.183 / 1167 | 0.201 / 1120 | -0.046 [-0.080, +0.007] F | 1.00 / 0.75 |
| optibench | phi4mini | 202 | 0.013 / 721 | 0.050 / 1501 | 0.045 / 1501 | 0.040 / 1499 | -0.005 [-0.023, +0.024] | 0.026 / 1241 | 0.026 / 1239 | -0.015 [-0.036, +0.020] | 1.00 / 0.69 |
| optibench | llama8b | 202 | 0.045 / 830 | 0.079 / 1582 | 0.078 / 1592 | 0.083 / 1594 | -0.010 [-0.029, +0.021] | 0.054 / 1216 | 0.058 / 1154 | -0.015 [-0.037, +0.019] | 0.99 / 0.45 |
| mamo | q17b | 656 | 0.000 / 990 | 0.004 / 1972 | 0.005 / 1971 | 0.004 / 1970 | +0.000 [-0.004, +0.007] F | 0.008 / 2094 | 0.008 / 1920 | -0.000 [-0.006, +0.009] F | 1.00 / 0.99 |
| mamo | q4b | 656 | 0.210 / 810 | 0.421 / 1494 | 0.445 / 1490 | 0.411 / 1490 | +0.025 [+0.005, +0.057] W | 0.367 / 1414 | 0.364 / 1401 | -0.031 [-0.059, +0.013] | 1.00 / 0.90 |
| mamo | q8b | 656 | 0.434 / 843 | 0.660 / 1309 | 0.666 / 1324 | 0.651 / 1317 | +0.004 [-0.014, +0.034] | 0.590 / 1160 | 0.577 / 1105 | -0.009 [-0.023, +0.014] | 0.99 / 0.56 |
| mamo | granite8b | 656 | 0.550 / 735 | 0.726 / 1127 | 0.721 / 1131 | 0.724 / 1127 | -0.005 [-0.020, +0.019] | 0.681 / 1076 | 0.685 / 1062 | -0.037 [-0.060, -0.002] F | 1.00 / 0.93 |
| mamo | nemo4b | 656 | 0.132 / 735 | 0.228 / 1446 | 0.234 / 1458 | 0.229 / 1437 | -0.002 [-0.022, +0.030] | 0.192 / 1419 | 0.202 / 1380 | -0.040 [-0.062, -0.007] F | 0.96 / 0.95 |
| mamo | gemma3b | 656 | 0.433 / 822 | 0.481 / 1149 | 0.478 / 1150 | 0.479 / 1151 | -0.013 [-0.027, +0.009] F | 0.474 / 1080 | 0.465 / 1023 | -0.008 [-0.026, +0.019] | 0.94 / 0.90 |
| mamo | phi4mini | 656 | 0.066 / 795 | 0.335 / 1578 | 0.338 / 1576 | 0.337 / 1576 | +0.001 [-0.013, +0.022] | 0.103 / 1052 | 0.102 / 1038 | -0.120 [-0.143, -0.084] F | 1.00 / 0.28 |
| mamo | llama8b | 656 | 0.027 / 962 | 0.080 / 1874 | 0.069 / 1868 | 0.070 / 1870 | -0.011 [-0.025, +0.010] | 0.080 / 1626 | 0.081 / 1581 | -0.001 [-0.012, +0.016] | 0.99 / 0.70 |
| bwor | q17b | 82 | 0.004 / 1758 | 0.004 / 3615 | 0.004 / 3646 | 0.004 / 3570 | -0.009 [-0.023, +0.014] | 0.004 / 3441 | 0.004 / 3269 | -0.008 [-0.022, +0.014] | 1.00 / 0.93 |
| bwor | q4b | 82 | 0.045 / 1486 | 0.085 / 2805 | 0.093 / 2976 | 0.077 / 2888 | +0.005 [-0.032, +0.064] | 0.061 / 2395 | 0.069 / 2348 | -0.012 [-0.035, +0.025] | 0.98 / 0.71 |
| bwor | q8b | 82 | 0.085 / 1409 | 0.130 / 2398 | 0.146 / 2415 | 0.134 / 2415 | +0.003 [-0.032, +0.058] | 0.114 / 1982 | 0.122 / 1866 | -0.013 [-0.037, +0.025] | 1.00 / 0.45 |
| bwor | granite8b | 82 | 0.085 / 1148 | 0.142 / 2126 | 0.126 / 2152 | 0.130 / 2118 | -0.016 [-0.039, +0.020] | 0.118 / 1763 | 0.118 / 1745 | -0.003 [-0.035, +0.047] | 0.97 / 0.69 |
| bwor | nemo4b | 82 | 0.008 / 1723 | 0.028 / 3526 | 0.024 / 3333 | 0.020 / 3462 | -0.017 [-0.051, +0.037] | 0.024 / 3160 | 0.024 / 3099 | -0.015 [-0.052, +0.044] | 1.00 / 0.97 |
| bwor | gemma3b | 82 | 0.020 / 1138 | 0.033 / 1996 | 0.024 / 1952 | 0.024 / 1956 | -0.008 [-0.023, +0.018] | 0.020 / 1843 | 0.024 / 1757 | -0.010 [-0.026, +0.016] | 1.00 / 0.84 |
| bwor | phi4mini | 82 | 0.000 / 1181 | 0.000 / 2423 | 0.004 / 2564 | 0.004 / 2458 | +0.000 [+0.000, +0.000] F | 0.004 / 2161 | 0.004 / 2159 | +0.000 [-0.009, +0.014] | 1.00 / 0.93 |
| bwor | llama8b | 82 | 0.012 / 1286 | 0.024 / 2359 | 0.012 / 2364 | 0.012 / 2332 | -0.012 [-0.033, +0.021] | 0.012 / 1845 | 0.012 / 1817 | -0.007 [-0.023, +0.018] | 0.92 / 0.45 |
| logior | q17b | 92 | 0.000 / 2263 | 0.000 / 4657 | 0.000 / 4769 | 0.000 / 4643 | -0.014 [-0.029, +0.010] | 0.000 / 4168 | 0.000 / 4198 | -0.012 [-0.026, +0.009] F | 1.00 / 0.93 |
| logior | q4b | 92 | 0.011 / 1803 | 0.040 / 3718 | 0.058 / 3664 | 0.043 / 3620 | +0.002 [-0.045, +0.076] | 0.036 / 3163 | 0.033 / 3100 | -0.012 [-0.043, +0.036] | 0.98 / 0.74 |
| logior | q8b | 92 | 0.069 / 1623 | 0.130 / 3000 | 0.123 / 2994 | 0.116 / 3029 | -0.007 [-0.036, +0.039] | 0.109 / 2421 | 0.112 / 2345 | -0.006 [-0.034, +0.039] | 1.00 / 0.52 |
| logior | granite8b | 92 | 0.040 / 1268 | 0.065 / 2443 | 0.094 / 2444 | 0.091 / 2441 | +0.004 [-0.026, +0.051] | 0.065 / 2019 | 0.072 / 1985 | -0.008 [-0.028, +0.025] | 0.99 / 0.64 |
| logior | nemo4b | 92 | 0.007 / 2222 | 0.018 / 4020 | 0.014 / 4098 | 0.011 / 4026 | -0.032 [-0.070, +0.027] | 0.018 / 3940 | 0.018 / 3955 | -0.028 [-0.070, +0.039] | 0.99 / 0.95 |
| logior | gemma3b | 92 | 0.007 / 1350 | 0.007 / 2554 | 0.011 / 2572 | 0.011 / 2572 | -0.011 [-0.032, +0.023] | 0.007 / 2208 | 0.007 / 2161 | -0.012 [-0.030, +0.015] | 1.00 / 0.76 |
| logior | phi4mini | 92 | 0.000 / 1410 | 0.007 / 2886 | 0.004 / 2988 | 0.004 / 2900 | -0.004 [-0.015, +0.014] | 0.004 / 2295 | 0.004 / 2283 | -0.002 [-0.011, +0.012] | 1.00 / 0.87 |
| logior | llama8b | 92 | 0.004 / 1564 | 0.004 / 2987 | 0.004 / 2965 | 0.007 / 2965 | -0.004 [-0.014, +0.013] | 0.007 / 2328 | 0.007 / 2288 | +0.000 [-0.000, +0.000] F | 0.98 / 0.57 |
| optc | q17b | 128 | 0.000 / 3234 | 0.003 / 6975 | 0.000 / 6621 | 0.000 / 6653 | -0.011 [-0.026, +0.012] | 0.000 / 6009 | 0.000 / 5925 | -0.010 [-0.024, +0.011] | 1.00 / 0.90 |
| optc | q4b | 128 | 0.005 / 2406 | 0.034 / 4905 | 0.023 / 4602 | 0.021 / 4640 | -0.012 [-0.034, +0.022] | 0.036 / 4090 | 0.031 / 4014 | +0.005 [-0.016, +0.037] | 0.99 / 0.80 |
| optc | q8b | 128 | 0.060 / 2251 | 0.112 / 4060 | 0.096 / 4080 | 0.094 / 4094 | -0.016 [-0.048, +0.034] | 0.086 / 2745 | 0.078 / 2731 | +0.007 [-0.015, +0.043] | 0.95 / 0.28 |
| optc | granite8b | 128 | 0.065 / 2010 | 0.115 / 3594 | 0.099 / 3595 | 0.102 / 3596 | -0.026 [-0.058, +0.025] | 0.076 / 2764 | 0.073 / 2750 | -0.022 [-0.052, +0.025] | 0.97 / 0.52 |
| optc | nemo4b | 128 | 0.021 / 3080 | 0.044 / 5971 | 0.049 / 5848 | 0.044 / 5831 | -0.007 [-0.034, +0.037] | 0.031 / 5408 | 0.031 / 5276 | -0.021 [-0.051, +0.028] | 1.00 / 0.92 |
| optc | gemma3b | 128 | 0.031 / 2197 | 0.039 / 4038 | 0.036 / 4035 | 0.036 / 4044 | -0.005 [-0.015, +0.011] | 0.031 / 3505 | 0.031 / 3483 | -0.007 [-0.017, +0.008] F | 1.00 / 0.86 |
| optc | phi4mini | 128 | 0.000 / 2236 | 0.000 / 4500 | 0.000 / 4648 | 0.000 / 4572 | -0.005 [-0.015, +0.011] | 0.000 / 3553 | 0.000 / 3535 | -0.004 [-0.012, +0.009] F | 1.00 / 0.92 |
| optc | llama8b | 128 | 0.000 / 2164 | 0.005 / 4266 | 0.005 / 4272 | 0.005 / 4264 | +0.000 [-0.007, +0.010] | 0.003 / 3410 | 0.003 / 3337 | -0.002 [-0.009, +0.011] | 0.97 / 0.61 |

| task | model | M1-M1R (banned rows) [95%] | M2-M2F (additional valid) [95%] | M1-FRESH+FB [95%] | parser accept M1 / M1R / FRESH+FB | single-print src M1 / FRESH+FB | leaks M1 / M1R |
|---|---|---|---|---|---|---|---|
| optibench | q17b | +0.005 [+0.000, +0.013] n 401 | +0.004 [+0.000, +0.014] n 231 | +0.002 [-0.005, +0.008] n 601 | 0.06 / 0.05 / 0.05 | 0.03 / 0.03 | 0 / 0 |
| optibench | q4b | +0.014 [-0.016, +0.044] n 277 | +0.059 [-0.016, +0.141] n 68 | +0.023 [+0.000, +0.050] n 435 | 0.29 / 0.24 / 0.25 | 0.00 / 0.00 | 0 / 0 |
| optibench | q8b | -0.041 [-0.097, +0.014] n 145 | +0.096 [+0.000, +0.220] n 52 | -0.022 [-0.058, +0.014] n 372 | 0.45 / 0.48 / 0.45 | 0.04 / 0.05 | 0 / 0 |
| optibench | granite8b | -0.018 [-0.053, +0.015] n 339 | -0.033 [-0.101, +0.036] n 122 | -0.030 [-0.062, +0.000] n 503 | 0.31 / 0.32 / 0.36 | 0.16 / 0.16 | 0 / 0 |
| optibench | nemo4b | +0.006 [-0.014, +0.025] n 513 | +0.000 [+0.000, +0.000] n 15 | -0.007 [-0.026, +0.014] n 585 | 0.19 / 0.18 / 0.20 | 0.04 / 0.05 | 0 / 0 |
| optibench | gemma3b | +0.004 [-0.010, +0.021] n 224 | -0.088 [-0.155, -0.026] n 125 | +0.005 [-0.014, +0.026] n 385 | 0.16 / 0.16 / 0.17 | 0.00 / 0.00 | 0 / 0 |
| optibench | phi4mini | +0.010 [-0.003, +0.024] n 312 | +0.000 [+0.000, +0.000] n 12 | -0.006 [-0.022, +0.009] n 542 | 0.12 / 0.12 / 0.12 | 0.05 / 0.05 | 0 / 0 |
| optibench | llama8b | -0.032 [-0.070, +0.000] n 93 | -0.024 [-0.064, +0.000] n 84 | -0.002 [-0.021, +0.017] n 438 | 0.23 / 0.25 / 0.24 | 0.11 / 0.11 | 0 / 0 |
| mamo | q17b | +0.001 [-0.002, +0.005] n 994 | +0.000 [-0.006, +0.006] n 1396 | +0.001 [-0.002, +0.004] n 1954 | 0.04 / 0.03 / 0.03 | 0.00 / 0.00 | 0 / 0 |
| mamo | q4b | +0.057 [+0.036, +0.079] n 1192 | +0.023 [-0.037, +0.084] n 256 | +0.035 [+0.015, +0.056] n 1380 | 0.46 / 0.39 / 0.42 | 0.00 / 0.00 | 0 / 0 |
| mamo | q8b | +0.082 [+0.021, +0.142] n 342 | +0.171 [+0.070, +0.268] n 152 | +0.012 [-0.018, +0.041] n 908 | 0.62 / 0.59 / 0.61 | 0.00 / 0.00 | 0 / 0 |
| mamo | granite8b | -0.011 [-0.047, +0.026] n 571 | -0.029 [-0.104, +0.041] n 242 | -0.013 [-0.042, +0.018] n 753 | 0.55 / 0.57 / 0.57 | 0.02 / 0.02 | 0 / 0 |
| mamo | nemo4b | +0.010 [-0.010, +0.030] n 920 | -0.034 [-0.064, -0.005] n 590 | +0.007 [-0.007, +0.021] n 1516 | 0.21 / 0.21 / 0.20 | 0.00 / 0.01 | 0 / 0 |
| mamo | gemma3b | -0.007 [-0.053, +0.040] n 146 | +0.067 [-0.000, +0.135] n 270 | -0.009 [-0.026, +0.007] n 639 | 0.31 / 0.30 / 0.32 | 0.00 / 0.00 | 0 / 0 |
| mamo | phi4mini | +0.004 [-0.037, +0.047] n 266 | +0.020 [-0.076, +0.110] n 99 | +0.003 [-0.015, +0.022] n 1751 | 0.40 / 0.40 / 0.39 | 0.01 / 0.01 | 0 / 0 |
| mamo | llama8b | -0.006 [-0.026, +0.012] n 472 | -0.004 [-0.033, +0.027] n 493 | -0.013 [-0.024, -0.002] n 1757 | 0.13 / 0.13 / 0.13 | 0.15 / 0.15 | 0 / 0 |
| bwor | q17b | +0.000 [+0.000, +0.000] n 163 | +0.000 [+0.000, +0.000] n 86 | +0.000 [+0.000, +0.000] n 244 | 0.01 / 0.01 / 0.01 | 0.06 / 0.05 | 0 / 0 |
| bwor | q4b | +0.034 [-0.009, +0.082] n 118 | -0.056 [-0.152, +0.059] n 36 | +0.010 [-0.024, +0.046] n 201 | 0.25 / 0.19 / 0.20 | 0.06 / 0.07 | 0 / 0 |
| bwor | q8b | +0.077 [+0.000, +0.162] n 39 | -0.080 [-0.250, +0.074] n 25 | +0.025 [-0.024, +0.076] n 162 | 0.35 / 0.30 / 0.34 | 0.09 / 0.08 | 0 / 0 |
| bwor | granite8b | -0.010 [-0.037, +0.000] n 96 | +0.000 [-0.128, +0.132] n 39 | -0.022 [-0.048, +0.005] n 186 | 0.25 / 0.24 / 0.26 | 0.10 / 0.09 | 0 / 0 |
| bwor | nemo4b | +0.005 [-0.026, +0.031] n 190 | +0.000 [+0.000, +0.000] n 3 | -0.004 [-0.022, +0.017] n 227 | 0.15 / 0.13 / 0.13 | 0.06 / 0.09 | 0 / 0 |
| bwor | gemma3b | +0.000 [+0.000, +0.000] n 95 | -0.018 [-0.058, +0.000] n 57 | -0.012 [-0.030, +0.000] n 164 | 0.21 / 0.21 / 0.20 | 0.00 / 0.01 | 0 / 0 |
| bwor | phi4mini | +0.000 [+0.000, +0.000] n 178 | +0.000 [+0.000, +0.000] n 3 | +0.004 [+0.000, +0.012] n 245 | 0.01 / 0.01 / 0.03 | 0.06 / 0.07 | 0 / 0 |
| bwor | llama8b | +0.000 [+0.000, +0.000] n 59 | +0.000 [+0.000, +0.000] n 43 | -0.015 [-0.034, +0.000] n 201 | 0.16 / 0.19 / 0.14 | 0.05 / 0.03 | 0 / 0 |
| logior | q17b | +0.000 [+0.000, +0.000] n 167 | +0.000 [+0.000, +0.000] n 100 | +0.000 [+0.000, +0.000] n 275 | 0.01 / 0.01 / 0.01 | 0.04 / 0.03 | 0 / 0 |
| logior | q4b | +0.027 [-0.012, +0.078] n 146 | +0.017 [+0.000, +0.056] n 59 | +0.020 [-0.012, +0.058] n 250 | 0.15 / 0.14 / 0.12 | 0.02 / 0.02 | 0 / 0 |
| logior | q8b | +0.034 [+0.000, +0.086] n 58 | -0.019 [-0.114, +0.064] n 52 | -0.009 [-0.034, +0.014] n 216 | 0.23 / 0.23 / 0.24 | 0.03 / 0.03 | 0 / 0 |
| logior | granite8b | +0.011 [-0.056, +0.074] n 89 | -0.041 [-0.123, +0.033] n 49 | +0.036 [+0.014, +0.061] n 225 | 0.16 / 0.17 / 0.15 | 0.12 / 0.09 | 0 / 0 |
| logior | nemo4b | +0.005 [+0.000, +0.017] n 191 | +0.000 [+0.000, +0.000] n 7 | -0.004 [-0.017, +0.008] n 243 | 0.14 / 0.12 / 0.16 | 0.05 / 0.06 | 0 / 0 |
| logior | gemma3b | +0.000 [+0.000, +0.000] n 123 | +0.000 [+0.000, +0.000] n 50 | +0.005 [+0.000, +0.014] n 222 | 0.14 / 0.15 / 0.16 | 0.01 / 0.00 | 0 / 0 |
| logior | phi4mini | +0.000 [+0.000, +0.000] n 150 | +0.000 [+0.000, +0.000] n 10 | -0.004 [-0.011, +0.000] n 270 | 0.03 / 0.03 / 0.04 | 0.05 / 0.09 | 0 / 0 |
| logior | llama8b | -0.013 [-0.046, +0.000] n 77 | +0.000 [+0.000, +0.000] n 59 | +0.000 [+0.000, +0.000] n 248 | 0.08 / 0.09 / 0.09 | 0.05 / 0.04 | 0 / 0 |
| optc | q17b | +0.000 [+0.000, +0.000] n 167 | +0.000 [+0.000, +0.000] n 161 | -0.003 [-0.008, +0.000] n 383 | 0.01 / 0.01 / 0.01 | 0.01 / 0.02 | 0 / 0 |
| optc | q4b | +0.004 [-0.009, +0.021] n 226 | +0.019 [+0.000, +0.050] n 104 | -0.011 [-0.026, +0.000] n 351 | 0.19 / 0.17 / 0.17 | 0.04 / 0.03 | 0 / 0 |
| optc | q8b | +0.027 [+0.000, +0.091] n 37 | +0.070 [-0.029, +0.167] n 43 | -0.020 [-0.056, +0.013] n 293 | 0.21 / 0.21 / 0.24 | 0.01 / 0.01 | 0 / 0 |
| optc | granite8b | -0.011 [-0.052, +0.025] n 88 | +0.021 [-0.071, +0.118] n 47 | -0.021 [-0.055, +0.011] n 280 | 0.17 / 0.19 / 0.23 | 0.02 / 0.02 | 0 / 0 |
| optc | nemo4b | +0.008 [-0.008, +0.025] n 242 | +0.000 [+0.000, +0.000] n 28 | +0.006 [-0.009, +0.022] n 347 | 0.11 / 0.12 / 0.14 | 0.05 / 0.06 | 0 / 0 |
| optc | gemma3b | +0.000 [+0.000, +0.000] n 200 | +0.000 [+0.000, +0.000] n 32 | -0.003 [-0.010, +0.000] n 310 | 0.08 / 0.09 / 0.09 | 0.00 / 0.01 | 0 / 0 |
| optc | phi4mini | +0.000 [+0.000, +0.000] n 191 | +0.000 [+0.000, +0.000] n 27 | +0.000 [+0.000, +0.000] n 372 | 0.03 / 0.02 / 0.03 | 0.03 / 0.02 | 0 / 0 |
| optc | llama8b | +0.000 [+0.000, +0.000] n 94 | +0.000 [+0.000, +0.000] n 82 | +0.000 [-0.008, +0.008] n 358 | 0.08 / 0.08 / 0.08 | 0.03 / 0.02 | 0 / 0 |

### Failure types per arm x model (code/exec5_outputs.py; share of all generated rows of the arm, all tasks and seeds)
| arm | model | n | correct | finish=length | no answer parsed | no_code | run mle | run re | run tle | wrong value |
|---|---|---|---|---|---|---|---|---|---|---|
| m1 | gemma3b | 1720 | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.79 | 0.00 | 0.14 |
| m1 | granite8b | 1947 | 0.24 | 0.00 | 0.00 | 0.00 | 0.00 | 0.64 | 0.00 | 0.12 |
| m1 | llama8b | 3002 | 0.03 | 0.00 | 0.10 | 0.00 | 0.00 | 0.77 | 0.00 | 0.10 |
| m1 | nemo4b | 2918 | 0.09 | 0.03 | 0.00 | 0.00 | 0.00 | 0.79 | 0.00 | 0.10 |
| m1 | phi4mini | 3180 | 0.17 | 0.01 | 0.02 | 0.00 | 0.00 | 0.72 | 0.00 | 0.07 |
| m1 | q17b | 3457 | 0.00 | 0.03 | 0.01 | 0.00 | 0.00 | 0.93 | 0.00 | 0.03 |
| m1 | q4b | 2617 | 0.21 | 0.01 | 0.00 | 0.00 | 0.00 | 0.64 | 0.00 | 0.14 |
| m1 | q8b | 1951 | 0.30 | 0.01 | 0.00 | 0.00 | 0.00 | 0.53 | 0.00 | 0.16 |
| m1r | gemma3b | 788 | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.81 | 0.00 | 0.12 |
| m1r | granite8b | 1183 | 0.35 | 0.00 | 0.00 | 0.00 | 0.00 | 0.51 | 0.00 | 0.14 |
| m1r | llama8b | 795 | 0.04 | 0.00 | 0.10 | 0.00 | 0.00 | 0.76 | 0.00 | 0.10 |
| m1r | nemo4b | 2056 | 0.08 | 0.03 | 0.00 | 0.00 | 0.00 | 0.79 | 0.00 | 0.09 |
| m1r | phi4mini | 1097 | 0.04 | 0.01 | 0.01 | 0.00 | 0.00 | 0.92 | 0.00 | 0.02 |
| m1r | q17b | 1892 | 0.00 | 0.03 | 0.01 | 0.00 | 0.00 | 0.93 | 0.00 | 0.03 |
| m1r | q4b | 1959 | 0.21 | 0.01 | 0.00 | 0.00 | 0.00 | 0.67 | 0.00 | 0.10 |
| m1r | q8b | 621 | 0.37 | 0.00 | 0.00 | 0.00 | 0.00 | 0.48 | 0.00 | 0.15 |
| m2 | gemma3b | 1118 | 0.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.78 | 0.00 | 0.12 |
| m2 | granite8b | 1389 | 0.27 | 0.00 | 0.00 | 0.00 | 0.00 | 0.63 | 0.00 | 0.10 |
| m2 | llama8b | 1789 | 0.06 | 0.00 | 0.16 | 0.00 | 0.00 | 0.69 | 0.00 | 0.09 |
| m2 | nemo4b | 2608 | 0.07 | 0.02 | 0.00 | 0.00 | 0.00 | 0.82 | 0.00 | 0.09 |
| m2 | phi4mini | 1324 | 0.06 | 0.01 | 0.01 | 0.00 | 0.00 | 0.88 | 0.00 | 0.03 |
| m2 | q17b | 3120 | 0.01 | 0.03 | 0.01 | 0.00 | 0.00 | 0.94 | 0.00 | 0.02 |
| m2 | q4b | 2053 | 0.18 | 0.01 | 0.00 | 0.00 | 0.00 | 0.68 | 0.00 | 0.12 |
| m2 | q8b | 955 | 0.43 | 0.01 | 0.01 | 0.00 | 0.00 | 0.46 | 0.00 | 0.10 |
| m2f | gemma3b | 583 | 0.11 | 0.00 | 0.00 | 0.00 | 0.00 | 0.76 | 0.00 | 0.13 |
| m2f | granite8b | 499 | 0.21 | 0.00 | 0.00 | 0.00 | 0.00 | 0.69 | 0.00 | 0.10 |
| m2f | llama8b | 771 | 0.05 | 0.00 | 0.14 | 0.00 | 0.00 | 0.73 | 0.00 | 0.08 |
| m2f | nemo4b | 687 | 0.09 | 0.01 | 0.00 | 0.00 | 0.00 | 0.84 | 0.00 | 0.06 |
| m2f | phi4mini | 151 | 0.10 | 0.00 | 0.03 | 0.00 | 0.00 | 0.85 | 0.00 | 0.03 |
| m2f | q17b | 2016 | 0.00 | 0.02 | 0.01 | 0.00 | 0.00 | 0.96 | 0.00 | 0.01 |
| m2f | q4b | 536 | 0.10 | 0.02 | 0.00 | 0.00 | 0.00 | 0.78 | 0.00 | 0.09 |
| m2f | q8b | 326 | 0.25 | 0.00 | 0.01 | 0.00 | 0.00 | 0.63 | 0.00 | 0.11 |
- Runtime errors ("run re") dominate every arm. Last error lines: AttributeError M1 5,970, M1-RANDOM 3,744, M2 4,951, M2-FIRST 1,991.
  TypeError M1 4,032, M1-RANDOM 1,637, M2 3,088, M2-FIRST 1,711. ImportError M1 1,642, M2 827. SyntaxError M1 933, M2 411.
- Truncation (finish=length) is 0-3% in every arm x model; the highest are q17b and nemo4b (3%).
- llama8b: 10-16% of rows have no parsed answer. The program ran but printed no value the contract reads.

### Examples (q4b MAMO, results/exec5/examples.json; lp = sampled-token log-probs)
- **M1 win**, mamo_complex-162, s3, gold 240385.
  - M1 (banned `objective.ObjectiveValue`; the fact block says `Objective.ObjectiveValue` does not exist): printed 240385.0, correct. 711 tokens, finish stop, lp_mean -0.035, lp_min -1.53.
  - M1-RANDOM (banned `cost.SetMaxValue`): ran and printed 2806.0, wrong. 658 tokens, lp_mean -0.046, lp_min -2.11.
- **M1 loss**, mamo_complex-73, s3, gold 158.
  - M1 banned `solver.BooleanVar`. The model wrote `solver.Boolean_var(...)` instead, which also does not exist: `AttributeError: 'Solver' object has no attribute 'Boolean_var'`. 569 tokens, lp_mean -0.083.
  - M1-RANDOM printed 158.0, correct. 698 tokens, lp_mean -0.071.
- **M2 win** over M2-FIRST, mamo_easy-112, s1, gold 60.
  - M2 printed 60.0. 277 tokens, lp_mean -0.034.
  - M2-FIRST: `AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'`. 257 tokens.
- **M2 loss**, mamo_easy-101, s2, gold 340000.
  - M2 (fact: `objective.SetObjectiveExpression` does not match): wrote `objective.SetMinimize(...)`, giving `AttributeError ... 'SetMinimize'`. 308 tokens, lp_mean -0.035.
  - M2-FIRST printed 340000.0. 271 tokens.

### Smoke (earlier calls)
M1 / M1-RANDOM re-smoke smoke6 (bwor + optc, 5 problems, seeds 1-3; 0 correct in every model x arm; results/smoke/sanity0_r3.json per_cell). Failure types by run status / last error line:
- gemma3b: M1 AttributeError 19, ok-but-wrong 4, ImportError 2. M1-RANDOM AttributeError 18, ok-but-wrong 1.
- phi4mini: M1 ImportError 15, SyntaxError 10 (e.g. `pip install ...` as code lines inside the block), ModuleNotFoundError 3, ok-but-wrong 1, NameError 1.
  M1-RANDOM ImportError 10, SyntaxError 7, NameError 1.
- llama8b: M1 ok-but-wrong 5, AttributeError 4, TypeError 3, other runtime errors 11, time limit 1. M1-RANDOM ok-but-wrong 3, AttributeError 2, no parse 2, TypeError 1.
- Mean output tokens per row: gemma3b ~880, phi4mini ~1,000, llama8b ~600 (bwor + optc). smoke3 under the old grammar: mostly 8,192 (cap).
- Examples (no win: 0 correct):
  - gemma3b bwor-BWOR-002 s1 M1 (no banned text in this row): 498 tokens, finish stop, lp_mean -0.029. `AttributeError: module 'ortools.linear_solver' has no attribute 'Solve...'`.
  - llama8b bwor-BWOR-003 s1 M1: 569 tokens, lp_mean -0.167. It ran and printed 480000.0; gold 420.3957. Wrong formulation.
  - gemma3b optc-4 s2 M1-RANDOM (banned `pywraplp.Solver.SUCCESS`): 810 tokens, lp_mean -0.012. It printed `No Best Solution`; gold 18640. The last statement is `solve_supply_chain()`, which the Revision 3 grammar now allows.

Smoke only (bwor + optc, first 5 problems, seeds 1-3; results/smoke/m1_diag.txt). Columns: rows / finish=length / finish=stop / stopped rows whose last code line is `print(` / correct.

| model (where) | M1 | M1-RANDOM | M2 | M2-FIRST |
|---|---|---|---|---|
| q4b (gs11) | 27 / 25 / 2 / 0 / 0 | 12 / 11 / 1 / 0 / 0 | 14 / 0 / 14 / 1 / 0 | 5 / 0 / 5 / 0 / 0 |
| q8b (gpu-server) | 24 / 24 / 0 / 0 / 0 | 7 / 7 / 0 / 0 / 0 | 11 / 1 / 10 / 1 / 0 | 5 / 1 / 4 / 1 / 0 |
| q17b (gpu-server) | 30 / 18 / 12 / 12 / 0 | 17 / 14 / 3 / 3 / 0 | 26 / 2 / 24 / 2 / 0 | 13 / 2 / 11 / 1 / 0 |
| nemo4b (gpu-server) | 27 / 23 / 4 / 4 / 0 | 24 / 22 / 2 / 2 / 0 | 26 / 3 / 23 / 1 / 0 | 5 / 0 / 5 / 0 / 0 |
| granite8b (gpu-server) | 19 / 17 / 2 / 2 / 0 | 8 / 6 / 2 / 2 / 0 | 8 / 0 / 8 / 2 / 0 | 1 / 0 / 1 / 0 / 0 |
| gemma3b (Slurm) | 25 / 12 / 13 / 6 / 0 | 19 / 11 / 8 / 4 / 0 | 21 / 0 / 21 / 0 / 0 | 5 / 0 / 5 / 0 / 0 |
| phi4mini (Slurm) | 30 / 17 / 13 / 5 / 0 | 18 / 9 / 9 / 2 / 0 | 21 / 0 / 21 / 2 / 0 | 2 / 0 / 2 / 0 / 0 |
| llama8b (Slurm) | 25 / 20 / 5 / 3 / 0 | 8 / 8 / 0 / 0 / 0 | 14 / 1 / 13 / 1 / 0 | 10 / 0 / 10 / 0 / 0 |

- Reference: E-0246 smoke FRESH+FB (same prompt as M1, no constraints) on the same tasks: finish=stop on nearly all rows (length: q8b 4, q17b 2, llama8b 1). Correct: bwor 14/599, optc 22/923.
- M2 / M2-FIRST, bwor + optc: 0 correct of 187. Status: runtime error 169, ok 18.
- Failure types (M1 / M1-RANDOM):
  - (i) Rambling inside the code block until the cap. Example: q8b bwor s1, 8,192 tokens, banned `sum_entries`, no leak, lp_mean -0.039. The text repeats "It is also designed to be accurate ... efficient ... readable ..." inside the unclosed ```python block.
    Another: granite8b bwor s1, no ban, lp_mean -0.026. It repeats `# The optimal objective value is printed, fulfilling the output contract.` comment lines.
  - (ii) Slurm models stopping with an unenforced grammar. Example: gemma3b bwor-BWOR-003 s1, finish=stop, banned `.GetCoeffs`. The text ends `if __name__ == '__main__':\n    solve_hongyin_problem()` with no closing fence.
  - (iii) Banned text present in the output, e.g. q4b bwor-BWOR-002 s1 `solver.INF`.
- No win example: M1 / M1-RANDOM have 0 correct rows.

## Deviations from the prereg
- M1 prompt = E-0246's FRESH+FB prompt byte-for-byte (v1 fact lines from the stored FB-1 row). This follows "FRESH+FB's prompt + seed ... No other change". The v2 extractor (E-0247 gate passed) is used for M1's banned call texts and for the M2 / M2-FIRST fact blocks.
- M1 banned texts: only E-0247's A/B rows have v2 symbols. Visible failures outside A/B (5,183) get no banned text, so M1 there = FRESH+FB prompt + grammar only.
  Each banned text is sent as itself plus ".<last component>" for a dotted text, so the ban holds under in-context tokenization (one registered sequence = one text; at most 8 texts).
- M1-RANDOM pool: the banned texts of other rows of the same task, all 8 models pooled (the prereg says "other rows of the same task"). Draws use random.Random("0|model|task|id|seed") and exclude texts that occur in this row's program.
- Rows where the two arms send an identical request are not generated twice: M1-RANDOM where M1 has no banned text, and M2-FIRST where only one call is flagged. The scorer uses the M1 / M2 row there.
- M1 grammar: exactly one ```python block whose last line is `print(<one expression>)` (top-level commas outside brackets / strings forbidden; the expression stays on one line). Free text is allowed before and after the block.
- M2 fact block: header "Facts from the installed libraries about calls in an earlier attempt (a static check of that program against the installed libraries; the program was not run):". Then one line per flagged call (line, call text, check message), the v2 symbol facts of the flagged symbols, the solver line and the contract line.
  FRESH+FB's header says "calls that failed", which does not hold before running.
- Revision 2 type check: the prereg says "argument-type checks ... against the validated overload prototypes of E-0247 v2". The pass validates by probing the installed library: it calls the SWIG wrapper on a witness receiver with type-representative arguments, which is how E-0247 v2 validates overload prototypes. It does not match types against prototype strings. The flag message quotes the library's TypeError, which for overloaded wrappers lists the C/C++ prototypes.
- Revision 2 scope: pywraplp only (the observed misses). cp_model / pywrapcp argument types are not checked.
- Static pass details (not fixed by the prereg):
  - Final-print check flags only "no print call at all" or "last top-level statement prints != 1 value".
  - SWIG generic signatures are checked by positional count against the dispatcher's C++ prototypes.
  - Unknown receivers are never flagged.
  - Instance attributes are checked on a library-built witness instance (ortools 9.15 CpModel's CamelCase methods exist only on instances).
- "Additional valid fact" (error-chain contrast) = >= 2 flags and the ALL block has more v2-resolved symbols than the FIRST block.
- All-zero boundary rule uses alpha 0.05 / 80 (80 tests).
- **exec_4, for the PI to confirm: M1 / M1-RANDOM grammar = code/blockgram.py, not the plain Revision 3 EBNF.**
  - Same block structure (text without ```, then ```python, code lines, a closing fence at a line start, then text without ```).
  - In addition: (a) model stop strings cannot occur, except right after the closed block. Without this, gemma / phi / llama / nemo can stop inside the block, so "one closed block" would not be enforced.
  - (b) The row's banned texts cannot occur anywhere in the reply (substring, as the registered leak check). The vLLM bad_words of Revisions 1-3 are still sent.
    Without (b), sanity (0) failed with 8/20 leaks through other token splits.
  - (b) extends what the grammar constrains beyond Revision 3's "block structure only". It enforces the registered bans; it adds no answer-line rule.
    M1-RANDOM gets the same treatment with its own random texts, so M1 - M1-RANDOM stays matched.
  - If the PI rejects (b): set E0248_TEXTBAN=0 in the lane env (grammar = blockgram with stop strings only) and re-run the full1 lanes. sanity (0) would then fail on leaks, as smoke4 showed.
- Run ids: full2 = M2 + M2-FIRST lanes, full1 = M1 + M1-RANDOM lanes (both prefixed E-0248-full, which finalize.sh collects). Rows go to the same raw folder as before.

## Problems / what a fix round needs
- Resolved: sanity (1) (PI option (b), Revision 2): 94.4% after the extension.
- Resolved (exec_4): M1 grammar (PI option (a) = Revision 3, plus the blockgram deviation above); sanity (0) PASS on smoke6.
- On the Slurm image, the grammar was not enforced on some rows. Probe that image's vLLM version / structured_outputs support before any re-smoke.
- build248 smoke needs E-0246's phi4mini optc fsym2 smoke rows (optc-0/1/2), or `--allow_missing` for a partial look.
- Resolved (exec_4): watcher login:2690961 killed.
- When the run proceeds: `bash experiments/E-0248/code/launch_full.sh`, then `touch code/gshost_ok` (already present).
  Move the 41 lines to the queue front as the brief says; launch_full.sh appends to the tail. Afterwards, `bash experiments/E-0248/code/finalize.sh`, which needs experiments/E-0246/results/finalize.done.
