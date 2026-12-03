# Preregistration — E-0026: PHP-OR-R, the PHP baseline on OR with a gold-independent answer reader (S0 re-calibration)

- Type: diagnostic (S0 calibration repair after the import audit of E-0001 / E-0005; replaces E-0025, withdrawn at pre-flight because its corrected grader was gold-dependent)
- Target claims: C-0001 (E-0001 licensed claim, OR part pending), C-0005 (E-0005, failed audit)
- Question: what are PHP's accuracy and utility on OR, relative to one attempt and to independent stop-at-agreement (ASC-2), when grading and the hint both use the corrected answer reader?

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| H0 (calibration, no direction claimed): the old-grader PHP gain on OR (+1.66 acc, +1.03 U) was mostly the grading artifact | PHP − one (corrected) accuracy CI includes 0 or its point estimate ≤ +0.8 | point estimate > +0.8 with CI excluding 0 |
This is a measurement of the baseline, not a method test. The numbers replace the OR row of E-0001 whatever they are.

## Design
- Manipulated: answer reader for base, hint, agreement and grading = poc/or_reader.read (never sees gold; symbolic boxed answers evaluated by sympy, else the old last-number reader), graded by run_nlopt.correct vs the recorded old-grader PHP-OR (E-0001).
- Controlled: model gpt-oss-120b, reasoning medium, S0 TIR arm unchanged, PHP's hint sentence and stop rule (two consecutive agreeing answers or 2 rounds), base = stored S0 seed-1 attempt; every round's tokens charged.
- Seeds: round seeds 73 (fresh; 71 was the old run, 72 belonged to the withdrawn E-0025). One seed: a calibration measurement, its precision is reported as a CI.
- Population: all 2,596 OR problems with a stored seed-1 attempt (11 sets); comparisons on those with stored seeds 1/2/5.
- Strongest simple baselines in the same table: one attempt (corrected), ASC-2 (corrected).
- Known-answer / sanity (run before registration): or_reader reads \boxed{158/27} → 5.8519, \boxed{15*sqrt(15)/2} → 29.047, No Best Solution → NBS, 1,200 → 1200, \frac{3}{4} → 0.75; on all 2,596 stored seed-1 rows its grades equal or_regrade.grader's (2,150 right, 446 wrong). The score refuses to print if any set is incomplete or duplicated.
- Trace reads reported: rounds used, finish reasons, tokens, hint-copy rate (final value = a hinted value), PHP regressions of a right base.

## Metrics
- Primary: PHP − one and ASC-2 − PHP, accuracy and U, paired bootstrap clustered by set (tir_score.ci).
- Secondary: tokens per problem, rounds distribution, regressions (base right → PHP wrong), copies of the hint.

## Decision rule
| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| any (complete) | E-0001's OR row is replaced; corrected PHP is identified | C-0001 re-audited with the OR row; C-0005's "upper bound" replaced by this measurement | S8 → S2 |
| incomplete after one resume | infeasible as run | none | report and stop the line |

## Budget
- Max GPU-hours: 4 (two lanes, GPUs 6 and 7, about 1 h each)
- Max wall-clock: 3 h

## Pseudocode
```
for set in OR sets: for problem with stored seed-1 attempt:
    g0 = read+grade(base.final); hist = [g0.value]
    for r in 0..1: f = solve(prompt + hint(hist), seed 73); g = read+grade(f.final); store f.final[-3000:]
        stop if g.value == hist[-1]
    correct = last non-empty round's grade (else base's)
score (poc/php_or_r.py score): one / ASC-2 (same reader, stored seeds 1,2,5) vs PHP-OR-R; paired bootstrap by set; traces
```
