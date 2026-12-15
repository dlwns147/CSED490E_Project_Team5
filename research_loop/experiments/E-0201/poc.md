# E-0201 — Route proof continuation on admitted gaps

**prediction not checked** · not run yet

- Tests **C-0363** (hypothesis, now hypothesized): On held-out competition proof problems with gpt-oss-20b and no answer-time checking, continuing only after a frozen terminal marker of an unresolved proof gap yields higher human-adjudicated proof validity than the strongest measured uniform or confidence-gated continuation mixture at equal gross token cost.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — frontier_lcb (lexical) = –, predicted < 0 · Lexical routing buys more valid proofs at equal tokens.
- **no data** [kill] — frontier_ucb (lexical) = –, predicted < 0 · A measured continuation mixture buys more valid proofs at equal tokens.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$0.64 · 485.5k tok | Codex 2 calls (6.2-sol 2) · 142.6k fresh of 1.71M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
