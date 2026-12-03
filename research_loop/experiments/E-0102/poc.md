# E-0102 — Fresh Qwen3-4B capability and reward screen

**prediction not checked** · not run yet


## 1. What the idea changes

```mermaid
flowchart LR
  P["Frozen development problems"] --> Q["Qwen3-4B, no tools"]
  Q --> T["Fresh traces (changed)"]
  T --> G["Offline correctness audit"]
  T --> R["Shortness, finish, majority scores"]
  G --> W["Within-state vs between-state alignment"]
  R --> W
  T --> C["Tokens and execution costs"]
  W --> D["Capability and precision decision"]
  C --> D
```

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 1.13M tok · 11 calls · ≈$0.27 | Codex 214.5k tok · 1 calls
- The iteration that designed it (shared with any other experiment it designed): Claude 3.35M tok · 4 calls · ≈$3.18 | Codex 2.40M tok · 5 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
