The registration has failed again. Thread T03 owns C-0053, the hypothesis that wrong attempts come partly from a hidden "confident shortcut" mode, which makes them use fewer tool calls and sound more confident. Its S1 design for this iteration was rejected twice by the faithfulness checker, so no prereg was locked and nothing was queued. This has now happened in several iterations: 26, 31, 32 and 36. Repeating S1 a fifth time is unlikely to give a different result.

The deeper problem is theoretical, not a matter of wording. The latest C-0053 note says the planned pilot measures mean paired contrasts. Those identify only products of the shortcut loadings with the mode imbalance (α·d, β·d), not the loadings themselves. So the covariance falsifier still needs lower bounds that the panel cannot supply [OBS:knowledge/claims.jsonl C-0053]. The synthesis also says heterogeneity is not identified with one discordant pair per problem [OBS:current/synthesis.md §1]. A prereg built on a hypothesis that cannot be identified will keep failing review.

The cheapest step is S3. In it, C-0053 should be either:
- restated as an identifiable, quantitative claim (for example, directly on the sign of α·d and β·d, with a stated MDE), or
- marked as needing a repeated-attempt design.

S3 costs no GPU and decides whether this thread deserves an experiment slot at all. Priority stays low, because T01, T02 and T04 hold the running experiments (E-0050, E-0051, E-0052) and this thread's question changes little else. A human has already been flagged about the repeated registration failures, so I am not escalating again.

```vote
next: S3
focus: [C-0053, C-0093, C-0090]
reason: "The confident-shortcut hypothesis C-0053 (wrong attempts use fewer tool calls and sound more confident) has failed preregistration several times because the planned paired pilot can only measure loading-times-imbalance products, not the hypothesis itself; restate it as an identifiable, quantitative prediction (or decide it needs repeated attempts per problem) before designing any more experiments."
est_cost_gpu_h: 0
unresolved_fatal: ["C-0053 latent-mode loadings and mode-overlap terms are not identified by a two-attempt paired panel, so its covariance falsifier cannot be tested as designed", "Prereg for T03 rejected twice by the faithfulness checker in iteration 36; nothing locked"]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: low
escalate: false
escalate_reason: ""
```