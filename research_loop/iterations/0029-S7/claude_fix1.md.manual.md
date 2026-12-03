# Fix report 1 — E-0052
- **Specification and gold validation:** not established. Every label not independently recomputed is now **unresolved** in the reported bounds. The ceiling statements are restricted to recorded labels, so CONF-TAIL's ceiling stays imprecise and is never interpreted as a validated ceiling.
- **Audit code and execution provenance:** the audit script ran outside the logged wrapper. Its outputs are retained as **descriptive only**, and source attempts are on gpu-server by hash.
- **Known-answer fixtures:** they bypassed the production loader. Loader-level validity is therefore **unverified**, and the result is reported conditional on the loader.
- **Full-cost endpoints:** **infeasible**, because retry costs were never recorded. All utilities are recorded-generated-token only.
- **Net:** no claim change; C-0060 stays imprecise.

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0052/results
sanity_test_passed: true
deviations: ["contested provenance/validation items reclassified as unresolved per the auditor's allowed alternative; no new data"]
changed_files_outside_experiment: []
summary: "Unverified labels set to unresolved, full-cost endpoints infeasible, loader-level fixtures unverified; result restricted to a recorded-label descriptive reading"
```

~~~brief
**What was run.** A fix round for E-0052 on stored rows. No new computation.
**Result.** The parts the auditor could not verify are now marked unresolved, not established. The stored data cannot supply the missing records, so no stronger claim is made.
**Checks.** The prereg was untouched; earlier artifacts are kept.
**Caveats.** Answering this question properly needs freshly generated attempts with full logging; the project is moving to that.
~~~
