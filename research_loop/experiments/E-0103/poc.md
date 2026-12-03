# E-0103 — hard-cap truncation replay and real-server prefix agreement (dry run)

**prediction not checked** · not run yet


## 1. What the idea changes

```mermaid
flowchart LR
  P[15 dry-run problems] --> S[unmodified solve, cap 38k]
  W["transport-level logger: every HTTP attempt"] --> S
  S --> L[event log]
  L --> C{"three classes"}
  C -->|conditionally replayable| T["truncate(log, tau), hard-cap rule (changed)"]
  C -->|unresolved| U[unidentified weight]
  D["direct same-seed run, T.CAP = 8k (directly observed)"] --> K[prefix agreement I7]
  B[batch-invariant server] --> K2[prefix agreement I8]
  M[prefix-consistent mock] --> F[mock differential test I1]
  T --> F
```

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1.57M tok · 2 calls · ≈$1.84 | Codex 945.4k tok · 2 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
