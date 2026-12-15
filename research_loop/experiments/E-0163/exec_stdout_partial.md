Continuing the interrupted E-0163 run: nothing was redone or resubmitted. Shard0 runs on gpu-server (GPU 7); shards 1 to 4 are Slurm jobs 1724609 to 1724612 (pending). All five are recorded in results/jobs/submitted.jsonl.

```exec-report
status: running
gpu_h_used: 0.87
results_dir: experiments/E-0163/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "evaluation size limited by the 16 GPU-h cap (280 problems); registered 7-point precision not reachable", registered: "lock size after dry run; omit efficacy-scale expansion if precision exceeds 7 pp", ran: "280 problems, diagnostic table", affects_decision: false}
changed_files_outside_experiment: []
summary: "Smoke and dry passed; 5 shards x 56 problems submitted and running or pending; merge, analysis and report follow when they end."
```

~~~brief
**What changed.** Nothing new since the last call: the five evaluation shards of E-0163 are running or waiting for a GPU.
**What was run.** The smoke and dry run (10 problems) passed earlier; the 280 held-out proof problems are split into five shards of 56.
**Result.** None yet.
**Checks.** Known-answer tests 6 of 6 and smoke passed.
**Caveats.** Evaluation size is limited by the 16 GPU-hour cap, so the 7-point precision target is not reachable. Efficacy stays on hold until human labels exist.
~~~
