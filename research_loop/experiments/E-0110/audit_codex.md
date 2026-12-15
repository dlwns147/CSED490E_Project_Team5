E-0110 (the fresh MathConstruct reader comparison) still fails re-audit because one previous blocker remains: the generated summary and figure mark an unresolved prediction as met. The comparator correction and withdrawal of the validated-accuracy interpretation resolve the other two blockers. No new generation or redesign is needed. [OBS:experiment/results/metrics.json] [OBS:experiment/exec_report.md:43] [OBS:experiment/poc.md:23] [INFER]

The corrected shortest-of-three comparator now matches the stored repair results: 74.6% benchmark accuracy, 15.64 thousand generated tokens per problem, and utility 66.8 across 276 instances and three generation seeds. Conditional cancellation is separately identified. These remain benchmark-label summaries, not independently validated mathematical accuracy. [OBS:experiment/results/fix1_comparators_partition.json] [OBS:experiment/exec_report.md:73]

**Remaining blocking finding.** C-0134 (distinct valid constructions explain rare agreement) is explicitly unresolved in the report, but `experiment/poc.md:23` still says “met,” and `experiment/figures/prediction-3.svg:21` displays “prediction met.” The separate status note does not correct these displayed conclusions. Update the summary and figure to say “threshold met; claim unresolved,” and ensure regeneration preserves that distinction. This changes the prediction verdict, not the measured stop rate. [OBS:experiment/exec_report.md:45] [OBS:experiment/results/C-0134_status.md] [OBS:experiment/poc.md:23] [OBS:experiment/figures/prediction-3.svg:21] [INFER]

```verdict
pass: false
redesign: false
redesign_reason: ""
blocking:
  - "C-0134 (distinct valid constructions explain rare agreement) remains incorrectly marked met in experiment/poc.md:23 and experiment/figures/prediction-3.svg:21, although experiment/exec_report.md:45 correctly leaves construction validity unresolved. Replace both verdicts with 'threshold met; claim unresolved' and preserve that distinction during regeneration. This changes the displayed prediction conclusion, not the measured stop rate; no new generation is required."
nonblocking:
  - "The corrected comparator values in experiment/results/metrics.json and the main report match experiment/results/fix1_comparators_partition.json. However, experiment/code/e0110_analyze.py:307-311 still writes the obsolete short1@4 representation. Update the result-writing path so rerunning analysis preserves the accepted correction."
  - "The explicit benchmark-label limitation resolves the earlier validated-accuracy blocker, but experiment/exec_report.md:34 retains the stronger specification-consistency assertion, and line 87 incorrectly attributes the gain only to fewer false agreements. Remove those stale statements and retain the recorded fallback-selection explanation."
  - "The known-answer-test history remains misstated at experiment/exec_report.md:51: the stored first zero-exit test log records a failed planted pair before the canonicalizer repair. Document the sequence and make a failed test return nonzero status."
  - "The earlier finite-panel inference caveat remains: distinguish the merge census identification interval from the binomial interval and acknowledge overlapping pair dependence before generalizing reader soundness."
  - "The minimum detectable effect was calculated after generation, and the label-free loader reads correctness fields before removing them. Correct the timing and label-isolation descriptions; the previous audit identified no correctness dependence in agreement calculation."
  - "The repair computation has a matching job record. The supplied records do not independently establish that no files outside the experiment were modified."
prereg_deviations:
  - "Generation used three seeds instead of four, with omission determined from observed full-seed runtime rather than solely the preregistered dry-run projection."
  - "Generation used Slurm RTXPro6000 instead of gpu-server."
  - "Canonical serialization changed to rational-tag normalization after the original planted-pair test failed."
  - "The comparator uses three candidates instead of four; authoritative metrics now separate full generation charging from conditional cancellation."
  - "The main executor session completed analysis and adjudication after the original executor stopped."
  - "Residual pairs were sampled for joint parsability without establishing construction validity; the report therefore leaves C-0134 unresolved."
```