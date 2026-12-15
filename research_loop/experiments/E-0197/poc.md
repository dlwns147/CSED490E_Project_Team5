# E-0197 — First-step completion reward at matched divergence

**prediction not met** · not run yet

- Tests **C-0357** (hypothesis, now hypothesized): For one fixed Qwen3-4B low-rank adapter initialization on MathConstruct, when a disjoint calibration split forecasts a positive AdamW-to-stochastic-gradient-descent reward efficiency ratio of at most 0.30, the first zero-moment AdamW step gains less than 65% as much end-of-sequence reward as the first stochastic gradient descent step at 0.02 nats of forward divergence per capped attempt.

## 1. What the idea changes

```mermaid
flowchart LR
  F[Fit rollouts] --> G[Shared reward gradient]
  G --> A[First AdamW step]
  G --> S[First SGD step]
  C[Calibration traces] --> M[Freeze forecast and match KL]
  A --> M
  S --> M
  M --> Z["Size for large-gap contrast (changed)"]
  Z --> E[Fresh paired evaluation]
  E --> O[Reward, offline accuracy, tokens]
```

## 2. Prediction vs result

- **not met** [win] — gap_win_lcb (mathconstruct) = 0, predicted > 0.0 · A valid comparison bounds the AdamW gain below 65% of the SGD gain.

![gap_win_lcb](figures/prediction-1.svg)

- **not met** [kill] — gap_kill_lcb (mathconstruct) = 0, predicted > 0.0 · A valid comparison bounds the AdamW gain above 65% of the SGD gain.

![gap_kill_lcb](figures/prediction-2.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude – | Codex 1 calls (6.2-sol 1) · 41.4k fresh of 329.2k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
