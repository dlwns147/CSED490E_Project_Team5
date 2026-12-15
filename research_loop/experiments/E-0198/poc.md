# E-0198 — Does correct length predict 64-draw losses?

**prediction not checked** · not run yet

- Tests **C-0358** (hypothesis, now hypothesized): Among math problems solved at least once in 64 draws from a released base checkpoint, normalized median correct-response length improves prediction of zero successes in 64 draws from the corresponding length-trained checkpoint within benchmark and exact observed base success count.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — qualified_pairs (length_vs_rarity) = –, predicted < 1.5 · Both pairs show a decision-relevant ranking gain.
- **no data** [kill] — precise_failed_pairs (length_vs_rarity) = –, predicted < 0.5 · At least one pair rules out a two-point gain.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$0.55 · 402.6k tok | Codex 2 calls (6.2-sol 2) · 163.0k fresh of 2.11M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
