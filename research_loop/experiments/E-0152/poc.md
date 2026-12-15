# E-0152 — Routing headroom among math solving modes

**prediction not checked** · audit ✗ failed · 1.94 GPU-h (self_reported)


## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

### Accuracy vs charged tokens, four solving modes, evaluation split

![Accuracy vs charged tokens, four solving modes, evaluation split](results/figures/frontier.png)

gpt-oss-20b, 3 seeds per problem; arms are means over problems and seeds. Boxed-only (registered) scoring. Selector and oracle points are at the primary budget (dev code-allowed mean cost); the registered frozen-mixture comparator is undefined (one dominating arm per benchmark). **How to read:** Euler test accuracy is near zero for every mode (floor effect). On AIME the code arms dominate the text arms; the hindsight oracle (triangle) is far above the cross-fitted selector (star).

### Per-session outcome shares by arm

![Per-session outcome shares by arm](results/figures/outcomes.png)

Evaluation sessions, 3 seeds; share correct, answered wrong, and hit the 8,192-token generation cap. **How to read:** Text high effort hits the cap in every Euler session and most AIME sessions; code arms rarely hit the cap on AIME.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$0.92 · 975.5k tok | Codex 3 calls (6.2-sol 2 · 6-luna 1) · 163.3k fresh of 1.61M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
