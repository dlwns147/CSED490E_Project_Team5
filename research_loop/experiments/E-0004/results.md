# Results — E-0004

Source: `docs/prereg/PREREG_DIFF.md` lines [2514, 2523]

## MUTVER — result (written 2026-12-01 09:48 UTC; registered rule, poc/mutverify_mcst.py score, CPU only)
1,974 OWN-EF rows (329 instances × 6 seeds, manifest-complete): no parsed object 661, no verifier 411, own verifier failed 388 (NameError 242 — helpers / globals the extraction drops; TypeError 78; imports 35; non-bool 28; other 5), **self-accepted 493**, self-rejected 21. Mutants: num ±1 killed 1,824 / 1,967, swap 391 / 493, drop 346 / 493, dup 338 / 493; 'same' control accepted 493 / 493.
| grading | precision, all self-accepted | precision, HIGH (kill ≥ 0.75) | P1 | P2 within-instance | P3 coverage | AUROC(kill) |
|---|---|---|---|---|---|---|
| official (registered) | 80.1% (493) | 78.4% (393) | −1.8 [−4.1, +0.8] | 0.563 (lower 0.479), 26 instances | 37.7% | **0.442** (kill: right 0.85, wrong 0.90) |
| corrected (reported) | 96.8% | 98.7% | +2.0 [+0.2, +4.4] | 0.722 (lower 0.500), 3 instances | 37.7% | 0.832 (right 0.87, wrong 0.65) |
| complete-result sensitivity, official | 81.5% (417) | 80.5% (338) | −1.1 [−3.5, +1.7] | 0.530, 19 instances | 35.0% | 0.395 |
**REGISTERED: FAIL** (P1, P2 and P3 all miss). **Reading.** Under official grading, candidates whose own verifier kills more mutants are *not* more often right (AUROC 0.44 — wrong ones are killed slightly more). The informative row is the grading discordance: **82 of the 493 self-accepted candidates are wrong under the official checker but right under the corrected one** (the known symmetry / bound defects, FINDINGS); with corrected grading, self-acceptance alone is already 96.8% precise and only 16 self-accepted candidates are wrong, so there is almost nothing left for mutation to filter (+2.0 points). The binding constraints on MathConstraint are coverage (only 493 / 1,974 attempts end with a runnable self-accepted verifier; 388 verifiers fail on extraction) and the official checker's own defects — not verifier strength. Scope as registered: association among recoverable verifiers only.

### SV-GATE — self-verification-gated sampling as a MathConstraint baseline (written 2026-12-01 09:50 UTC; descriptive, poc/svgate_mcst.py, stored rows, CPU)
Closest published form: Sample, Scrutinize and Scale (2502.01839). Policy: attempts in seed order 13, 14, 1, …; stop at the first whose own verifier accepts its own object; else the first (or last) attempt. Self-acceptance occurs on only 21–27% of attempts per seed, so the gate rarely stops early. 329 instances:
| arm | official acc / U | corrected acc / U | tokens |
|---|---|---|---|
| one attempt (s13) | 82.67% / 80.90 | 91.49% / 89.72 | 3.55k |
| PHP-MCST (s75) | 86.02% / 82.71 | **94.83% / 91.53** | 6.61k |
| SV-2 (first) | 84.19% / 80.85 | 92.71% / 89.36 | 6.69k |
| SV-4 (first) | 86.02% / 80.01 | 94.53% / 88.52 | 12.01k |
| SV-8 (first) | 87.54% / 76.65 | 96.05% / 85.16 | 21.77k |
SV-K − PHP (corrected): SV-2 acc −2.13 [−4.46, 0.00], U −2.17 [−4.43, −0.03]; SV-4 −0.30 / U −3.00 [−5.08, −0.93]. **Reading.** A self-verification gate is not a stronger baseline than PHP on MathConstraint (it is dominated at every K in utility). Under corrected grading MathConstraint is close to saturated — one attempt 91.5%, PHP 94.8%, eight attempts with a gate 96.1% — so at most ~5 points of headroom remain, against ~42 points on Euler (one attempt 51.8%).
