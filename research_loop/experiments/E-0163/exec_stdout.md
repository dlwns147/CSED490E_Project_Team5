The four Slurm shard reruns of E-0163 were recorded rc 1 only because of a wrapper bug (cleanup in poc/slurm/job.sh ended with a bare exit; fixed as F19). Their logs show 56/56 units and lane exit 0, the merged data has n = 280 with none missing (results/logs/rc_correction.txt). I appended four correction rows (rc 0, correction_of_rc 1) to results/jobs.jsonl, kept the original rows and their GPU-h, and did not rerun any shard. The known-answer tests were rerun and pass 6 of 6; the results are unchanged.

```exec-report
status: done
gpu_h_used: 15.65
results_dir: experiments/E-0163/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "evaluation size 280 (cap-limited); 7-point precision not reachable", registered: "lock size after dry run", ran: "280 problems, diagnostic table", affects_decision: false}
  - {what: "first Slurm shards failed and were rerun; rc 1 of the reruns corrected to 0 (job.sh F19 wrapper bug)", registered: "shards on gpu-server then Slurm", ran: "correction rows appended, originals kept", affects_decision: false}
  - {what: "recorded GPU-h 24.34 includes queue wait; lane-measured 15.65 against the 16 cap", registered: "16 GPU-h cap", ran: "15.65 lane-measured", affects_decision: false}
changed_files_outside_experiment: []
summary: "rc 1 of shards 1-4 was the job.sh cleanup bug; correction rows added, no rerun, numbers unchanged; human-calibrated metrics on HOLD."
```

~~~brief
**What changed.** The crash flag on E-0163 was a recording error: four shard jobs finished correctly but were logged as failed because of a bug in the job wrapper script.
**What was run.** No GPU work. I checked the logs and merged data, appended correction rows, reran the known-answer tests and the precheck.
**Result.** Unchanged: refinement 0.475 at 31.4k charged tokens against 0.533 for the matched uninterrupted baseline (judge only, minus 5.8 points).
**Checks.** All four logs show 56 of 56 units and a clean lane exit; the merged analysis has 280 of 280 problems. Known-answer tests 6 of 6 pass.
**Caveats.** Human labels are still pending, so the registered human-calibrated bounds stay on hold. Original GPU-hour records are kept, so the recorded total still includes the failed and queued time.
~~~
