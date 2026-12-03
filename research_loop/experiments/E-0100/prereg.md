# Preregistration — E-0100: RESTART confirmation on fresh Euler seeds (confirm tier; operator experiments use the E-01xx range so they never collide with loop-created IDs)

- Type: poc · Part A · Setting (iii) no check · from pilot P01 (host/rloop/pilots/P01/README.md)
- Registered 2026-12-02T16:36Z, before any fresh seed-21..26 row exists (lanes rs0, rs3–rs7 queued minutes earlier). Script poc/restart_confirm.py sha256 ea6eb2b443480ffe…

```
E-0100 RESTART confirmation (confirm tier; Part A; standard no-check setting).  Registered before any fresh row exists.
Policy frozen from pilot P01 (Euler cross-fit choice, all folds): cap t = 38000 generated tokens, at most m = 2 attempts; run attempts in seed order,
stop at the first attempt that finished 'submitted' within the cap, cost = sum of min(tokens, t); no completion = wrong.
Data: FRESH gpt-oss-120b S0 attempts on Project Euler (170 = euler + eulert), seeds 21-26 (generated after this registration).
Rotations: attempt 1 = seed s, attempt 2 = seed s+1 (cyclic over 21..26); ASC-2 uses s, s+1, s+2.
Arms: ONE, RESTART, ASC-2 (stop at agreement), ALWAYS-SHORTER.  Primary (accuracy-tokens trade-off, paired by problem, 95% problem-clustered bootstrap,
B = 20000, seed 20261205):
  (1) RESTART vs ONE: accuracy difference and token difference;
  (2) RESTART vs ASC-2: accuracy non-inferiority with margin 1.0 point (lower limit > -1.0) AND token difference upper limit < 0.
Decision: RESTART "improves on ONE" iff (1) accuracy lower limit > 0; "dominates ASC-2" iff (2).  PHP comparison is a separate later run.
Traces reported: completion rate per attempt, cap hits, finish reasons, tokens.  Completeness: every problem x seed exactly once, else INCOMPLETE.
usage (gpu-server, poc/): python restart_confirm.py
```
