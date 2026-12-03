# Execution report — E-0048 Project Euler binary failure-partition diagnostic

**Summary.** Claude implemented the locked prereg in `poc/euler_failure_diagnostic.py`; a copy is in `experiments/E-0048/results/`. The inputs were frozen by hash (manifest), and every command ran through the logged gpu-server wrapper `tools/gpu-server_job.sh`, which writes `results/jobs.jsonl` and `results/jobs/*.log`. The registered known-answer checks ran before any real endpoint was computed.

**Most checks passed, but the rescue-interval calibration FAILED in the rare-failure configurations.** The prereg says "failed calibration stops threshold interpretation; do not retune within this registration". So the diagnostic stopped. **No real-data endpoint was computed.** The audit sample was not drawn, and no outcome was read.

## Known-answer results (`results/ka.json`)

| check | result |
|---|---|
| KA1, payoff-algebra enumeration | pass |
| KA2, max(0,E[D]) ≤ A ≤ H on 200 random panels | pass |
| KA4 cfg0, ceiling coverage (planted A = 0) | 0.964, pass |
| KA4 cfg1, ceiling coverage (planted A = 3) | 0.978, pass; detection of lower bound > 2: 0.966 |
| KA4 cfg2, ceiling coverage (planted A = 0) | 0.974, pass |
| KA4 cfg3, ceiling coverage (planted A = 3, q = 0.05) | 0.962, pass; detection 0.068 |
| KA6 rescue interval, q = 0.5, r = 0 / 0.2 | coverage 0.974 / 0.988, pass |
| **KA6 rescue interval, q = 0.05, r = 0 / 0.2** | **coverage 0.542 / 0.564, FAIL** (required ≥ 0.90) |

**Cause.** With a 5% failure rate and 170 clusters, many bootstrap replicates contain no failure-and-wrong first attempt. The registered rule counts those as unresolved, which counts as non-detection, so coverage collapses. KA3 (reproducing the historical ONE row) runs inside `run` and was not reached.

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0048/results
sanity_test_passed: false
deviations: []
changed_files_outside_experiment: ["poc/euler_failure_diagnostic.py", "tools/gpu-server_job.sh"]
summary: "Registered calibration failed: rescue-interval coverage 0.54-0.56 at failure rate 0.05; per the prereg the diagnostic stopped before any real endpoint was computed"
```

~~~brief
**What was run.** The instrument checks for the Euler failure diagnostic. The diagnostic asks whether a visibly failed first attempt marks the cases where a second attempt pays off. The checks ran on synthetic data only.
**Result.** The ceiling and algebra checks passed. The interval for the rescue-rate difference failed its calibration when failures are rare (5% of first attempts): coverage was about 55% where at least 90% is required.
**Checks.** As registered, the diagnostic stopped. No Euler result was computed or read. Inputs are frozen by hash, and every command is logged with time, return code and full output.
**Caveats.** The next step is an instrument repair: a rescue interval that stays valid when one group is rare, for example an exact or score interval within clusters. It will be registered as a new design rather than a retune of this one.
~~~
