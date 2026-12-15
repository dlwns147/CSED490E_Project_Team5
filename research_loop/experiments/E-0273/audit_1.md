# Audit E-0273

## Recomputed verdict

**FACT-5 becomes the multi-repair reference for Qwen3-4B on both tasks. FACT-3 remains the reference for Qwen3-8B on both tasks.** The registered experiment is descriptive, so the overall method-adoption verdict is `hold`.

I independently counted correct outcomes in `per_unit.jsonl`. The counts reproduce all 20 accuracy estimates in `metrics.json`. I inspected the reported bootstrap intervals and their implementation without executing the analyzer.

| Model | Task | FACT-3 correct | FACT-5 correct | Gain (pt) | 95% CI (pt) | Extra tokens | Reference |
|---|---|---:|---:|---:|---:|---:|---|
| 4B | MAMO | 1,160/1,968 | 1,246/1,968 | +4.37 | [3.46, 5.34] | 332 | FACT-5 |
| 4B | OptiBench | 188/606 | 211/606 | +3.80 | [2.31, 5.45] | 829 | FACT-5 |
| 8B | MAMO | 1,491/1,968 | 1,522/1,968 | +1.58 | [1.07, 2.13] | 121 | FACT-3 |
| 8B | OptiBench | 272/606 | 277/606 | +0.83 | [0.17, 1.65] | 365 | FACT-3 |

Both 4B cells clear the 2-point threshold even at the reported lower confidence bound. The 8B MAMO estimate misses the threshold by 0.42 points, within sampling uncertainty. Its registered action remains FACT-3 because the rule uses the point estimate and a positive lower bound. The 8B OptiBench interval lies entirely below 2 points.

The win and kill rows concern the same contrast. The preregistered per-cell decision takes precedence over the pooled diagnostic in `score.py`.

## Per level and outputs

### Accuracy and charged tokens

Each entry gives accuracy in percent and mean input-plus-output tokens, including CHEAP. Accuracy was independently recomputed. Token means were inspected against `metrics.json` and `tables.md`.

| Model | Task | FACT-1 | FACT-2 | FACT-3 | FACT-4 | FACT-5 |
|---|---|---|---|---|---|---|
| 4B | MAMO | 43.45 / 1519 | 54.22 / 1940 | 58.94 / 2215 | 61.18 / 2401 | 63.31 / 2547 |
| 4B | OptiBench | 22.61 / 1502 | 28.22 / 2023 | 31.02 / 2470 | 33.17 / 2921 | 34.82 / 3299 |
| 8B | MAMO | 67.02 / 1322 | 73.98 / 1509 | 75.76 / 1604 | 76.93 / 1675 | 77.34 / 1725 |
| 8B | OptiBench | 37.62 / 1239 | 43.23 / 1568 | 44.88 / 1793 | 45.38 / 1996 | 45.71 / 2158 |

### Marginal gains

| Model | Task | Round 4 gain, 95% CI (pt) | Round 5 gain, 95% CI (pt) |
|---|---|---|---|
| 4B | MAMO | +2.24 [1.63, 2.90] | +2.13 [1.47, 2.79] |
| 4B | OptiBench | +2.15 [1.16, 3.30] | +1.65 [0.66, 2.81] |
| 8B | MAMO | +1.17 [0.76, 1.68] | +0.41 [0.15, 0.71] |
| 8B | OptiBench | +0.50 [0.00, 1.16] | +0.33 [0.00, 0.83] |

The rival prediction of at least 2 points **each round** holds at the point estimates only for 4B MAMO. All four 4B marginal intervals contain 2 points. Both 8B tasks support diminishing returns at the registered threshold.

### Seed breakdown

Correct counts are independently tallied from `per_unit.jsonl`. The final column gives the FACT-5 minus FACT-3 percentage-point difference.

