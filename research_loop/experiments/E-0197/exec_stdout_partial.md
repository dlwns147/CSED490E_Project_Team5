# E-0197 exec report (S7, iteration 439)

E-0197 (matched-KL AdamW vs SGD first-step pilot on MathConstruct with Qwen3-4B) passed its known-answer test and its smoke run on 2 fit problems, but the registered stages project far above the 2 GPU-hour cap. The run stopped before fit. As the prereg requires, both verdict metrics were set to 0 (prerequisite failed, not measured).

**Question.** At a KL step matched to 0.02 nats, does the first SGD step raise completion more than the first AdamW step (ratio R in (0, 0.30])?

## What ran
All runs used the `gpu48` profile (RTX 6000 Ada), exact fp32, Qwen3-4B, a 1,024-token cap and seed 0.

| job | command | rc | GPU-h |
|---|---|---|---|
| 1730577 | `e0197_lane.sh smoke` (profile gpu) | 1 | 0.044 |
| 1730601 | `e0197_lane.sh smoke` | 1 | 0.15 |
| 1730671 | `e0197_lane.sh smoke` | 0 | 0.204 |
| 1730839 | `e0197_lane.sh smoke+precision` | 0 | 0.21 |
| (CPU) | `python3 experiments/E-0197/code/e0197_feasibility.py` (profile cpu) | 0 | 0 |

Total measured: 0.404 GPU-h (`results/jobs.jsonl`).

## Results (from `results/smoke/*.json`, `results/feasibility.json`)
- **Known-answer test** (Bernoulli KL and gain against closed form): pass.
- **Smoke checks:** all pass.
  - The A-factor gradient is 0, and the B-factor gradient norm is 40.1.
  - The AdamW step matches its formula to within 3e-7.
  - B writes back exactly (difference 0), and the frozen policy's logits equal the base model's.
  - KL calibration reaches the target in 3 passes: AdamW step size 4.06e-5 gives 0.0202 nats, and SGD step size 5.57e-4 gives 0.0202 nats.
- **Probe** (12 fit problems x 4 rollouts):
  - Completion rate is 0.146.
  - 3 of 12 problems have mixed outcomes.
  - Mean generation is 982 tokens.
- **Measured fp32 speed:**
  - 5.17 s per rollout (batch 48)
  - 0.41 s per trace per policy scored
  - 0.82 s per gradient trace
- **Projection in fp32:**
  - The stages before evaluation need 3.84 GPU-h.
  - Evaluation needs 2.41, 4.58 or 8.92 GPU-h at n = 2, 4 or 8 draws.
  - The total is 6.66 GPU-h at n = 2, against a cap of 2.0 (0.40 already used).
- **Projection in bf16:**
  - Rollouts take 2.62 s, about twice as fast as fp32.
  - The total is still 4.34 GPU-h at n = 2.
- **The bf16 precision check (48 probe traces) rules out bf16:**
  - Rounding alone gives KL(fp32 frozen || bf16 frozen) of 0.323 nats per trace on average (max 0.469), against the 0.02-nat target.
  - At the calibrated SGD step, the bf16-measured KL(frozen || SGD) is 0.494 nats, against an exact fp32 value of 0.0137.
  - The per-trace standard deviation of the log-ratio error is 1.14, against a signal standard deviation of 0.57.

## Deviations
- `smoke+precision` is an added diagnostic stage. It produced no verdict data.
- Two smoke runs failed before the pipeline was fixed.
- The verdict files hold the prerequisite-failed zeros.

