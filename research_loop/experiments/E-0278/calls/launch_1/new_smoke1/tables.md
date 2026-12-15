# E-0278 tables (per model x task; no pooled averages)

## q4b/bwor  (n problems 11 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 9.09 | 2723 |
| FACT-2 | 9.09 | 4224 |
| FACT-3 | 9.09 | 4766 |
| FACT-4 | 9.09 | 4989 |
| FACT-5 | 9.09 | 5221 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +223 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +231 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +454 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 1 | 2 | 4 | 2 | 0 | 0 | 0 | 0 |
| 2 | 6 | 0 | 2 | 2 | 1 | 0 | 1 | 0 | 0 |
| 3 | 4 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 3, 're': 6}; finish {'stop': 9}
- round 2: status {'ok': 3, 're': 3}; finish {'length': 1, 'stop': 5}
- round 3: status {'ok': 2, 're': 2}; finish {'stop': 4}
- round 4: status {'re': 2}; finish {'stop': 2}
- round 5: status {'ok': 1, 're': 1}; finish {'stop': 2}

## q4b/logior  (n problems 8 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 0.00 | 3094 |
| FACT-2 | 12.50 | 3946 |
| FACT-3 | 12.50 | 4381 |
| FACT-4 | 25.00 | 4625 |
| FACT-5 | 25.00 | 4748 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +12.50 | [+0.00, +37.50] | +244 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +123 |
| FACT-5 - FACT-3 | +12.50 | [+0.00, +37.50] | +367 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +12.50 pt, 95% CI [+0.00, +37.50]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 0 | 1 | 3 | 2 | 0 | 0 | 0 | 0 |
| 2 | 5 | 1 | 1 | 3 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'re': 5, 'ok': 1}; finish {'stop': 6}
- round 2: status {'re': 3, 'ok': 2}; finish {'stop': 5}
- round 3: status {'ok': 1, 're': 2}; finish {'stop': 3}
- round 4: status {'re': 1, 'ok': 1}; finish {'stop': 2}
- round 5: status {'re': 1}; finish {'stop': 1}

## q4b/optc  (n problems 6 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 0.00 | 6297 |
| FACT-2 | 0.00 | 7575 |
| FACT-3 | 0.00 | 8051 |
| FACT-4 | 0.00 | 9832 |
| FACT-5 | 0.00 | 10325 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +1781 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +493 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +2274 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 0 | 2 | 2 | 1 | 0 | 1 | 0 | 0 |
| 2 | 4 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| 5 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 3, 're': 3}; finish {'length': 2, 'stop': 4}
- round 2: status {'ok': 2, 're': 2}; finish {'stop': 4}
- round 3: status {'re': 2}; finish {'stop': 2}
- round 4: status {'ok': 1, 're': 1}; finish {'length': 1, 'stop': 1}
- round 5: status {'re': 2}; finish {'stop': 2}

## q8b/bwor  (n problems 12 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 25.00 | 2232 |
| FACT-2 | 25.00 | 2928 |
| FACT-3 | 25.00 | 3125 |
| FACT-4 | 25.00 | 3334 |
| FACT-5 | 25.00 | 3565 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +209 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +231 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +441 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2 | 1 | 3 | 2 | 0 | 0 | 0 | 0 |
| 2 | 5 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'re': 5, 'ok': 3}; finish {'stop': 8}
- round 2: status {'ok': 3, 're': 2}; finish {'stop': 5}
- round 3: status {'re': 2}; finish {'stop': 2}
- round 4: status {'re': 2}; finish {'stop': 2}
- round 5: status {'re': 2}; finish {'stop': 2}

## q8b/logior  (n problems 12 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 25.00 | 1942 |
| FACT-2 | 25.00 | 2508 |
| FACT-3 | 25.00 | 2843 |
| FACT-4 | 25.00 | 3063 |
| FACT-5 | 25.00 | 3274 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +220 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +211 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +432 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 1 | 2 | 2 | 3 | 0 | 0 | 0 | 0 |
| 2 | 5 | 0 | 2 | 0 | 3 | 0 | 0 | 0 | 0 |
| 3 | 3 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 3, 're': 5}; finish {'stop': 8}
- round 2: status {'ok': 2, 're': 3}; finish {'stop': 5}
- round 3: status {'ok': 1, 're': 2}; finish {'stop': 3}
- round 4: status {'re': 2}; finish {'stop': 2}
- round 5: status {'re': 2}; finish {'stop': 2}

