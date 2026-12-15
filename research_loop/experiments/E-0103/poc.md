# E-0103 — hard-cap truncation replay and real-server prefix agreement (dry run)

**prediction not checked** · audit ✓ passed · 0.48 GPU-h (self_reported)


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

### Where same-seed runs stop sharing tokens

![Where same-seed runs stop sharing tokens](results/figures/prefix_divergence.png)

Each dot is one problem (seed 141): the generated-token index at which the direct 8,000-token run first differs from the 38,000-token run replayed to 8,000 tokens. **How to read:** Dots near 0 mean the two same-seed runs diverge almost immediately; a star at 8,000 means they agree on the whole capped stream.

### How many attempts are still running at each cutoff

![How many attempts are still running at each cutoff](results/figures/reach_probability.png)

Share of the 45 default-mode 38k attempts (10 Euler + 5 MathConstruct problems x 3 seeds) whose replay at the cutoff ends at the cap without a submission. **How to read:** A low curve means a cutoff rarely binds, so moving it changes little.

## Model usage

- Running and auditing: Claude 4 calls · ≈$0.02 · 319.4k tok | Codex 1 calls (6-astra 1) · 94.0k fresh of 730.8k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.84 · 1.57M tok | Codex 2 calls (6-astra 2) · 131.9k fresh of 945.4k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
