# Audit E-0264

## Recomputed verdict

**Qwen3-4B MAMO wins. Qwen3-8B MAMO holds. The cross-model mechanism claim remains unresolved.** The full-run evidence supports the registered per-model actions.

I reconstructed the repair differences from the retained outcome counts and checked them against the prediction rows, `decisions.json`, `actions.md` and `metrics.json`. All differences below are percentage points.

| Registered row | FACT / FRAME repairs | Estimate | 95% cluster interval | Holm decision bounds | Result |
|---|---:|---:|---:|---:|---|
| 4B WIN ≥7.5 | 428 / 211 of 1,211 | +17.92 | [14.54, 21.37] | [14.10, 21.82] | Met |
| 4B KILL ≤2 | Same | +17.92 | [14.54, 21.37] | [14.10, 21.82] | Unmet |
| 8B WIN ≥7 | 292 / 260 of 532 | +6.02 | [0.93, 11.22] | [0.93, 11.22] | Unmet |
| 8B KILL ≤2 | Same | +6.02 | [0.93, 11.22] | [0.93, 11.22] | Unmet |

- **4B** — 217 additional repairs, or 17.9191 points. The estimate clears WIN by 10.42 points. Even the adjusted lower bound clears the effect threshold by 6.60 points.
- **8B** — 32 additional repairs, or 6.0150 points. The estimate misses WIN by 0.985 points, inside the uncertainty. Six additional net repairs would clear the point threshold. The upper bound exceeds 7, so KILL also fails.
- **Holm** — The reported uncertainty supports testing 4B first. Its decisive WIN opens step 2 for 8B. The alternative first-step 8B bounds [0.18, 11.99] would also yield HOLD.
- **Reconciliation** — All four prediction statuses agree with the reference scorer. The registered per-model rule governs. `metrics.json` reports the same decisions, 3,095 units, 9,285 calls and 52,647 per-unit records.

The point estimates and threshold comparisons were recomputed. I inspected the supplied percentile intervals and bootstrap implementation. I did not execute the 10,000-resample bootstrap or independently regenerate its intervals.

## Per level and outputs

### Repair by model, task and fact availability

FACT, FRAME and FRESH are conditional repair percentages. Intervals are the reported problem-cluster 95% intervals.

| Model | Task | Subset | n | FACT | FRAME | FRESH | FACT−FRAME [95%] | FRAME−FRESH [95%] |
|---|---|---|---:|---:|---:|---:|---|---|
| 4B | MAMO | Named | 1,211 | 35.3 | 17.4 | 16.7 | +17.9 [14.5, 21.4] | +0.7 [−2.0, 3.6] |
| 4B | MAMO | Empty | 169 | 8.9 | 11.2 | 7.7 | −2.4 [−7.8, 3.0] | +3.6 [−1.9, 9.1] |
| 4B | MAMO | All | 1,380 | 32.1 | 16.7 | 15.6 | +15.4 [12.3, 18.6] | +1.1 [−1.6, 3.7] |
| 4B | OptiBench | Named | 378 | 12.2 | 7.7 | 6.3 | +4.5 [0.8, 8.4] | +1.3 [−2.1, 4.7] |
| 4B | OptiBench | Empty | 57 | 10.5 | 14.0 | 7.0 | −3.5 [−15.3, 8.8] | +7.0 [−4.4, 18.6] |
| 4B | OptiBench | All | 435 | 12.0 | 8.5 | 6.4 | +3.4 [−0.2, 7.2] | +2.1 [−1.4, 5.5] |
| 8B | MAMO | Named | 532 | 54.9 | 48.9 | 39.8 | +6.0 [0.9, 11.2] | +9.0 [3.5, 14.6] |
| 8B | MAMO | Empty | 376 | 50.8 | 50.8 | 33.5 | 0.0 [−6.0, 6.0] | +17.3 [10.9, 23.7] |
| 8B | MAMO | All | 908 | 53.2 | 49.7 | 37.2 | +3.5 [−0.3, 7.4] | +12.4 [8.3, 16.6] |
| 8B | OptiBench | Named | 294 | 16.3 | 24.8 | 11.9 | −8.5 [−14.3, −2.9] | +12.9 [7.6, 18.4] |
| 8B | OptiBench | Empty | 78 | 25.6 | 34.6 | 23.1 | −9.0 [−24.7, 6.8] | +11.5 [0.0, 23.7] |
| 8B | OptiBench | All | 372 | 18.3 | 26.9 | 14.2 | −8.6 [−14.4, −3.2] | +12.6 [7.6, 17.9] |

