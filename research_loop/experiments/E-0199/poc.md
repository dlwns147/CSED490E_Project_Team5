# E-0199 — does sharing an edge set add a translation penalty?

**prediction not checked** · not run yet

- Tests **C-0359** (hypothesis, now hypothesized): When Qwen3-4B (thinking mode) translates English bipartite-graph theorems into the project's declarative statement language with gold symbol declarations supplied, the shortfall of its whole-statement faithful rate below the product of its standalone clause faithful rates is at least 0.10 larger on theorems whose premises share an edge set than on matched twin theorems that give each premise its own edge set.

## 1. What the idea changes

```mermaid
flowchart LR
  T[reference theorem] --> U["unshared twin: one edge set per premise (changed)"]
  T --> W1[whole draw, gold symbols]
  U --> W2[whole draw, gold symbols]
  T --> C1[clause draws alone]
  U --> C2[clause draws alone]
  W1 & W2 & C1 & C2 --> G[two-way equivalence grader]
  G --> D["Delta = shortfall(shared) minus shortfall(unshared)"]
```

## 2. Prediction vs result

- **no data** [win] — delta_point (twins) = –, predicted < 0.1 · Shared-twin shortfall exceeds unshared by the card's size.
- **no data** [win] — delta_ci_low (twins) = –, predicted < 0.0 · Cluster-bootstrap lower bound excludes zero.
- **no data** [win] — delta_failure_bound_ci_low (twins) = –, predicted < 0.0 · Gap survives the worst-case relabelling of malformed and truncated draws.
- **no data** [win] — unshared_gap_abs (twins) = –, predicted < 0.05 · Zero-sharing calibration: the product fits the unshared twin.
- **no data** [win] — g_hat (twins) = –, predicted < 0.85 · Multiplier (shared w/product over unshared w/product) at most 0.85.
- **no data** [win] — logloss_gain_vs_product_ci_low (twins) = –, predicted < 0.0 · Held-out g model beats the pure product.
- **no data** [win] — logloss_gain_vs_const_ci_low (twins) = –, predicted < 0.0 · Beats the constant-rate model.
- **no data** [win] — logloss_gain_vs_length_ci_low (twins) = –, predicted < 0.0 · Beats the English-length logistic.
- **no data** [kill] — delta_ci_high (twins) = –, predicted < 0.1 · A 10-point shared-object shortfall is excluded.
_Left out as null / non-numeric in metrics.json: delta_ci_high (1), delta_ci_low (1), delta_failure_bound_ci_low (1), delta_point (1), g_hat (1), logloss_gain_vs_const_ci_low (1), logloss_gain_vs_length_ci_low (1), logloss_gain_vs_product_ci_low (1), unshared_gap_abs (1)._

## 3. Figures from the run

### Stage 0 faithful and well-formed shares by arm

![Stage 0 faithful and well-formed shares by arm](results/figures/stage0_rates.png)

10 fit theorems and their unshared twins, 32 draws per arm, Qwen3-4B thinking mode; bars faithful share, dots well-formed share. **How to read:** Only about 17 percent of premise-clause draws and 43 percent of whole draws are well-formed, so the clause product is near zero and the product-minus-whole gap is not interpretable; stage 1 was not run.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.44 · 535.8k tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
