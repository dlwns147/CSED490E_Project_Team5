# E-0157 fix round 2 report (ceiling eligibility and pe776 vote key)

E-0157 (joint-lateness gate against the RESTART-to-plurality chord, stored gpt-oss-120b Euler bank, 170 problems x 3 seeds) was sent back for two logic issues. Both are fixed and the full analysis was rerun. The hindsight ceiling now only cancels where all three attempts are still running, which lowers its upper bound from 0.0408 to 0.0125 (below the 0.02 line), so the decision-table row changes from "class not closed" to "no cancel gate of this class is worth building". All gate, chord, frontier and capture rows are unchanged; the five known-answer tests pass again.

## Fixes (`code/e0157_gate_chord.py`, written as `.new` then `mv`)
1. Ceiling eligibility: `ceiling_stat` (inside every bootstrap replicate) and the exported per-problem ceiling contributions (`per_unit.jsonl`, new field `ceiling_contrib_at_point_s` in `per_problem.jsonl`) are multiplied by the all-three-running flag g. The ceiling is still at least d_chord of the joint gate and at least 0 (known-answer test 5 passes).
2. pe776 vote key: `vote_key` now uses only the registered normaliser on the model's own boxed text; the E-0150 override changes offline correctness only. The label audit excludes the one overridden attempt (pe776 seed 151) from the label-versus-regrade comparison (0 other mismatches over 2,550 states). Agreement-stop and frontier results regenerated.
3. A bug in the first rerun (ceiling checkpoint 8k has no capture statistic) was fixed with a separate per-checkpoint ceiling helper; the final run is job `full_fix2c` (rc 0, CPU, 0 GPU-h); earlier failed attempts are in `results/jobs/`.

## Registered rows before and after (`results_before_fix2/` versus `results/analysis.json`, `metrics.json`)
| row | before | after |
|---|---|---|
| d_chord_ci_high (kill, < 0.02) | -0.0111 | -0.0111 |
| d_chord_ci_low (win, > 0) | -0.0873 | -0.0873 |
| d_front_ci_low (win, > 0) | -0.1170 | -0.1170 |
| capture_ci_high (< 0.5, shown only) | 0.2395 | 0.2395 |
| ceiling_ci_high (< 0.02) | 0.0408 | 0.0125 |
Per checkpoint ceiling (estimate [95% interval]): 8k 0.0 [0.0, 0.0125]; 12k 0.0 [0.0, 0.0058]; 16k 0.0 [0.0, 0.0023] (before: 0.0 [0.0, 0.0145]; 0.0176 [0.0033, 0.0406]; 0.0176 [0.0016, 0.0408]). Gate minus chord: -3.5 points at 16,000 tokens [-6.4, -1.1], -5.3 at 12,000 [-8.7, -2.3]; gate minus full frontier -5.3 [-10.0, -1.8] and -7.1 [-11.7, -3.1]; input-token variants unchanged (d_chord upper -0.0101, lower -0.0885, d_front lower -0.1047). The only arm point that moved is the agreement stop, 29,642 -> 29,648 mean generated tokens (accuracy 0.5412 unchanged), because pe776 seed 151 no longer agrees by gold substitution. Break-even token price range: still empty. Known-answer tests 1-5: all pass.
Decision rule: kill row met and ceiling upper bound below 0.02 -> no cancel gate of this class is worth building; C-0289 killed; stop the cancellation line (interpretation is left to the next stage).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0157/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations: []
changed_files_outside_experiment: []
summary: "After masking the ceiling to all-three-running and removing the gold substitution from the pe776 vote key: d_chord_ci_high -0.011 (kill met), d_chord_ci_low -0.087, d_front_ci_low -0.117, capture_ci_high 0.240 unchanged; ceiling_ci_high 0.0408 -> 0.0125 (< 0.02); 5/5 known-answer tests pass"
```

~~~brief
**What changed.** The two audit issues on E-0157 are fixed; the oracle ceiling's upper bound drops from 4.1 to 1.2 points, below the 2-point line.
**What was run.** The same replay of the stored Euler attempts, with the best-possible cancel choice now allowed only where all three attempts are still running, and with the pe776 answer-time vote key taken from the model's own text; the full analysis, bootstrap and known-answer tests were rerun.
**Result.** Gate minus the restart-to-voting chord stays at -3.5 points at 16,000 tokens and -5.3 at 12,000 (upper bound -1.1 points), gate minus the full frontier -5.3 and -7.1; the ceiling upper bound is now 1.25 points (per checkpoint 1.25, 0.58, 0.23). By the decision table the kill row is met and the ceiling is below 2 points, so no cancel gate of this class gains meaningfully on this bank.
**Checks.** All five known-answer tests pass; 2,550 attempt states regraded with no label mismatch beyond the documented pe776 override; precheck passes; zero GPU hours.
**Caveats.** Only the agreement-stop token cost moved by the vote-key fix (29,642 to 29,648). Same Euler bank as before; capped arms are conditional on the cap-replay assumption; progressive-hint prompting, online DeepConf, ESC and early-exit baselines remain unmeasured.
~~~
