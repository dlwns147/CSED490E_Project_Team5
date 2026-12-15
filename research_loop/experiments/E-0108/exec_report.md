# E-0108 execution report — PSCREEN-DEV: infeasible as written (known-answer test 3 fails before any GPU use)

**Summary.** The CPU steps ran: the manifest was frozen, and known-answer tests 1 (accounting) and 2 (closed form) pass. Test 3 (screen coverage) fails. With n = 40 problems, the preregistered kill rule ("simultaneous 90% upper bound over the 10 restart cells < +2.0 U") discontinues the grid at a true gain of 0 in only **5%** of 300 replications (s_D 9, independent cells); the prereg requires at least 80%. The kill row therefore cannot fire on this sample size, so the PoC cannot be decisive. The prereg classes a known-answer failure as **infeasible as designed (not falsified)**, so no GPU was used and no generation or judging ran.

## What ran (CPU, `results/`)
- **`prep`:** the OPC pool S2test/S3/S4 has 600 problems (100 / 200 / 300); no label was read. 40 problems were drawn with numpy seed 20261203.
  - `manifest.json` sha256 9e3a55e9…; 560 problems frozen in `heldout_pool.json`.
  - Judge-sanity set: 20 human-correct + 20 human-incorrect proofs, seed 20261204, 0 problem overlap with the manifest.
- **`tests` (`tests.json`):**
  - Accounting passes: hand-computed ONE@16k = 0.1667 / 8,850 tokens; RESTART(8k,2) = 0.5 / 8,667.
  - Closed form passes: replay 0.3189 vs G = 0.32.
  - **Screen coverage fails:** kill rate 0.05 at gain 0 and 0.00 at gain +4.

**How power depends on n and noise.** Kill rate at a true gain of 0 (target ≥ 0.80), from 150–200 synthetic replications per cell. s_D = noise of the paired U contrast; ρ = correlation of noise across restart cells, which share attempts.

| n | s_D 6, ρ 0 | s_D 6, ρ 0.8 | s_D 9, ρ 0 | s_D 9, ρ 0.8 |
|---|---|---|---|---|
| 40 | 0.41 | 0.61 | 0.07 | 0.34 |
| 80 | — | 0.86 | 0.41 | 0.45 |
| 120 | — | 0.94 | 0.62 | 0.69 |
| 160 | — | 1.00 | 0.71 | 0.85 |

At the prereg's own planning noise (s_D 9), the 10-cell max-statistic bound needs roughly 160 problems before the kill rule works. The rule is never trigger-happy: the kill rate at a true +4 U gain is 0 everywhere.

## The exact change that would make it runnable (for the owner)
Choose one:
1. **Bigger first round.** Take n = 160 manifest problems from the frozen pool (560 remain, so the held-out test keeps 400). GPU cost scales about 4×: roughly 3–6 GPU-h, at Slurm RTXPro6000 throughput to be measured in the dry run.
2. **Fewer cells.** Keep n = 40 but pre-register a single restart cell (for example RESTART(16k, 2), chosen from E-0107-type evidence) with a one-sided paired bound. This removes the max over 10 cells and needs about n ≥ (1.28 · s_D / 2)², i.e. 33–56 for s_D 6–9.
3. **Two stages.** Make the 40-problem bank a pure s_D / yield calibration with no kill row, and put the kill decision on the held-out run sized from the measured s_D.

## Deviations
None executed. The planned hardware is Slurm RTXPro6000, the same GPU type as gpu-server, per the user's 12-03 instruction.
