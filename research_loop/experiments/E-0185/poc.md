# E-0185 — Live fixed-budget closure on Project Euler

**prediction met** · not run yet

- Tests **C-0290** (problem, now open): Baseline suite B0 (PI 2026-12-04: 'are you measuring baselines for comparison?'; CHARTER section 4 required recent baselines). Measure, on the same problems, seeds, caps and token accounting as our arms, an accuracy-tokens table per Part that every later claim must cite: Part A (gpt-oss-20b/120b; Euler, MathConstruct, AIME): DeepConf online (arXiv:2508.15260), EAT early exit (arXiv:2509.26522), s1 budget forcing (arXiv:2501.19393), ESC / ASC, short-m@k online (arXiv:2505.17813), against one attempt and RESTART. Part B (Qwen3-4B, MathConstruct held-out families, E-0147's budget and split): length-penalty RL (L1-LCPO arXiv:2503.04697 / ShorterBetter), TTRL majority reward (arXiv:2504.16084), gold-answer RLVR, beside E-0147's finish-short policy and best frozen decoding. Part P (E-0114 proof bank or fresh hard proofs): DeepSeekMath-V2-style generate-then-self-verify (arXiv:2511.22570) and generative-verifier best-of-n (arXiv:2511.13027) at matched tokens against one long attempt. GPU on gpu-server first (free GPUs now) else Slurm; report tokens, finish/cap rates and logprob clues beside accuracy; state any baseline not run as a gap.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **met** — incomplete_or_unreconciled_keys (heldout) = 0, predicted < 1.0 · Every scheduled problem–seed–arm key must have a terminal outcome and a reconciled usage ledger.

![incomplete_or_unreconciled_keys](figures/prediction-1.svg)

## 3. Figures from the run

### Held-out Euler accuracy against billed tokens, gpt-oss-20b, three live policies

![Held-out Euler accuracy against billed tokens, gpt-oss-20b, three live policies](results/figures/accuracy_tokens.png)

160 held-out Euler problems, seeds 181 and 182 averaged within problem; bars are 95% problem-clustered bootstrap intervals. **How to read:** Left uses gross billed tokens (every call's full prompt plus generated tokens), right uses generated tokens only. Upper left is better.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 78.8k fresh of 909.2k tok
- The iteration that designed it (shared with any other experiment it designed): Claude – | Codex 3 calls (6-luna 2 · 6.2-sol 1) · 116.2k fresh of 1.28M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
