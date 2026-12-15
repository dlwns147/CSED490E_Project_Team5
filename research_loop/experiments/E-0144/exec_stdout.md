E-0144 (FINUP-4) ended at the probe: the positive control `bias2.5` failed, so the probe is not validated and C-0221 is untested (infeasible-for-purpose); also no real learning rate reached the selection rule. 5.19 GPU-h used (cap 12). Details: `experiments/E-0144/exec_report.md`, `results/probe.json`, `results/probe_diag.json`, `results/train_log.json`.

Gates passed: reused E-0135 certificate (hashes identical), G8 probe power (false-positive 0.087, power 0.77), isolation and refusals, G7 technical dry gate (20/20 rows, losses finite, mask 200/200).

Training: per-token log-ratio of the real step -0.00010 at 1e-5 and -0.00062 at 3e-5 (both inside the predicted ranges); sequence KL 1.6 and 10.9 nats; F=1 traces fall less than F=0 at every lr.

Probe (base F_pub rate 0.375 on 64 attempts): lr 1e-5 0.453, log odds ratio +0.54 (80% lower bound +0.12); lr 3e-5 0.469, +0.59 (+0.24); lr 1e-4 0.328, -0.41; lr 3e-4 0.359, -0.13; lr 1e-3 0.266, -0.97; bias2.5 0.344, -0.24. Threshold 0.95. Higher lrs degrade the last-1000-token log-probability (-0.32 at 1e-3 versus -0.155).

Fix: validate the probe with a stronger control (bias 5 to 8) and enlarge it (8 seeds) around lr 3e-5 to 1e-4, or move to the multi-step KL-dosed design.

```exec-report
status: failed
gpu_h_used: 5.19
results_dir: experiments/E-0144/results
sanity_test_passed: true
infeasible: true
deviations: ["positive control bias2.5 failed (log odds ratio -0.24 < 0.95): probe not validated, infeasible-for-purpose", "no real lr reached the selection rule (best +0.59 at lr 3e-5)", "wave 2 and held-out evaluation not run (decision rule stop)", "probe wave 1 split over two parallel GPU lanes", "train logs copied manually from the raw adapter directory"]
changed_files_outside_experiment: []
summary: "Gates and training passed; probe wave 1 failed the bias2.5 positive control and no real lr reached log odds ratio 0.95 (best +0.59 at 3e-5); C-0221 untested; 5.19 GPU-h."
```

~~~brief
**What changed.** E-0144 (FINUP-4) finished its probe and stopped: the positive-control decoding bias did not raise the finish rate, so the probe is not validated and the transfer question stays untested; separately no learning rate reached the required dose.
**What was run.** Stage-0 reuse checks and a power simulation (both passed), training of five real and five label-shuffled one-step adapters, a dry gate (passed), and a probe of 16 in-sample problems times 4 seeds for the base, five real adapters and a plus-2.5 bias on the thinking-close token.
**Result.** Base finish rate 0.375. Real adapters: 0.453 at 1e-5 (log odds ratio +0.54) and 0.469 at 3e-5 (+0.59), against the required 0.95; at 1e-4 and above the rate falls (0.328, 0.359, 0.266) and answer quality of the final tokens degrades. Bias control: 0.344 (log odds ratio -0.24). Measured per-token log-ratio of the step matched the predicted ranges (-0.00010 at 1e-5, -0.00062 at 3e-5).
**Checks.** Hash, isolation, power (false positive 0.087, power 0.77), technical dry gate and loss mask all passed; 5.19 of 12 GPU-hours used; no held-out evaluation was run.
**Caveats.** The probe has only 64 attempts per arm (standard error about 0.5 in log odds), so the two small-lr gains are not resolved; the control failure means even a real effect would have been unmeasurable here. The fix is a stronger control and a larger probe, or a multi-step design.
~~~
