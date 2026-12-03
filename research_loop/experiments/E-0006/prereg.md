# Preregistration — E-0006: OR wrong-answer audit (Claude labels)

- Imported 2026-12-02 from `docs/prereg/PREREG_DIFF.md` lines [2534] (registered).
- Registration text copied verbatim from the record; it was written before the run (see its timestamp).

### OR wrong-answer audit (collab c05 Codex-3 premise; Codex read-only, written 2026-12-01 09:57 UTC)
Frozen sample: 40 of the 471 wrong one-attempt answers (S0 seed 1, random.Random(105)), full statements and all code cells (a first export by me cut statements and code and was voided). Codex's labels: **GOLD (gold wrong or problem ill-posed / data missing) 17**, **GRADER (right answer marked wrong; symbolic form) 5**, MODELLING 10, TWO-READINGS 7, ARITH-DATA 1. TWO-READINGS 7 / 40 = 17.5% [7.3, 32.8] < 30% → Codex-3 (robust solving across interpretations) **DROPPED** by its registered rule. By set, GOLD concentrates in optnew (6), omtf (3), easyc (3). **Reading.** More than half of the sampled OR "errors" (22 / 40 = 55%, 95% CI ≈ [38, 71]) are benchmark defects, not model errors; the model-attributable OR error rate at one attempt is ≈ 18.2% × 18/40 ≈ 8%. Any OR method gain must therefore be read against a noise floor of the same size as the gains we measured (≤ 1.7 points), and per-set results on optnew / omtf are dominated by label defects. Labels are one auditor's (Codex) reading — not independently double-coded.
