# E-0121 exec report: INFEASIBLE at stage 0 (no GPU job was run)

**Summary.** Stage-0 CPU checks ran (inputs, eval manifest, F_pub on the 512 stored E-0102 rows, loss-mask check, planted known-answer tests of the residual estimator). The loss-mask check and planted tests (a) and (c) pass. Planted test (b) (precision loss, registered range R in [-0.57, -0.37]) fails: the exact planted R on the E-0102 data is -0.17 and the estimator returns -0.146 (CI [-0.38, +0.08]), so the estimator is correct but the registered range is not reachable on this data. Separately, the residual R cannot separate the registered alternatives at 8 + 8 attempts per problem (planted 95% CI width about 2.1-2.5 against a 0.45 separation). Per the task rules (known-answer failure) no GPU job was started (0.0 GPU-h).

## What ran (all CPU via `rloop job --gpus 0`, logs in results/logs_txt/, records in results/jobs.jsonl)
`code/fin_stage0.py` (3 runs: first, a fix of my own test (c) and added diagnostics; the last run is the reported one, `results/stage0.json`).
- Inputs: all present (E-0102 gen/graded/manifest/sha ref, Qwen3-4B, rft_rl_step2.py, run_compute.py, start_server.sh, E-0112 common/stats).
- Eval manifest (`results/manifest_eval.json`): 98 instances in 34 families (bucket 1: 53 instances / 19 families; new development families: 45 instances / 15 families); bucket 0 excluded; none of the 42 E-0102 training families.
- F_pub on 512 stored attempts: 119 finished (all F_pub=1; 0 F_pub without finish, 0 correct without F_pub), 54 correct. 25 problems have mixed F_pub; training batch 200 traces (79 F=1, 121 F=0, 2.95M response tokens). Probe set: 16 mixed problems (`results/probe_set.json`), their stored finish rate 0.406 (all problems 0.232).
- Integrity check (i) loss mask: 200/200 traces pass (response-only mask, full prompt kept, terminal `<|im_end|>` included for all 79 stopped traces, response length equals usage.completion_tokens, prompt tokens equal usage.prompt_tokens). Checks (ii) sha256 and (iii) log-probability direction need the GPU lane and were not reached.
- Residual estimator: R = sum(dA - df*p_x)/sum(df) over E (finish-change weights), finished = F_pub, p_x = F_pub precision in base estimation attempts, undefined p_x bounded in [0,1], family-clustered bootstrap (ratio inside each replicate).

## Known-answer results (results/stage0.json, planted on the E-0102 empirical distributions, 256 attempts per problem to remove sampling noise)
| test | registered | observed | pass |
|---|---|---|---|
| (a) planted tilt, 15% of capped replaced by same-problem finishers | R in [-0.10, 0.10], CI covers 0 | R = -0.006, CI [-0.130, 0.123] (n_E = 24) | yes |
| (b) planted precision loss, 15% capped -> finished, correct ~ Bernoulli(0.03) | R in [-0.57, -0.37] | R = -0.146, CI [-0.380, 0.078]; exact planted truth -0.173 | **no** |
| (c) planted undefined precisions (10% of E) | bounded interval contains true R | tilt: [-0.161, -0.008] holds -0.035; loss: [-0.213, -0.107] holds -0.107 | yes (my construction; see below) |

Why (b) fails: R_true = 0.03 - (precision weighted by finish change). Finish-change weights follow each problem's capped share, which is largest on hard problems with low precision, so the weighted precision is 0.20. The registered range corresponds to the pooled finished precision of E-0102 (54/119 = 0.454; R = 0.03 - 0.454 = -0.424). No correct estimator of the registered R can land in [-0.57, -0.37] on this data.

Precision of R at the registered 8 + 8 attempts per problem (40 planted replicates, E about 25 problems, planted finish change m about 0.06): median 95% CI width 2.13 (tilt) and 2.48 (loss); 0 of 40 intervals fall inside +/-0.15 or entirely below -0.15; R undefined (m near 0) in about half the replicates. The prereg's own gate (residual MDE must separate |R| <= 0.15 from R <= -0.30) is not met.

## Deviations / notes
- Test (c) as registered ("delete finishers ... true R") is ambiguous. My first version deleted finishers from the base data, which also changed base accuracy and finish rate, and failed for that reason (bug in my test, not in the estimator). Final version: finish rate and accuracy stay as measured, only p_x is declared unmeasurable, truth uses the hidden exact p_x.
- Run order: the one-item command and every GPU stage were not run, because the prereg places the known-answer tests before any GPU job.
- No file under prereg.md / prereg.lock was changed; no file outside the experiment directory was changed.

## Fix that would make it runnable
1. Replace the (b) range by the planted truth of the registered estimator: R_true = 0.03 - finish-change-weighted precision = -0.17 (use [-0.27, -0.07]), or change the weights so that they match the pooled precision (-0.42).
2. Redesign the mechanism residual: with 8 + 8 attempts per problem R's CI is about 2 wide. Either drop R as a verdict-carrying quantity (keep m, dU, dA, dktok vs base and vs bias) or estimate p once from pooled base finishers and cut the per-problem ratio; the gate in the prereg then has to be recomputed on that estimator.
3. The utility endpoints (dU, dA, dktok, in-sample probe, bias calibration) are unaffected and ready: code/fin_step.py, fin_gen.py, e0121_lane.sh are written but untested on GPU.

Files: results/stage0.json, results/manifest_eval.json, results/probe_set.json, results/batch_one_group.jsonl, results/raw/batch.jsonl (training batch), results/metrics.json (empty groups, no data), code/*.
