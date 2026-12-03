

<!-- rloop: format repair -->
```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0050/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "E-0050 fixture passed all checks; run done (rc=0): 3312 records, 0 missing keys, 0 strict pairs, 17038 relaxed pairs (all lineage unknown) over 276 instances."
```

<!-- rloop: format repair -->
~~~brief
**What changed.** E-0050 ran to completion (rc=0): 3312 records with 0 missing keys, 0 strict pairs and 17038 relaxed pairs across 276 instances. The lineage of every relaxed pair is unknown.
**What was run.** E-0050's data-assembly and pairing pass over the stored records. It first ran on a fixture as a known-answer check, then on the full data, and it counts strict pairs against relaxed pairs.
**Result.** 3312 records, 276 instances, 0 strict pairs, 17038 relaxed pairs and 0 missing keys. It used 0.0 GPU-hours and no seeds apply (no training). The prereg's numeric predictions are not listed in the run report, so this result is not compared to them here.
**Checks.** The fixture sanity test passed all checks. No deviations from the prereg were recorded and no files outside the experiment changed.
**Caveats.** There are zero strict pairs, so any analysis that needs strict pairs has no data. Because all relaxed pairs have unknown lineage, their pairing cannot be checked and may mix attempts that do not belong together.
~~~
