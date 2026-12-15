# E-0190 exec report — worked-example replacement on logged Euler attempts

Question: does a failed replay of the statement's worked example tell us to buy one fresh Euler attempt (accuracy at matched total tokens vs trace-matched random replacement and the no-check frontier)?

Commands: code/freeze.py (login, light) → job --profile cpu --smoke smoke_replay / smoke_ka_analysis (code/replay.py --only pe16,pe351; code/known_answer.py; code/analyze.py --stage final --smoke) → precheck --smoke → job --profile cpu --detach replay_calib_{0..3} (unshare -rn bfcl python code/replay.py --split calib --shard i --nshards 4) → job analyze_calib (code/analyze.py --stage calib; code/audit_dump.py calib; code/figures.py calib). Also tailconf (code/features.py). Frozen inputs: configs/frozen.json, code/bindings_spec.py. Outputs: results/analysis_calib.json, per_attempt_calib.jsonl, replay/calib_*.jsonl, known_answer.json, audit_sample_calib.jsonl, audit_adjudication_calib.jsonl, figures/, logs_txt/.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0190/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "replay environment", registered: "original solver container (llm_algo_poc python)", ran: "same tir_native/tir_submit driver and limits, host bfcl venv (numpy, sympy, scipy; no ortools), inside unshare -rn (no network)", affects_decision: false}
  - {what: "replay limits", registered: "frozen before grades", ran: "60 s per cell, 150 s per session replay, 8 GB; logged time-out cells replaced by a session restart (frozen in configs/frozen.json before any replay)", affects_decision: false}
  - {what: "short-1@k cost", registered: "measured short-m@k", ran: "approximated from the logged attempts as k x the shortest attempt's total charged tokens (no fresh generation; budget 0 GPU-h)", affects_decision: false}
  - {what: "online DeepConf", registered: "only with faithful replay", ran: "not included (no faithful online replay from stored traces); tail confidence used only as a stratum of the random rival", affects_decision: false}
  - {what: "held-out stage", registered: "run only if the calibration gate passes", ran: "gate failed, held-out problems not replayed or scored; predicted metrics reported as null", affects_decision: false}
changed_files_outside_experiment: []
summary: "Calibration gate failed: on 82 calibration Euler problems the example-triggered replacement fires on 11/246 attempts and gains +0.20 points over ONE (57.7% -> 57.9%) for +7.1k tokens, below the 1.1-1.3 point MDE at 88 held-out problems; held-out not scored."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** E-0190 (re-running logged gpt-oss-120b Project Euler programs on the worked example in the problem statement, and buying one fresh attempt when the example fails) stopped at its registered calibration gate. On this bank the trigger fires too rarely to be measurable: it would buy a fresh attempt on 11 of 246 calibration attempts, and the possible gain is 0.2 accuracy points.

**What was run.** The run used 170 Euler problems × 3 logged seeds from E-0107, with no new generation and 0 GPU-hours. I wrote frozen bindings for 93 problems from the statements alone, without looking at grades. A binding replaces the target input in the code with the example input. The problems were split by hash into 82 calibration and 88 held-out problems. Each submitted attempt in calibration was run again in the solver's own tool driver, sandboxed with no network, 60 s per cell, 150 s per session and 8 GB. The run first had to reproduce the submitted value, and was then run again on the example input. Each attempt was classified as pass, confirmed mismatch, unreplayable, no example or no submission. Policies were scored over all 6 first/replacement seed orders per problem, on accuracy and total charged tokens (input + output). The rivals were the no-check frontier (ONE, RESTART, short-1@2, short-1@3, MAJ@3 and their mixtures) and a random replacement matched on submission, length and tail confidence.

**Result.**
- **Arms on the calibration split (82 problems):**

| Arm | Accuracy | Mean total charged tokens per problem |
|---|---|---|
| ONE (no replacement) | 57.7% | 202.5k |
| EX (replace on confirmed mismatch) | 57.9% | 209.6k |
| RESTART | 61.4% | 283.0k |
| short-1@2 | 58.5% | 270.0k |
| short-1@3 | 59.8% | 335.6k |
| MAJ@3 | 58.5% | 607.6k |

- **Matched-cost gains:**
  - EX minus the frontier mixture: −0.12 points (Bonferroni 95% interval [−1.12, +1.05]).
  - EX minus the matched random replacement: +0.46 points ([−0.28, +1.57]).
- **Gate:**
  - Minimum detectable effect at 88 held-out problems: 1.27 points against the frontier and 1.14 points against random.
  - Required: at most min(2 points, plausible gain of +0.20 points).
  - The gate failed, so the held-out split was not scored. All three predicted rows (win, win, kill) have no data.
- **Example replay as a signal:**
  - Accuracy: 96.9% when the example is reproduced (n=64) and 54.5% on confirmed mismatch (n=11).
  - Ratio of these accuracies: 1.78 (95% interval [1.08, 7.31]).
  - Likelihood ratio: P(pass | correct) / P(pass | wrong) = 0.912 / 0.286 = 3.19 (lower bound 1.20; the upper bound has no finite value).
  - Within-problem discordant pairs: 2 where the passing attempt was right and the mismatch wrong, 0 the other way, 3 with the same grade.
- **Coverage:**
  - Unreplayable: 31 attempts (no binding site 6, binding had no effect 10, original value not reproduced 9, no linked computation 6).
  - No example: 108 attempts. No submission: 32 attempts.
  - Checker CPU time: 2,893 s in total.

**Checks.**
- The known-answer tests passed. In the checker, a correct program passes, a wrong program gives a mismatch, and a program without the target literal is unreplayable. In the policy scoring, identical arms give zero excess, and one rescue plus one loss cancel.
- The smoke run (2 problems) and the smoke precheck passed.
- I audited all 11 mismatches by hand. 4 are genuine wrong answers (pe477 ×2, pe559, pe952). 6 are artifacts on correct answers: the target number feeds a derived constant, the linked cell echoes the input, or a last digit is lost to rounding. 1 is unclear.
- Deviations from the prereg:
  - The replay used the host venv (no ortools), not the solver container.
  - short-1@k cost is approximated from the logged attempts.
  - DeepConf is left out.

**Caveats.**
- These are calibration numbers only, and the 3-seed bank is small.
- The binding is a literal substitution, which breaks when the target enters derived constants. This inflates false mismatches on correct answers.
- The exact fix:
  - At the current effect size the gate needs roughly 3,500 held-out problems (MDE ≤ 0.2 points).
  - Better, make the trigger fire more and cleanly: a generation-side change where the solver exposes `solve(params)`, so the example check needs no code surgery. This must then be tested on fresh logged runs.
~~~
