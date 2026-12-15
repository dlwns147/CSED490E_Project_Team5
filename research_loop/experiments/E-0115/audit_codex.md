E-0115 (restarting an attempt at an unsubmitted-message boundary) passes this repair audit as a retrospective pilot. The exponent-format grading discrepancy is corrected in a separately reported sensitivity analysis, and the stored results support the reported changes. The message-2 result remains **imprecise/HOLD**, not evidence of superiority. [OBS:experiment/results/gradefix/analysis.json] [INFER]

The correction applies consistently to full attempts and stopped-message answers before policy evaluation. Both reruns have successful job records and matching logs in the original experiment’s `results/jobs/` directory. The repair leaves answer selection and token charging unchanged. [OBS:experiment/code/e0115_restartk.py:118] [OBS:experiment/results/jobs.jsonl]

Across 170 Euler problems and three seeds, corrected RESTART accuracy is 54.12%, versus 54.71% for message-2 restarting. Message-2 restarting uses 0.81 thousand more generated tokens per problem; its utility difference remains +0.18, with a 95% confidence interval of [−0.47, +0.92]. Message-1 restarting’s corrected utility difference is −5.33 [−6.91, −3.88]. These agree with the repair report and rerun logs. [OBS:experiment/results/gradefix/analysis.json] [OBS:experiment/results/logs_txt/full_fix1.txt]

The affected problem’s stored message-1 contrast changes from +16.666667 accuracy points to zero, while its token difference stays unchanged. The corresponding utility values satisfy the registered accounting formula; message-2 contrasts remain zero for that problem. This is a consistency check of stored arithmetic, not an independent experimental rerun. [OBS:experiment/results/per_problem_contrasts.csv:108] [OBS:experiment/results/gradefix/per_problem_contrasts.csv:108]

```verdict
pass: true
blocking: []
nonblocking:
  - "The registered-grader tables and figures retain a known numerical-equivalence false negative. Explicitly label their grader convention in figure captions and present corrected accuracy alongside them, so readers do not mistake those values for corrected mathematical accuracy. [OBS:experiment/exec_report.md] [OBS:experiment/results/figures.yaml]"
  - "The descriptive conditional-logit fit returns coefficients without optimizer convergence diagnostics and uses NaN-skipping bootstrap percentiles. Record convergence and finite-fit denominators before interpreting that regression substantively. [OBS:experiment/code/e0115_restartk.py:346]"
  - "The utility figure places paired-difference intervals on an absolute-utility scale. Its caption explains the construction, but plotting utility differences directly would prevent confusion with marginal confidence intervals. [OBS:experiment/code/e0115_figs.py:9]"
  - "The generated overview still says 'not run yet' despite containing completed results. Regenerate its status and include the grading sensitivity. [OBS:experiment/poc.md:3]"
prereg_deviations:
  - "The repair adds an exponent-format grading sensitivity while retaining the registered grader as primary; corrected results are stored separately. [OBS:experiment/exec_report.md]"
  - "The conditional-logit bootstrap uses 1000 resamples instead of the registered 20000. [OBS:experiment/code/e0115_restartk.py]"
  - "Token accounting excludes failed requests and earlier-try generated tokens; stored sanity checks report neither case in this bank, so this deviation does not alter the reported comparison. [OBS:experiment/results/gradefix/analysis.json]"
  - "The fresh-bank power projection assumes the same 170 problems, three seeds and observed variance rather than specifying a separately sized confirmation. The result supports HOLD only. [OBS:experiment/results/mde.json]"
```