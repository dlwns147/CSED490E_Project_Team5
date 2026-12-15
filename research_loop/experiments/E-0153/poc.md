# E-0153 — 4k-token confidence abort on stored Euler attempts

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0284** (solution, now parked): On gpt-oss-120b Project Euler attempts in the no-check setting, abandoning still-running attempts at 4,000 generated tokens when their lowest windowed log-probability confidence is below a threshold frozen on development problems gives higher accuracy at matched generated tokens than random abandonment at 4,000 tokens and than the best mixture of fixed token caps.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — diff_frontier (abort_rule) = –, predicted < 0.02 · at least 2 points above fixed-cap mixtures
- **no data** [win] — diff_frontier_ci_low (abort_rule) = –, predicted < 0.0 · the gain over caps is resolved
- **no data** [win] — diff_random_ci_low (abort_rule) = –, predicted < 0.0 · the signal carries information beyond elapsed tokens
- **no data** [win] — loss_test_p (abort_rule) = –, predicted < 0.05 · lost-correct rate certified below 5%
- **no data** [win] — saved_tokens_lower_bound (abort_rule) = –, predicted < 500 · the saving is certified above 500 tokens per attempt
- **no data** [kill] — diff_frontier_ci_high (abort_rule) = –, predicted < 0.02 · a 2-point gain over caps is ruled out
- **no data** [kill] — diff_random_ci_high (abort_rule) = –, predicted < 0.02 · a 2-point gain over random abandonment is ruled out
_Left out as null / non-numeric in metrics.json: diff_frontier (1), diff_frontier_ci_high (1), diff_frontier_ci_low (1), diff_random_ci_high (1), diff_random_ci_low (1), loss_test_p (1), saved_tokens_lower_bound (1)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0273 (killed): On gpt-oss-120b Project Euler attempts in the no-check setting, aborting still-running attempts at one frozen checkpoint in ascending order of estimated eventual-correctness per remaining token, using whether the solver has already sent an unsubmitted-answer reminder, gives higher accuracy at matched generated tokens than random abortion at that checkpoint and than the best mixture of fixed token caps.
- C-0274 (killed): For a frozen stopping rule that must pass both a lost-correct limit and a minimum token saving, sequential betting confidence sequences need at least 15% fewer calibration problems on average than a two-look procedure using the same bounds, without certifying less often.
- C-0285 (parked): For certifying a lost-correct rate below 5% at level 0.05, an exact test on the total loss count over three seeds per problem, valid under every within-problem dependence pattern, reaches 80% power at a true 1% rate with at most 99 problems when seeds are independent, compared with 124 problems for one seed per problem.
- C-0288 (parked): On stored gpt-oss-120b Project Euler attempts from E-0107 (three seeds per problem), the correct answers lost by a frozen token cap of 24k or 16k generated tokens cluster within problems with an intraclass (beta-binomial) correlation of at least 0.3, because whether a correct attempt exceeds the cap is driven mainly by the problem's required reasoning length, which would remove most of the three-attempt calibration gain predicted by E-0154.
- C-0289 (parked): For gpt-oss-120b on Project Euler with three parallel attempts and plurality selection in the no-check setting, cancelling all three when every one is still running at a checkpoint (16,000 generated tokens, or 12,000 if 16,000 lacks precision) loses at most 20% as many correct problems per saved token as randomly cancelling unfinished attempts at the same checkpoint.
  - G-0046: engine KILL verdict of E-0151: kill condition met: mean_calibration_problems betting vs two_look (relative) = 0.08234 (> -0.03: met)
  - G-0047: In the audited CPU simulation E-0151 (10,000 paired runs, lost-correct rate 1%) the implemented plug-in betting procedure needed 159.8 calibration problems on average versus 147.7 for the two-look exact test and certified 71.7% versus 89.2% of runs, so it was dominated by both the two-look and the fixed n=124 procedure; it was cheaper only when the lost-correct rate was exactly zero.
  - G-0048: engine KILL verdict of E-0150: kill condition met: diff_random_ci_high abort_rule = 0.003931 (< 0.02: met); diff_frontier_ci_high abort_rule = 0.003573 (< 0.02: met)
  - G-0049: In the audited replay E-0150 (119 held-out problems x 3 seeds) the rule was 0.33 points below matched random cancellation (95% CI -1.20 to +0.39) and 0.39 points below the fixed-cap frontier (-1.33 to +0.36), saving 131 tokens per attempt while losing three correct answers; reminded attempts have lower correctness but 3-4 times fewer remaining tokens, so cancelling them is never efficient per token.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$2.16 · 2.29M tok | Codex 2 calls (6.2-sol 2) · 112.3k fresh of 782.1k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
