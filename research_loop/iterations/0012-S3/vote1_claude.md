Every Euler-gap hypothesis from iteration 12 (C-0046, C-0047, C-0048, C-0060 and the others) is still reasoning or speculation. None has been measured, so moving to S4 (Solution) would need an exploration exception that nothing justifies yet.

The cheapest step that cuts the most uncertainty is an S1 diagnostic on stored rows only. It checks that the Euler seed 1–6 records are eligible (Euler is the Project Euler set of 170 problems, which is where the gap is). It reconciles recorded tokens against full charged cost. It then computes the two quantities that decide whether any method is worth building:

- **Partition ceiling:** the most a no-check gate (one that cannot verify answers) can gain using only information visible after the first attempt.
- **Held-out policy value:** what a gate whose rules are learned on some problems actually gains on others.

Both come with the minimum detectable effect (MDE), measured against the 2-point utility bar. Utility is U = 100·accuracy − 0.5·(thousands of tokens).

This must lock as one executable prereg with a fixed analysis and a known-answer power test, not a fifth open-ended S1. If the observable ceiling falls under 2 points, or the MDE exceeds it, we redirect cheaply before spending any GPU time.

```vote
next: S1
focus: [C-0057, C-0047, C-0048, C-0060]
reason: "None of the iteration-12 explanations for the Euler gap has been measured. So far we only know that buying a second attempt in hindsight gives 55.5% at 10.9k tokens, against a 51.5% single attempt at 10.5k. Next, run one locked, CPU-only diagnostic on stored rows. It checks that the records are eligible, reconciles token costs, and computes three things with their minimum detectable effect (MDE): the partition ceiling for features visible after the first attempt (C-0057), the held-out learned-gate value, and the selector contrast (C-0060). These numbers decide whether a no-check acquisition method can clear the 2-point utility bar at all."
est_cost_gpu_h: 0
unresolved_fatal: ["Partitioning first attempts by their (unknowable) correctness inflates the ceiling; it is allowed only as an offline diagnostic, never as a gate feature"]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: false
escalate_reason: ""
```