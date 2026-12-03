# Preregistration — E-0101: RESTART confirmation on fresh MathConstruct seeds (confirm tier, operator E-01xx)

- Registered 2026-12-02T18:32Z, before fresh seed-21..25 rows exist. Script poc/restart_confirm_mc.py sha256 53bf5c6325083ad4…

```
E-0101 RESTART confirmation on MathConstruct (confirm tier; Part A; standard no-check setting).  Registered before any fresh seed-21..25 row
exists (lanes rm3..rm7 queued minutes earlier).  Policy frozen from pilot P01 (MathConstruct folds chose m = 3, cap 12099 or 38000; frozen here:
t = 12099 generated tokens, m = 3): run attempts in seed order, stop at the first that finished 'submitted' within the cap; cost = sum of min(tokens,t);
no completion = wrong.  Data: fresh OWN-EF attempts (tirsubf_OWN_mcong_medium_s21..25), 276 instances, clustered by source problem.
Rotations: attempts s, s+1, s+2 (cyclic over 21..25).  Arms: ONE, RESTART, ASC-2 (agreement = identical normalised boxed text), ALWAYS-SHORTER.
Decisions (paired, problem-clustered bootstrap 95%, B = 20000, seed 20261206): RESTART "improves on ONE" iff the accuracy lower limit > 0;
"dominates ASC-2" iff accuracy lower limit > -1.0 point AND token difference upper limit < 0.  Completeness enforced.
usage (gpu-server, poc/): python restart_confirm_mc.py
```
