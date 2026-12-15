E-0106 (the request-token-limit invariance pilot) **still does not pass re-audit**, although the repair addresses the main statistical-design defects. Grouped scheduling and actual solver-call histories are now implemented, and the revised logprob result is appropriately classified as imprecise. Execution provenance remains incomplete; the available evidence supports completion of the repair lane, but not verification of every reported run. [OBS:experiment/code/e0106_cap.py] [OBS:experiment/results/logs_txt/lane_events.txt] [INFER]

### Previous blockers: repair status

| Previous issue | Re-audit finding |
|---|---|
| Missing execution evidence | Partially repaired. Fixture logs, repair-lane events, server output and solver traces are present, but important inputs and logs remain absent. [OBS:experiment/results/logs_txt/] |
| Imputed logprob contrast | The new function selects the union of the top-five token sets and retrieves probabilities from larger lists. The stored analysis reports zero missing union tokens, supporting the exact interpretation for this run. [OBS:experiment/code/e0106_cap.py:261] [OBS:experiment/results/analysis_fix1.json] |
| Incorrect history population | Actual later solver-call prompts replace partial response prefixes. However, the repair uses a separately generated, 16,000-token-capped history bank and fewer histories than registered; those qualifications must accompany the result. [OBS:experiment/code/e0106_cap.py:205] [OBS:experiment/exec_report.md:23] |
| Incorrect scheduling | The implementation now waits for each window of 16 requests before starting another, retaining all four arms of each problem-seed within that window. [OBS:experiment/code/e0106_cap.py:178] |
| Overstated conclusion | The opening explicitly withdraws distributional equality and the proposed cause of non-reproduction. The copied historical section still contains those assertions and should be removed or explicitly marked withdrawn. [OBS:experiment/exec_report.md:16] [OBS:experiment/exec_report.md:85] |

### Blocking finding

**Execution provenance is still insufficient to close the original blocker.** The final analysis job appears in `experiment/results/jobs.jsonl`, but its corresponding `20261203-192704_b82b70_analyze_fix` log is absent. The three supplied lane-job text copies are empty, and `lane_events.txt` contains only the repair lane, so it cannot substantiate the executor’s assertion that every phase across the experiment completed successfully. The Step 0 source files and imported solver/client/server implementations are represented by hashes, not readable artifacts in this package. Hashes identify expected files but cannot establish their contents or correctness. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/] [OBS:experiment/results/inputs_manifest.json] [INFER]

**Fix:** include the final analysis log, original-lane execution records, and readable dependency snapshots and Step 0 inputs, with explicit mappings from job records to retained logs. If historical evidence cannot be recovered, mark the affected historical results unverifiable and exclude them from audited conclusions. The repair-lane event log does support successful completion of its two phases and cleanup; the transport exit code alone is therefore not evidence that those phases crashed. [OBS:experiment/results/logs_txt/lane_events.txt] [INFER]

### Nonblocking findings

- **The minimum detectable effect remains incorrectly calculated.** `step3_stat` bootstraps problems but computes its MDE from individual histories at `experiment/code/e0106_cap.py:299`. Use `2.80 × SD(bootstrap means)` for the implemented history-weighted estimator. This correction does not itself invalidate the problem-clustered interval or its imprecise classification. [OBS:experiment/code/e0106_cap.py:293] [INFER]

- **The intersection sensitivity analysis is mislabeled.** `lp_inter` intersects every returned dictionary entry, so the repaired probes use intersections of top-20 lists rather than top-five sets. Restrict the function to the intended top-five sets or label the sensitivity analysis accurately; the primary union statistic is separate. [OBS:experiment/code/e0106_cap.py:272] [INFER]

- **Sanity-test coverage remains incomplete.** The restored fixture log demonstrates execution of the original tests, but the logprob fixture still exercises `lpdist`, not the repaired union contrast. Add an end-to-end fixture with changing token sets, missing-token rejection, and a planted cap-minus-repeat effect; retain the previously requested tied-time Cox reference test. [OBS:experiment/results/logs_txt/job_20261203-162109_a4d36b_fixtures.txt] [OBS:experiment/code/e0106_cap.py:468] [INFER]

