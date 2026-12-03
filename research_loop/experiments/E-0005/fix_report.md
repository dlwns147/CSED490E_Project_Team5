# Fix report, round 1 — E-0005 (Claude, 2026-12-02 03:32 UTC)
1. **"Upper bound" → imputation.** It is not a bound. Corrected PHP on OR is unidentified and is measured by E-0026 (running), with a gold-independent reader.
2. **Arithmetic reconciled** with poc/or_regrade_reconcile.py (stored rows, gpu-server), on 2,591 problems.
   - Cross-tab (base old, base corrected, PHP recorded): (F,F,F) 412, (F,F,T) 33, (F,T,F) 4, (F,T,T) 23, (T,T,F) 13, (T,T,T) 2106.
   - The 27 seed-1 flips split as PHP right 23 / wrong 4.
   - PHP's 56 repairs of a wrong base = 23 artifact + 33 genuine. **The record's "20 of 56" was wrong; it is 23.**
   - The imputation adds exactly the 4 (F,T,F) rows = +0.15 points (83.44 → 83.60), so the arithmetic is consistent.
3. Recorded in docs/prereg/PREREG_DIFF.md, "Import audit of the record and corrections".
