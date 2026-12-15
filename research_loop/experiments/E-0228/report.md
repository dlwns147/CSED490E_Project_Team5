status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0228

## Milestones
- [x] code written: `code/gen.py` (copy of poc/run_form.py + wp_sirl.run_optimind; changes listed in its docstring), `code/build.py`
  (offline table: re-grade, stage-by-stage reconstruction, SC-3 / DIFF, hull, leakage, per_unit), `code/regrade_check.py`, `code/lane.sh`,
  `code/wrap.sh`, `code/submit.sh`, `code/finalize.sh`
- [x] sanity (0) re-grade and (2) planted fixture: PASS (results/smoke/regrade.md, results/smoke/selftest.txt)
- [x] sanity (1) + smoke through the production scorer: PASS (results/smoke/smoke.md; score.py: all win / kill rows have values,
  problems []; code hash e77c249189452da7098bb8c667ad8a5094fb22c426f2999ae33201b739de5d42)
- [x] full run launched 2026-12-06 ~03:20 KST (12 Slurm jobs, run ids below; `code/launch_full.sh`)
- [x] exec_2 (2026-12-06): every full-run output complete (no re-launch); build.py switched to the simplified OURS (prereg Amendment 3)
  with ablation rows and active-param x tokens; re-smoke PASS (code hash 8d658cb2cb084384ab7e834df7281b9654c9fb5b5d90e54e654d78fa48779bf7);
  finalize.sh ran (results/finalize.done); score.py ran (verdict.json)
