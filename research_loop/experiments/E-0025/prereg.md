# Preregistration — E-0025: PHP-OR-C, the PHP baseline on OR under the corrected grader (S0 re-calibration)

- Type: diagnostic (S0 calibration repair after the import audit of E-0001 / E-0005)
- Target claims: C-0001 (E-0001 licensed claim, OR part pending), C-0005 (E-0005, failed audit)
- Question: what are PHP's accuracy and utility on OR, relative to one attempt and to independent stop-at-agreement (ASC-2), when grading and the hint both use the corrected answer reader?

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| H0 (calibration, no direction claimed): the old-grader PHP gain on OR (+1.66 acc, +1.03 U) was mostly the grading artifact | PHP − one (corrected) accuracy CI includes 0 or its point estimate ≤ +0.8 | point estimate > +0.8 with CI excluding 0 |
This is a measurement of the baseline, not a method test. The numbers replace the OR row of E-0001 whatever they are.

## Design
- Manipulated: grader and hint reader (corrected, poc/or_regrade.grader) vs the recorded old-grader PHP-OR (E-0001).
- Controlled: model gpt-oss-120b, reasoning medium, S0 TIR arm unchanged, PHP's hint sentence and stop rule (two consecutive agreeing answers or 2 rounds), base = stored S0 seed-1 attempt; every round's tokens charged.
- Seeds: round seeds 72 (fresh; 71 was the old run). One seed: a calibration measurement, its precision is reported as a CI.
- Population: all 2,596 OR problems with a stored seed-1 attempt (11 sets); comparisons on those with stored seeds 1/2/5.
- Strongest simple baselines in the same table: one attempt (corrected), ASC-2 (corrected).
- Known-answer / sanity: the corrected grader re-grades the 27/26/28 symbolic flips (OR-REGRADE); the score refuses to print if any set is incomplete or duplicated.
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
    g0 = corrected_grade(base.final); hist = [g0.value]
    for r in 0..1: f = solve(prompt + hint(hist), seed 72); g = corrected_grade(f.final); store f.final[-3000:]
        stop if g.value == hist[-1]
    correct = last non-empty round's grade (else base's)
score: one / ASC-2 (corrected, stored seeds 1,2,5) vs PHP-OR-C; paired bootstrap by set
```
