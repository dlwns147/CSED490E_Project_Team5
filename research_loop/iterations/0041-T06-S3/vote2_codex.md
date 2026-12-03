I reviewed the synthesis and ledger for C-0101 (label-free Qwen3-8B efficiency training) and C-0103 (efficiency learning that harms unseen-family accuracy); neither has established fresh training benefits. [OBS:current/synthesis.md] [OBS:knowledge/claims.jsonl]
I favor S1 because the synthesis already identifies concrete adversarial objections, while capability, generation semantics, and endpoint-specific power remain unresolved. [OBS:current/synthesis.md] [INFER]
The S5 argument correctly identifies blockers, but a bounded diagnostic design can address those blockers directly without authorizing an underpowered training comparison. [INFER]
First specify the capability and throughput screen; require justified effect margins and detectable effects before admitting discriminating reward or matched-update experiments. [INFER]
Keep rollout associations separate from evidence that training preserves accuracy on unseen families, and preserve finish-only and shuffled-reward controls. [INFER]

```vote
next: S1
focus: [C-0101, C-0103]
reason: "Design a bounded capability and throughput screen for C-0101 (label-free Qwen3-8B efficiency training), then resolve power and evaluation requirements for C-0103 (training-family gains accompanied by unseen-family accuracy loss); the synthesis has already identified the objections that this diagnostic design must address."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The discriminating reward and matched-update comparisons lack validated endpoint-specific detectable effects, meaningful-effect margins, and an accuracy-noninferiority margin."
  - "Tool access, generation and finalization semantics, and complete cost accounting remain unspecified for the fresh-model comparison."
  - "Historical covariance reports lack independently inspected supporting artifacts in the supplied bundle and cannot certify fresh-design power."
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