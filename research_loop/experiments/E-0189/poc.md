# E-0189 — Adjudicated supply for paired proof certification

**prediction not met** · audit ✗ failed · 0 GPU-h (self_reported)

- Tests **C-0332** (problem, now open): It is unknown whether RobustPABench miniF2F supplies at least 88 distinct evaluation theorem families with a faithful Lean statement, a valid written original, and a step-deleted copy with a material inference gap.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** — eligible_family_lower_95 (evaluation) = 29, predicted > 87.0 · The integer lower confidence bound reaches 88 eligible evaluation theorem families.

![eligible_family_lower_95](figures/prediction-1.svg)

- **met** — eligible_family_upper_95 (evaluation) = 58, predicted < 88.0 · The integer upper confidence bound rules out 88 eligible evaluation theorem families.

![eligible_family_upper_95](figures/prediction-2.svg)

## 3. Figures from the run

### One-sided confidence bounds on eligible families

![One-sided confidence bounds on eligible families](results/figures/bounds.png)

Shaded band = one-sided 95% lower and upper confidence bounds on the number of eligible families in the 113-family frame for each possible sample count; vertical lines = the four adjudication scenarios. **How to read:** Pass 1: 12 of 32 sampled eligible; the one-sided 95% upper confidence bound is 58 families against the target of 88, and the one-sided 95% lower confidence bound is 29. These are bounds, not a count of known eligible families. Upper bounds for passes (b), (c), (d): 47, 47, 58.

## Model usage

- Running and auditing: Claude 4 calls · ≈$0.06 · 56.7k tok | Codex 4 calls (6.2-sol 3 · 6-luna 1) · 138.5k fresh of 955.6k tok
- The iteration that designed it (shared with any other experiment it designed): Claude – | Codex 1 calls (6.2-sol 1) · 129.9k fresh of 2.15M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
