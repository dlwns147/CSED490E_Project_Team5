# Results — E-0014

Source: `docs/prereg/PREREG_DIFF.md` lines [2683]

### HINT-DIST — result (written 2026-12-01 17:28 UTC; registered scorer; FAR complete 127 / 127)
| arm (127 Euler) | correct | copies the hint | no answer | tokens | U |
|---|---|---|---|---|---|
| NONE | 60.6% | — | 17 | 8.89k | 56.19 |
| BASE (own answer) | 70.9% | 103 | 5 | 8.25k | 66.74 |
| PERT (near-wrong) | 66.9% | 20 | 7 | 9.24k | 62.31 |
| FAR (base × 1000 + 7) | 63.0% | **21** | **4** | 9.35k | 58.31 |
Base wrong (39): NONE 17.9%, BASE 25.6%, PERT 28.2%, FAR 20.5%; FAR copies the absurd value on 15 / 39, PERT its near value on 14 / 39. PERT − FAR +3.94 [−3.15, +11.81]; FAR − NONE +2.36 [−4.72, +10.24]; PERT − NONE +6.30 [−0.79, +14.17] → **REGISTERED: NO SEPARABLE EFFECT AT n = 127** (not equivalence). **What the rows do show:** (i) copying does not depend on plausibility — a value 1000× too large (with extra digits) is submitted as the answer as often as a one-digit edit (21 vs 20; 15 vs 14 when the base was wrong), i.e. adoption is a *fallback when the session cannot compute*, not a judgement that the hint is near; (ii) any hint cuts non-submission from 17 to 4–7 — the "fallback" component of ADOPT-FIT is content-free; (iii) the correctness ordering PERT > FAR > NONE is the one a content effect predicts, but n = 127 cannot separate 4 points. For the PHP theory: the agreement LR of a shown answer is low because copying happens exactly where the model's own computation fails — so agreement after a hint is least informative on the hardest problems.
