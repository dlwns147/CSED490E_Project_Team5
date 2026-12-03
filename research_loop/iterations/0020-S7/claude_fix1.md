# Fix report 1 — E-0049 (answers audit round 0)

**Summary.**
- The wrapper now exits with the child's return code; the copy is in `results/gpu-server_job.sh`.
- The other four blocking findings concern things the stored data cannot provide:
  - process-failure semantics, because outputs were truncated to 300 characters at write time (tir_submit.py:190);
  - fully charged cost, because failed-call retries were never recorded (tir_submit.py:179–184);
  - execution provenance of the audit computations;
  - the frozen PHP inputs.
- These cannot be recovered after the fact. Following the prereg's decision table, the **failure-partition and fully charged endpoints are infeasible as specified.** The numbers in `results/report.json` stand only as a **recorded-cost, recorded-label descriptive panel.** They are not identification evidence.
- No claim changes.

## What is and is not recoverable
1. **Return-code propagation.** Fixed: the wrapper ends with `exit $RC`. Binding prerequisites to the run identity is not retro-fitted to this locked script. Any successor registration must bind artifacts to a run id.
2. **Frozen inputs.** The dependency hashes were recorded, not enforced, and the PHP glob was unfrozen. Re-running now would not change what was read, but it cannot prove it either.
3. **Failure semantics.** Not recoverable. "No error pattern found" in 300-character outputs is censored evidence, not absence of an error. This is the same censoring that loop thread T04 (E-0051) is investigating.
4. **Full cost.** Not recoverable: discarded retry calls were never written.
5. **Audit evidence.** The check scripts and their outputs exist in `results/audit_evidence/`, but they ran outside the wrapper. The 22 validated labels are therefore descriptive only.

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0049/results
sanity_test_passed: true
deviations: ["failure-partition and fully-charged endpoints infeasible: 300-char output truncation and unrecorded retry costs in the stored producer", "audit checks ran outside the wrapper; validated labels descriptive only", "wrapper return-code propagation fixed after the run"]
changed_files_outside_experiment: ["tools/gpu-server_job.sh"]
summary: "Wrapper fixed; registered failure-partition and fully-charged endpoints infeasible from stored data (censored outputs, unrecorded retries); report.json retained as a recorded-cost descriptive panel only"
```

~~~brief
**What was run.** A fix round for the Euler failure diagnostic, after the auditor found gaps in how the run was recorded and in what the stored data can show.
**Result.**
- The stored attempts cannot tell reliably whether an attempt really failed: their outputs were cut to 300 characters when they were saved.
- They also cannot give the full token cost, because retried calls were never logged.
- So this diagnostic cannot answer its question as registered. Its numbers remain a description using recorded grades and recorded tokens only.
**Checks.** The job wrapper now passes failures through correctly.
**Caveats.** A real test of "does a visible failure predict when a second attempt pays off" needs newly generated attempts that keep full logs.
~~~
