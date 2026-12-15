# E-0208 — Veto-screened stopping and first-survivor voting on stored E-0177 draws

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0369** (solution, now hypothesized): On 111 theorems with 32 stored Qwen3-4B Lean translation draws each, drawing in order, discarding translations refuted by a frozen candidate-only 5-CPU-second finite counterexample search, and stopping when one surviving meaning class has two draws (cap 8, fallback earliest-tie survivor plurality) cuts mean charged model tokens by at least 25% against fixed-8 vetoed plurality with exact-statement faithful selection no more than 5 points lower, and sits above the capped first-survivor frontier at matched mean tokens (extension (i); the same rule without the veto and with syntax-only keys is the no-check arm).
- Tests **C-0370** (hypothesis, now hypothesized): Among stored Qwen3-4B Lean translations that survive a frozen candidate-only finite counterexample veto, wrong survivors concentrate in one true-but-weaker meaning class per theorem, so survivor plurality at 8 draws exceeds the first survivor by less than 5 points in exact-statement faithful selection, as predicted from held-out survivor class shares, while the first survivor with stopping uses at most half the charged tokens of fixed-8 vetoed plurality (extension (i)).

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — tokens_stop_veto (stop_veto vs fixed8_veto_plurality, relative) = –, predicted < -0.25 · stopping uses at least 25% fewer charged tokens than fixed-8 vetoed plurality
- **no data** [win] — acc_diff_vs_fixed8_ci_low (stop_veto) = –, predicted < -0.05 · accuracy is non-inferior to fixed-8 vetoed plurality within 5 points (3 points is unreachable at 111 theorems)
- **no data** [win] — acc_diff_vs_first_survivor_matched_ci_low (stop_veto) = –, predicted < 0.0 · the stopping rule lies above the first-survivor frontier at matched mean tokens
- **no data** [kill] — acc_diff_vs_first_survivor_matched_ci_high (stop_veto) = –, predicted < 0.05 · a gain of 5 points over first survivor is excluded, so a repeat does not earn its tokens
- **no data** [win] — acc_diff_vote8_vs_first_ci_high (vote8_veto) = –, predicted < 0.05 · survivor voting does not beat the first survivor by 5 points
- **no data** [win] — tokens_first_survivor (first_survivor vs fixed8_veto_plurality, relative) = –, predicted < -0.5 · submitting the first survivor uses at most half the charged tokens
- **no data** [kill] — acc_diff_vote8_vs_first_ci_low (vote8_veto) = –, predicted < 0.03 · voting clearly pays, so survivors are diffuse
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$1.15 · 698.2k tok | Codex 2 calls (6.2-sol 2) · 93.1k fresh of 807.7k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
