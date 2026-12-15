E-0121 stopped at stage 0 (CPU only, 0.0 GPU-h): infeasible as registered. Details in `experiments/E-0121/exec_report.md`, `experiments/E-0121/results/stage0.json`.

Passed: all inputs present; eval manifest frozen (98 instances, 34 families); F_pub on 512 stored rows (119 finished, 54 correct, 25 mixed groups, 200-trace batch, 79 F=1 / 121 F=0); loss-mask check 200/200; planted tests (a) tilt (R = -0.006, CI [-0.130, 0.123]) and (c) undefined precisions.

Failed: planted test (b) precision loss. Registered range R in [-0.57, -0.37]; estimator gives -0.146 (CI [-0.380, 0.078]) against exact planted truth -0.173. The registered range corresponds to pooled finished precision 0.454, but finish-change-weighted precision is 0.20. Also, at 8 + 8 attempts the residual's planted 95% CI is about 2.1-2.5 wide (separation needed 0.45), so the prereg's own residual-power gate fails.

Fix: re-register test (b) range to about [-0.27, -0.07] (or pooled weights, -0.42), and redesign or drop R as a verdict quantity; dU, dA, dktok parts are ready (code/fin_step.py, fin_gen.py, e0121_lane.sh written, untested on GPU).

```exec-report
status: failed
gpu_h_used: 0.0
results_dir: experiments/E-0121/results
sanity_test_passed: false
infeasible: true
deviations: ["No GPU stage run: planted known-answer test (b) fails (registered R range [-0.57,-0.37] unreachable; exact planted R = -0.173, estimate -0.146) and residual power gate fails (planted CI width about 2.1-2.5 at 8+8 attempts)", "known-answer test (c) implemented with p_x declared unmeasurable while finish rate and accuracy stay measured"]
changed_files_outside_experiment: []
summary: "Stage 0 stopped: planted precision-loss test (b) cannot land in the registered range on E-0102 data (truth -0.17 vs range -0.57..-0.37) and R is unresolvable at 8+8 attempts; loss mask, tilt and undefined-precision tests pass; 0 GPU-h."
```

~~~brief
**What changed.** E-0121 (one finish-only LoRA step vs frozen model and a logit-bias policy) was stopped before any GPU work: one of its own preregistered known-answer tests cannot pass on the stored E-0102 data.
**What was run.** CPU checks only: evaluation manifest (98 instances, 34 families), finish reward on 512 stored attempts (119 finished, 54 correct, 25 mixed problems, 200-trace training batch), loss-mask check, and planted tests of the residual estimator.
**Result.** Mask check passed on 200 of 200 traces. Planted tilt test passed (residual -0.006 against 0 expected, range plus or minus 0.10). Planted precision-loss test failed: expected range -0.57 to -0.37, estimator gave -0.146 and the exact planted value is -0.173; the registered range assumes pooled finished precision 0.45, while the finish-change-weighted precision is 0.20. At 8 + 8 attempts per problem the residual's planted 95% interval is about 2.1 to 2.5 wide, against the 0.45 gap it must separate.
**Checks.** 0.0 GPU-hours used; prereg files untouched. One of my own test constructions (undefined precisions) was wrong at first and was fixed; the final run is reported.
**Caveats.** The GPU code (training step, generation client, lane script) is written but untested. The fix needs a new registered range for the precision-loss test and a redesign or demotion of the residual; the utility comparisons are not affected.
~~~
