# E-0205 — Screened plurality vs plain plurality and the first-survivor frontier (E-0177 draw replay)

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0355** (solution, now hypothesized): For small-model Lean translations of true graph theorems, discarding every translation refuted by a validated candidate-only finite counterexample (one frozen 5-CPU-second random search per candidate, no retries) before the equivalence-class plurality vote raises faithful-selection of the exact submitted statement at eight draws by at least 5 points over plain eight-draw plurality at zero extra model tokens (extension (i): external checker).
- Tests **C-0364** (solution, now parked): After the countermodel veto, taking the plurality class among surviving Lean translations at eight draws and submitting its earliest draw selects a faithful statement at least 5 points more often than taking the first surviving draw, on the same 111 theorems and the same 8-draw subsets (extension (i): external checker).

## 1. What the idea changes

```mermaid
flowchart LR
  D[8 to 32 stored draws] --> W[candidate-only witness search]
  W --> V[drop refuted draws (changed)]
  V --> P[plurality over survivors]
  V --> F[first survivor frontier]
  P --> C[paired comparison at matched tokens]
  F --> C
```

## 2. Prediction vs result

- **no data** [win] — gain_vs_plain_point (screened_plurality) = –, predicted < 0.05 · At least 5 points over plain 8-draw plurality on the same draws.
- **no data** [win] — gain_vs_plain_lcb (screened_plurality) = –, predicted < 0.0 · The cluster-bootstrap 95% lower bound excludes no gain.
- **no data** [kill] — gain_vs_plain_ucb (screened_plurality) = –, predicted < 0.05 · The upper bound excludes a 5-point gain, so screening adds nothing worth its cost.
- **no data** [win] — gain_vs_frontier_lcb (screened_plurality) = –, predicted < 0.0 · Voting beats the best first-survivor mixture at the same charged tokens, bounds recomputed in each replicate.
- **no data** [kill] — gain_vs_frontier_ucb (screened_plurality) = –, predicted < 0.05 · The first-survivor frontier already matches voting within 5 points.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0327 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.
- C-0356 (parked): Drawing translations in order, discarding refuted ones and stopping when one surviving class has two draws (cap eight draws, fallback earliest-tie survivor plurality) cuts mean charged model tokens by at least 25% against fixed-eight vetoed plurality at faithful-selection within 3 points, and sits on or above the matched-token mixture of fixed-draw veto policies and the same stopping rule without the veto (extension (i)).

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$0.61 · 1.26M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
