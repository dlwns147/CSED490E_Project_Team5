The synthesis wasn't locked: the checker rejected it twice, and the apply log says no prereg block was registered. That makes S7 invalid. The prereg's content (the validated matched-shortness test) has broad agreement, so the cheapest next step is another S1 that fixes the rejected points and gets a short prereg locked.

1. The apply log says "NOT LOCKED: prereg … rejected twice", so there is no locked prereg on an active experiment and S7 fails its guard.
2. Both candidates and both reviews agree that the first diagnostic is a 0-GPU-hour termination-matched shorter-attempt test on the stored MathConstruct OWN-EF attempts (C-0073 against C-0071's premise, with C-0075 label audit). Only the registration failed, not the idea.
3. Several unknowns can be settled in minutes and should be resolved inside S1 before the prereg is locked:
   - a field census of the stored rows (C-0080);
   - which model generated the OWN-EF rows (20b or 120b), read from the recipe metadata;
   - a count of identical normalized answers, to see whether majority vote means anything on MathConstruct.
4. This thread and main have now spent many S1 iterations with no real-data measurement. The next S1 should be narrow: the matched endpoint only, with the census deferred. I'm raising this with the PI.
5. C-0074 is already parked. Nothing is killed: no prediction has been tested.

```vote
next: S1
focus: [C-0073, C-0075, C-0080, C-0071]
reason: "Re-register, narrowly, the zero-GPU test of whether the shorter-attempt signal on MathConstruct (0.66 within pairs, C-0054) survives once attempts are matched on how they terminated (C-0073), with a label audit (C-0075) and a stored-row field census (C-0080), because last iteration's preregistration was rejected twice and never locked, so execution is blocked."
est_cost_gpu_h: 0
unresolved_fatal:
  - "No locked preregistration exists for the matched shorter-attempt test, so execution (S7) is blocked."
  - "C-0078: no power calculation for any training endpoint that includes variability between independent training runs exists yet."
  - "It is unknown whether stored MathConstruct rows contain exact finish reasons, truncation status and non-missing token counts (C-0080); if not, the matched test is infeasible rather than negative."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "Thread T01 (label-free RL) has a preregistration that the checker rejected twice and that was never locked, and the project has spent many diagnose iterations without a real measurement. Please check whether the narrow matched shorter-attempt preregistration can be approved as is, or say which specific checker objections must be fixed."
```