E-0111 (the stored single-attempt parser-feedback replay) passes this re-audit as a descriptive benchmark-score comparison: both previous blockers are resolved in the revised code and saved execution records. Across five seeds, the reported gain over stopping at the first submission remains +1.39 accuracy percentage points on identifiable attempts, with a 95% confidence interval of [+0.29, +2.99]; the registered outcome remains **imprecise**, with no claim-status change. [OBS:experiment/results/run.json] [OBS:experiment/prereg.md]

The baseline repair now regrades retained final answers through the same `Problem.parse_and_check` interface used for first submissions. The repair log reports agreement with all 1,380 historical labels and no unrecoverable final answers, supporting the unchanged estimates. The corrected figure compares matched attempts in its left panel and displays full-population bounds separately in its right panel. [OBS:experiment/code/replay.py:85] [OBS:experiment/results/logs_txt/job_20261204-021451_4069c6_run_fix1.txt] [OBS:experiment/results/figures/ef_vs_first.png]

This acceptance does not establish mathematical validity, a standard no-check benefit, or improved utility. The experiment remains restricted to benchmark scoring in the self-test-prompted setting, and first-submission token costs remain unavailable. I inspected code, stored records and the rendered figure without running experimental code or producing new labels. [OBS:experiment/exec_report.md] [OBS:experiment/prereg.md]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "experiment/exec_report.md:41 still says correctness came from stored labels, although replay.py:85-90 now uses regraded final answers. Update the stale sentence to describe the repaired implementation; the saved regrades agree with historical labels, so this wording correction does not change the result. [OBS:experiment/code/replay.py:85]"
  - "experiment/exec_report.md:56 incorrectly suggests that the retrospective minimum detectable effect can release the run from descriptive-only status. The power calculation occurred after labels were read; retain descriptive status and no claim-status change. [OBS:experiment/exec_report.md:67]"
  - "experiment/exec_report.md:62 treats estimated identification-bound endpoints as decision limits without distinguishing sampling uncertainty. Report the bound estimates and their bootstrap intervals separately; the saved intervals still leave the registered materiality decision imprecise. [OBS:experiment/results/run.json]"
  - "experiment/code/replay.py:86 falls back to historical correctness when a final-answer regrade returns no result, and lines 60-62 treat grader exceptions as false scores. The saved repair run reports all final regrades as agreeing and no unrecoverable objects, so these fallback paths are not demonstrated to affect this result. Before reuse, explicitly distinguish evaluation failures from benchmark rejection and bound unresolved final scores. [OBS:experiment/code/replay.py:60] [OBS:experiment/results/run.json]"
  - "The supplied snapshot does not retain the imported run_compute reader, benchmark grader or instance artifacts used by replay.py:75-77. Preserve those dependencies and their versions for reproducibility; the present acceptance is limited to the visible implementation and retained execution evidence. [OBS:experiment/code/replay.py:75]"
  - "Repair jobs have matching ledger entries and retained text logs, but the ledger names log files absent from results/jobs. Correct the references to results/logs_txt without rerunning generation. [OBS:experiment/results/jobs.jsonl]"
  - "The no-feedback equality test checks equality assigned by the implementation rather than independently validating the original generation boundary. Retain this limitation when describing the known-answer tests. [OBS:experiment/code/replay.py:88]"
  - "First-submission token costs are unavailable, preventing a fully charged paired utility comparison; active-parameter cost is also unreported. Restrict the conclusion to descriptive benchmark accuracy in the self-test-prompted setting. [OBS:experiment/exec_report.md:69]"
  - "No outside-experiment changes are reported, but the supplied snapshot cannot independently verify their absence. [OBS:experiment/exec_stdout.md]"
prereg_deviations:
  - "Baseline reconstruction now regrades retained final text rather than directly reproducing scores from stored a_norm; the saved repair run reports complete agreement with historical labels."
  - "The minimum detectable effect was computed after stored labels were read rather than before estimation."
  - "Ambiguous boundaries were operationalized as successful re-parsing or grader exceptions, while complete submissions followed by stopping were treated as identified."
  - "Unresolved first submissions were assigned the full difference range from feedback correctness minus one to feedback correctness."
  - "Machine-readable metrics contain per-seed identifiable-subset values, while the main estimate pools identifiable attempts."
  - "First-submission token costs were unavailable; only feedback-arm generated-token means were reported."
  - "Figure generation used the geo environment because matplotlib was unavailable in the bfcl environment."
```