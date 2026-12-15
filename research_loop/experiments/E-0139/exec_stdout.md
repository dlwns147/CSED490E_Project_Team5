E-0139 ran on the stored E-0107 Euler bank (CPU only, 0 GPU-h). Details: experiments/E-0139/exec_report.md.
Engine issue: the one-item pre-run failed (rc 2) because the engine ran `timeout 900 cd ... && ...` (shell syntax error) with $EXP unset; I reran the one-item command by hand (rc 0).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0139/results
sanity_test_passed: true
infeasible: false
deviations:
  - "engine one-item pre-run failed (engine bug, rc 2); rerun by hand with absolute paths, rc 0"
  - "prereg has no predictions block; metrics.json groups are arms (ONE, RESTART, RG1, ...), contrasts (RESTART_minus_ONE, RG1_minus_RESTART) and all; sentinels +-1000 for kc_star with no crossing"
  - "all 10053 requests reconstructed (sha ok 100%), none charged conservatively; one try per attempt so earlier-try prefill = 0"
changed_files_outside_experiment: []
summary: "Non-overlap is 0.72% (0.65-0.82) of re-sent input; reminders hold 4.0% of non-overlap; RESTART-ONE +1.00 U (M0) becomes -0.25 U at ku=1,kc=0.025,h=1 and -4.21 at h=0.9; sanity 1-4 pass"
```

~~~brief
**What changed.** E-0139 (accounting sensitivity on the stored E-0107 Euler bank) showed that only 0.72% (95% CI 0.65-0.82%) of the re-sent input is non-overlap, about 1.45 of 201.1 thousand tokens per attempt.
**What was run.** A CPU replay of all 510 stored attempts (170 problems x 3 seeds, 10,053 requests). Each request's input was split into the part shared with the previous request's prompt plus completion (overlap) and the rest (non-overlap). ONE, RESTART and RG1 were re-priced under the declared cache-hit and price scenarios, with 10,000 problem-clustered bootstrap resamples.
**Result.** Reminder requests are 7.5% of requests but hold 4.0% (3.7-4.4%) of the non-overlap, against the prereg's expected ~9%. Each adds exactly 40 tokens. First requests hold 38.7% and other later requests 57.3%. RESTART minus ONE is +1.00 U with generated tokens only (CI -0.26 to 2.38). With input price 1 and cached price 0.025 it is -0.25 U (CI -1.57 to 1.15) at hit rate 1, -4.21 at 0.9 and -20.0 at 0.5. With input price 0.25 and cached price 0.01 at hit rate 0.9 it is -0.44 U. The break-even cached price for RESTART vs ONE (hit rate 1) is 0.019 (replicate median 0.021, 0.0016-0.057); 12.7% of replicates have no positive crossing. RG1 minus RESTART stays negative in every scenario, from -1.46 (generated only) to -8.96 U.
**Checks.** All four known-answer tests passed: 100% of requests reconstruct with matching hash and length, the planted 500-token break is recovered exactly, E-0136's +1.00, -1.46 and 35.97/32.89/25.63 are reproduced, and equal prices reduce to the full-prefill model. The engine's one-item pre-run failed because of an engine shell bug and was rerun by hand. The prereg has no predictions block, so group names are my own.
**Caveats.** Overlap is token-level, so block-level cache hits would be lower. The hit rate h is declared, not measured. Every attempt used one try, so there was no earlier-try prefill. No request failed reconstruction, so the upper-bound scenario equals the point estimate.
~~~
