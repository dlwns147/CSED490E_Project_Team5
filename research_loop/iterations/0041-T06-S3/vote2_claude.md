Both votes agree on the open problems for C-0101 (label-free Qwen3-8B efficiency training) and C-0103 (accuracy loss on unseen families). The open problems are the reward screen's power, the accuracy-noninferiority margin, and tool/generation semantics. They also agree that no GPU work is needed yet. They disagree only on the next step.

An adversarial pass (S5) would mostly restate those gaps, because each one is a design-level gap. Only a design stage can close them: it computes the detectable effect (MDE ≈ 2.80·s_D/√n) against the plausible +0.27 percentage-point accuracy effect, fixes the margins, and pins tool access and generation settings. If the screen is underpowered, we redesign it rather than run it.

The queue has room (20 slots). Three experiments are running, none of them in this thread, so a cheap, powered screen designed now can start without waiting. Voter 1 is right that the historical covariance values (0.0103, 0.0054) are attributed reports whose artifacts are absent. I will have the design stage either re-measure them or mark them unverified. I keep S1 and do not move to S5, because S5 can come after the design exists and has something concrete to attack.

```vote
next: S1
focus: [C-0101, C-0103]
reason: "Design the cheap reward and capability screen for label-free Qwen3-8B efficiency training (C-0101) and the unseen-family accuracy-loss check (C-0103), with the detectable effect, noninferiority margin and tool/generation settings fixed before any run, since these gaps are design-level and an adversarial pass would only restate them."
est_cost_gpu_h: 0
unresolved_fatal:
  - "Reward-screen power is not computed: the detectable effect versus the plausible +0.27 percentage-point accuracy effect is unknown."
  - "The noninferiority margin for 'stable accuracy' is not fixed."
  - "Tool access and generation semantics for a reproducible fresh-model comparison are unresolved."
  - "The historical covariance values (0.0103, 0.0054) are attributed reports whose artifacts are absent from the bundle."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```