| Model | Task | Seed | F1 | F2 | F3 | F4 | F5 | Gain |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4B | MAMO | 1 | 293 | 355 | 390 | 405 | 420 | +4.57 |
| 4B | MAMO | 2 | 295 | 367 | 389 | 400 | 415 | +3.96 |
| 4B | MAMO | 3 | 267 | 345 | 381 | 399 | 411 | +4.57 |
| 4B | OptiBench | 1 | 55 | 66 | 74 | 76 | 80 | +2.97 |
| 4B | OptiBench | 2 | 42 | 53 | 58 | 62 | 63 | +2.48 |
| 4B | OptiBench | 3 | 40 | 52 | 56 | 63 | 68 | +5.94 |
| 8B | MAMO | 1 | 431 | 481 | 492 | 498 | 502 | +1.52 |
| 8B | MAMO | 2 | 449 | 494 | 502 | 509 | 512 | +1.52 |
| 8B | MAMO | 3 | 439 | 481 | 497 | 507 | 508 | +1.68 |
| 8B | OptiBench | 1 | 74 | 88 | 90 | 90 | 92 | +0.99 |
| 8B | OptiBench | 2 | 77 | 88 | 91 | 94 | 94 | +1.49 |
| 8B | OptiBench | 3 | 77 | 86 | 91 | 91 | 91 | 0.00 |

Every 4B seed clears the point threshold. Every 8B seed falls below it. OptiBench 4B seed 3 accounts for 12 of the 23 additional correct outcomes, but the reference choice is consistent across seeds.

### Failure types and recorded outputs

| Model | Task | Round | Reached | Correct | Wrong answer | API | Runtime | No output |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4B | MAMO | 4 | 314 | 44 | 29 | 218 | 22 | 1 |
| 4B | MAMO | 5 | 241 | 42 | 12 | 170 | 16 | 1 |
| 4B | OptiBench | 4 | 207 | 13 | 25 | 119 | 46 | 4 |
| 4B | OptiBench | 5 | 169 | 10 | 16 | 102 | 39 | 2 |
| 8B | MAMO | 4 | 97 | 23 | 13 | 52 | 9 | 0 |
| 8B | MAMO | 5 | 61 | 8 | 7 | 34 | 10 | 2 |
| 8B | OptiBench | 4 | 112 | 3 | 13 | 26 | 69 | 1 |
| 8B | OptiBench | 5 | 96 | 2 | 8 | 24 | 62 | 0 |

No timeout or context-overflow outcomes were reported. The 1,297 new calls match the sum of reached-round counts. Independent counts of successful output records match the incremental accuracy counts across all seeds and rounds.

- **Persistent API errors.** On 4B MAMO `mamo_easy-17`, seed 2, round 5, the generated program repeats `solver.INFINITY` despite an earlier fact about that symbol. The attribute error received 606 input and 271 output tokens, with mean sampled-token log probability −0.049.
- **Runtime modeling errors.** An 8B OptiBench round-5 program maximizes the product of two CVXPY variables. The recorded DCP exception supports its runtime-failure classification. Its 205 generated tokens had mean log probability −0.084.
- **Successful repairs.** On 8B OptiBench seed 1, round 5, `optibench-93` returns 147000 after generating 310 tokens. `optibench-138` returns 36 after generating 327 tokens. Both finish normally, with mean log probabilities −0.051 and −0.097 respectively.
- **Length failures.** Twelve new outputs reach 8,192 generated tokens. All are scored incorrect, including the repeated truncation of 4B `optibench-564`, seed 3, in both rounds.

The examples show substantial overlap in sampled-token confidence between successes and failures. They also show why the API-specific rival cannot be inferred from the overall gain alone. In particular, runtime errors dominate the remaining 8B OptiBench failures.

## Validity

