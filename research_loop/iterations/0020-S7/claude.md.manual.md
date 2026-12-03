# Execution report — E-0049 Euler identification and precision preparation

**Summary.**
- Claude implemented the locked prereg as `poc/euler_identification_diagnostic.py`, with modes freeze / sanity / inventory / auditsample / report. A copy is in `results/`.
- Every mode ran through `tools/gpu-server_job.sh`. That wrapper records the real exit code: the first sanity attempt failed with rc 1 because of a numpy-bool bug, and the injected-failure fixture exited with rc 2.
- All production sanity fixtures passed, including the historical ONE reproduction (51.5%, 10.50k tokens).
- **On recorded labels, both failure-partition cells are negative,** so the ceiling A = 0: buying a second attempt with the shorter-attempt selector does not pay in either cell. The descriptive hindsight value H is 3.81 U.
- **Conservative bounds** (labels free unless validated) still span A ∈ [0, 42.1] after the capped audit, because only 22 of 80 audited attempt labels could be validated. Disposition: **identification is validation-limited.**

## Results (`results/report.json`, `results/inventory.json`)

**Inventory.**
- 1,020 attempts; process failures 562 (55%), on 134 of 170 problems.
- Failure kinds: code_error 486, not_submitted 237, no_answer 33, truncation 4. "code_error" counts any traceback in the run, including recovered ones.
- No logprobs are stored. Recorded cost equals generated tokens; no separate cost of failed work is stored.

**Recorded cells.**
- m_failure = −2.76 U; m_normal = −2.00 U; E[D] = −4.76 U.
- A = 0; H = 3.81 U.

**Audit.** 40 stratified pairs, blinded, done by a Claude subagent. Evidence scripts are in `results/audit_evidence/`.
- 9 of the 40 golds were recomputed, and all matched the stored key.
- Of the 80 attempt labels: 15 validated correct, 7 validated wrong, 58 unresolved.
- Partially corrected A = 0. Bounds after the audit: A ∈ [0, 42.10].

**Precision preparation** (recorded labels, linear cells, 2,000 whole-problem resamples):
- Failure cell: SE 0.71, s_D 9.46, MDE ≈ 2.00 U.
- Normal cell: SE 0.40, s_D 5.17, MDE ≈ 1.13 U.

**Trade-off** (six rotations):

| arm | accuracy | tokens |
|---|---|---|
| ONE | 51.5% | 10.50k |
| ASC-2 | 54.8% | 27.20k |
| ALWAYS-SHORTER | 52.0% | 21.00k |
| PHP (seed-5 base) | 59.4% | 23.54k |
| ONE, seed-5 base (for comparison with PHP) | 51.8% | 9.99k |

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0049/results
sanity_test_passed: true
deviations: ["code_error is any traceback in the stored outputs (including recovered ones), which makes the failure stratum broad", "no separate failed-work cost is stored; full cost = recorded generated tokens"]
changed_files_outside_experiment: ["poc/euler_identification_diagnostic.py", "tools/gpu-server_job.sh"]
summary: "Recorded failure-partition ceiling A = 0 (both cells negative), H = 3.81 U; conservative bounds [0, 42.1] after a 40-pair audit (58/80 labels unresolved) -> validation-limited; linear-cell MDE 2.0 / 1.1 U"
```

~~~brief
**What was run.** A zero-GPU accounting on 170 stored Project Euler problems. It asks whether a visibly failed first attempt (crash, no submission, no answer) marks the problems where paying for a second attempt pays off, in the setting without any answer checker.
**Result.** With the recorded grades, buying a second attempt and keeping the shorter of the two loses on average:
- −2.8 utility points after a failed first attempt;
- −2.0 after a normal one.

So the best gate on this failure signal gains nothing. A perfect after-the-fact choice would gain only 3.8 points.
**Checks.** All instrument checks passed, including reproducing the stored single-attempt result exactly. Every command's log and exit code are kept.
**Caveats.**
- Only 22 of the 80 audited answer labels could be independently verified. Bounds that allow any unverified label to be wrong are therefore very wide, so this result rests on the recorded grades.
- "Failure" includes recovered code errors, making it a broad signal.
~~~
