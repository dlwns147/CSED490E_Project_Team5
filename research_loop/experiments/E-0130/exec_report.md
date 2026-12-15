# E-0130 exec report: INFEASIBLE at stage 0 (certificate_pass false; no GPU job was run, 0.0 GPU-h)

**Summary.** Stage 0 (CPU) ran with code copied from E-0121 and extended as the prereg says. G1, G2, G3, G6 and the token-accounting and loss-mask parts of G4 pass. The coverage criterion of G4 fails on its registered 200 replicates: planted tilt at 8+8 attempts covered 0.915 and the shuffled-label null at 4+4 covered 0.915 (threshold 0.93). A 2000-replicate diagnostic gives 0.93 to 0.95 in every configuration, so the interval is calibrated and the 200-replicate gate is noisy, but the registered gate was not met, so per the rules nothing was run on the GPU and `certificate_pass` is false (the launcher refuses to start).

## Stage-0 results (results/stage0.json)
- G1: all inputs present; manifest sha256 fb5aa9e6...ea0dd2 matches; batch 200 traces (79 finished, 121 capped, 2,950,366 response tokens).
- G2 (exact-tilt surrogate on the 512 stored E-0102 rows, 64 problems x 8): beta-binomial fit a=0.189, b=0.606; the zero-inflated fit collapses to pi0=0 (AIC 213.2 vs 215.2). delta_req = 1.166 (common logit shift giving held-out m = 0.10 at rho = 1). G_sel (predicted in-sample finish gain on the 16 probe problems at delta_req) = 0.223. Predicted at rho = 1: m 0.117, dA +0.042, dktok -0.455, dU +4.4; at rho = 0.5: m 0.055, dA +0.020, dktok -0.216, dU +2.1 (stored-problem surrogate, shrunk precisions). Family effect from 20 same-family pairs: ICC clamped at 0.5 (sigma 1.53 on the logit scale), a conservative setting.
- G3 staged certificate (1500 replicates per scenario, 98 problems in 34 families, heterogeneity tau = 0.5 delta_bar, c = 0.05 selected): erroneous stop at m = 0.10: 0.011 (limit 0.10); "transfers" (final lower bound > 0) at m = 0.10: 0.989 (limit 0.75); at m = 0: 0.005 (limit 0.05); MDE at 8+8 = 2.8 x 0.0196 = 0.055 (limit 0.09); class T (m_hat >= 0.10 and lower > 0) at m = 0.10: 0.49; E1 stop rate at m = 0: 0.989. Pass. (I read "transfers" as lower 95% bound > 0; the prereg does not define it.)
- G4: planted tilt m = 0.10, 200 replicates: 4+4 mean error +0.0009, coverage 0.935 (pass); 8+8 mean error -0.0006, coverage 0.915 (**fail**, limit 0.93). Shuffled null: 4+4 coverage of 0 = 0.915 (**fail**), 8+8 0.945 (pass). Token accounting on stored rows 512/512 and prompt tokens constant per problem; loss mask 200/200. 
- Diagnostic, not a gate (`results/g4_diagnostic.json`, `code/fin_g4_diag.py`): 2000 replicates with 1000 resamples: planted coverage 0.936 (4+4), 0.932 (8+8); null 0.951, 0.938; 600 replicates with 20,000 resamples: 0.940, 0.957, 0.938, 0.945. With 200 replicates the coverage has a standard error of 0.015, so a correct 95% interval fails a 0.93 threshold in about 10% of tests per cell.
- G5 (descriptive): finish-time CDF ratio fin/base at 8k/12k/16k: tilt 1.41/1.41/1.40, hazard scaling 1.73/1.60/1.41 (difference +0.32/+0.19/+0.006); no finished stored attempt is shorter than 4k so the 4k ratio is undefined (0).
- G6: dry run into a scratch root with a local stand-in server left E-0121 results (17 files) and raw (1 file) byte-identical; a row with a wrong fingerprint was refused (exit 5); the launcher exited 6 without `certificate_pass: true`.

## Deviations / notes
- Certificate not granted: `certificate_pass: false`. No GPU job, so no training, probe or evaluation.
- First stage-0 attempt only; I did not rerun with other seeds to obtain a passing 200-replicate coverage, as that would be selection on a noisy gate.
- Interpretation choices: "transfers" in the certificate (see G3); the shuffled null used planted data at m = 0.10 with labels permuted within problems.

## Exact fix
Evaluate the coverage criterion of G4 with at least 2000 replicates (standard error 0.005) and a threshold of 0.92, or keep 200 replicates and a threshold of 0.90 (95% minus 3 standard errors). With either, the existing numbers pass (2000 replicates: all four cells 0.932 to 0.951). Everything else is ready: `code/e0130_lane.sh`, `fin_gen.py` (fingerprint, dry10), `fin_step.py` (lr grid 1e-4, 3e-4, 1e-3, 3e-3 via LRS), `fin_stats.py` (paired contrasts, Mantel-Haenszel). The GPU-side code is untested.

Files: results/stage0.json, results/g4_diagnostic.json, results/metrics.json (empty groups), code/.
