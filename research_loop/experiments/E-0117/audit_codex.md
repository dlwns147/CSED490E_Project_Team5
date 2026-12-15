E-0117 (printed-integer fallback on stored Euler attempts) passes this re-audit for its bank-specific negative conclusion. The previous blocking error is fixed: shuffled candidates now come from another problem with the same seed, and missing donors preserve the text fallback. [OBS:experiment/code/e0117_printfb.py:140-154] The repair run’s retained log matches the reported unchanged results. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0117/results/jobs/20261204-020403_664bb7_full_fix1.log]

Across 170 problems and three seeds, the baseline and printed-fallback arms both achieve 50.98% accuracy at 10.298 thousand generated tokens per attempt; their utility difference remains 0.00, below the registered +0.25 kill threshold. The corrected shuffled comparison also remains 0.00. [OBS:experiment/results/analysis.json] This supports stopping this frozen reader on this bank, without resolving whether broader printed-answer recovery works. [INFER]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The planted synthetic-bank test remains absent, as acknowledged in experiment/exec_report.md, Checks (d). Zero observed rescues do not substitute for testing known rescues and harms. The sanity_test_passed flag should describe the format fixtures only; add the planted test before reusing the pipeline."
  - "experiment/code/e0117_printfb.py:138-139 reports a fresh-bank minimum detectable effect of zero from the observed zero variance. That value does not establish prospective power. Restrict the conclusion to the stored bank and use a nondegenerate power model for any fresh study."
  - "experiment/code/e0117_printfb.py:84-89 and 113-129 still lack fully numeric-equivalence-corrected baseline arms. The prior audit found the known submitted-answer discrepancy cancels in these reader contrasts; absolute corrected accuracies remain unverified."
  - "experiment/code/e0117_printfb.py:158-171 retains attempt-2 text fallback ahead of attempt-1 printed fallback, contrary to the preregistered restart priority. The prior audit found this immaterial to the current negative result; implement the registered priority before reuse."
  - "experiment/results/adjudication_sample.json lacks item-level contextual rationales. The report's explanation that printed candidates are intermediate computations is stronger than the retained adjudication evidence. Preserve contextual records or qualify that explanation."
  - "Numerical input-token and active-parameter-token accounting, the hit-rate interval, and requested finish-reason and failure-kind strata remain absent. Shared trajectories preserve the primary reader contrast, but unchanged costs by construction should be distinguished from tabulated costs."
  - "The repair job and its successful log were verified at the original experiment path, although the repair log is absent from the supplied snapshot. Retain that log with the portable audit artifacts."
  - "experiment/figures/prediction-2.svg:358 labels the shuffled aggregate as n=1 because metrics.json stores one aggregate value. Clarify that this represents 1,000 draws over the same bank, rather than one experimental observation. The displayed mean and threshold verdict agree with the analysis."
prereg_deviations:
  - "The original same-problem shuffle donor error was repaired, and the corrected analysis was rerun."
  - "The planted synthetic-bank recovery test was omitted."
  - "The restart reader retains a different fallback priority."
  - "Numeric-equivalence-corrected results were not produced for all arms."
  - "No reader hits existed for adjudication; the retained miss sample covers candidate-bearing misses."
  - "Numerical input-token and active-parameter-token accounting, the hit-rate interval, and requested trace strata were omitted."
  - "The scientific-notation fixture required a regex repair before the original full run."
  - "The main executor session performed the runs."
```
