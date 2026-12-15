Audit repair for E-0115. The blocking issue was a grader false negative: pe776 seed 151 submitted `9.627509725002e+33` against the gold `9.627509725002e33`. I added a grader-fix sensitivity switch (`E0115_GRADEFIX=1`, which rewrites `e+` to `e` before grading) and reran both variants on CPU at 0 GPU-hours. The fix changes exactly one string in the bank.

- **Rerun with the registered grader.** It reproduces every earlier number exactly.
- **Absolute accuracy, corrected grader.** RESTART 54.12% (was 53.92%), ONE 51.18% (was 50.98%), RESTART2 54.71% (was 54.51%).
- **Message-1 restart (RESTART1 − RESTART).** -5.33 U [-6.91, -3.88] with the corrected grader, against -5.23 before. The registered grader gave RESTART1 a spurious +16.7 accuracy points on pe776. The C-0181 outcome is unchanged.
- **RESTART2 − RESTART.** Unchanged at +0.18 U [-0.47, +0.92], because pe776 never reaches a second message. The minimum detectable effect stays at 0.99 U and the decision stays imprecise (hold).

Details are in experiments/E-0115/exec_report.md, under "Audit round 0 repair".

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0115/results
sanity_test_passed: true
infeasible: false
deviations:
  - "prefill counts successful requests with usage (same convention as E-0107 RESTART); the bank has 0 failed requests and 0 earlier tries"
  - "projected fresh-bank MDE assumes the same 170-problem pool and 3 seeds, so it equals the screen MDE 0.99 U"
  - "metrics.json values are per attempt-1 seed; their mean equals the all-pairs estimate"
  - "C-0186 conditional-logit bootstrap uses 1,000 resamples instead of 20,000"
  - "audit repair: added E0115_GRADEFIX sensitivity (e+NN -> eNN regrade; changes only pe776 s151); registered grader stays primary, corrected run in results/gradefix/"
changed_files_outside_experiment: []
summary: "pe776 e+33 false negative fixed as sensitivity: RESTART 54.12% (was 53.92), RESTART1-RESTART -5.33 U [-6.91,-3.88] (was -5.23), RESTART2-RESTART unchanged +0.18 [-0.47,+0.92]; decision imprecise/HOLD"
```

~~~brief
**What changed.** The audit found one wrongly graded answer: problem pe776, seed 151, written as 9.627509725002e+33 when the gold is 9.627509725002e33, which is the same value. Correcting it raises every policy's accuracy by 0.1 to 0.2 points and makes the restart-at-first-message comparison slightly worse, at -5.33 utility instead of -5.23. The restart-at-second-message result is unchanged.
**What was run.** The same CPU replay of the 510 logged Euler attempts was rerun twice: once with the registered grader and once with a correction that reads "e+" exponents as "e". The correction changes only this one answer.
**Result.**
- With the corrected grader, termination-triggered RESTART scores 54.12% (53.92% before), a single attempt 51.18% (50.98%), and restart at message 2 54.71% (54.51%).
- Restart at message 2 versus RESTART is still +0.18 utility, interval -0.47 to +0.92, below the +0.5 needed to advance. The minimum detectable effect is 0.99, so the outcome is imprecise (hold).
- Restart at message 1 versus RESTART is -5.33 utility, interval -6.91 to -3.88. The registered grader had given it a false +16.7-point gain on pe776. The prediction of -2.0 or worse still holds.
**Checks.**
- The registered-grader rerun reproduces all earlier numbers exactly.
- The k = 4 replay still equals RESTART, and the accounting identity gap is 1e-16.
- The registered grader remains the primary result; the corrected one is reported alongside it.
**Caveats.**
- This is a retrospective single-bank screen.
- The late-submitter term rests on 46 attempts.
- Only exponent-format false negatives were searched for. Other grader formats were not re-audited here; E-0107's audit found no other mismatches.
~~~