The 4B MAMO result survives inclusion of all failures. For 8B MAMO, FRAME alone produces a larger point gain than adding the fact block. On 8B OptiBench, adding the block actively reduces repair relative to FRAME.

### Failure kind

Both registered prediction rows for each model use the same contrast. Their eligible failure-kind levels are missing and misused members. Empty-fact levels below are secondary evidence.

| Model/task | Missing member | Misused real member | No answer | No library symbol |
|---|---|---|---|---|
| 4B MAMO | +18.1 [14.7, 21.6], n=1,192 | +5.3 [−17.6, 26.1], n=19 | −3.6 [−11.4, 3.9], n=83 | −1.2 [−9.4, 7.1], n=86 |
| 4B OptiBench | +6.5 [1.5, 12.0], n=261 | 0.0 [−4.7, 4.8], n=117 | −7.3 [−21.4, 7.1], n=41 | +6.2 [−14.3, 26.7], n=16 |
| 8B MAMO | +7.3 [0.6, 14.2], n=342 | +3.7 [−4.7, 11.7], n=190 | −0.6 [−7.2, 6.0], n=323 | +3.8 [−9.1, 16.7], n=53 |
| 8B OptiBench | −6.6 [−17.0, 3.5], n=137 | −10.2 [−16.7, −4.0], n=157 | −9.3 [−29.5, 11.5], n=54 | −8.3 [−29.2, 8.3], n=24 |

No timeout level appears. For 4B MAMO, missing members account for **216 of the 217 net repairs**. Misused real members contribute one.

### Fact length

| Model/task | 1–150 tokens | 151–300 tokens |
|---|---|---|
| 4B MAMO | +14.3 [10.6, 18.1], n=935 | +30.1 [23.7, 36.3], n=276 |
| 4B OptiBench | +1.6 [−1.6, 4.9], n=305 | +16.4 [2.7, 31.0], n=73 |
| 8B MAMO | +6.2 [1.0, 11.5], n=518 | 0.0 [−46.2, 42.9], n=14 |
| 8B OptiBench | −7.4 [−13.0, −1.9], n=215 | −11.4 [−25.9, 3.7], n=79 |

No mechanism units exceed 300 fact tokens. Both populated 4B MAMO bins support the decision. These descriptive bins do not isolate a causal effect of length.

### Generated outputs and cost

Triplets follow FACT / FRAME / FRESH order.

| Model/task | Repaired | Valid wrong | New crash | Same crash | Mean output tokens | Length caps |
|---|---|---|---|---|---|---|
| 4B MAMO | 443/230/215 | 201/114/116 | 523/790/821 | 213/246/228 | 442/448/441 | 2/4/2 |
| 4B OptiBench | 52/37/28 | 58/62/37 | 239/263/285 | 86/73/85 | 540/512/590 | 6/4/8 |
| 8B MAMO | 483/451/338 | 123/134/83 | 237/215/289 | 65/108/198 | 485/461/503 | 2/1/5 |
| 8B OptiBench | 68/100/53 | 65/80/38 | 197/151/200 | 42/41/81 | 406/402/443 | 1/0/1 |

On 4B MAMO, FACT eliminates 300 crashes relative to FRAME, yielding 213 additional repairs and 87 additional valid wrong answers. On 8B OptiBench, FACT produces 46 additional new crashes and loses 32 repairs. Output caps cannot account for either difference.

Concrete checks:

- `q4b:mamo:s2:mamo_easy-16` produces an OR-Tools SCIP program, 273 output tokens, stdout `150`, gold `150`, correctly marked repaired.
- `q4b:mamo:s2:mamo_easy-9` prints `40000` against gold `40020` and is accepted. The difference is approximately 0.05%. Exact numerical equality is therefore outside the supported interpretation. The external grader's tolerance implementation was unavailable.
- `q8b:mamo:s1:mamo_easy-28` receives a correction for nonexistent `SumArray.Value`, prints `50` against gold `50`, while FRAME and FRESH both print `No Best Solution` and are marked wrong.
- The retained examples include concrete replacements for nonexistent `Objective.SetMinimize`, including `SetMinimization`. This supports the plausibility of API repair.

The generation path requests log probabilities, but the frozen writer omits them. No token-level logits, probabilities or margins were available for inspection.

| Model/task | CHEAP accuracy | FACT / FRAME / FRESH accuracy | Charged tokens FACT / FRAME / FRESH | Stored SD-1 accuracy / tokens |
|---|---:|---|---|---|
| 4B MAMO | 21.0% | 43.5 / 32.7 / 31.9% | 1,520 / 1,432 / 1,379 | 46.6% / 1,907 |
| 4B OptiBench | 12.9% | 21.5 / 19.0 / 17.5% | 1,535 / 1,443 / 1,449 | 23.9% / 1,892 |
| 8B MAMO | 43.4% | 67.9 / 66.3 / 60.6% | 1,314 / 1,263 / 1,250 | 51.9% / 1,619 |
| 8B OptiBench | 21.3% | 32.5 / 37.8 / 30.0% | 1,242 / 1,177 / 1,160 | 34.8% / 1,615 |

The 4B MAMO mechanism WIN does not establish superiority over SD-1. On those same mechanism units, FACT trails stored SD-1 by 3.6 points [−7.0, −0.2], with lower token cost.

## Validity

- **PASS — coverage.** The registered 1,380/435/908/372 failures sum to 3,095 per arm. Three arms give 9,285 calls. The MAMO mechanism counts match 1,211 and 532. The per-unit record count reconciles with the metric-writing logic.
- **PASS — production scorer path.** `analyze.py:28–30` uses `answer_of` and `correct` on stored outputs and gold. The recorded disagreement count is 0/9,285. The external implementations were unavailable for independent inspection.
- **PASS — fit/evaluation separation.** No model fitting occurs. Evaluation IDs and visible CHEAP failures determine eligibility before repair outcomes. The probes informed design and precision on overlapping benchmark units, so this is a conditional benchmark experiment.
- **PASS — matched baseline and registered rival.** The three live arms share the original problem, CHEAP start, model, seed formula, temperature 0.7, non-thinking mode and 8,192-token cap. FRAME retains the solver and contract lines. All 3,095 derived FRAME checks pass in the configuration record. SD-1 joins every reported failure.
- **FAIL — complete job-stamp verification.** All four full jobs and the four latest smoke jobs have matching START/EXIT timestamps and zero exit codes. Four earlier smoke exits are recorded, but the reused run IDs have only the later logs retained. Those earlier stamps cannot be independently matched.
- **PASS — lock, on recorded evidence.** `prereg.lock`, the scorer's recorded SHA-256 and reconciliation agree on `818d2bcf76e378645f8acfd70b8a25fde0be34c70c221de3c9a64ef0a7a0da73`. No independent second file read or rehash was performed.
- **PASS — runtime target.** Full logs, shard configuration records and inspected per-unit hardware fields identify gs07 RTX 3090 GPUs 4–7. Records show Qwen3-4B/8B bf16 and vLLM 0.22.0. The four full job durations sum to approximately 1.19 GPU-hours, below the three-hour cap.
- **PASS — smoke path.** Probe p1 reports 20/20 FACT prompt matches and 5/5 FRAME removal checks. The retained live smoke has 144 calls. The production launcher uses the same generation entry point and configuration capture. The subsequent documented code change concerns served-model binding. Independent full-generation source hashing was unavailable.
- **FAIL — historical sanity, one descriptive cell.** 4B MAMO 32.1% falls inside [29.1, 35.1], 4B OptiBench 12.0% inside [9.6, 17.7], and 8B MAMO 53.2% inside [47.5, 55.0]. **8B OptiBench 18.3% falls below [21.2, 32.2]**, despite 372/372 matching FACT prompt hashes. This cell carries no registered decision.
- **FAIL — recording and prompt deviations.** Requested log probabilities were discarded. Two 4B OptiBench prompt mismatches are verified hint deviations, while `s3:optibench-444` is an additional unexplained mismatch. Its maximum direct effect on that all-failure rate is 0.23 points. Neither MAMO cell has a historical FACT prompt mismatch.
- **PASS — registered decision logic.** The exact paired count differences, problem-cluster resampling design, recorded step order, inclusive point thresholds and interval gates support the actions. The ordinary scorer's unit bootstrap is unsuitable as a replacement for the registered cluster bounds.
- **PASS — aggregate and figures.** The reported totals and decisions reconcile. No full-run result figure requiring numerical comparison was present.
- **PASS — citations.** The named comparator exists as Chen et al., [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128). The prereg registers no published numerical reference, and `related.md` lists zero papers. Internal E-0239 and E-0258 source datasets were unavailable for direct verification.

