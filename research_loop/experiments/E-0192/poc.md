# E-0192 — Shared difficulty and restart recovery

**prediction not met** · not run yet

- Tests **C-0346** (hypothesis, now hypothesized): For unchecked gpt-oss-120b rigorous-solution generation, shared problem difficulty lowers the strict-acceptance recovery of a fresh draw on first-draw misses and keeps the archived restart contrast below a three-percentage-point gain over uninterrupted generation at equal mean charged tokens.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — suppression_lcb_pp (restart) = –, predicted < 0 · Recovery among misses is below the independence forecast.
- **no data** [win] — forecast_skill_lcb (restart) = –, predicted < 0 · Shared difficulty improves held-out recovery forecasts under the Brier loss.
- **met** [win] — matched_acceptance_gain_ucb_pp (restart) = -3.708, predicted < 3.0 · The archival contrast excludes the PI's target.

![matched_acceptance_gain_ucb_pp](figures/prediction-3.svg)

- **no data** [kill] — matched_acceptance_gain_lcb_pp (restart) = –, predicted < 3 · The archival contrast exceeds the claimed limit.
- **not met** [kill] — suppression_ucb_pp (restart) = 39.36, predicted < 0.0 · Recovery moves opposite to the shared-difficulty prediction.

![suppression_ucb_pp](figures/prediction-5.svg)

_Left out as null / non-numeric in metrics.json: forecast_skill_lcb (1), matched_acceptance_gain_lcb_pp (1), suppression_lcb_pp (1)._

## 3. Figures from the run

### Restart at 24k vs single attempts, and recovery among first-draw misses

![Restart at 24k vs single attempts, and recovery among first-draw misses](results/figures/restart_recovery.png)

Left - held-out strict-judge validity vs mean charged tokens (one archived seed pair per problem). Right - accepted second-draw rate among problems whose first draw had not finished by 24k tokens; bars = 95% problem-bootstrap intervals with model refits. **How to read:** Left, the red square vs the blue cross is the matched-cost gain. Right, observed below the independence forecast means recovery is suppressed; the shared-difficulty forecast should sit near the observed bar.

## Ruled out on the way

- C-0345 (parked): For unchecked gpt-oss-120b rigorous-solution generation, extending from 32,000 to 36,000 generated tokens only after natural final-channel entry improves proof validity over both the measured uninterrupted frontier and random extension at equal mean total tokens.
  - G-0064: The audited E-0191 development replay stopped because the 4.09-percentage-point upper bound against the matched uninterrupted frontier was below the 4.93-point minimum detectable effect for 140 held-out problems. The preregistered decision metrics were unmeasured.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 60.5k fresh of 393.9k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 4 calls · ≈$0.77 · 476.5k tok | Codex 2 calls (6.2-sol 2) · 157.8k fresh of 1.75M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
