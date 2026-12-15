# E-0114 execution report — PSCREEN-CAL: BUDGET-INCOMPLETE (high-effort bank stopped by the budget rule)

**Summary.** The generation budget ran out before the high-effort proof bank was complete, so by the preregistered decision rule the experiment is **BUDGET-INCOMPLETE**. That outcome overrides every win and kill row, and the traces are kept for descriptive use and throughput planning.

| | Value |
|---|---|
| Problems | 30 (manifest cut from 40 to a seeded prefix of 30 by the dry-run projection rule) |
| High-effort attempts issued | 125 of 180 (rounds 0–3 complete, 5 of round 4); 55 BUDGET_CENSORED |
| Completed | 73 |
| Truncated at 48k | 52 |
| Medium arm, fork (FORCE16) phase, second judge readings | skipped by their own budget projections |
| GPU-hours | **2.59 measured** (Slurm RTXPro6000), over the 2.0 ceiling (see Deviations) |

## What ran (gpt-oss-120b, vLLM, max-model-len 65,536 asserted; Slurm RTXPro6000)
- **CPU:**
  - **prep:** manifest rebuilt; sha256 9e3a55e9… as frozen.
  - **tests:** known-answer tests 1–5 all pass (`results/tests.json`), including the single-cell screen coverage that replaced E-0108's failed test 3, and variance-component recovery.
- **Judge sanity** (40 human-labelled OPC proofs, none from manifest problems): passed.
  - Strict balanced accuracy 0.875 (TPR 0.85, TNR 0.90; requirement ≥ 0.75).
  - Score ≥ 5 balanced accuracy 0.90.
  - 0 ungraded.
  - A first attempt used a verdict parser with a bug (`sanity_run1_parserbug.json`); it was fixed before any bank generation.
- **Dry run:** passed. Token recounts and the context assertion are correct; 2 of 3 forks are non-empty.
- **Throughput projection:**
  - Measured: about 565 generated tokens/s aggregate and about 79 tokens/s per stream.
  - The bank for 40 problems was projected at 9,347 s against 4,819 s available, so the manifest was cut to its seeded prefix of 30 (the minimum allowed).
- **High-effort bank:** 7,731 s; 4.26M generated tokens. Issuing stopped at the 1.7 GPU-h limit and in-flight requests were cancelled (BUDGET_CENSORED).
- **Judge reading 1:** on all 73 completed proofs (140k judge tokens).

## Descriptive results (not decision-bearing; `results/descriptive.json`)

| Quantity | Value |
|---|---|
| Completed proof length | median 24.3k tokens (IQR 13.7k–32.7k) |
| Completed by 16k | 24 of 73 |
| Thinking still open at 16k | 99 issued attempts |
| Strict-valid (judge 7/7, explicit VALID) | 44 / 73 completed (60%) |
| Acceptance at score ≥ 5 | 56 / 73 (77%) |
| Strict-valid among completions by 16k | 20 / 24 (83%) |
| Strict-valid among completions after 16k | 24 / 49 (49%) |
| Truncated at 48k | 52 of 125 issued (42%) |

- **Late completions.** Later completions are less often valid. This is consistent with C-0120, but descriptive only: it pools problems and is not the within-problem contrast.
- **Cost.** One high-effort attempt takes about 10 minutes at about 79 tokens/s per stream. That speed, not the GPU, made the planned 40 × 6 bank unaffordable within 2 GPU-h.

## Decision
- The prereg's row "High-effort bank incomplete (budget stop …)" is reached: BUDGET-INCOMPLETE, overriding every row. Next stage per the prereg: D, a smaller fresh pilot.
- The measured throughput gives a planning number: about 0.6 GPU-h per 30 high-effort attempts at 48k on one RTXPro6000.
- No Claude audit was run. With the bank incomplete, no contrast exists to audit, so this is not an outcome-dependent omission.

## Deviations
1. **GPU over the ceiling.** 2.59 GPU-h measured against the 2.0 ceiling. The 1.7 GPU-h issue stop was applied to the generation phase timer and did not count the Slurm job's docker image load, server start and the dry-run lane (0.19 GPU-h, separate job). Cancellation and judging then ran past 2.0.
2. **Manifest cut to 30 problems** by the preregistered projection rule, before any grade was seen.
3. **Hardware.** Slurm RTXPro6000 (allowed by the prereg).
4. **Executor hand-over.** The executor agent stopped on a usage limit after the GPU phases; this report and the descriptive summary were written by the main session from the stored files.
