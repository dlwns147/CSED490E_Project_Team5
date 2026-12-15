# E-0156 — Reveal a computed value before program revision

**prediction not checked** · audit ✗ failed · 0 GPU-h (self_reported)

- Tests **C-0275** (hypothesis, now parked): On existing numerical math problems whose statements require computing a value before selecting a mathematical case, revealing a model-written program's intermediate value permits a revision policy to exceed the accuracy of frozen baseline mixtures at matched charged tokens and to outperform the same revision policy with the value masked.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — frontier_gain_accuracy (revealed) = –, predicted < 0.15 · The revealed policy clears the investment threshold against the strongest measured mixture affordable at 8,192 charged tokens per problem.
- **no data** [win] — frontier_gain_lb95 (revealed) = –, predicted < 0.0 · The simultaneous interval supports positive frontier gain.
- **no data** [win] — matched_reveal_minus_mask_lb95 (revealed) = –, predicted < 0.0 · Revealing the value improves accuracy at equal mean charged tokens.
- **no data** [win] — native_reveal_minus_mask_lb95 (revealed) = –, predicted < 0.0 · The same-program contrast is positive before differences in mixture weights can influence it.
- **no data** [kill] — frontier_gain_ub95 (revealed) = –, predicted < 0.15 · The simultaneous interval excludes the gain needed to confirm the policy at the registered budget.
- **no data** [kill] — matched_reveal_minus_mask_ub95 (revealed) = –, predicted < 0.0 · The simultaneous interval excludes a positive contribution from revealing the value at equal mean cost.
_Left out as null / non-numeric in metrics.json: frontier_gain_accuracy (1), frontier_gain_lb95 (1), frontier_gain_ub95 (1), matched_reveal_minus_mask_lb95 (1), matched_reveal_minus_mask_ub95 (1), native_reveal_minus_mask_lb95 (1)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.29 · 261.8k tok | Codex 4 calls (6.2-sol 2 · 6-luna 2) · 150.0k fresh of 1.63M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
