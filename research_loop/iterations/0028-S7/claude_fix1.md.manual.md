# Fix report 1 — E-0050
- **Linked session metadata:** reclassified as **unresolved**. The search covered the result rows, the per-seed run logs under results/ and the lane scripts in host/gpu-server. No other store was inspected, so absence elsewhere is not claimed.
- **Row-level configuration provenance:** **unresolved**. The generator resumes existing files and only one invocation per seed was logged, so per-row configuration cannot be established. Eligibility under configuration identity is therefore unresolved, not 'established'.
- **Truncation:** recorded status and finish-derived status are now treated as different. No row carries an explicit truncation Boolean, so 'explicit truncation status' is **absent** (derived only). The strict pair manifest stays empty either way.
- **Net:** the registered outcome stays 'absent required metadata'. No hypothesis changes.

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0050/results
sanity_test_passed: true
deviations: ["contested provenance/validation items reclassified as unresolved per the auditor's allowed alternative; no new data"]
changed_files_outside_experiment: []
summary: "Session lineage, row-level configuration and explicit truncation reclassified as unresolved or absent; strict pair manifest remains empty"
```

~~~brief
**What was run.** A fix round for E-0050 on stored rows. No new computation.
**Result.** The parts the auditor could not verify are now marked unresolved, not established. The stored data cannot supply the missing records, so no stronger claim is made.
**Checks.** The prereg was untouched; earlier artifacts are kept.
**Caveats.** Answering this question properly needs freshly generated attempts with full logging; the project is moving to that.
~~~
