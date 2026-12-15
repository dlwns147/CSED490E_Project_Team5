# Preregistration — Can three seeds per problem shrink a valid loss certificate?

**In plain words:** We compute exactly how many problems a worst-case-valid test needs with three attempts per problem instead of one. A win means extra seeds are worth studying on real losses; a kill means calibration effort should go to distinct problems.

- Type: poc
- Target claims: C-0285
- Code change: new
- Depends on: none
- Actions: win → measure cap-loss correlation across seeds and charge the extra generation; kill → keep one seed per problem and drop the total-count three-seed test
- Retry because: none
- Rival mechanism: the worst-case dependence patterns force such a low allowed loss count that extra seeds give no gain; this predicts a required count near or above 124 even with independent seeds.
- Threshold basis: the calculation has no sampling noise. A reduction of at least 20% (99 problems or fewer) is my judgement of what could justify three times the attempts per problem; under 15% (106 or more) would not.
- Size: exact computation over n = 59 to 170 problems. The result is deterministic up to the stated numerical tolerance, so the MDE is zero sampling error.
- Inputs: none
- Start from: none
- One-item command: none (new code; first run n = 59)
- Expected fields: per n: allowed total loss count, worst null distribution, null probability, power for one and three seeds
- Question: what is the smallest problem count with 80% power for a valid three-seed test?

## Machine-readable predictions
`n80_ratio` is the three-seed problem count divided by 124. If no n up to 170 qualifies, report 170/124.
```predictions
- {claim: C-0285, role: win, metric: n80_ratio, group: three_seed, direction: below, threshold: 0.80, p: 0.15, why: "at least 20% fewer problems in the best case"}
- {claim: C-0285, role: kill, metric: n80_ratio, group: three_seed, direction: above, threshold: 0.85, p: 0.65, why: "the best-case gain is too small to pay for three attempts per problem"}
```

## Hypotheses and predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0285 | 80% power at 99 problems or fewer | 106 or more |

## Design
- Model: each problem has K lost attempts out of 3, with K independent across problems. Null: E[K]/3 ≥ 0.05 over every distribution on {0,1,2,3}.
- Statistic (fixed now): total lost attempts; reject if total ≤ c(n). c(n) is the largest c whose maximum null probability is at most 0.05.
- Maximization: search the boundary E[K] = 0.15 (two free parameters) on a grid, refine locally, and confirm with a finer grid; report the margin to 0.05.
- Baseline: one prespecified seed per problem, exact binomial (80% power first at 124).
- Power: true rate 1%, independent seeds (the intended best case). Sensitivity, not used for the verdict: beta-binomial correlation 0.05, 0.1, 0.3, and 1.
- Also report attempts generated (3n against n).
- Known-answer tests: under perfectly shared outcomes the null probability equals Bin(n, 0.05) at floor(c/3); n = 59 with c = 1 must exceed 0.05 (hand value 0.052 at 1% one-loss and 4.67% three-loss problems); correlation 1 gives the one-seed power.
- Scope: a kill applies to the total-count statistic, not to every possible clustered test.

## Metrics
- Primary: n80_ratio.
- Secondary: c(n), power curves, attempt counts.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| Ratio below 0.80 | best case is useful | stays hypothesized | A, then real-loss correlation |
| Ratio above 0.85 | extra seeds do not pay | refuted for this statistic | A |
| Between | marginal | unchanged | A |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1 h CPU

## Pseudocode
```
for n in 59..170:
  for c descending: worst = max over null grid P(sum K <= c); keep first c with worst <= 0.05
  power = P(Bin(3n, 0.01) <= c)
n80 = first n with power >= 0.8
```
