# E-0273 tables (per model x task; no pooled averages)

## q4b/mamo  (n problems 13 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 46.15 | 1141 |
| FACT-2 | 53.85 | 1458 |
| FACT-3 | 61.54 | 1731 |
| FACT-4 | 76.92 | 1942 |
| FACT-5 | 76.92 | 2029 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +15.38 | [+0.00, +38.46] | +211 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +87 |
| FACT-5 - FACT-3 | +15.38 | [+0.00, +38.46] | +298 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +15.38 pt, 95% CI [+0.00, +38.46]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 3 | 1 | 5 | 0 | 0 | 0 | 0 | 0 |
| 2 | 5 | 1 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| 3 | 4 | 1 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 4, 're': 5}; finish {'stop': 9}
- round 2: status {'re': 4, 'ok': 1}; finish {'stop': 5}
- round 3: status {'ok': 1, 're': 3}; finish {'stop': 4}
- round 4: status {'ok': 2, 're': 1}; finish {'stop': 3}
- round 5: status {'re': 1}; finish {'stop': 1}

## q4b/optibench  (n problems 14 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 28.57 | 1182 |
| FACT-2 | 28.57 | 1378 |
| FACT-3 | 28.57 | 1584 |
| FACT-4 | 28.57 | 1732 |
| FACT-5 | 28.57 | 1842 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +149 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +110 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +258 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 3 | 3 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2 | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| 3 | 4 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 6, 're': 4}; finish {'stop': 10}
- round 2: status {'re': 4}; finish {'stop': 4}
- round 3: status {'ok': 1, 're': 3}; finish {'stop': 4}
- round 4: status {'re': 2, 'ok': 1}; finish {'stop': 3}
- round 5: status {'re': 2}; finish {'stop': 2}

## q8b/mamo  (n problems 18 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 72.22 | 955 |
| FACT-2 | 77.78 | 1134 |
| FACT-3 | 77.78 | 1279 |
| FACT-4 | 88.89 | 1429 |
| FACT-5 | 88.89 | 1482 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +11.11 | [+0.00, +27.78] | +150 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +54 |
| FACT-5 - FACT-3 | +11.11 | [+0.00, +27.78] | +203 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +11.11 pt, 95% CI [+0.00, +27.78]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 4 | 1 | 3 | 0 | 0 | 1 | 0 | 0 |
| 2 | 4 | 1 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 6, 're': 3}; finish {'stop': 9}
- round 2: status {'ok': 1, 're': 3}; finish {'stop': 4}
- round 3: status {'re': 3}; finish {'stop': 3}
- round 4: status {'re': 1, 'ok': 2}; finish {'stop': 3}
- round 5: status {'re': 1}; finish {'stop': 1}

## q8b/optibench  (n problems 16 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 31.25 | 1290 |
| FACT-2 | 43.75 | 1605 |
| FACT-3 | 43.75 | 1730 |
| FACT-4 | 43.75 | 1858 |
| FACT-5 | 43.75 | 1993 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +127 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +135 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +262 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| 2 | 6 | 2 | 1 | 1 | 2 | 0 | 0 | 0 | 0 |
| 3 | 3 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| 4 | 3 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| 5 | 3 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 6, 're': 6}; finish {'stop': 12}
- round 2: status {'re': 3, 'ok': 3}; finish {'stop': 6}
- round 3: status {'re': 3}; finish {'stop': 3}
- round 4: status {'re': 3}; finish {'stop': 3}
- round 5: status {'re': 3}; finish {'stop': 3}

## Failure types per task x model x seed x round (results/failure_types.jsonl; not pooled over seeds)

| model | task | seed | round | reached | api_invention | runtime_failure | timeout | no_output (inclusive) | of which context_overflow | answered_correct | answered_wrong | unclassified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q4b | mamo | 1 | 1 | 9 | 5 | 0 | 0 | 0 | 0 | 3 | 1 | 0 |
| q4b | mamo | 1 | 2 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| q4b | mamo | 1 | 3 | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| q4b | mamo | 1 | 4 | 3 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| q4b | mamo | 1 | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q4b | optibench | 1 | 1 | 10 | 4 | 0 | 0 | 0 | 0 | 3 | 3 | 0 |
| q4b | optibench | 1 | 2 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q4b | optibench | 1 | 3 | 4 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| q4b | optibench | 1 | 4 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| q4b | optibench | 1 | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 1 | 9 | 3 | 0 | 0 | 1 | 0 | 4 | 1 | 0 |
| q8b | mamo | 1 | 2 | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| q8b | mamo | 1 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 4 | 3 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| q8b | mamo | 1 | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | optibench | 1 | 1 | 12 | 3 | 3 | 0 | 0 | 0 | 3 | 3 | 0 |
| q8b | optibench | 1 | 2 | 6 | 1 | 2 | 0 | 0 | 0 | 2 | 1 | 0 |
| q8b | optibench | 1 | 3 | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | optibench | 1 | 4 | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | optibench | 1 | 5 | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |

