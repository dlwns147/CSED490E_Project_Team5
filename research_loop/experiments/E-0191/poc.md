# E-0191 — Final-channel proof extension

**HOLD (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0345** (hypothesis, now parked): For unchecked gpt-oss-120b rigorous-solution generation, extending from 32,000 to 36,000 generated tokens only after natural final-channel entry improves proof validity over both the measured uninterrupted frontier and random extension at equal mean total tokens.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — worst_rival_valid_gain_lcb_pp (writeout) = –, predicted < 0 · Both equal-cost validity contrasts clear zero.
- **no data** [kill] — worst_rival_valid_gain_ucb_pp (writeout) = –, predicted < 0 · At least one rival excludes a positive gain.
_Left out as null / non-numeric in metrics.json: worst_rival_valid_gain_lcb_pp (1), worst_rival_valid_gain_ucb_pp (1)._

## 3. Figures from the run

### Development-split validity vs mean charged tokens, phase rule vs rivals

![Development-split validity vs mean charged tokens, phase rule vs rivals](results/figures/acc_tokens.png)

Strict offline judge (unresolved grading failures counted invalid), 140 development (the size gate kept the held-out half sealed) problems, one archived draw each; bars = 95% problem-bootstrap intervals of each arm (absolute values; the paired contrasts are in exec_report.md). **How to read:** Blue line = upper hull of uninterrupted-cap mixtures (the frontier rival); open blue circles = the measured caps; red = the phase rule; grey = random extension with the same expected charge; open diamond = best uninterrupted mixture at the phase rule's charge.

## Model usage

- Running and auditing: Claude 3 calls · ≈$0.00 · 0 tok | Codex 3 calls (6.2-sol 3) · 189.8k fresh of 1.16M tok
- The iteration that designed it (shared with any other experiment it designed): Claude 4 calls · ≈$0.77 · 476.5k tok | Codex 2 calls (6.2-sol 2) · 157.8k fresh of 1.75M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
