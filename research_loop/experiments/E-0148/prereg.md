# Preregistration — Does cross-seed plurality add correctness signal among publishers?

- Type: diagnostic
- Target claims: C-0265
- Code change: small
- Depends on: none
- Inputs: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0146/gen/base, host/rloop/experiments/E-0146/code/fin_grade_probe.py, host/rloop/experiments/E-0146/code/fin_common.py
- Start from: fin_grade_probe.py (offline grading) and fin_common.last_boxed (answer extraction)
- One-item command: none
- Expected fields: per attempt: problem, seed, fold, F_pub, canonical answer, matches_other_fold_plurality, correct
- Question (one sentence): Among published answers, is matching a plurality formed from other seeds associated with higher correctness?
- Size: Independent units are the problems (at most 16; 10 usable is the working assumption), since attempts within a problem share one answer key. Under an assumed between-problem SD of 0.3 and 10 usable problems, the minimum detectable lift is about 0.27, which is larger than the 0.10 decision threshold. As written, this size does not resolve the threshold: only a lift of about 0.27 or more is detectable, and no population claim follows.

## Machine-readable predictions
```predictions
- claim: C-0265
  metric: precision_lift
  group: plurality_match
  direction: above
  threshold: 0.10
  why: "agreement carries correctness information beyond publication"
```

## Design
- **Data:** the 512 stored base attempts (16 selected problems × seeds 105-136). Check file count, text, finish reason and fingerprint first.
- **Folds:** seeds 105-120 and 121-136. Form the plurality in one, score the other, then swap.
- **Equality (reference-free):** remove whitespace, `$`, `\left` and `\right`, and map `\dfrac` and `\tfrac` to `\frac`. No reordering. Ties go to the smallest SHA-256 of the string.
- **Baseline:** mean correctness of all publishers of the same problem and scoring fold, which is the expectation of a random reward with the same count.
- **Known-answer test:** planted agreement on correct answers gives positive lift; permuted correctness labels average about 0.
- **Also report:** how often any answer repeats, how many attempts are rewarded, and an audit of up to 20 unparsed or disputed answers.

## Metrics
- **Primary:** precision lift averaged over problems and folds with at least one match, with a problem-clustered bootstrap 95% interval.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Lift above 0.10, lower bound above 0 | Distinct signal on these problems | stays hypothesized (selected set) | test on fresh families |
| Upper bound below 0.10 | No material lift on these problems | parked | no new consensus variants; keep the baseline |
| Otherwise | Imprecise | none | none |
| Fewer than 6 problems with a match | Infeasible to estimate | none | report sparsity only |

## Size
At most 16 problems. If the between-problem standard deviation of lift were 0.3 with 10 usable problems, the minimum detectable effect would be about 0.27 (an assumption). Only a large effect can be resolved, and no population claim follows.

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 h

## Pseudocode
```
load rows; extract and canonicalize published answers; grade offline
for each problem and fold direction: plurality -> match set -> lift
bootstrap over problems; run known-answer checks
```