- **PASS — Coverage.** The full record has 51,480 metric rows, consistent with 5,148 problem-seed units, five prefixes and two metrics. The reported cell sizes, correct counts and continuation counts agree.
- **PASS — Production scorer path.** `analyze273.py` calls `analyze258.grade`, which calls `run_nlopt.correct` using cleaned golds. The external scorer implementation and underlying golds were unavailable for independent verification.
- **PASS — Fit/evaluation leakage.** No fitted intervention or evaluation-label-driven round selection appears in the inspected arm logic. Continuation depends on visible failure.
- **PASS — Matched comparator.** The prefixes share stored CHEAP and FACT-1–3 outcomes. The analyzer carries forward stopped outcomes and accumulates charged tokens for reached rounds.
- **PASS — Registered rival.** The actual comparison measures the incremental returns of the two additional fact-assisted rounds. It supports a descriptive depth comparison.
- **FAIL — Job exit reconciliation.** Both full-run logs contain START and successful EXIT stamps, with 521 and 209 completed continuation units. The available job ledger does not establish matching exit records for every launch. The first two GPU smoke logs exit 1, with subsequent smoke runs succeeding.
- **PASS — Lock.** The independently computed SHA-256 matches `prereg.lock` exactly, `36b060030f5c29f4c63dcd3f4bedb380086ca6006bac5074d13c6ea22d7c3aa0`.
- **PASS — Citations.** The preregistration relies on internal experiment records and specifies no published reference numbers or external paper titles.
- **PASS — Runtime target.** `Runs on` permits any target. The full logs document execution on Slurm nodes n47 and n53.
- **FAIL — Smoke and sanity evidence.** The supplied `results/` directory lacks `smoke/`, its manifest, the code-hash comparison and the saved 100% regrade result. The check is implemented in `smoke_cpu.py`. Successful GPU smoke logs alone do not establish that result.
- **PASS — Registered deviations.** The inspected continuation logic implements the registered sandbox variant, task-specific limits and guarded context handling. All 730 full-run continuation prompts passed the logged round-3 prompt reconstruction check, with zero changed rerun statuses.
- **PASS — Tables and figures.** The reported accuracy estimates and decisions agree with the independently counted correct outcomes. The tables agree with the inspected metric values. No separate figures were supplied.

## Against published work

No published comparison was registered. The evaluated arm is a continuation of the project's stored FACT prefixes using locally served Qwen3 models, non-thinking generation, temperature 0.7, an 8,192-token generation ceiling and the registered sandbox variant. The 8B continuation has a 20,480-token serving context. The evidence supports that configuration's descriptive reference choice.

## Could not check

- I inspected the problem-clustered, 2,000-draw bootstrap implementation and recorded intervals. I did not independently regenerate any interval or seed-specific interval under the read-only, no-code directive.
- I could not independently recompute every token mean from the unit records, verify the external gold keys, or establish the stored-round regrade agreement. Incorrect historical grades could change the reference decisions.
- The missing smoke artifacts prevent verification of code identity and checkpoint-hash provenance. The full-run rows themselves are present.
- The available records do not establish comparable end-to-end GPU and CPU costs for all five prefixes. The cost comparison here is limited to reported charged tokens.

I found no demonstrated scoring or arm-logic defect that changes a registered reference choice. The missing verification records are recorded as validity limitations.

```audit
pass: true
verdict: hold
interval: "FACT-5 minus FACT-3, percentage points, inspected problem-clustered 95% CIs: 4B MAMO +4.37 [3.46,5.34], 4B OptiBench +3.80 [2.31,5.45], 8B MAMO +1.58 [1.07,2.13], 8B OptiBench +0.83 [0.17,1.65]."
full_run_verified: true
scope: "Descriptive FACT depth continuation on MAMO and OptiBench, seeds 1–3, with stored E-0258 prefixes and registered local-variant rounds 4–5. Select FACT-5 for both Qwen3-4B cells and retain FACT-3 for both Qwen3-8B cells. No method adoption or hull comparison."
published: []
blocking: []
nonblocking: []
```