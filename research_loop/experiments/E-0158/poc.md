# E-0158 — Verify the supply of computed case splits

**prediction not met** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0275** (hypothesis, now parked): On existing numerical math problems whose statements require computing a value before selecting a mathematical case, revealing a model-written program's intermediate value permits a revision policy to exceed the accuracy of frozen baseline mixtures at matched charged tokens and to outperform the same revision policy with the value masked.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** — panel_ready (supply) = 0, predicted > 0.5 · At least one benchmark provides 90 verified evaluation clusters and 10 separate verified development clusters.

![panel_ready](figures/prediction-1.svg)

- **met** — panel_ruled_out (supply) = 1, predicted > 0.5 · Every screened benchmark has at least one split whose eligible supply is bounded below the required count.

![panel_ruled_out](figures/prediction-2.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6.2-sol 2) · 102.3k fresh of 660.7k tok
- The iteration that designed it (shared with any other experiment it designed): Claude – | Codex 1 calls (6.2-sol 1) · 107.7k fresh of 1.03M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
