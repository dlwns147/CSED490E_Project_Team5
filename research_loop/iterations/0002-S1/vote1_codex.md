[OBS:STATE.yaml] Calibration passed; synthesis approval remains false after two rejections.
[OBS:experiment/prereg.md] E-0027 selects the strongest comparator on evaluation rows, but does not specify repeating comparator selection inside its bootstrap.
[INFER] Its exclusion bounds therefore need a selection-aware uncertainty procedure before they can close a policy class.
[OBS:experiment/prereg.md] The policy grid varies K while headroom is defined for fixed-K classes; the planted-signal check requires improvement without ensuring decision headroom.
[INFER] Freeze class-compatible grids and validate signal recovery on a synthetic population with analytically known attainable utility.
[INFER] Overall policy gains cannot establish within-problem selection information without separating stopping gains from answer-selection gains.
[OBS:experiment/prereg.md] The power gate permits interpreting underpowered cells; replace this with an explicit diagnostic-only boundary and a redesign requirement before confirmatory testing.
[INFER] Return to S1 to repair and re-register the design; preserve the existing lock and leave claims un-killed.

```vote
next: S1
focus: [C-0025, C-0029, C-0033, C-0034, C-0035]
reason: "Repair comparator-selection uncertainty, fixed-class estimands, signal-identification checks, and power handling before execution."
est_cost_gpu_h: 0
unresolved_fatal:
  - "Evaluation-selected comparator lacks a specified selection-aware uncertainty procedure."
  - "Policy grid varies K without reconciling fixed-K headroom estimands."
  - "Planted-signal acceptance requires utility improvement without guaranteed attainable headroom."
  - "Combined stopping and selection gains do not identify within-problem signal information."
  - "Underpowered cells remain eligible for inferential decisions without a clear diagnostic-only restriction."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: true
escalate_reason: "The twice-rejected synthesis was applied; unresolved design flaws warrant non-blocking PI visibility while S1 repairs proceed."
```