E-0131 (LENGRADE-R2, aligned and gemini-excluded length test of the proof grader plus a within-problem family-affinity contrast) did not produce any estimate. The run stopped at the prereg's known-answer tests: test 2's second criterion failed, so the outcome is "infeasible" under the prereg's decision rule, and no stored verdict was analysed. Full report: `experiments/E-0131/exec_report.md`; raw outputs in `experiments/E-0131/results/`.

- Alignment scan: 155 of 3,262 proofs flagged, 14 of them human-valid. I read all 14: 1 confirmed misaligned (the known S3 hmmt_feb_2025_14 j=2 row, which KAT 1 also flagged), 13 confirmed fine. Rule (c) was unavailable because `opc.jsonl` has no `score` field.
- KATs: planted length gap recovered a mean of 15.20 pp (pass) but the replication SD was 3.12 pp against the gate SD of 2.28 pp (ratio 1.37, limit 25%): FAIL. Planted family ratio 1.76 (target 1.75 +/- 0.3), null coverage 19/20 and 20/20, and the join check all pass.
- Power gate: worst-case MDE 6.4 pp for length and 5.3 pp for family, so both contrasts would be feasible.
- Cause and fix: the gate SD is computed at one null rate (0.11) while the planted test uses rates 0.10, 0.175 and 0.25, so the comparison is between unlike variances. A diagnostic at the planted rates gave a bootstrap SD of 2.78 pp against a replication SD of 2.66 pp (ratio 0.96). The prereg needs that comparison SD changed; I did not edit the prereg or relax the test.

```exec-report
status: failed
gpu_h_used: 0.0
results_dir: experiments/E-0131/results
sanity_test_passed: false
infeasible: true
deviations:
  - "stopped at KAT 2 (replication SD 3.12 pp vs gate SD 2.28 pp, ratio 1.37 > 1.25); no stored verdict analysed; metrics.json not written"
  - "KAT 4 uses stored verdicts under permuted labels only; alignment rule (c) unavailable (opc.jsonl has no score field)"
changed_files_outside_experiment: []
summary: "Infeasible as written: KAT 2 SD criterion compares the planted-rate replication SD (3.12 pp) with a null-rate gate SD (2.28 pp); at planted rates the bootstrap SD is 2.78 vs 2.66 (ratio 0.96); fix = compare at planted rates; no results read"
```

~~~brief
**What changed.** E-0131 (LENGRADE-R2, aligned and gemini-excluded length test plus family-affinity bound) produced no estimates: it stopped at its own known-answer tests, so the run counts as infeasible as written.
**What was run.** CPU only, no model call. An alignment scan of 3,262 stored proofs (155 flagged, 14 of them human-valid, which I read: 1 truly misaligned, 13 fine), then the join check, planted-effect and null tests, and the power gate on synthetic verdicts. Stored verdicts were not analysed.
**Result.** No predicted quantity was measured (predictions: length gap win above 10 pp / kill below 5 pp; family risk ratio win above 1.5 / kill below 1.2). The power gate says both contrasts would be detectable: minimum detectable effect 6.4 pp for length and 5.3 pp for family. Planted length gap recovered 15.20 pp; planted family ratio recovered 1.76.
**Checks.** Failed: the planted-length test requires the spread of repeated estimates to be within 25 percent of the gate's spread, and it was 3.12 pp against 2.28 pp. The cause is that the gate's spread is computed at one null rate while the test plants different rates; at the planted rates the two spreads agree (2.66 pp vs 2.78 pp). The fix for the prereg owner is to compare against the spread at the planted rates. The other tests passed. No GPU used.
**Caveats.** I did not edit the prereg or loosen the test, and no verdict-based number was read. The within-run null test uses stored verdicts under shuffled labels only. Alignment rule (c) could not be applied because `opc.jsonl` has no score list.
~~~
