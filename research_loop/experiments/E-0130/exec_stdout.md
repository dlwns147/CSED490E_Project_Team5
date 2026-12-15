E-0130 stopped at stage 0 (CPU only, 0.0 GPU-h): the stage-0 certificate is not granted because the registered 200-replicate coverage criterion of G4 failed. Details: `experiments/E-0130/exec_report.md`, `results/stage0.json`, `results/g4_diagnostic.json`.

Passed: G1 inputs and manifest hash; G2 surrogate (delta_req 1.166 logit units, predicted in-sample gain 0.223, predicted held-out m 0.117 at rho 1 with dU +4.4); G3 staged certificate (erroneous stop 0.011, "transfers" at m=0.10 0.989, at m=0 0.005, MDE 0.055; c = 0.05); token accounting 512/512; loss mask 200/200; G6 isolation, fingerprint refusal and launcher refusal.

Failed: G4 coverage. Planted tilt at 8+8 covered 0.915 and the shuffled null at 4+4 covered 0.915 (threshold 0.93, 200 replicates). A 2000-replicate diagnostic gives 0.932 to 0.951 in all cells, so the interval is calibrated and the gate is statistically noisy (standard error 0.015), but it was not met, so nothing was run.

Fix: assess G4 coverage with at least 2000 replicates and threshold 0.92 (or 200 replicates and 0.90). The GPU-side code is written and untested.

```exec-report
status: failed
gpu_h_used: 0.0
results_dir: experiments/E-0130/results
sanity_test_passed: false
infeasible: true
deviations: ["certificate_pass false: G4 coverage 0.915 (planted 8+8) and 0.915 (shuffled null 4+4) below the registered 0.93 on 200 replicates; 2000-replicate diagnostic 0.932-0.951", "no GPU stage run"]
changed_files_outside_experiment: []
summary: "Stage 0 certificate not granted: G4 coverage gate failed on 200 replicates (0.915 vs 0.93) though a 2000-replicate diagnostic shows calibrated intervals; other gates pass; 0 GPU-h."
```

~~~brief
**What changed.** E-0130 (FINUP-2, the redesign of E-0121) was stopped before any GPU work because one registered statistical gate was not met in stage 0.
**What was run.** CPU checks: input and manifest check, surrogate predictions from the 512 stored E-0102 attempts, a simulation of the staged procedure, planted-effect and shuffled-label tests of the interval, token and loss-mask checks, and isolation tests of the new code.
**Result.** Surrogate: the required common logit shift is 1.17, which gives a predicted in-sample finish gain of 0.22 and a held-out gain of 0.10 to 0.12, with a predicted utility change of about +2 to +4. The staged procedure passes its certificate (wrongly stopping a true 0.10 effect 1.1% of the time, detecting it 99%, false positive 0.5%, detectable effect 0.055). The interval coverage gate failed: 0.915 against 0.93 required in two of four cells at 200 replicates.
**Checks.** Loss mask 200 of 200, token accounting 512 of 512, isolation, fingerprint and launcher refusal all pass; 0.0 GPU-hours used; prereg untouched.
**Caveats.** With 2000 replicates the same intervals cover 93% to 95%, so the failed gate is mostly sampling noise of a 200-replicate test; the fix is a larger replicate count or a lower threshold. The GPU-side code is untested.
~~~
