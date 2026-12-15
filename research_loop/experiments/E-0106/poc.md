# E-0106 — cap-association probes and fixed-history logprob comparison (gpt-oss-120b, vLLM)

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)


## 1. What the idea changes

```mermaid
flowchart LR
  L["E-0103 stored logs: logprobs, divergence"] --> F["free CPU checks"]
  P1["Pilot 1: caps 1k/8k/38k at fixed histories and 180 problem-seeds"] --> H["cap-pair vs identical-pair reproducibility (descriptive)"]
  F --> V{"cap-associated change?"}
  H --> V
  P2["Pilot 2: 510 fresh logged Euler attempts, cap 38k"] --> R["replay at 8k to 38k (conditional)"]
  V --> R
  R --> S["tau2, zeta1, zeta2: projected K=6 MDE for C-0146 vs RESTART"]
  P2 --> Z["hazard clocks: per-call, per-token, call index; termination recode"]
  S --> G{"admit full bank? (needs direct 16k subset arm)"}
```

## 2. Prediction vs result

_No machine-readable prediction in the prereg (`predictions` block)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 4 calls · ≈$0.09 · 100.2k tok | Codex 3 calls (6-astra 3) · 162.1k fresh of 791.1k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.45 · 1.94M tok | Codex 1 calls (6-astra 1) · 53.3k fresh of 256.1k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
