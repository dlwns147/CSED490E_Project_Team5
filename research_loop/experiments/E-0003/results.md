# Results — E-0003

Source: `docs/prereg/PREREG_DIFF.md` lines [2505]

## MENU-PROBE — result (written 2026-12-01 09:48 UTC; registered scorer poc/menu_probe.py score)
| group | arm | accuracy | mean tokens | calls | U | submitted / no answer | REDUCTION artifact written |
|---|---|---|---|---|---|---|---|
| never-solved (57) | P (plain) | 0 / 57 | 11.53k | 18.5 | −5.77 | 39 / 18 | 8 |
| never-solved (57) | M (8-family menu) | 0 / 57 | 13.16k | 20.4 | −6.58 | 44 / 13 | 3 |
| controls (19) | P | 4 / 19 | 15.04k | 23.8 | 13.54 | 16 / 3 | 4 |
| controls (19) | M | 4 / 19 | 16.35k | 27.4 | 12.88 | 12 / 7 | 3 |
Never-solved: discordant 0 / 0, one-sided exact McNemar p = 1.000 → **benefit not demonstrated** (registered); M − P tokens +1.62k [+0.21, +3.09], **utility −0.81 [−1.54, −0.11]**. Controls: 2 / 2 discordant. The registered blind family audit is **not feasible**: the REDUCTION artifact was written on 18 / 152 sessions (12%), and the families named are mostly "none". **Reading.** Offering a menu of reduction families does not unlock any of the 57 never-solved Euler problems and costs tokens; together with EUL-LIB (routines not called) and the audit (missing reductions dominate), the residue is not a *recognition* problem that a menu or library fixes. Caveat (Codex post-hoc c04): missing artifacts are unobserved reductions, not absent mathematics; non-submissions are counted wrong.
