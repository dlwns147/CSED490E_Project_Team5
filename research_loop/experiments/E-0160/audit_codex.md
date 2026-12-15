**Promote the four-arm frozen reference for descriptive use.** The registered split-integrity rule passes. None of the 15 calibration families appears among the 19 held-out families. Every family indicator in `per_unit.jsonl` is zero, so the overlap count is 0 against the strict threshold of 1. Resampling those families always gives 0 overlaps and a margin of exactly 1 family. This is a property of the fixed split. The accuracy ordering is much less certain.

| Frozen arm | Held-out correct / 424 | Mean accuracy | Mean deployed ktokens |
|---|---:|---:|---:|
| Default T0.6 | 29 | 6.84% | 15.794 |
| T0.3 | 24 | 5.66% | 15.843 |
| Forced close at 8,192 | 26 | 6.13% | 18.176 |
| Forced close at 12,288 | 30 | 7.08% | 24.629 |

The highest-accuracy arm gains one correct answer over default T0.6, or **0.24 percentage points**, at an additional **8.835 ktokens** per attempt. Its paired family-bootstrap 95% interval is approximately **−0.5 to +1.0 percentage points**, placing the accuracy gain inside the noise. At matched deployed cost, the 8,192-token arm is 0.77 points below the mixture of T0.6 and the 12,288-token arm, with a 95% interval of approximately −2.0 to +0.1 points. The preregistration sets no trained-policy decision threshold.

Each arm covers 45 calibration problems × 4 seeds and 53 evaluation problems × 8 seeds. The split fixture also records zero overlap with training families. The new T0.3 generation log confirms the checkpoint hash and all 424 exports. The baseline and both forced-close rivals use the registered settings, with forced continuations paired to the same T0.6 problem and seed. The grader calls the original offline reader and MathConstruct checker. The restarted-call fixture reconciles 18,034 deployed tokens with 26,226 measurement tokens, including the 8,192-token unused donor suffix. The run used 2.011 GPU-hours against a budget of 4.

The analysis retry exposed a reporting bug. `b0_analysis.py` appends to `per_unit.jsonl`, so all 636 evaluation metric rows appear twice. The copies are identical. Counting each unit once preserves the means above, and the bootstrap code uses the underlying problem and family records. The new result-producing jobs have successful execution records and logs. Three preliminary executions failed and have logged successful replacements. The zero-duration correction entries are bookkeeping. For the seven reused arm/split combinations, the package contains E-0147’s graded rows but omits its original job logs, limiting independent verification of their execution history.

```audit
pass: true
verdict: promote
interval: "Fixed-split overlap margin +1 family, empirical 95% interval [+1, +1]. Force12288 minus default accuracy +0.24 percentage points, paired family-bootstrap 95% interval approximately [-0.5, +1.0], inside the noise."
blocking: []
nonblocking:
  - "The analysis retry duplicated all 636 evaluation metric rows. Deduplication preserves the means and registered family-clustered intervals."
  - "Original E-0147 execution logs are absent for the seven reused arm/split combinations. Their graded rows are available."
  - "The reported pre-scale precision uses same-panel outcomes, and realized SE is inferred from percentile-interval width. Neither enters the decision rule."
```