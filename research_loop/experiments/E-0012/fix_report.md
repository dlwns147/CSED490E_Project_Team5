# Fix report, round 1 — E-0012 (Claude, 2026-12-02 03:32 UTC)
- Implemented the registered parametric bootstrap with refits: poc/theory_fit.py predict_zero_count_refit, BOOT=refit, B = 400. Run on gpu-server CPU over the stored rows.
  - Each replicate simulates p_i from the fitted model, draws first-3-seed successes, refits the same family, and draws the all-n zero count from the refit.
- Results (90% intervals):

| Data | ZIBB | BB | Observed |
|---|---|---|---|
| Euler (all-6 zeros) | 56.4 [41, 73] | 53.7 [41, 68] | 57 |
| MathConstruct (all-12 zeros) | 25.8 [12, 41] | 13.9 [6, 25] | 15 |

- **Both models cover both families.** H1 fails because BB is never outside, not because ZIBB is outside. The earlier "point mass at 0 refuted on MathConstruct" is **withdrawn**: three seeds cannot distinguish the models.
- H2 (π0 = 0.42) and H3 (AUROC 0.554, heuristic size parser) are unchanged.
- Not fixed: k* reporting, parser deviation, duplicate handling. These were nonblocking and are acknowledged.
