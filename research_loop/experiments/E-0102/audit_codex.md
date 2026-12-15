E-0102 (the fresh Qwen3-4B capability and reward screen) does **not pass audit in the supplied snapshot**. The reported primary statistics agree across the retained summaries, but missing implementation and execution logs prevent verification, and the checker admission gate remained unresolved when generation continued. These are audit and conformance failures, not evidence that the scientific hypothesis was falsified. [OBS:experiment/results/metrics.json] [OBS:experiment/results/summary_full.json] [OBS:experiment/results/preflight_resolution.md]

## Blocking findings

1. **The implementation is absent.** `experiment/code/` is empty, while `experiment/exec_report.md:185` locates generation, grading, analysis, fixtures and figure scripts in an unavailable `poc/` directory. Consequently, I cannot verify reward construction, source-cluster bootstrap weighting, split isolation, exception handling, checkpoint loading, or figure production from raw results. Supply the exact executed source and configuration snapshots, including parser/checker dependencies and the reported outside-directory changes. This requires recovering artifacts, not automatically rerunning generation. [OBS:experiment/code/] [OBS:experiment/exec_report.md]

2. **Execution provenance and complete cost accounting cannot be verified.** `experiment/results/jobs/` is empty, and the cited `lane_events.log` is absent. `jobs.jsonl:8` records calibration with zero allocated GPUs; line 17 reconstructs the remaining-generation job from the missing lane log. The ledger also lacks matching generation records for the dry lane and interrupted calibration described at `exec_report.md:151–155`. The reported panel token totals do not establish the cost of discarded work. Restore the logs, preserve failed-job history, and reconcile allocated GPU time, wall-clock time, and discarded-attempt tokens separately from baseline inference cost. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/jobs/] [OBS:experiment/exec_report.md]

3. **The checker gate was replaced with a sensitivity analysis.** `preflight_resolution.md:21–24` explicitly leaves three reference constructions unverifiable, then permits continuation with an exclusion sensitivity. The registration requires passing grading fixtures and no unresolved execution defect before continuation (`prereg.md:136–146`). The report’s statement that every admission gate passed is therefore unsupported. Reported capped/unparsed outputs on those instances and stable sensitivity estimates limit the apparent numerical impact, but cannot retrospectively satisfy the gate. Correct the conformance statement, document the deviation, and resolve the reference checks before claiming a validated mechanism result; retain the present estimates as exploratory pending verification. [OBS:experiment/results/preflight_resolution.md] [OBS:experiment/prereg.md] [OBS:experiment/exec_report.md]

## Checks and nonblocking findings

- **Summary consistency:** `metrics.json` and `summary_full.json` agree on within-state covariance \(W=-0.0006975\), its reported interval, accuracy, and mean output tokens. The rounded reported decomposition is internally consistent: \(C=W+B\). This checks consistency between stored summaries; it does not independently validate their computation from raw attempts. [OBS:experiment/results/metrics.json] [OBS:experiment/results/summary_full.json]
- **Sanity tests:** `fixtures.json` records passing state-only, planted-covariance, exhaustive-permutation, tie-handling and reward-zeroing tests. Their execution and implementation remain unverifiable without the missing source and logs. [OBS:experiment/results/fixtures.json]
- **Baseline fairness:** All reward diagnostics reportedly use the same unchanged-checkpoint attempts, and the accuracy–tokens caption correctly labels reweighted points as hypothetical distributions. No trained-policy superiority is demonstrated. [OBS:experiment/prereg.md] [OBS:experiment/results/figures.yaml]
- **Permutation reproducibility:** The executor acknowledges iteration over `set(Z)` despite fixed permutation seeds (`exec_report.md:172`). Sort states and have the executor rerun only the affected diagnostic, retaining the original result. [OBS:experiment/exec_report.md]
- **Interpretation:** Replace “all” association being between states with “the positive total association is predominantly between states.” Restrict equivalence language to the registered problem-averaged, eight-attempt statistic; it does not establish absence of correctness information within individual problems or neutrality after training. [OBS:experiment/exec_report.md:12] [OBS:experiment/prereg.md]
- **Utility:** For the reported 512 retained attempts, the report gives accuracy 10.5%, mean generated length 15.14 thousand tokens, and utility 2.89 including prompt tokens. Prefer that inclusive value over the generated-only 2.98 in summaries, while reporting discarded execution costs separately. [OBS:experiment/exec_report.md:71]

```verdict
pass: false
blocking:
  - "The supplied experiment/code directory is empty, so the executed generation, grading, statistical analysis, fixtures and figure implementations cannot be audited. Supply the exact executed source and configurations."
  - "The supplied results/jobs directory is empty and lane_events.log is missing. Restore execution logs and reconcile missing generation records, GPU allocation, wall-clock time and discarded-attempt token costs."
  - "Generation continued despite three unresolved reference-checker fixtures, contrary to prereg.md admission requirements. Correct the claimed gate pass, document the deviation and resolve evaluation validity before mechanism attribution."
nonblocking:
  - "The shuffled diagnostic depends on unordered state iteration despite fixed permutation seeds. Use deterministic state ordering and rerun only the affected diagnostic."
  - "Interpretation must remain limited to exploratory problem-averaged eight-attempt statistics; the results do not establish absence of within-problem information or neutrality after training."
  - "Headline utility should use the reported prompt-inclusive value, with discarded execution costs reported separately."
prereg_deviations:
  - "The executor continued with unresolved reference-checker fixtures and substituted an exclusion sensitivity for the required fixture pass."
  - "The remaining-generation lane added a timeout, model-file hash verification and cleanup handling after pre-flight review."
  - "An earlier calibration lane was interrupted and its outputs were reportedly discarded; complete failed-work accounting is not available in the supplied snapshot."
  - "The executor removed a failed SSH job record and reconstructed the remaining-generation job record from a lane log that is absent from the supplied snapshot."
  - "The executor added parser-scope, grading-sensitivity and trace analyses while retaining the registered primary analysis."
  - "Model and tokenizer identity were documented through local file hashes after calibration rather than resolved immutable identifiers recorded before generation."
  - "Fixed permutation seeds did not ensure reproducibility because state iteration depended on Python hash order."
```