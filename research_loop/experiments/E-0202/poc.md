# E-0202 — Does schema masking after reasoning lower formal-statement faithfulness?

**prediction not met** · not run yet

- Tests **C-0362** (hypothesis, now hypothesized): When Qwen3-4B reasons freely and only its final JSON statement block is token-masked to the statement-language schema, the share of finite-model-faithful statements among accepted outputs (block closed within the cap, grammatical, guard-passing) is at least 4 points lower than under exact rejection sampling from the same thinking prefixes, as predicted by minus the covariance between faithfulness and the logged mask weight product divided by its mean.

## 1. What the idea changes

```mermaid
flowchart LR
  P[English theorem] --> T[Qwen3-4B thinking prefix, shared]
  T -->|capped| X[charged, scored as failure]
  T --> M["final block: schema-masked, log Z_t (changed)"]
  T --> U[final block: unconstrained]
  U --> R[accept if closed, in L(G), guard passes]
  M --> R2[accept if closed, in L(G), guard passes]
  R --> D[paired faithful-share contrast with label bounds]
  R2 --> D
  R --> Q[policy replay: accuracy vs tokens]
  R2 --> Q
```

## 2. Prediction vs result

- **not met** [win] — delta_win_bound (masked) = 0.04, predicted < 0.0 · max(point+0.04, upper95) of masked minus exact faithful share, at the worse label bound, is below 0: loss of at least 4 points with an interval excluding zero.

![delta_win_bound](figures/prediction-1.svg)

- **met** [kill] — delta_faithful_lower95 (masked) = 0, predicted > -0.04 · A 4-point loss is excluded under every label bound, so masking after reasoning is non-inferior at the margin.

![delta_faithful_lower95](figures/prediction-2.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.40 · 464.2k tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
