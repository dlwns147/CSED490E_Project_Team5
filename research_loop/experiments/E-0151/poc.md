# E-0151 — calibration cost of sequential certification

**KILL (engine)** · audit ✓ passed · 0 GPU-h (self_reported)

- Tests **C-0274** (solution, now killed): For a frozen stopping rule that must pass both a lost-correct limit and a minimum token saving, sequential betting confidence sequences need at least 15% fewer calibration problems on average than a two-look procedure using the same bounds, without certifying less often.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — mean_calibration_problems (betting vs two_look, relative) = 0.08234, predicted < -0.15 · at least 15% cheaper calibration

![mean_calibration_problems](figures/prediction-1.svg)

- **not met** [win] — certify_probability (betting vs two_look) = -0.1746, predicted > -0.02 · the saving is not bought by certifying less

![certify_probability](figures/prediction-2.svg)

- **met** [kill] — mean_calibration_problems (betting vs two_look, relative) = 0.08234, predicted > -0.03 · the two-look procedure is as cheap

![mean_calibration_problems](figures/prediction-3.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0273 (killed): On gpt-oss-120b Project Euler attempts in the no-check setting, aborting still-running attempts at one frozen checkpoint in ascending order of estimated eventual-correctness per remaining token, using whether the solver has already sent an unsubmitted-answer reminder, gives higher accuracy at matched generated tokens than random abortion at that checkpoint and than the best mixture of fixed token caps.
- C-0284 (parked): On gpt-oss-120b Project Euler attempts in the no-check setting, abandoning still-running attempts at 4,000 generated tokens when their lowest windowed log-probability confidence is below a threshold frozen on development problems gives higher accuracy at matched generated tokens than random abandonment at 4,000 tokens and than the best mixture of fixed token caps.
- C-0285 (parked): For certifying a lost-correct rate below 5% at level 0.05, an exact test on the total loss count over three seeds per problem, valid under every within-problem dependence pattern, reaches 80% power at a true 1% rate with at most 99 problems when seeds are independent, compared with 124 problems for one seed per problem.
- C-0288 (parked): On stored gpt-oss-120b Project Euler attempts from E-0107 (three seeds per problem), the correct answers lost by a frozen token cap of 24k or 16k generated tokens cluster within problems with an intraclass (beta-binomial) correlation of at least 0.3, because whether a correct attempt exceeds the cap is driven mainly by the problem's required reasoning length, which would remove most of the three-attempt calibration gain predicted by E-0154.
- C-0289 (parked): For gpt-oss-120b on Project Euler with three parallel attempts and plurality selection in the no-check setting, cancelling all three when every one is still running at a checkpoint (16,000 generated tokens, or 12,000 if 16,000 lacks precision) loses at most 20% as many correct problems per saved token as randomly cancelling unfinished attempts at the same checkpoint.
  - G-0048: engine KILL verdict of E-0150: kill condition met: diff_random_ci_high abort_rule = 0.003931 (< 0.02: met); diff_frontier_ci_high abort_rule = 0.003573 (< 0.02: met)
  - G-0049: In the audited replay E-0150 (119 held-out problems x 3 seeds) the rule was 0.33 points below matched random cancellation (95% CI -1.20 to +0.39) and 0.39 points below the fixed-cap frontier (-1.33 to +0.36), saving 131 tokens per attempt while losing three correct answers; reminded attempts have lower correctness but 3-4 times fewer remaining tokens, so cancelling them is never efficient per token.
  - G-0050: The stored-attempt replay E-0153 stopped at its precision gate with no verdict, the stored problems are not blind, and the rule is judged a variant of the confidence-based stopping in Deep Think with Confidence (arXiv:2508.15260).

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6.2-sol 2) · 125.6k fresh of 566.5k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$2.31 · 2.42M tok | Codex 2 calls (6.2-sol 2) · 115.3k fresh of 1.10M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
