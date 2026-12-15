# E-0278 tables (per model x task; no pooled averages)

## q8b/mamo  (n problems 1 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 0.00 | 1303 |
| FACT-2 | 0.00 | 2208 |
| FACT-3 | 0.00 | 3127 |
| FACT-4 | 0.00 | 4043 |
| FACT-5 | 0.00 | 5006 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +916 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +963 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +1879 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 4 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 5 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'re': 1}; finish {'stop': 1}
- round 2: status {'re': 1}; finish {'stop': 1}
- round 3: status {'re': 1}; finish {'stop': 1}
- round 4: status {'re': 1}; finish {'stop': 1}
- round 5: status {'re': 1}; finish {'stop': 1}

## Failure types per task x model x seed x round (results/failure_types.jsonl; not pooled over seeds)

| model | task | seed | round | reached | api_invention | runtime_failure | timeout | no_output (inclusive) | of which context_overflow | answered_correct | answered_wrong | unclassified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q8b | mamo | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 3 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 4 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | mamo | 1 | 5 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