## Redesign options (projected from the measured fp32 rates)
1. **Keep the design and raise the cap to at least 7 GPU-h.** That covers the 6.66 GPU-h projected at n = 2. Raise the wall-clock limit to at least 5 h as well, because the stages before evaluation alone take 3.84 h in series.
2. **Shrink the design.** Each step below adds to the one before it.

   | change | new GPU-h | total GPU-h |
   |---|---|---|
   | Drop the 3 AdamW tuning arms | 4.69 | 5.09 |
   | Also use 12 sizing and 80 evaluation problems | 3.32 | 3.72 |
   | Also use 24 fit, 16 calibration, 12 sizing and 40 evaluation problems | 2.07 | 2.47 |

   None of these fits within the 1.60 GPU-h left under the cap. Every shrink also cuts the 160 units per arm that the 1.4-point contrast was sized for.
3. **Shorten the token cap.** Rollouts run to the cap (982 of 1,024 tokens), so cost scales roughly with the cap. But the reward is "finish by the cap", so a different cap changes the metric (the completion rate was 0.146 at 1,024) and needs a new prereg.

bf16 is not a fix. A larger generation batch than 48 was not measured.

```exec-report
status: failed
gpu_h_used: 0.404
results_dir: experiments/E-0197/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "added smoke+precision diagnostic stage (bf16 vs fp32 on 48 probe traces)", registered: "smoke then fit", ran: "smoke, precision check, then stop", affects_decision: false}
  - {what: "run stopped after smoke; verdict metrics set to prerequisite-failed zeros", registered: "smoke, fit, calibrate, size, evaluate", ran: "smoke only", affects_decision: false}
changed_files_outside_experiment: []
summary: "Smoke and known-answer tests pass, but measured fp32 rates project 6.66 GPU-h at n=2 (3.84 GPU-h before evaluation) against a 2 GPU-h cap; bf16 is 2x faster but its rounding KL (0.32 nats/trace) is 16x the 0.02-nat target; verdict metrics set to 0."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** E-0197 (a matched-KL test of whether the first SGD step raises completion more than the first AdamW step, on MathConstruct with Qwen3-4B) cannot run under its 2 GPU-hour cap. Its pipeline was shown to work, but the measured speed puts the registered design at about 6.7 GPU-hours.
**What was run.** The known-answer test, a smoke run on 2 fit problems, and a 48-rollout probe on 12 fit problems, all in full 32-bit precision on one 48 GB RTX 6000 Ada card. Also a check of whether 16-bit (bfloat16) arithmetic could be used to save time. No fit, calibration, sizing or evaluation stage was run. Following the prereg, both verdict metrics were set to 0 as "prerequisite failed".
**Result.**
- Measured speed: 5.17 seconds per 1,024-token rollout, 0.41 seconds per trace per policy scored, and 0.82 seconds per gradient trace.
- Projected cost: 3.84 GPU-hours before evaluation, and 6.66 GPU-hours in total with 2 draws per policy, against a cap of 2 (0.40 already used on smoke runs).
- 16-bit arithmetic halves rollout time (2.62 seconds), but the total would still be 4.34 GPU-hours. Its rounding alone shifts the frozen model by 0.32 nats per trace, 16 times the 0.02-nat step target. At the calibrated SGD step it reads the step's divergence as 0.49 nats, against a true 0.014.
- The probe completion rate is 0.146, and only 3 of 12 problems had mixed outcomes.
**Checks.**
- The known-answer test passes.
- All smoke checks pass, with exact adapter writeback and frozen logits equal to the base model's.
- Step-size calibration reached 0.0202 nats for both optimizers in 3 passes.
- Deviations: the 16-bit precision check was added, and the run stopped after smoke.
**Caveats.** Redesign options are projected from one smoke run's speeds; a generation batch larger than 48 was not measured.
1. Keep the design and raise the cap to at least 7 GPU-hours and the wall-clock limit to at least 5 hours.
2. Shrink the design. Even dropping the AdamW tuning arms and using 24 fit, 16 calibration, 12 sizing and 40 evaluation problems still needs 2.07 new GPU-hours, against 1.60 left. It would also leave far fewer than the 160 units the contrast was sized for.
3. Shorten the 1,024-token cap. This changes the reward definition and needs a new prereg.
~~~
