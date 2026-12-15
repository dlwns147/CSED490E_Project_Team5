# E-0204 — DPO on refuted translations vs survivor-only SFT (Qwen3-4B, bipartite matching lemmas)

**prediction not met** · audit ✗ failed · 0.151 GPU-h (measured)

- Tests **C-0365** (solution, now hypothesized): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B by preference optimization on pairs of (countermodel-surviving translation, countermodel-refuted translation of the same prompt) gives a higher one-shot rate of faithful, Lean-proved statements than supervised fine-tuning on the same surviving positives at matched training compute, in the standard no-check setting at answer time.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **met** [win] — dpo_minus_sft_faithful_rate (dpo) = 0.1, predicted > 0.05 · A gain of at least 5 points in one-shot faithful, Lean-proved rate over survivor-only SFT at matched steps.

![dpo_minus_sft_faithful_rate](figures/prediction-1.svg)

- **met** [win] — dpo_minus_sft_faithful_rate_lo95 (dpo) = 0.08875, predicted > 0.0 · The paired theorem-clustered 95% lower bound excludes zero.

![dpo_minus_sft_faithful_rate_lo95](figures/prediction-2.svg)

- **met** [win] — dpo_over_sft_token_ratio (dpo) = 1, predicted < 1.1 · One-shot token cost stays within 10% of the SFT arm.

![dpo_over_sft_token_ratio](figures/prediction-3.svg)

- **met** [win] — n_fixture_pass_of_3 (dpo) = 3, predicted > 2.5 · Known-answer tests pass; otherwise the run is infeasible, not informative.

![n_fixture_pass_of_3](figures/prediction-4.svg)

- **not met** [kill] — dpo_minus_sft_faithful_rate_hi95 (dpo) = 0.1113, predicted < 0.02 · The paired upper bound is below +0.02: refuted negatives add nothing worth keeping.

![dpo_minus_sft_faithful_rate_hi95](figures/prediction-5.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 3 calls · ≈$0.48 · 434.9k tok | Codex 2 calls (6.2-sol 2) · 68.6k fresh of 513.3k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.58 · 1.19M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
