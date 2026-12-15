Fix round 2 for E-0191 (final-channel proof extension), CPU only, 0 GPU-h. The joint-coverage percentiles were corrected to the 1.25th/98.75th, as the report already stated (the code had used 2.5/97.5), and known-answer test 9 checks the levels. Over all 32 label assignments on development: phase minus frontier [-4.21, +4.09] pp, phase minus random [0.00, +6.27] pp. The frontier upper bound of 4.09 pp is below the 4.93 pp MDE, so the registered gate still stops: held-out sealed, registered bounds null (HOLD). Details: experiments/E-0191/exec_report.md, section 'Fix round 2'.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0191/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "held-out comparison not run; registered size gate stopped (worst_rival_valid_gain_lcb_pp and worst_rival_valid_gain_ucb_pp null, per_unit dev rows only)", registered: "140 dev + 140 held-out with stop at a justified upper bound if plausible gain < MDE", ran: "dev 140; frontier dev UCB 4.09 pp (1.25/98.75 percentiles, extreme over all 32 label assignments) < held-out MDE 4.93 pp -> stop, held-out sealed", affects_decision: false}
  - {what: "extension charge interpretation", registered: "B = charge for extension, same token accounting as E-0163", ran: "primary = streamed stop at 32k unless F (no re-sent prefix); resend-charged variant reported beside it", affects_decision: false}
  - {what: "simultaneous bounds method and blind auditor", registered: "simultaneous 95% across rivals; blind audit of changed submissions", ran: "Bonferroni percentile bootstrap at 1.25/98.75 (4000 draws), extreme over all 2^5 label assignments; blind Claude subagent labels used as sensitivity only", affects_decision: false}
changed_files_outside_experiment: []
summary: "Fix 2: percentiles corrected to 1.25/98.75; dev phase-frontier [-4.21,+4.09] pp, phase-random [0.00,+6.27] pp over all 32 label assignments; gate still stops (4.09 < MDE 4.93); held-out sealed (HOLD)."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** The joint 95% ranges are now computed at the percentile levels the report stated (1.25th and 98.75th). The ranges widen slightly, and the size gate still stops before the held-out half.
**What was run.** CPU only, on the same 140 development problems and the same 32 labellings of the 5 ungraded proofs, with 4,000 problem-bootstrap draws each. A new known-answer test checks the percentile levels.
**Result.** Phase rule minus best uninterrupted mixture at equal tokens: from -4.21 to +4.09 percentage points (point +0.2 to +0.9). Phase rule minus random extension: from 0.00 to +6.27 points (point +2.8). The largest plausible gain over the frontier (4.09 points) is below the 4.93-point minimum detectable effect, so the held-out half stays unopened and the registered bounds stay unmeasured (hold).
**Checks.** All 9 known-answer tests pass, and the smoke precheck passes. Deviations are unchanged.
**Caveats.** The gain rests on 4 extended drafts. The bounds changed only through the corrected percentile level.
~~~
