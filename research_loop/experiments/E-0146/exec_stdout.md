E-0146 (FINUP-6) ran through stage 1 and ended infeasible: the random-sign null gate K5 failed, and every reweighted arm is class I (imprecise). Details: `experiments/E-0146/exec_report.md`, `results/is_analysis.json`, `results/is_gates.json`.

Gates passed: G8' at rung 2 (512 traces, cutoff 0.55: 0.94 / 0.04 / 0.72 / 0.015), K1 (|log w| = 0), K2 on the real estimator, K3 (HF versus vLLM 0.0106 nats per token), K3b. K4 could not be evaluated: under common-support reweighting the stop-bias policies shift nothing (predicted 0.00).

Arms on 512 fresh traces of 16 probe problems (finish log-odds shift; base finish rate 0.387): plain gradient at KL 0.3: +0.47, SE 0.41, 80% lower bound +0.12, upper bound 1.13, ESS 43, real minus shuffled +0.54; Adam lr 1e-5: +0.23, SE 0.27, ESS 50; plain gradient at KL 0.6: +0.31, ESS 39.8 (ineligible). No win (needs lower bound 0.55) and no kill (needs upper bound below 0.75). Random-sign null draw 1 gives +0.76 (SE 0.36): K5 fails. Four of eight arms have negative measured KL; effective sample size is only 38 to 50 of 512.

Cause: weights far more dispersed than the calibrated KL (kappa-equivalent about 1.2) and a first-order bias from weighting vLLM samples with HF numerics. Fix: reweight with the same engine that sampled (vLLM prompt log-probabilities for base and merged adapter), use weaker updates (true KL at most 0.1) and 64 or more calibration traces.

```exec-report
status: failed
gpu_h_used: 10.44
results_dir: experiments/E-0146/results
sanity_test_passed: false
infeasible: true
deviations: ["K5 null gate failed: random-sign draw 1 delta_hat 0.757 (SE 0.363) > 2 SE", "K4 not evaluable (common-support reweighting cannot represent stop-bias; predicted shift 0)", "common-support reweighting instead of each policy's own top-k/top-p set (own-support gives log w = -inf)", "Adam lr 3e-5/1e-4 and conditional Adam-targeted arms not run; calibration on 32 traces", "first dose attempt crashed (staged torch.save) and was rerun under the same name; first lane script wrote base rows and index lines into E-0144 paths (rows moved back)", "rloop-measured GPU-h 10.44 exceeds the 9.5 cap because one job's 1.7 h queue wait is counted; compute time about 7.7 h"]
changed_files_outside_experiment: ["experiments/E-0144/results/gen_probe_base_index.jsonl (appended lines by the mislabelled lane)"]
summary: "Evaluator built and gates K1/K2/K3/K3b/G8' pass, but null gate K5 fails and all eight 512-trace arms are class I (best lb80 +0.12, ub95 1.13, ESS 43); infeasible."
```

~~~brief
**What changed.** E-0146 (FINUP-6) measured, by exact importance reweighting of 512 fresh base traces, how much one finish-only update shifts the finish odds; the answer is unresolved because the method's own null check failed.
**What was run.** The power gate (passed at 512 traces), the reweighting evaluator and its identity and numerics checks (passed), a gradient pass over the 200 training traces, calibrated plain-gradient, label-shuffled and random-sign updates, and reweighting of eight arms on 512 new traces of the 16 probe problems.
**Result.** Base finish rate 0.387. Best eligible arm: plain-gradient update at about 0.3 nats, log-odds shift +0.47 (standard error 0.41, 80% lower bound +0.12, 95% upper bound 1.13), real minus shuffled +0.54; Adam-sign at 1e-5: +0.23 (standard error 0.27). Neither a win (lower bound at least 0.55) nor a kill (upper bound below 0.75). A random-sign null update shows +0.76, failing the null check.
**Checks.** Identity, numerics (0.0106 nats per token), planted tilt and the power ladder passed; the null check K5 failed; the stop-bias end-to-end check could not be evaluated. Effective sample size was only 38 to 50 of 512, and four of eight arms had negative measured KL. GPU use is 10.44 hours as measured by the job records, which count 1.7 hours of queue waiting; about 7.7 hours were compute.
**Caveats.** Selected problems only, so nothing supports a population claim. Reweighting used the base policy's kept token set (the registered own-set version gives zero weights), the HF-versus-vLLM numerics bias the weights, and calibration on 32 traces was too noisy to reach the target KL. The fix is to score both policies with the sampling engine and use weaker updates.
~~~
