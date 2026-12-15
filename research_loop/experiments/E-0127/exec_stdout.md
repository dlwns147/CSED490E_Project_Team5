E-0127 (LENGRADE-R, a rubric-matched within-problem test of length-dependent proof-grader error) ran: 3,496 stored gpt-oss-120b verdicts over 660 problems plus 450 fresh strict 0-7 judgments. Both predicted primary contrasts fall in the "below 5 pp" kill range, but only the stored one is powered. Full report: `experiments/E-0127/exec_report.md`; raw data in `experiments/E-0127/results/`.

Key numbers (one run; 95% bootstrap CI over problems; d = longest third minus shortest third within problem):
- Stored medium-effort, human-invalid: d = -1.30 pp (CI -4.92 to +2.50, 373 problems), abs 1.30 vs win >10 / kill <5. MDE 5.5 pp, so confirmatory.
- Fresh strict arm, human-valid threshold interaction |d7 - d5| = 0.67 pp (CI -5.33 to +6.67, 150 problems) vs win >10 / kill <5. MDE 14.1 pp, so descriptive only. d5 = +4.67 (CI +0.67 to +8.67), d7 = +5.33 (CI -2.00 to +12.00).
- Stored human-valid d = +2.06 pp (CI -2.83 to +6.63). Low-effort stored: invalid -5.76, valid -11.64 pp. Within-cell is S1 only (MDE 12.7, descriptive): invalid +1.36 pp (CI -7.82 to +10.88).
- 450/450 fresh rows finished with stop, 0 errors, 0 truncations; mean 1.5-1.7k completion tokens.

Deviation: the E-0114 parser scored 94.4% of fresh rows (KAT 3 needs 95%). I added parser v2, re-scored the saved responses without new generation, and checked all 25 added scores by hand (100% scored). Parser v1 results are kept in `results/fresh_analysis_v1.json`. GPU 0.172 h measured (cap 0.75).

```exec-report
status: done
gpu_h_used: 0.172
results_dir: experiments/E-0127/results
sanity_test_passed: true
infeasible: false
deviations:
  - "E-0114 parser scored 94.4% of fresh rows (<95% KAT 3); parser v2 fallback re-scored saved responses (100%); v1 kept as sensitivity"
  - "fresh threshold interaction MDE 14.1 pp and within-cell MDE 12.7 pp exceed 10 pp, so both are descriptive; prereg-budgeted fresh arm run as written, no further judging"
changed_files_outside_experiment: []
summary: "Stored paired false-accept gap |d| 1.30 pp (CI -4.92..+2.50, 373 problems, MDE 5.5); fresh strict threshold interaction 0.67 pp (CI -5.33..+6.67, 150 problems, MDE 14.1, descriptive); one run, GPU 0.172 h"
```

~~~brief
**What changed.** E-0127 (LENGRADE-R, within-problem length test of proof-grader error) ran: the stored medium-effort judge's false-accept gap between longest and shortest proofs of the same problem was 1.30 pp in absolute value, and the fresh strict-prompt threshold interaction was 0.67 pp.
**What was run.** For 660 problems with at least three proofs, the longest third of proofs was compared with the shortest third within each human-label class, using 3,496 stored gpt-oss-120b verdicts. A fresh arm of 450 judgments (150 human-valid and 75 human-invalid problem pairs from S3 and S4) used the strict 0-7 prompt, scored at 5 of 7 or more and at 7 of 7.
**Result.** Predictions were a win above 10 pp and a kill below 5 pp for both primary contrasts. Stored false-accept gap: -1.30 pp (95% interval -4.92 to +2.50, 373 problems, one run); minimum detectable effect 5.5 pp, so it counts as confirmatory and lies in the kill range. Fresh threshold interaction: 0.67 pp (interval -5.33 to +6.67, 150 problems), but its minimum detectable effect is 14.1 pp, so it is descriptive only. Human-valid gaps: +2.06 pp stored; +4.67 pp at 5 of 7 and +5.33 pp at 7 of 7 fresh. The low-effort stored judge showed -5.76 pp (invalid) and -11.64 pp (valid). The within-generator check covers only one generator in set S1 (49 problems, +1.36 pp, descriptive).
**Checks.** Planted-gap test recovered 14.8 pp (target 15 plus or minus 4); the permutation null covered zero in 20 of 20; the join check passed. The prereg parser scored only 94.4% of fresh rows (needs 95%), so I added a fallback parser, re-scored the saved responses (100%) and checked all 25 by hand; results under the old parser are kept. All 450 fresh judgments finished normally with no truncation. GPU use was 0.17 hours against a 0.75 cap.
**Caveats.** One run with one sampling seed. Two of three decision contrasts are underpowered (more than 10 pp detectable), which by the prereg table means redesign before more fresh judging. The generator confound across the corpus is unresolved because nearly all problem-by-generator cells hold a single proof, and generator mix differs strongly between length thirds.
~~~
