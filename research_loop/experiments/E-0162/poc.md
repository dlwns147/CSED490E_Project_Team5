# E-0162 — TTRL-style majority-reward RL versus the frozen frontier (pilot)

**prediction not checked** · not run yet

- Tests **C-0296** (hypothesis, now hypothesized): For Qwen3-4B on held-out MathConstruct families, six LoRA steps with a TTRL-style plurality reward over eight attempts do not gain 3 or more accuracy points over token-matched frozen decoding, because the reward mainly credits completion and carries little correctness information among submitted answers.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — acc_excess_ub95 (trained_minus_frozen) = –, predicted < 0.03 · A gain of 3 accuracy points or more over the frozen mixture is excluded.
- **no data** [kill] — acc_excess_lb95 (trained_minus_frozen) = –, predicted < 0.0 · A resolved positive gain contradicts the claim that majority reward is on or below the frozen frontier.
- **no data** — cond_cov_reward_correct (submitted_step1) = –, predicted < 0.0 · Shows whether the reward favours correct answers among submitted attempts.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.86 · 2.08M tok | Codex 2 calls (6.2-sol 2) · 93.9k fresh of 922.3k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
