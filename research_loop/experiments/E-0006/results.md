# Results — E-0006

Source: `docs/prereg/PREREG_DIFF.md` lines [2574]

### OR wrong-answer audit — Claude's measurement (written 2026-12-01 12:44 UTC; Claude subagent, blind to Codex's labels; host/collab/data/or_wrong40_claude_labels.jsonl)
40 frozen wrong one-attempt answers: **GOLD 15** (missing data 10 — costs absent in 6, machine assignment absent in 3, integral infeasibility in 1; gold verifiably wrong 5 — e.g. optnew-52 LP optimum 7 vs gold 9 with supply / demand signs flipped, easyc-108 / -530 exhaustive search beats the gold, logior-039 gold below the proven minimum), **GRADER 5** (3 boxed fractions, 2 sqrt / pi expressions equal to gold), MODELLING 10, TWO-READINGS 8, ARITH-DATA 1, UNCLEAR 1. **Benchmark defects 20 / 40 = 50% (95% CI ≈ [34, 66])**; TWO-READINGS 8 / 40 = 20% [9, 36] < 30% → the robust-across-interpretations idea stays dropped. Same conclusion as the withdrawn Codex count (22 / 40 defects, 7 two-readings): about half of the sampled OR errors are benchmark defects; the model-attributable OR error rate at one attempt is ≈ 18.2% × 20 / 40 ≈ 9%, the same order as every OR method gain measured.
