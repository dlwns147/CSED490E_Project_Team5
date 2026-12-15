# E-0161 — L1-style length RL versus the frozen frontier (pilot)

**prediction not checked** · not run yet

- Tests **C-0295** (hypothesis, now hypothesized): For Qwen3-4B on held-out MathConstruct families with a 16,384-token cap, six LoRA steps of an L1-style gold-label length reward do not gain 3 or more accuracy points over mixtures of frozen decoding policies at matched mean tokens.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — acc_excess_ub95 (trained_minus_frozen) = –, predicted < 0.03 · A gain of 3 accuracy points or more over the frozen mixture is excluded.
- **no data** [kill] — acc_excess_lb95 (trained_minus_frozen) = –, predicted < 0.0 · A resolved positive gain contradicts the claim that the arm is on or below the frozen frontier.
- **no data** — acc_excess (trained_minus_instructed_base) = –, predicted < 0.0 · Separates the effect of training from the effect of the length instruction.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.86 · 2.08M tok | Codex 2 calls (6.2-sol 2) · 93.9k fresh of 922.3k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
