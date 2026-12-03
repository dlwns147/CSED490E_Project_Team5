# Results — E-0005

Source: `docs/prereg/PREREG_DIFF.md` lines [2496, 2467]

## OR-REGRADE — a grading artifact inside PHP's OR gain (written 2026-12-01 09:47 UTC; descriptive correction, poc/or_regrade.py)
Found while preparing Codex's c05 OR-ambiguity audit: the OR grader reads the **last number** inside \boxed{}, so exact symbolic answers are marked wrong (\boxed{158/27} → 27, \boxed{15*sqrt(15)/2} → 2). With a sympy fallback for symbolic boxed answers (same RN.correct rule on the value), 27 / 26 / 28 S0 attempts flip wrong → right on seeds 1 / 2 / 5 (≈ 1.0% of OR rows; 73 of 116 symbolic answers on seeds 1/2/5 equal the gold). PHP's hint then carried the mis-parsed number ("near to 27.0"), and its re-solve answered in decimals: **20 of PHP-OR's 56 repairs of a wrong base (net +43) are this artifact**. A second bug: asc2_offline.py re-graded "\boxed{NBS}" as wrong (fixed in or_regrade.py by using each attempt's own grade).
| OR (2,591; PHP-OR s71 population) | accuracy | tokens | U |
|---|---|---|---|
| one attempt, old grader / corrected | 81.78% / 82.83% | 1.17k | 81.20 / 82.24 |
| ASC-2 (last non-empty), old / corrected | 83.02% / 83.79% | 2.55k | 81.74 / 82.52 |
| PHP-OR old / **upper bound** corrected (PHP rows keep no finals; counted right if graded right or its base was symbolic-and-equal) | 83.44% / ≤ 83.60% | 2.44k | 82.22 / ≤ 82.38 |
PHP − one attempt: old +1.66 [+0.68, +2.73], U +1.03 [+0.12, +2.02] → corrected **≤ +0.77 [+0.30, +1.69], U ≤ +0.14 [−0.28, +0.92]**. ASC-2 − PHP: old (NBS bug fixed) −0.42 [−1.57, +0.66] → corrected +0.19 [−0.49, +0.90], U +0.14. **Corrections to earlier entries:** (i) the ASC-2 OR row (−1.04 to −1.16) was partly the NBS bug; under correct grading independent stop-at-agreement **ties** PHP on OR; (ii) PHP's OR utility gain over one attempt is not shown once the grader is fixed; (iii) every OR comparison where an arm re-solves with a hint or aggregates values (PHP-OR, OR-AGG, ORPOOL3, ORM20, RECIPE3, HINT-PROBE OR) can carry this artifact — they must be re-scored with the corrected grader before any OR claim is reused. Euler, MathConstraint and OEIS graders are unaffected (string / checker grading).

### Correction to the ASC-2 offline read (written 2026-12-01 08:56 UTC, after Codex's post-hoc review)
Two script bugs fixed (poc/asc2_offline.py, now in the repo): the "last" rule used the third attempt even when it was empty (PHP's rule is the last NON-EMPTY answer), and an OR answer of 0 was treated as empty. Re-run over four seed orders (OR 1/2/5, 1/5/2, 2/1/5, 5/2/1; Euler 5/6/1, 5/1/6, 6/5/1, 1/6/5):
| | ASC-2(last) − PHP accuracy | utility |
|---|---|---|
| OR | −1.04 to −1.16, every 95% interval includes 0 | −1.09 to −1.21, every interval includes 0 |
| Euler | −4.12 to −5.29, upper ends +0.59 / 0.00 / −0.59 | **−5.79 to −6.98, every interval below 0** |
**Corrected reading.** PHP's accuracy gain over independent stop-at-agreement is not shown on either family; its utility advantage is shown on Euler only (fewer tokens than a third independent attempt — PHP's hinted re-solve stops earlier or is shorter, which can be a stopping/length effect, not hint content). The earlier sentence "the hint content contributes about a point on OR and about four on Euler" is **withdrawn**. Not running the yoked-stopping test is a priority call, not a resolution of the mechanism.
