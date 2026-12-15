# E-0102 — Fresh Qwen3-4B capability and reward screen

**prediction not checked** · audit ✗ failed · 5.02 GPU-h (self_reported)


## 1. What the idea changes

```mermaid
flowchart LR
  P["Frozen development problems"] --> Q["Qwen3-4B, no tools"]
  Q --> T["Fresh traces (changed)"]
  T --> G["Offline correctness audit"]
  T --> R["Shortness, finish, majority scores"]
  G --> W["Within-state vs between-state alignment"]
  R --> W
  T --> C["Tokens and execution costs"]
  W --> D["Capability and precision decision"]
  C --> D
```

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

### Accuracy vs mean generated tokens, Qwen3-4B on 64 MathConstruct development problems

![Accuracy vs mean generated tokens, Qwen3-4B on 64 MathConstruct development problems](results/figures/acc_tokens.png)

The measured point is the unchanged model (8 attempts per problem, 16,384-token cap). The other points are hypothetical panels reweighted by exp(eta x reward), eta in {1, 2, 4, 8}, for the termination-controlled shortness reward, the finish-only reward and the majority reward. They are not trained policies. **How to read:** Moving up and to the left is better. Every reward moves the panel only a little, because 77% of attempts hit the cap and receive zero reward.

### Generated tokens per attempt, by problem and outcome

![Generated tokens per attempt, by problem and outcome](results/figures/length_by_outcome.png)

Problems are sorted by the number of correct attempts (out of 8). Colour marks correct, wrong and capped attempts. **How to read:** Most problems have all 8 attempts at the 16,384-token cap. Correct attempts are concentrated in a few problems and are shorter.

### Within-state correctness-shortness covariance W per problem

![Within-state correctness-shortness covariance W per problem](results/figures/w_by_problem.png)

W is computed for each problem from its 8 attempts. Only problems with mixed outcomes can be non-zero. **How to read:** The few non-zero W values have both signs and cancel out. The panel mean is -0.0007, inside the ±0.010 equivalence band.

## Model usage

- Running and auditing: Claude 16 calls · ≈$0.28 · 1.41M tok | Codex 2 calls (6-astra 2) · 115.5k fresh of 580.2k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 4 calls · ≈$3.18 · 3.35M tok | Codex 5 calls (6-astra 5) · 310.2k fresh of 2.40M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
