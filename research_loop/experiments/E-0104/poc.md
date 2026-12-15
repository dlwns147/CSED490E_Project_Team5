# E-0104 — preparation and dry run for the reader-validity check (T08)

**prediction not checked** · audit ✓ passed · 0 GPU-h (self_reported)


## 1. What the idea changes

```mermaid
flowchart LR
  G["E-0102 graded rows (answer_text, finish, L)"] --> W[whitelist loader: no labels]
  W --> P["rho_ref: reference type + get_depth (contract B)"]
  W --> C["rho_S coerce: public type + depth (contract S, changed)"]
  W --> V["rho_S valid: exact depth or one-level wrap, else reject (changed)"]
  P --> R["F, R=F*S, Z, majority"]
  C --> R
  V --> R
  R --> T["field-status strata: match / conflict / int-set / str-or-None depth 0 / ref-undefined / unspecified"]
  R --> K["frozen coefficients T_F, T_R, W_R, T_M"]
  K --> Y["Y* review by max abs c, bounds L,H"]
```

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 4 calls · ≈$1.48 · 1.68M tok | Codex 4 calls (6-astra 4) · 236.5k fresh of 1.40M tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.58 · 1.43M tok | Codex 2 calls (6-astra 2) · 145.0k fresh of 918.6k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
