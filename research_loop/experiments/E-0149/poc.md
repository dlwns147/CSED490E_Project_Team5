# E-0149 — can a judged split beat one long proof attempt by a measurable amount?

**prediction not met** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0271** (hypothesis, now parked): For hard natural-language proofs at matched mean charged tokens, a finite-attempt model with the judge's true-accept and false-accept rates and a first-completed-proof fallback predicts on held-out problems whether generating several capped proofs and selecting one with the judge (a with-check comparator) is more accurate than one uninterrupted attempt.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** — best_split_gain_ub95_points (judged_split) = 0, predicted > 7.0 · Only a predicted gain above about 7 accuracy points could be detected with about 400 problems.

![best_split_gain_ub95_points](figures/prediction-1.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0272 (parked): On natural-language proofs with human validity labels, majority-of-three judging by gpt-oss-120b does not improve fully charged proof selection over one judge call plus spending the saved tokens on more generation, because repeated judgments of the same proof are strongly dependent.
  - G-0045: E-0149 gave a 95% upper bound of 0.0 accuracy points for the best judged allocation against one uninterrupted attempt at matched tokens (threshold 7 points; 30 problems). Comparable splits with two or three attempts lost 13.5 to 25.1 points. This is not a refutation: accuracy was modeled rather than graded, budgets above a 48k-capped attempt had no baseline, and repeat judging was never run.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 52.1k fresh of 394.6k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$2.08 · 1.91M tok | Codex 2 calls (6.2-sol 2) · 92.4k fresh of 676.5k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