## q8b/optc  (n problems 8 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 12.50 | 2961 |
| FACT-2 | 25.00 | 3543 |
| FACT-3 | 25.00 | 3910 |
| FACT-4 | 25.00 | 4273 |
| FACT-5 | 25.00 | 4668 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +363 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +394 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +757 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 0 |
| 2 | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 2, 're': 3}; finish {'stop': 5}
- round 2: status {'ok': 1, 're': 2}; finish {'stop': 3}
- round 3: status {'re': 2}; finish {'stop': 2}
- round 4: status {'re': 2}; finish {'stop': 2}
- round 5: status {'re': 2}; finish {'stop': 2}

## goss/mamo  (n problems 17 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 82.35 | 990 |
| FACT-2 | 88.24 | 1113 |
| FACT-3 | 88.24 | 1192 |
| FACT-4 | 94.12 | 1277 |
| FACT-5 | 94.12 | 1322 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +5.88 | [+0.00, +17.65] | +85 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +45 |
| FACT-5 - FACT-3 | +5.88 | [+0.00, +17.65] | +130 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +5.88 pt, 95% CI [+0.00, +17.65]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| 2 | 3 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 3 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 4 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 5 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |

Round status / finish reason:

- round 1: status {'no_code': 3}; finish {'stop': 3}
- round 2: status {'ok': 1, 'no_code': 2}; finish {'stop': 3}
- round 3: status {'no_code': 2}; finish {'stop': 2}
- round 4: status {'no_code': 1, 'ok': 1}; finish {'stop': 2}
- round 5: status {'no_code': 1}; finish {'stop': 1}

## goss/optibench  (n problems 16 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 43.75 | 1282 |
| FACT-2 | 43.75 | 1490 |
| FACT-3 | 50.00 | 1683 |
| FACT-4 | 50.00 | 1821 |
| FACT-5 | 50.00 | 1973 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +138 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +151 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +290 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 | 2 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| 2 | 3 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| 3 | 3 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 4, 're': 3}; finish {'stop': 7}
- round 2: status {'re': 3}; finish {'stop': 3}
- round 3: status {'ok': 1, 're': 2}; finish {'stop': 3}
- round 4: status {'re': 2}; finish {'stop': 2}
- round 5: status {'re': 2}; finish {'stop': 2}

## goss/bwor  (n problems 15 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 26.67 | 1959 |
| FACT-2 | 33.33 | 2167 |
| FACT-3 | 33.33 | 2291 |
| FACT-4 | 33.33 | 2291 |
| FACT-5 | 33.33 | 2291 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +0 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +0 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +0 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 2, 're': 2}; finish {'stop': 4}
- round 2: status {'re': 1, 'ok': 1}; finish {'stop': 2}
- round 3: status {'ok': 1}; finish {'stop': 1}

## goss/logior  (n problems 17 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 47.06 | 2226 |
| FACT-2 | 47.06 | 2705 |
| FACT-3 | 47.06 | 3087 |
| FACT-4 | 47.06 | 3492 |
| FACT-5 | 47.06 | 3880 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +405 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +388 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +793 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 1 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| 2 | 3 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 5 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'re': 3, 'ok': 3}; finish {'stop': 6}
- round 2: status {'ok': 1, 're': 2}; finish {'stop': 3}
- round 3: status {'re': 2}; finish {'stop': 2}
- round 4: status {'re': 2}; finish {'stop': 2}
- round 5: status {'re': 2}; finish {'stop': 2}

## goss/optc  (n problems 17 x seeds [1])

| arm | accuracy | mean tokens (in+out, CHEAP incl.) |
|---|---|---|
| FACT-1 | 76.47 | 2723 |
| FACT-2 | 76.47 | 3134 |
| FACT-3 | 76.47 | 3521 |
| FACT-4 | 76.47 | 3951 |
| FACT-5 | 76.47 | 4235 |

