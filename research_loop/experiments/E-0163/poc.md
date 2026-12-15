# E-0163 — Paired Part P proof baseline suite

**HOLD (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0298** (hypothesis, now parked): On held-out hard natural-language proof problems, one fixed self-verification and refinement pass on frozen gpt-oss-120b yields higher blind strict-valid accuracy than the strongest uninterrupted-generation mixture at the same mean charged token cost.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — human_matched_delta_ci_low (refinement) = –, predicted < 0.0 · The lower paired confidence bound places refinement above the strongest matched-cost uninterrupted mixture.
- **no data** [kill] — human_matched_delta_ci_high (refinement) = –, predicted < 0.0 · The upper paired confidence bound places refinement below the strongest matched-cost uninterrupted mixture.
_Left out as null / non-numeric in metrics.json: human_matched_delta_ci_high (1), human_matched_delta_ci_low (1)._

## 3. Figures from the run

### Strict-judge validity vs mean charged tokens

![Strict-judge validity vs mean charged tokens](results/figures/acc_tokens.png)

Mean over problems, 95% paired problem-bootstrap bars on both axes; judge-only accuracy, human labels pending. **How to read:** Blue = uninterrupted single attempts at 16k/32k/48k/96k caps; red = one critique plus one rewrite; green = best of two with verifier.

## Model usage

- Running and auditing: Claude 4 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 76.9k fresh of 664.4k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$0.83 · 1.25M tok | Codex 2 calls (6.2-sol 2) · 143.9k fresh of 1.44M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
