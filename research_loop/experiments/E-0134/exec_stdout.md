E-0134 (LENGRADE-R3, the repaired known-answer stage for E-0131 followed by the aligned, gemini-excluded length test and the within-problem family contrast) ran on CPU only. All known-answer tests and the power gate passed, so the analysis ran on the stored gpt-oss-120b verdicts. Full report: `experiments/E-0134/exec_report.md`; raw outputs in `experiments/E-0134/results/`.

- Known-answer tests (1,000 replications per cell): planted 15 pp gap covered in 950/1000 (rho 0), 942/1000 (rho 0.5); null covered 0 in 954/1000 with no win firing; win fired in 962/1000 at the planted gap. Planted family ratio 1.75 gave mean 1.78 and 90% coverage 901/1000. Null permutations covered zero in 94/100 (length) and 92/100 (family). Power gate MDE 6.4 pp (length) and 4.9 pp (family).
- Length (aligned, no gemini, 334 problems): paired false-accept gap +2.59 pp (95% interval -1.95 to +6.89); fixed-effects slope +3.08 pp per doubling (+1.88 to +4.33). Metrics: `len_win_pp` 0.0 (win condition not met), `len_kill_pp` 99.0 (kill condition not met because the slope interval excludes 0).
- Family (all generators, 339 problems): risk ratio 2.69 (90% interval 2.09 to 3.55), absolute difference +12.7 pp; `family_kill_rr` 99.0. The OpenAI partition ranks 1 of 15 two-versus-four partitions. The implied precision shortfall is 0.079 at the point ratio (0.052 to 0.114 at the 90% bounds); 0.14 would need a ratio of 4.25.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0134/results
sanity_test_passed: true
infeasible: false
deviations:
  - "descriptive power curve uses interval-only win/kill conditions (slope not computed per replication); family planted tests use independent verdicts; null-permutation intervals use 1,000 draws"
changed_files_outside_experiment: []
summary: "KATs and gate passed; length gap +2.59 pp (95% CI -1.95..+6.89, 334 problems), slope +3.08 pp/doubling (+1.88..+4.33); family RR 2.69 (90% 2.09..3.55, 339 problems); CPU only"
```

~~~brief
**What changed.** E-0134 (LENGRADE-R3) ran: after the repaired tests passed, the aligned, gemini-excluded false-accept gap between the longest and shortest proof thirds was +2.59 percentage points, and the judge accepted OpenAI-family invalid proofs 2.69 times as often as other generators' within the same problem.
**What was run.** CPU only, no model call. A verdict-free known-answer stage on the real structure (planted gaps, planted family ratios, power gate), then 100 + 100 within-problem permutation checks, then the analysis of 3,262 stored gpt-oss-120b medium-effort verdicts over 660 problems with human labels.
**Result.** Predictions: length win above 10 pp (with an agreeing slope) and kill below 5 pp (interval inside plus or minus 8, slope interval including 0); family win ratio above 1.5, kill below 1.2 (upper bound under 2.0), diagnostic 3.5. Observed (one run): length gap +2.59 pp (95% interval -1.95 to +6.89, 334 problems), so the win condition is not met; the generator-adjusted slope is +3.08 pp per doubling (+1.88 to +4.33), so the kill condition is not met either. The gap was -1.30 pp when gemini proofs were included. Family ratio 2.69 (90% interval 2.09 to 3.55, 339 problems; 5.03 at low effort), above the win threshold and below 3.5. Implied precision shortfall 0.079 (0.052 to 0.114) against the 0.14 of interest, which would need a ratio of 4.25.
**Checks.** All passed: planted 15 pp gap covered in 950 and 942 of 1,000 replications (needed 920), null coverage 954, win condition fired in 962 (needed 900), family tests and power gate passed, null permutations 94 and 92 of 100. This shows the E-0131 failure came from the test comparison, not from an overconfident bootstrap.
**Caveats.** One stored reading per proof, no replication seeds; the length interval is wide (minimum detectable effect 6.4 pp). The family contrast compares other generators, not the judge's own proofs. Ratio by generator is heterogeneous (o3 2.19, o4-mini 1.82, the other four below 1.0), and the paired length gap changes sign when gemini is excluded.
~~~