- **The repair wrapper still masks phase failures.** Although `ph` returns a phase’s status, its callers do not act on that status, and the wrapper ends with `exit 0`. Preserve cleanup while propagating failure and retaining separate lane logs. The recorded repair phases did return zero, so this is a reliability defect rather than evidence of failure in this run. [OBS:experiment/code/e0106_lane_fix.sh:23] [OBS:experiment/results/logs_txt/lane_events.txt] [INFER]

- **Reporting needs one authoritative result section.** Remove the copied claim that server numerics determine divergence, the historical “primary” labels and superseded decision, and the previously flagged throughput and exact-five-entry descriptions. Describe the hazard interval as lying within the specified margin rather than establishing identical rates. [OBS:experiment/exec_report.md:5] [OBS:experiment/exec_report.md:67] [OBS:experiment/exec_report.md:85] [OBS:experiment/exec_report.md:106] [INFER]

The revised summary and `metrics.json` agree with `analysis_fix1.json`: the cap-minus-repeat contrast is reported as **+0.0028 nats, 95% interval [−0.0094, +0.0158]**, over 229 histories from 60 problems; the grouped divergence hazard ratio is **0.99 [0.85, 1.14]**, using 180 problem-seeds with seeds 161–163. These are inspected stored estimates, not independently recomputed aggregates. No analysis code was executed during this audit. [OBS:experiment/results/analysis_fix1.json] [OBS:experiment/results/metrics.json]

The defensible disposition remains **incomplete and imprecise**, with no claim promotion or validation of replay. Accuracy and utility were not measured by this instrument-validation pilot. No figures or external-change diff were supplied. [OBS:experiment/prereg.md] [OBS:experiment/exec_report.md:38] [OBS:experiment/exec_stdout.md] [INFER]

```verdict
pass: false
blocking:
  - "Execution provenance remains incomplete: the final repair-analysis log, original-lane execution records, readable Step 0 inputs, and imported dependency snapshots are absent. Restore these artifacts or explicitly exclude unverifiable historical results from audited conclusions."
nonblocking:
  - "The repaired Step 3 MDE still treats histories as independent; calculate it from the problem-clustered bootstrap distribution used for the reported estimator."
  - "The intersection sensitivity statistic uses all returned top-20 entries on repaired probes; restrict it to top-five sets or correct its description."
  - "The restored fixtures do not test the repaired end-to-end union contrast or tied-time Cox estimation; add targeted validation."
  - "The repair wrapper still exits successfully after phase failures; propagate failure while preserving cleanup and lane-specific logs."
  - "The report retains withdrawn causal assertions, superseded primary labels and decision text, and previously flagged numerical descriptions; produce one consistent current report."
  - "No external-change diff or figure manifest was supplied; outside-change and figure provenance checks remain unavailable."
prereg_deviations:
  - "Round-0 histories were partial response prefixes, and its extension changed the prefix mixture and omitted initial prompts."
  - "Round-0 logprob contrasts imputed missing probabilities and used globally shuffled requests instead of grouped windows; these results are now secondary."
  - "The repair generated separate solver histories with a 16000-token cap and concurrency 60, selecting later calls by request-index fractions."
  - "The repaired history bank contains 229 histories rather than the registered 240, giving problems unequal history counts."
  - "Repair probes request 20 logprobs and the repair server allows 20, whereas the preregistration specified five."
  - "The repair reused seeds 161–163 after their earlier execution; it is not an independent seed replication."
  - "The reported Step 3 MDE uses individual-history variation rather than problem-clustered uncertainty."
  - "A custom Breslow-ties Cox implementation was used."
  - "The reported aggregate GPU use is 2.034 GPU-hours, exceeding the registered 2.0 GPU-hour ceiling."
  - "GPU accounting and the repair-lane exit status were amended after execution, with transport status retained separately."
```