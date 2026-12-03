Vote: go to S8 (Analyze). E-0048, the Project Euler failure-partition diagnostic, passed its audit, but only as a stopped, infeasible run. It never reached real data.

- **Why it stopped.** The rescue-rate interval passed calibration when half of first attempts fail. It failed at a 5% failure rate: about 42% of the 500 synthetic panels could not form the interval, because some bootstrap replicates had no failed-and-wrong first attempt. Overall coverage was 0.54–0.56, below the 0.90 the prereg (locked analysis plan) required. Among panels that did form it, coverage was 0.95–0.96, so the problem is rare groups, not intervals that are too narrow.
- **Why S8.** The audit passed, which satisfies the S8 guard. S8 is the cheapest correct next step: write down that the four focus claims are untested (infeasible, not falsified) and pin down the redesign. That means an interval that stays defined when a group is rare, plus the analysis-path fixes the auditor listed.
- **Why not straight to a new prereg.** Redesigning before recording the infeasible outcome would skip that step and risk reading the stop as evidence against the hypotheses.
- **Claims.** None should be killed or parked, because the experiment produced no scientific evidence either way.
- **Other thread.** T01 (Part B, reinforcement learning with a label-free reward) is not affected.

```vote
next: S8
focus: [C-0047, C-0048, C-0057, C-0059]
reason: "E-0048 (the Project Euler failure-partition diagnostic) passed audit as infeasible: its rescue-rate interval could not be formed in about 42% of synthetic panels when only 5% of first attempts fail, so no real data was analysed; S8 should record the focus claims as untested and specify an interval that stays defined for rare groups before any new preregistration."
est_cost_gpu_h: 0
unresolved_fatal: ["The rescue-rate bootstrap interval is undefined in about 42% of panels at a 5% failure rate, so any redesign needs an interval that stays defined when a group is rare."]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```