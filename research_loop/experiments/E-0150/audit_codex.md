The re-audit passes for E-0150, the reminder-based stopping replay on 119 held-out Project Euler problems with three stored seeds per problem. The executor now grades the outputs from the replay states each policy used and documents the specification review. Both paired 95% upper bounds remain below the preregistered gain of 2 percentage points, so both thresholds for dropping the rule are met. This conclusion is conditional on stored capped replays matching direct capped runs. [OBS:experiment/results/audit_actual_outputs.json] [OBS:experiment/exec_stdout.md] [OBS:experiment/results/analysis.json] [OBS:experiment/prereg.md]

| Comparison at 10,461 mean generated tokens per attempt | Rule minus comparator | Paired 95% interval |
|---|---:|---:|
| Random stopping at the same checkpoint | −0.33 percentage points | −1.20 to +0.39 |
| Best matched-cost mixture of baselines chosen on development problems | −0.39 percentage points | −1.33 to +0.36 |

The rule achieved 48.18% accuracy, and matched random stopping achieved 48.51%. The frontier comparison remained negative after charging input tokens. The original labels and the scientific-notation correction give the same registered decisions. The stored development results show that the power gate and both known-answer tests passed. [OBS:experiment/results/analysis.json] [OBS:experiment/results/metrics_round0.json] [OBS:experiment/results/metrics.json] [OBS:experiment/results/analysis_dev.json]

The previous blocker is resolved. For problem `pe980`, seed 153, the audit records the partial output at the 8,000-token cap separately from the correct boxed answer submitted at 8,215 tokens. The 38,000-token comparison includes all three lost-correct attempts, with the submitted answers and the aborted outcomes recorded separately. The executor documented its answer-format review, and the stored solutions-file provenance corroborates the gold answers in those cases. The corrected audit job has a matching successful job record and source log. [OBS:experiment/results/audit_actual_outputs.json:2352] [OBS:experiment/results/audit_actual_outputs.json:2996] [OBS:experiment/results/audit_specifications.json] [OBS:host/rloop/experiments/E-0107/results/gold_provenance.json] [OBS:experiment/exec_stdout.md] [OBS:experiment/results/jobs.jsonl]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The disagreement script marks rule cancellations using the lost-correct list and constructs random-stopping disagreements only when the random policy cancels. The report therefore overstates how literally it reconstructs every policy output. The exhaustive capped and full-state regrade plus the explicit review of all three lost-correct attempts cover the outcomes used by the decision. Future reports should construct both random outcomes and record cancellations from the actual rule mask. [OBS:experiment/code/e0150_audit2.py:40] [OBS:experiment/code/e0150_audit2.py:71]"
  - "The specification artifact retains full statements, gold answers and keyword flags. The executor's report supplies the format judgments in aggregate. A per-problem judgment would make that review easier to trace. [OBS:experiment/code/e0150_audit2.py:80] [OBS:experiment/exec_stdout.md]"
  - "The measured replay and corrected audit have matching CPU job records and source logs. The job records lack input fingerprints, and the reported smoke run lacks a matching record. [OBS:experiment/results/jobs.jsonl] [OBS:previous_audit.md]"
prereg_deviations:
  - "The executor sampled up to 20 disagreements per comparator and regraded every evaluation attempt at all five caps. The preregistration specified one random sample of 20 additional disagreements plus all lost-correct cases. [OBS:experiment/prereg.md:45] [OBS:experiment/code/e0150_audit2.py:62]"
  - "The executor accepted one full-run answer with an explicit plus sign in its scientific-notation exponent. The strict-label sensitivity gives the same decision on every registered threshold. [OBS:experiment/results/label_overrides.json] [OBS:experiment/results/metrics_round0.json] [OBS:experiment/results/metrics.json]"
  - "The executor specified a SHA-256 rank split, required both reminder groups to be present, and searched abort probabilities in steps of 0.05. The earlier execution also used a 30-problem smoke run in place of the registered one-problem check and added a descriptive confidence comparator using log probabilities outside the locked input list. [OBS:experiment/exec_stdout.md] [OBS:previous_audit.md]"
```