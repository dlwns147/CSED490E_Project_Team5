# E-0273 tables (per model x task; no pooled averages)

## q8b/mamo  (n problems 18 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 72.22 | 955 |
| FACT-2 | 77.78 | 1134 |
| FACT-3 | 77.78 | 1279 |
| FACT-4 | 77.78 | 1330 |
| FACT-5 | 77.78 | 1427 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +51 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +97 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +148 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 4 | 1 | 3 | 0 | 0 | 1 | 0 | 0 |
| 2 | 4 | 1 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3 | 0 | 0 | 1 | 0 | 0 | 2 | 1 | 0 |
| 5 | 3 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |

Round status / finish reason:

- round 1: status {'ok': 6, 're': 3}; finish {'stop': 9}
- round 2: status {'ok': 1, 're': 3}; finish {'stop': 4}
- round 3: status {'re': 3}; finish {'stop': 3}
- round 4: status {'re': 1, 'serve_error': 1, 'context_overflow': 1}; finish {'stop': 1, 'serve_error': 1, 'context_overflow': 1}
- round 5: status {'re': 1, 'ok': 1, 'context_overflow': 1}; finish {'stop': 2, 'context_overflow': 1}

## Failure types per task x model x seed x round (results/failure_types.jsonl; not pooled over seeds)

| model | task | seed | round | reached | api_invention | runtime_failure | timeout | no_output (inclusive) | of which context_overflow | answered_correct | answered_wrong | unclassified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q8b | mamo | 1 | 1 | 9 | 3 | 0 | 0 | 1 | 0 | 4 | 1 | 0 |
| q8b | mamo | 1 | 2 | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| q8b | mamo | 1 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 4 | 3 | 1 | 0 | 0 | 2 | 1 | 0 | 0 | 0 |
| q8b | mamo | 1 | 5 | 3 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |

