# E-0206 — Preference training on refuted translations vs survivor-only SFT at matched compute

**prediction not checked** · not run yet

- Tests **C-0365** (solution, now hypothesized): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B by preference optimization on pairs of (countermodel-surviving translation, countermodel-refuted translation of the same prompt) gives a higher one-shot rate of faithful, Lean-proved statements than supervised fine-tuning on the same surviving positives at matched training compute, in the standard no-check setting at answer time.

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

- **no data** [win] — gain_vs_sft_double_point (preference) = –, predicted < 0.05 · At least 5 points over the compute-matched SFT control.
- **no data** [win] — gain_vs_sft_double_lcb (preference) = –, predicted < 0.0 · The clustered lower bound excludes no gain.
- **no data** [win] — token_ratio_vs_sft (preference) = –, predicted < 1.1 · One-shot tokens within 10% of the supervised arm.
- **no data** [kill] — gain_vs_sft_double_ucb (preference) = –, predicted < 0.02 · Negatives add nothing decision-relevant.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$0.61 · 1.26M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