## Against published work

The live experiment runs a one-retry FACT/FRAME/FRESH ablation. The additional comparator is stored E-0239 `repplain1`, joined by model, task, problem and seed. It is a local one-round Self-Debugging comparator. The published method uses its own prompting and evaluation settings. [Chen et al.](https://arxiv.org/abs/2304.05128)

There is no registered published value, reproduction tolerance or matched published configuration. Consequently no numerical reproduction difference or uncertainty is defined. The stored comparator supports the within-suite comparisons above.

## Findings

### Nonblocking V — The intervention identifies the complete diagnostic block

The primary manipulation removes the header and attempt block together. Even the nominally empty FACT condition contains an explicit no-library-symbol message. The experiment separates the diagnostic block from the solver and contract lines, while leaving the contributions of the header, failure description and checked replacement information bundled.

The 4B WIN is concentrated in missing-member failures, which contribute 216/217 net repairs. The evidence supports an effect of supplying that diagnostic block on those failures. It does not independently isolate the truth or verification of its API facts as the causal ingredient.

**Correction:** Retain the WIN and record the mechanism at the level of the supplied missing-member diagnostic block.

### Nonblocking V — Historical transfer fails on 8B OptiBench

FACT repairs 18.3% against the historical 26.6%, a difference of −8.3 points and 2.9 points below the historical interval's lower endpoint. All 372 prompt hashes match. The contemporaneous FACT−FRAME estimate is −8.6 [−14.4, −3.2].

**Correction:** Report this cell as a current-runtime adverse result with failed historical sanity. Leave the historical attribution open. The two MAMO actions remain unchanged.

## What I could not check

I could not regenerate bootstrap distributions, independently regrade all outputs using the external production modules, inspect the missing probability signals, verify the earlier overwritten smoke logs, or reconstruct all historical joins from their source data. The supplied full-run rows and output evidence are sufficient for the point verdict. The unavailable bootstrap regeneration limits independent verification of the interval gates.

```audit
pass: true
verdict: hold
interval: "4B MAMO +17.92 pp, cluster 95% [14.54, 21.37], Holm [14.10, 21.82], WIN. 8B MAMO +6.02 pp, cluster 95% and Holm [0.93, 11.22], HOLD. Intervals inspected, not independently regenerated."
full_run_verified: true
scope: "On gs07 Qwen3-4B MAMO CHEAP failures with named library symbols, adding the complete FACT diagnostic block to FRAME increases one-retry conditional repair by 17.92 points, almost entirely through missing-member failures. Qwen3-8B MAMO remains unresolved under the registered magnitude rule. No cross-model mechanism claim or OptiBench promotion."
published: []
blocking: []
nonblocking:
  - class: V
    flip: "4B WIN -> 4B WIN with narrower mechanism attribution"
    bound: "216 of 217 net mechanism repairs come from missing-member failures. Misused real members contribute 1/19, +5.3 pp [-17.6, 26.1]."
    finding: "The treatment jointly adds the diagnostic header, attempt description and checked API information. Their separate causal contributions are unidentified."
    fix: "Attribute the gain to the supplied missing-member diagnostic block and retain the registered per-model decision."
  - class: V
    flip: "8B OptiBench descriptive result -> current-runtime descriptive result only. MAMO decisions unchanged."
    bound: "18.3% versus historical 26.6% [21.2, 32.2], with 372/372 matching FACT prompt hashes. Current FACT-FRAME -8.6 pp [-14.4, -3.2]."
    finding: "The registered historical sanity check fails on 8B OptiBench despite full prompt-hash agreement."
    fix: "Record the adverse contemporaneous comparison and leave historical mechanism transfer unresolved for this cell."
```