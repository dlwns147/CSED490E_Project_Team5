Reasoning:
- S3 for C-0070 (label-free reinforcement learning, Part B) produced eight hypotheses, C-0071 through C-0078. None has been tested, so S4 is blocked. I see no case for an exploration exception.
- The cheapest way to discriminate among them is a frozen census of stored attempts. It needs 0 new GPU-hours and separates the main candidates:
  - C-0073: length signal disappears once termination state is matched.
  - C-0075: label, execution or token-accounting artifacts explain the signal.
  - C-0076: malformed answers that agree with each other still earn reward.
  - C-0077: the problem pool sits too close to 0 or 1 correctness to give signal.
  - C-0072: frequent wrong answers get reinforced; this census can only check how often problems have a wrong-mode majority.
- If the length signal goes away once termination is matched, the reward behind C-0071 (reward transfer to training) loses its basis before any GPU time is spent. That makes this the step with the most information per unit cost. It is S1 inside this thread, and the census needs its own locked preregistration before it runs.
- Gradient alignment (C-0071, C-0074) and training power (C-0078) need training runs, so they wait. The census should still record the stored-row standard deviation needed later for the minimum-detectable-effect (MDE) calculation.
- I don't see a reason to split: one census covers all of these. Priority stays high, because a negative termination result would cut most of Part B cheaply.

```vote
next: S1
focus: [C-0073, C-0075, C-0077, C-0076, C-0072, C-0071]
reason: "Run a zero-GPU census of stored attempts. It checks four things: whether the shorter-attempt signal (0.66 within pairs on MathConstruct) survives once finish reason and truncation are matched (C-0073); whether label or token-accounting artifacts explain it (C-0075); whether difficulty extremes leave too little signal (C-0077); and whether malformed or wrong-majority answers would be rewarded (C-0076, C-0072). This should happen before any training spend on the reward-transfer hypothesis (C-0071)."
est_cost_gpu_h: 0
unresolved_fatal: ["C-0078: no endpoint-specific power calculation that includes variability across independent training runs exists yet, so no training efficacy run can be preregistered", "Required termination and execution fields for MathConstruct stored rows may be missing (reviews report absent tool outputs), which would make the C-0073 test infeasible rather than negative"]
kill: []
park: [C-0074]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```