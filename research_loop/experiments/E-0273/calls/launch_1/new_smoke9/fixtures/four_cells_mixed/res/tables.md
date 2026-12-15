# E-0273 tables (per model x task; no pooled averages)

## q4b/mamo  (n problems 1000 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 50.00 | 900 |
| FACT-2 | 50.00 | 900 |
| FACT-3 | 50.00 | 900 |
| FACT-4 | 50.00 | 1150 |
| FACT-5 | 52.00 | 1900 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +250 |
| round 5 (FACT-5 - FACT-4) | +2.00 | [+1.20, +2.90] | +750 |
| FACT-5 - FACT-3 | +2.00 | [+1.20, +2.90] | +1000 |

Decision table (verdict of record, per cell): reference = FACT-5 (FACT-5 - FACT-3 = +2.00 pt, 95% CI [+1.20, +2.90]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

## q4b/optibench  (n problems 50 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 50.00 | 900 |
| FACT-2 | 50.00 | 900 |
| FACT-3 | 50.00 | 900 |
| FACT-4 | 50.00 | 1150 |
| FACT-5 | 52.00 | 1900 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +250 |
| round 5 (FACT-5 - FACT-4) | +2.00 | [+0.00, +6.00] | +750 |
| FACT-5 - FACT-3 | +2.00 | [+0.00, +6.00] | +1000 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +2.00 pt, 95% CI [+0.00, +6.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

## q8b/mamo  (n problems 100 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 50.00 | 900 |
| FACT-2 | 50.00 | 900 |
| FACT-3 | 50.00 | 900 |
| FACT-4 | 50.00 | 1150 |
| FACT-5 | 53.00 | 1900 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +250 |
| round 5 (FACT-5 - FACT-4) | +3.00 | [-3.00, +9.00] | +750 |
| FACT-5 - FACT-3 | +3.00 | [-3.00, +9.00] | +1000 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +3.00 pt, 95% CI [-3.00, +9.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

## q8b/optibench  (n problems 1000 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 50.00 | 900 |
| FACT-2 | 50.00 | 900 |
| FACT-3 | 50.00 | 900 |
| FACT-4 | 50.00 | 1150 |
| FACT-5 | 53.00 | 1900 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +250 |
| round 5 (FACT-5 - FACT-4) | +3.00 | [+2.00, +4.10] | +750 |
| FACT-5 - FACT-3 | +3.00 | [+2.00, +4.10] | +1000 |

Decision table (verdict of record, per cell): reference = FACT-5 (FACT-5 - FACT-3 = +3.00 pt, 95% CI [+2.00, +4.10]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

## Failure types per task x model x seed x round (results/failure_types.jsonl; not pooled over seeds)

| model | task | seed | round | reached | api_invention | runtime_failure | timeout | no_output (inclusive) | of which context_overflow | answered_correct | answered_wrong | unclassified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

