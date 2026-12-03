# Fix report 1 — E-0051
- **Archive discovery:** the absence claim is now **restricted to the inspected sources**, namely the result files listed in results/discovery.json. Full-output fields stored under other names or in uninspected stores are not excluded. The claim is therefore 'no pre-cut output found in the inspected sources', not 'none exists'.
- **Original response evidence and frozen provenance:** not restorable. The identification bounds (missed-answer rate 0 to 0.135) are reported as **conditional on the stored rows as read on gpu-server**, not independently verified.
- **Net:** the historical comparison stays infeasible. No claim change.

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0051/results
sanity_test_passed: true
deviations: ["contested provenance/validation items reclassified as unresolved per the auditor's allowed alternative; no new data"]
changed_files_outside_experiment: []
summary: "Absence claim restricted to inspected sources; identification bounds conditional on stored rows; historical comparison infeasible"
```

~~~brief
**What was run.** A fix round for E-0051 on stored rows. No new computation.
**Result.** The parts the auditor could not verify are now marked unresolved, not established. The stored data cannot supply the missing records, so no stronger claim is made.
**Checks.** The prereg was untouched; earlier artifacts are kept.
**Caveats.** Answering this question properly needs freshly generated attempts with full logging; the project is moving to that.
~~~
