# E-0139 — overlapping vs non-overlapping re-sent input on the E-0107 Euler bank

**prediction not checked** · audit ✓ passed · 0.000561 GPU-h (measured)


## 1. What the idea changes

```mermaid
flowchart LR
  B[E-0107 stored attempts] --> R[rebuild each request prompt]
  R --> S["split input: overlap R vs non-overlap N (changed)"]
  S --> C["cost K = G + ku*N + (ku(1-h)+kc*h)*R (changed)"]
  C --> P[ONE / RESTART / RG1 replay]
  P --> D[paired shifts and kc break-even with intervals]
```

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6-astra 1) · 65.5k fresh of 404.4k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$3.06 · 3.36M tok | Codex 1 calls (6-astra 1) · 74.5k fresh of 406.5k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
