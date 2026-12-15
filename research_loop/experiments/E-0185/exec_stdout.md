E-0185 (live fixed-budget closure on Project Euler) was sent back because three Slurm shard jobs are recorded with exit code 1. The cause is the `poc/slurm/job.sh` wrapper, not the experiment: its EXIT-trap `cleanup()` ended with a bare `exit`, so the job's status was the last cleanup command's, not the lane's (fixed by the PI as F19: the job now exits with the lane's code). Each affected shard's lane exited 0 with all 240 keys complete and reconciled. Nothing was rerun on a GPU and every result number is unchanged.

## Verification (`results/logs/rc_correction.txt`)
| job | executor | recorded rc | log line | rows / reconciled / unresolved | rows file |
|---|---|---|---|---|---|
| 20261205-081525_02848c_shard_0 | Slurm | 1 | lane exit 0 (01:02:27 UTC) | 240 / 240 / 0 | raw/full_shard0of4/rows.jsonl: 240 rows, 240 reconciled |
| 20261205-081525_8d101e_shard_2 | Slurm | 1 | lane exit 0 (00:14:12 UTC) | 240 / 240 / 0 | raw/full_shard2of4/rows.jsonl: 240 rows, 240 reconciled |
| 20261205-081525_f8a234_shard_3 | Slurm | 1 | lane exit 0 (00:18:00 UTC) | 240 / 240 / 0 | raw/full_shard3of4/rows.jsonl: 240 rows, 240 reconciled |
Across all four shards `analysis.json` integrity: 960 scheduled keys, 960 present, 0 incomplete, 160 paired problems. The gpu-server shard (shard 1) was recorded with rc 0.

## Correction rows
One row per affected job was appended to `results/jobs.jsonl` (same `name`, rc 0, secs 0, gpu_h 0, `correction_of_rc: 1`, a note citing F19 and `results/logs/rc_correction.txt`). The original rows were not edited or deleted. `poc/slurm/job.sh` was not touched.

## Checks
Known-answer fixtures rerun through the job command (`sanity_rerun`, CPU): 7 of 7 pass (same results as before). Precheck: OK. Results (`results/analysis.json`, `metrics.json`, `per_unit.jsonl`) are unchanged: incomplete_or_unreconciled_keys = 0 for both seeds; accuracy, gross billed tokens and paired savings as in the previous report (one 27.5%, close4000 16.9%, close8000 25.0% accuracy; 162.9k, 26.2k, 66.7k gross billed tokens per problem). GPU-hours are unchanged (correction rows add 0).

```exec-report
status: done
gpu_h_used: 3.91
results_dir: experiments/E-0185/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "arms as separate live sessions with the same seed", registered: "static-closure policies versus one unforced attempt with paired seeds", ran: "each problem-seed-arm key is its own session, so trajectories can diverge before a trigger (prefix variation named in the prereg)", affects_decision: false}
  - {what: "cached-token accounting rule", registered: "reconcile every request", ran: "absent prompt-token details counted as zero cached tokens after the smoke flagged one cold-cache request", affects_decision: false}
changed_files_outside_experiment: []
summary: "Three Slurm shard rc 1 values were a job.sh cleanup-trap artifact (F19); lanes exited 0 with 240/240 reconciled keys each; correction rows appended, no rerun, numbers unchanged."
```

~~~brief
**What changed.** The three Slurm shard jobs of E-0185 that were recorded as failed (exit code 1) are corrected to success in the job records; no experiment number changed.
**What was run.** No GPU work. I checked each affected shard's log and its rows file, appended one correction row per job, and reran the known-answer tests on a CPU node.
**Result.** Each of the three shards ended its lane with exit 0 and has 240 of 240 keys complete and reconciled; across all four shards 960 of 960 keys are complete, as before.
**Checks.** Known-answer tests 7 of 7 pass; precheck OK; original job rows untouched.
**Caveats.** The cause is the job wrapper's cleanup step ending with a bare exit (already fixed by the PI as F19). Recorded GPU-hours still include Slurm queue time; real lane time was about 3.9 GPU-hours.
~~~