| gain | mean (pt) | 95% CI (pt, problem-clustered paired bootstrap) | extra tokens |
|---|---|---|---|
| round 4 (FACT-4 - FACT-3) | +0.00 | [+0.00, +0.00] | +430 |
| round 5 (FACT-5 - FACT-4) | +0.00 | [+0.00, +0.00] | +284 |
| FACT-5 - FACT-3 | +0.00 | [+0.00, +0.00] | +714 |

Decision table (verdict of record, per cell): reference = FACT-3 (FACT-5 - FACT-3 = +0.00 pt, 95% CI [+0.00, +0.00]; rule: >= +2 pt and lower bound > 0, ties at +2 count)

Per-round outcome / failure category (units that reach the round; all seeds; the last round included):

| round | reached | answered_correct | answered_wrong | api_invention | runtime_failure | timeout | no_output | context_overflow | unclassified |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 5 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

Round status / finish reason:

- round 1: status {'ok': 2, 're': 2}; finish {'stop': 4}
- round 2: status {'re': 2}; finish {'stop': 2}
- round 3: status {'re': 2}; finish {'stop': 2}
- round 4: status {'ok': 1, 're': 1}; finish {'stop': 2}
- round 5: status {'re': 1}; finish {'stop': 1}

## Failure types per task x model x seed x round (results/failure_types.jsonl; not pooled over seeds)

| model | task | seed | round | reached | api_invention | runtime_failure | timeout | no_output (inclusive) | of which context_overflow | answered_correct | answered_wrong | unclassified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| goss | bwor | 1 | 1 | 4 | 2 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| goss | bwor | 1 | 2 | 2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| goss | bwor | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| goss | logior | 1 | 1 | 6 | 2 | 1 | 0 | 0 | 0 | 1 | 2 | 0 |
| goss | logior | 1 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| goss | logior | 1 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | logior | 1 | 4 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | logior | 1 | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | mamo | 1 | 1 | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| goss | mamo | 1 | 2 | 3 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 |
| goss | mamo | 1 | 3 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| goss | mamo | 1 | 4 | 2 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| goss | mamo | 1 | 5 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| goss | optc | 1 | 1 | 4 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 |
| goss | optc | 1 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | optc | 1 | 3 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | optc | 1 | 4 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| goss | optc | 1 | 5 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | optibench | 1 | 1 | 7 | 2 | 1 | 0 | 0 | 0 | 2 | 2 | 0 |
| goss | optibench | 1 | 2 | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | optibench | 1 | 3 | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| goss | optibench | 1 | 4 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| goss | optibench | 1 | 5 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q4b | bwor | 1 | 1 | 9 | 4 | 2 | 0 | 0 | 0 | 1 | 2 | 0 |
| q4b | bwor | 1 | 2 | 6 | 2 | 1 | 0 | 1 | 0 | 0 | 2 | 0 |
| q4b | bwor | 1 | 3 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| q4b | bwor | 1 | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q4b | bwor | 1 | 5 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| q4b | logior | 1 | 1 | 6 | 3 | 2 | 0 | 0 | 0 | 0 | 1 | 0 |
| q4b | logior | 1 | 2 | 5 | 3 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| q4b | logior | 1 | 3 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| q4b | logior | 1 | 4 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| q4b | logior | 1 | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q4b | optc | 1 | 1 | 6 | 2 | 1 | 0 | 1 | 0 | 0 | 2 | 0 |
| q4b | optc | 1 | 2 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| q4b | optc | 1 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q4b | optc | 1 | 4 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| q4b | optc | 1 | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | bwor | 1 | 1 | 8 | 3 | 2 | 0 | 0 | 0 | 2 | 1 | 0 |
| q8b | bwor | 1 | 2 | 5 | 2 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| q8b | bwor | 1 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | bwor | 1 | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | bwor | 1 | 5 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | logior | 1 | 1 | 8 | 2 | 3 | 0 | 0 | 0 | 1 | 2 | 0 |
| q8b | logior | 1 | 2 | 5 | 0 | 3 | 0 | 0 | 0 | 0 | 2 | 0 |
| q8b | logior | 1 | 3 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| q8b | logior | 1 | 4 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | logior | 1 | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | optc | 1 | 1 | 5 | 3 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| q8b | optc | 1 | 2 | 3 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| q8b | optc | 1 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | optc | 1 | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| q8b | optc | 1 | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

