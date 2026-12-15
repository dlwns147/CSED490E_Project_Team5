# E-0196 — Locate decisive Lean translation tokens

**prediction not met** · not run yet

- Tests **C-0350** (hypothesis, now hypothesized): Among held-out, guard-passing, unfaithful first translations of matching and geometry theorems by Qwen3-4B, the three lowest-margin structural Lean token positions locate a dominant drop of at least 0.50 in conditional completion faithfulness more often than three uniformly selected structural positions.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — lift_point_lower (margin) = -0.09365, predicted > 0.3 · The conservative point estimate warrants policy work.

![lift_point_lower](figures/prediction-1.svg)

- **not met** [win] — lift_ci_low (margin) = -0.1071, predicted > 0.0 · Paired evidence clears uniform slots.

![lift_ci_low](figures/prediction-2.svg)

- **not met** [kill] — lift_ci_high (margin) = 0.9333, predicted < 0.3 · Even optimistic evidence excludes the useful lift.

![lift_ci_high](figures/prediction-3.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$0.92 · 465.3k tok | Codex 2 calls (6.2-sol 2) · 136.1k fresh of 1.88M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