- [x] exec_2 verdict KILL (gain -0.0494, 3,255 units): failed audit_1 (OptiMind read by its own OMOBJ wrapper; OptiBench cell 127, not 202)
- [x] exec_3 (2026-12-06): one common answer reader for every arm (OptiMind's 3,480 stored programs re-executed on CPU, no generation);
  OptiBench decision cell = 202; re-smoke PASS (code hash 73ca737c65478ed946ce74d64dba9759cbe554d91655cf72b6e31345ac3e3257); finalize.sh
  and score.py ran
- [x] done: **verdict HOLD** (pooled gain_vs_hull -0.0032, 95% CI [-0.0142, +0.0073]: win row met, kill row not met; token_frac 0.7585
  [0.7473, 0.7706]: win row not met; 3,480 units, problems [])

## Stored cells (re-graded with OR_CLEAN ids, reconstructed stage by stage; no generation)
`results/stored_only/table_idea1.md` (build.py on stored rows only). Reconstruction reproduces the inventory's recorded numbers, e.g.
o20 BWOR OURS (SB->T->T) 67.1% @ 3.93k, q32 BWOR 64.2% @ 7.83k, o20 LogiOR 61.2% @ 5.54k, q32 LogiOR 56.2% @ 11.21k.
OptiBench third ∩ Xiao audit = 127 problems (the inventory's "~127"); MAMO audited = 656.
Stored and complete (3 seeds, formx / formxtb2000 / formxt): q8b x {OptiBench, MAMO, BWOR, LogiOR}; o20 x {OptiBench, BWOR, LogiOR};
q32 x {OptiBench (1 missing row: formxt s2 optibench-318), BWOR, LogiOR}. q8b MAMO formxt and formxtb2000 were already stored (the
inventory's open "(?)": no generation needed). LLMOPT-14B stored for OptiBench / MAMO / BWOR / LogiOR (llmopt_llm14 + 11-20 rerun rows).

## Missing cells (exactly what is generated)
| block | model | arms x seeds | problems | generations |
|---|---|---|---|---|
| optc pool (formx source arm `free`, seeds 1-2) | o20, q14a, q8b | free x 2 | 128 | 768 |
| optc ladder | q8b, o20, q32 | formx, formxt, formxtb2000 x 3 | 128 | 3,456 |
| MAMO audited | o20 | formxt, formxtb2000 x 3 (formx stored) | 656 | 3,936 |
| MAMO audited | q32 | formx, formxt, formxtb2000 x 3 | 656 | 5,904 |
| OptiBench third | q32 | formxt s2, optibench-318 | 1 | 1 |
| OptiMind-SFT | specialist | seeds 1-3 (optc: 2-3; seed 1 stored) | 202 + 656 + 82 + 92 (+128 x 2) | 3,352 |
| total | | | | ~17.4k |
OptiMind rows for OptiBench / BWOR / LogiOR / MAMO recorded in the inventory (CLEAN-X, seed 1) are not on disk (only optc / indc / mamoc
s1 exist), so all three seeds are generated there.

## Smoke
exec_3 re-smoke PASS (results/smoke/smoke.md, "exec_3 re-smoke"). Reader smoke: bwor-BWOR-018 OptiMind s1 expected 6, actual 6.0 (exact).
Generalist rows: 37,431 of 37,431 match the common reader. Selftest: 23 / 23. score.py on results/smoke (2 problems x 15 cells): every win /
kill row has a value, problems [], hold (30 < 82 units). Code hash 73ca737c65478ed946ce74d64dba9759cbe554d91655cf72b6e31345ac3e3257.
The exec_1 smoke follows.
PASS (details, expected / actual / tolerance: results/smoke/smoke.md). Code hash `e77c249189452da7098bb8c667ad8a5094fb22c426f2999ae33201b739de5d42`.
- (0) re-grade 30 stored rows per task: 0 of 150 differ from stored correctness (expected 0, tolerance 0).
- (2) planted 3-seed fixture: 15 / 15 known SC-3 / DIFF / OURS-chain / hull answers.
- (1) one problem per new cell, seeds 1-3, every stage (E-0228-smoke2-{q8b,oss20,q32b,optimind}, all rc 0, 0 retries).
- score.py on results/smoke (1-2 units per cell, all 15 cells): every win / kill row has a value, `problems: []` (verdict hold: 25 units < 82, as expected).
Two smoke failures were fixed before the full run. (a) A 4-problem optc pool had no strict-check-passing program, and formx refuses to run
without its fact. The smoke pool was raised to 16; the full pool uses all 128. (b) The Slurm image has no gurobipy, so every OptiMind program
crashed. lane.sh now installs gurobipy 14.0.0 (the version on the stored OptiMind runs' host) into the job's ephemeral container; the
invalid rows were set aside.

## Full run (all 12 jobs ended rc 0; outputs complete)
| run id | Slurm job | what |
|---|---|---|
| E-0228-pool-q8b / -pool-q14a / -pool-oss20 | 1736196 / 1736197 / 1736198 | optc `free` s1-2 (formx pool source) |
| E-0228-optc-q8b / -optc-oss20 / -optc-q32b | 1736199 / 1736200 / 1736201 | optc formx / formxt / formxtb2000 s1-3 (afterok on the 3 pool jobs) |
| E-0228-mamo-oss20 | 1736202 | MAMO audited formxt / formxtb2000 s1-3 |
| E-0228-mamo-q32b-s1 / -s2 / -s3 | 1736203 / 1736204 / 1736205 | MAMO audited formx / formxt / formxtb2000, one seed each (s2 also OptiBench formxt optibench-318) |
| E-0228-om-mamo / E-0228-om-rest | 1736206 / 1736207 | OptiMind-SFT s1-3 on MAMO audited / OptiBench third, BWOR, LogiOR (+ optc s2-3) |

All 9 independent jobs started and their vLLM servers came up (RTX6000ADA / A6000); E-0228-pool-q8b already ended rc 0.
Raw rows go to ~/SJ/POSTECH/nlp_data/rloop_raw/E-0228/raw. After all jobs end:
1. `bash experiments/E-0228/code/finalize.sh`. It runs build.py on stored + raw rows, writing results/table_idea1.md, per_unit.jsonl and
   metrics.json. It refuses if a cell, a stage row or OptiMind coverage is missing; otherwise it writes results/finalize.done.
2. `python scripts/score.py experiments/E-0228 --out experiments/E-0228/verdict.json`.

gpu-server GPU 7 was free (3 MiB used at ~03:05 KST) but was not used. The gpu-server container has the same poc/ code and the Qwen3-32B-AWQ /
gpt-oss-20b weights. It lacks the stored MAMO pool rows (results/x3/*_mamo_mips_s1-2), the audit ids (nlp_data/clean_or) and the OptiMind
weights. Using it would mean copying project files outside experiments/E-0228 on gpu-server, so every shard went to Slurm (the brief's fallback).

## Result (exec_3: one common answer reader, OptiBench cell = 202; full table: results/table_idea1.md; metrics.json; per_unit.jsonl)
**Verdict line (score.py): `hold`, problems [], units 3,480 (required 82).** The exec_2 KILL (gain -4.94, 3,255 units) is superseded. It used
the OMOBJ wrapper reader for OptiMind only and the 127-item OptiBench cell.
| row | value | 95% CI | status |
|---|---|---|---|
| win: gain_vs_hull (ours) >= -0.0101 | -0.0032 | [-0.0142, +0.0073] | met |
| win: token_frac (ours) <= 0.6001 | 0.7585 | [0.7473, 0.7706] | not met |
| kill: gain_vs_hull (ours) < -0.03 | -0.0032 | [-0.0140, +0.0069] | not met |

The pooled values are problem-weighted (score.py). Cell-equal values: gain -0.80 points, token_frac 0.874. Without the pool charge: gain -0.20 /
-0.58 points, token_frac 0.547 / 0.777 (problem-weighted / cell-equal). Per model (charged, problem-weighted): Qwen3-8B -0.69 / 0.700,
gpt-oss-20b -0.31 / 0.911, Qwen3-32B-AWQ +0.04 / 0.665.

### The common reader (brief item 1)
Every arm uses one rule, the generalist arms' rule from poc/run_form.py (= gen.py). The program runs alone with no wrapper. Limits are
timeout 60 s and 4 GiB. CPU time is capped at 3,600 s on optibench / bwor / logior / optc and is unset on mamo. If the run status is ok,
the answer is run_nlopt.value_of of the last non-empty stdout line; otherwise there is no answer. Each program keeps its own solver.
- Generalist arms (formx / formxtb2000 / formxt, 37,431 stored rows): the stored answer equals this reader applied to the stored stdout in
  37,431 of 37,431 rows (code/reader_check.py -> results/reader_check.md). They ran under the same limits. 0 change. 0 programs import gurobipy.
- OptiMind-SFT: all 3,480 stored programs (5 tasks x 3 seeds) were re-executed on CPU without the OMOBJ wrapper. This replaces the old
  200 s / 8 GiB / 1,600 s CPU limits with 60 s / 4 GiB (code/reread.py; Slurm CPU job E-0228-reread, 1737372, rc 0; gurobipy 14.0.0 as in
  the stored runs). No model generation. Example: bwor-BWOR-018 s1 now reads 6 (the wrapper read 34; gold 34), as audit_1 described.
- LLMOPT-14B: the same last-line rule applied to the stored stdout of its final round. Its earlier reader, objective_of, took the last line
  naming an objective. LLMOPT's code is stored truncated to 1,500 characters, so it was NOT re-executed. Its limits stay those of the
  stored run (120 s, 2 GiB, Pyomo with the SCIP shim) and are not matched. A final-round stderr containing a Traceback counts as not ok.
- Prompts (a fact for reading the table): the generalist prompts (P_FREE / P_MIP) say "Print ONLY the optimal objective value". OptiMind's
  model-card system prompt and LLMOPT's official prompts specify no output format.

Rows whose correctness changes under the common reader (problem x seed; right->wrong / wrong->right of rows). The specialist rows are
the same in each task's three model cells:
| task | OptiMind-SFT | OptiMind acc wrapper -> common | LLMOPT-14B | generalist arms |
|---|---|---|---|---|
| OptiBench third (202) | 131 / 23 of 606 | 71.9% -> 54.1% | 21 / 4 of 606 | 0 |
| MAMO audited (656) | 265 / 1 of 1,968 | 94.5% -> 81.1% | 205 / 0 of 1,968 | 0 |
| BWOR (82) | 67 / 1 of 246 | 64.6% -> 37.8% | 27 / 1 of 246 | 0 |
| LogiOR (92) | 104 / 1 of 276 | 63.7% -> 26.4% | 24 / 0 of 276 | 0 |
| optc (128) | 222 / 1 of 384 | 84.7% -> 27.1% | not stored | 0 |
| total | 789 / 27 of 3,480 | 88.1% -> 63.0% pooled (old pooled on the 127 cell) | 277 / 5 of 3,096 | 0 of 37,431 |
(The wrapper accuracies are back-computed from the counts: common + (right->wrong - wrong->right) / rows.)

### OptiBench decision cell (brief item 2)
The full 202-item third with original keys. The Xiao audit covers 127 of the 202 and gives the same label on all 127; 0 differ
(build.py key_check -> metrics.json optibench_key_check). The audit removes problems and corrects no key. Reported beside the decision cell:
| OptiBench | Qwen3-8B | gpt-oss-20b | Qwen3-32B-AWQ |
|---|---|---|---|
| 202 (decision): gain_vs_hull charged (no charge); token_frac | -1.1 (+0.0); 0.74 | +0.1 (+0.1); 0.94 | -0.1 (-0.1); 0.72 |
| 127 third x audit (reported): gain_vs_hull charged; token_frac | -2.1; 0.67 | +0.0; 0.88 | +0.0; 0.64 |

### Every arm: accuracy, mean tokens, active-param x tokens (brief item 5)
Pooled over the 15 cells, problem-weighted. Tokens include the amortized pool charge for fact-using arms. Active-param x tokens is in
B x ktok per problem. Per cell: table_idea1.md.
| arm | accuracy | mean tokens | active-param x tokens |
|---|---|---|---|
| CHEAP | 72.7% | 5.13k | 52.2 |
| ALWAYS-THINK+F | 78.9% | 10.23k | 141.9 |
| T->T (retry = next-seed full-think resampling) | 82.1% | 11.16k | 156.4 |
| **OURS** | 80.9% | 7.73k | 92.7 |
| OURS-1 (ablation) | 79.1% | 6.41k | 72.5 |
| OURS+SB (ablation) | 81.5% | 7.35k | 85.2 |
| OURS+SB+R (ablation; R = next-seed full-think resampling) | 82.3% | 7.89k | 93.1 |
| OURS-SB (ablation; earlier OURS; R as above) | 81.5% | 8.64k | 108.6 |
| FF+SB+F (secondary) | 79.5% | 6.31k | 70.1 |
| SC-3 | 83.7% | 21.49k | 335.7 |
| DIFF | 80.9% | 7.74k | 92.9 |
| OptiMind-SFT (common reader) | 63.0% | 2.32k | 8.3 |
| LLMOPT-14B (12 cells; common reader on stored output) | 64.6% | 3.44k | 48.2 |

### Per cell: frontier verdict and OURS-gate signed recovery-minus-reversal, side by side (brief item 4)
gain_vs_hull is charged, in points. The gate value is (recoveries - reversals) / (3 x n), in points: rows where the cheap pair agrees and
OURS stops, compared with the paired full think. Model order is Qwen3-8B / gpt-oss-20b / Qwen3-32B-AWQ.
| task | gain_vs_hull | token_frac | OURS-gate recoveries - reversals (counts) | agree rate |
|---|---|---|---|---|
| OptiBench (202) | -1.1 / +0.1 / -0.1 | 0.74 / 0.94 / 0.72 | +2.1 (29-16) / -3.1 (1-20) / +1.0 (18-12) | 58 / 72 / 64% |
| MAMO (656) | +0.0 / +0.0 / +0.0 | 0.57 / 0.86 / 0.53 | -3.5 (32-100) / -1.7 (13-47) / -4.9 (22-118) | 90 / 93 / 95% |
| BWOR (82) | -6.1 / -2.7 / -0.3 | 1.01 / 1.04 / 0.96 | +2.4 (7-1) / -2.8 (1-8) / -2.4 (3-9) | 16 / 37 / 27% |
| LogiOR (92) | -0.8 / -1.7 / +0.8 | 1.07 / 1.07 / 1.01 | +0.0 (2-2) / -2.2 (2-8) / -4.3 (4-16) | 13 / 38 / 22% |
| optc (128) | +0.0 / +0.0 / +0.0 | 0.83 / 0.95 / 0.82 | +3.1 (28-16) / +0.5 (17-15) / +1.0 (18-14) | 58 / 72 / 59% |

Points that set the charged hull at OURS's tokens (results/hull_setters.md, code/hull_setters.py):
- DIFF alone: MAMO q8b / o20, optc x 3.
- CHEAP-DIFF mixture: o20 OptiBench, q32 MAMO.
- LLMOPT-14B with T->T or DIFF: q8b / q32 OptiBench.
- OptiMind-SFT with T->T: BWOR x 3.
- OptiMind-SFT with DIFF: q32 LogiOR.
- ALWAYS-THINK+F with T->T: q8b LogiOR.
- CHEAP with T->T: o20 LogiOR.

Facts needed to read the table (unchanged from exec_2 unless stated):
- OURS (Amendment 3) is the registered DIFF policy with a different agreement tolerance (run_nlopt.correct vs 1e-6 relative). DIFF stays
  in the decision hull as registered, so gain <= 0 wherever OURS = DIFF. The hull without DIFF is reported per cell in table_idea1.md.
- Retry rows (T->T, OURS+SB+R, OURS-SB) are **next-seed full-think resampling**: the stored formxt output of seed s%3+1 (the records' retry,
  poc/analyze_ho32.py). They are not a failure-conditioned retry turn; no such turn was generated. Rows reaching the resample under OURS+SB+R
  range from 0 of 1,968 (q32 MAMO) to 87 of 276 (q8b LogiOR); per cell in table_idea1.md.
- Pool charge per problem: OptiBench 2,522, MAMO 4,740, BWOR 4,751, LogiOR 5,534, optc 6,361 tokens.

## Calls
- 2026-12-06 exec_1: mapped the stored rows, wrote code/, re-graded and reconstructed the stored cells (results/stored_only/), ran sanity
  (0)-(2) and the smoke (pass), launched the 12 full-run jobs. Files changed: experiments/E-0228/{code/*, results/*, jobs.jsonl, report.md}.
  Outside the project root: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0228/ (raw rows, smoke rows, the gurobipy 14.0.0 wheel).
  No file changed in poc/, the kit or results/x3.
- 2026-12-06 exec_2: verified all 12 full-run outputs complete (63 raw files at full row counts, 0 request retries; no re-launch, no GPU
  used). Changed build.py to the simplified OURS + ablations OURS-1 / OURS+SB / OURS+SB+R / OURS-SB, OURS-gate leakage, active-param x
  tokens, hull without DIFF (reported), per-policy acc / tok_charged rows in per_unit.jsonl. Re-smoked (PASS), ran finalize.sh and
  score.py (KILL). Files changed: experiments/E-0228/{code/build.py, results/table_idea1.md, results/per_unit.jsonl, results/metrics.json,
  results/build.log, results/finalize.done, results/score.txt, results/smoke/{smoke.md, per_unit.jsonl, metrics.json, table_idea1.md,
  selftest_exec2.txt, build_exec2.log, score_exec2.txt}, verdict.json, report.md}. Nothing outside experiments/E-0228 changed.

- 2026-12-06 exec_3 (audit_1 fix; CPU only, no GPU, no generation): wrote code/reread.py, code/reread.sh, code/submit_cpu.sh, code/reader_check.py and
  code/hull_setters.py. Re-executed the 3,480 stored OptiMind programs under the common reader (Slurm CPU jobs E-0228-reread-smoke 1737363 and
  E-0228-reread 1737372, both rc 0). Changed build.py: common reader for OptiMind and LLMOPT, reader-change counts, OptiBench decision cell 202
  with the 127 reported beside it, key check, labels. Re-smoked (PASS), ran finalize.sh and score.py (HOLD). Files changed: experiments/E-0228/
  {code/build.py, code/reread.py, code/reread.sh, code/submit_cpu.sh, code/reader_check.py, code/hull_setters.py, results/table_idea1.md,
  results/per_unit.jsonl, results/metrics.json, results/build.log, results/finalize.done, results/score.txt, results/reader_check.md,
  results/hull_setters.md, results/logs/E-0228-reread{,-smoke}.log, results/sbatch/sbatch_E-0228-reread{,-smoke}.sh, results/smoke/{smoke.md,
  per_unit.jsonl, metrics.json, table_idea1.md, selftest_exec3.txt, build_exec3.log, score_exec3.txt; exec_2 smoke files renamed *_exec2.*},
  jobs.jsonl, verdict.json, report.md}. Outside the project root: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0228/{reread, reread_smoke}/
  (re-read rows). Nothing changed in poc/, the kit, prereg.md or prereg.lock.

## Deviations from the prereg
- optc formx pool: nothing stored for optc, so its pool is built here as for the other held-out sets (oss20, q14a, q8b `free` programs,
  seeds 1-2, strict check) and the formx prompt is the solver-choice prompt (P_FREE) of the held-out sets (stored OptMATH used P_MIP with a
  mips pool, which needs the x3 mined examples). Same pool rule and amortized charge; does not change what the rows compare.
- OptiBench "corrected keys where the audit covers it" (exec_3): decision cell = all 202 of the third. On the 127 it covers, the Xiao audit's
  labels equal the original keys (0 differ), so every key is the original. The 127-item third ∩ audit is reported beside it. (exec_2 used
  the 127 as the decision cell; audit_1 FAIL.)
- LLMOPT-14B's execution limits are not matched (code stored truncated; not re-executable). The common reader is applied to its stored output.
- Pooling: score.py takes the mean over per_unit rows (problem x cell units), i.e. problem-weighted pooling (MAMO weighs most); the
  cell-equal pooled values are reported beside it in table_idea1.md / metrics.json.
- Hull definition (not specified in the prereg): randomised mixtures of baseline points plus the null point (0 tokens, 0 accuracy), with
  free disposal (mean tokens <= OURS's).
- q14a's pool runs (free on optc) are not in the smoke (same code path as q8b's `free`).

## Problems / what a fix round needs
- exec_3: the verdict moved from KILL to HOLD only because of the reader and the 202-item cell. OptiMind loses 789 rows (right->wrong) and
  gains 27 under the common last-line reader. Its prompt asks for no output format; the generalist prompt asks for the objective only.
- Generation used 26.61 GPU-hours (wall-clock incl. vLLM start-up) against the registered 25.
- The amended OURS is the registered DIFF baseline (see Result), and DIFF is in the decision hull. The verdict is therefore about whether
  the agreement gate reaches the hull, mostly OptiMind-SFT, at its own tokens.
