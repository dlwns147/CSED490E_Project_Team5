# E-0200 — MAMO ComplexLP answer-key swap on identical outputs

**prediction not met** · not run yet

- Tests **C-0360** (hypothesis, now hypothesized): On MAMO ComplexLP, rescoring identical sampled outputs of Qwen2.5-7B and its RLVR checkpoint Qwen-2.5-7B-SimpleRL-Zoo against the independently corrected SIRL answer key shrinks the base-minus-RLVR pass@64 gap by at least 30% relative to the original key, because RLVR sharpens the answer distribution (exponent beta>1) and tilts it only toward truly correct answers (eta>0), so non-modal mass that sometimes matches a wrong original key is removed without compensation.
- Tests **C-0361** (hypothesis, now hypothesized): Any change in the base-minus-RLVR pass@64 gap between the original and corrected MAMO ComplexLP answer keys is produced by the answer reader or by truncation of outputs rather than by the keys, so it vanishes when unresolved attempts are scored as all-miss or all-hit under both keys.

## 1. What the idea changes

```mermaid
flowchart LR
  P[211 original prompts] --> M1[Qwen2.5-7B x128]
  P --> M2[SimpleRL-Zoo x128]
  M1 --> S[identical outputs]
  M2 --> S
  S --> K1[original key]
  S --> K2["corrected key (changed)"]
  K1 --> C[C = 0.70 D_old - D_corr]
  K2 --> C
```

## 2. Prediction vs result

- **not met** [win] — C_lo95 (key_swap) = 0, predicted > 0.0 · The 95% lower bound of C = 0.70*D_old(64) - D_corr(64) is above zero, so the correction removed at least 30% of an established gap, under the robust reader bounds.

![C_lo95](figures/prediction-1.svg)

- **not met** [kill] — C_hi95 (key_swap) = 0, predicted < 0.0 · The upper bound is below zero with a crossover established, so 30% shrinkage is ruled out for this correction set and checkpoint pair.

![C_hi95](figures/prediction-2.svg)

- **not met** — robust_C_lo (key_swap) = 0, predicted < 0.0 · If the reader-bound interval spans zero the effect is reader-sensitive and C-0361 stays unresolved.

![robust_C_lo](figures/prediction-3.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.34 · 349.5k tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
