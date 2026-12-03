# P01 — pilot batch 1 (2026-12-02 16:28 UTC; pilot tier: numbers and traces only, no claim changes)
Script poc/pilot_restart_screen.py; run on gpu-server CPU via the job wrapper (results/jobs.jsonl and logs). Stored rows; standard no-check setting.

## RESTART (Codex idea A1, renewal-optimal answering)
Each attempt is capped at t tokens; stop at the first attempt that finishes 'submitted'; at most m attempts. (t, m) is cross-fitted on problem folds.

| family | RESTART | ONE | Δaccuracy [95%] | Δtokens [95%] | chosen (t, m) |
|---|---|---|---|---|---|
| Euler | 54.0% @ 14.30k | 51.5% @ 10.50k | **+2.55 [+1.47, +3.63]** | +3.80k [+2.98, +4.72] | (38000, 2) |
| OR | 83.1% @ 1.17k | 83.0% @ 1.17k | +0.10 [+0.04, +0.18] | +0.00k | (20485, 2) |
| MathConstruct | 82.0% @ 6.29k | 80.2% @ 5.17k | **+1.78 [+0.75, +2.95]** | +1.12k [+0.65, +1.69] | (12099–38000, 3) |

Context on the same stored rows:
- **Euler.** ASC-2 54.8% @ 27.20k; GATE-NC = ONE; PHP 59.4% @ 23.54k (base seed 5). RESTART reaches ASC-2's accuracy within 0.8 points at about half its tokens. PHP stays higher in accuracy.
- **MathConstruct.** GATE-NC 82.1% @ 7.05k; ASC-2 82.2% @ 14.71k. RESTART matches both at fewer tokens: 1.6 accuracy points per extra ktok, against GATE-NC's 1.0.

## REWARD SCREEN for Part B (Codex B2 / Claude B1)
Within-problem Cov(correctness, shortness rank), raw and residual after the termination state:
- Euler ≈ 0 [−0.004, +0.008] and residual ≈ 0.
- OR ≈ 0.
- **MathConstruct 0.0103 [+0.0047, +0.0162]; residual 0.0054 [+0.0007, +0.0101].**

A label-free shortness reward carries signal only on MathConstruct, so the Part B RL pilot should train there.
