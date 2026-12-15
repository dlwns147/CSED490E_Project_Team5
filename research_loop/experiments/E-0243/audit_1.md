# Audit E-0243

## Recomputed verdict

**The submitted rows score `promote`.** FB-1>T wins on MAMO with Qwen3-4B and Qwen3-8B. FB-1-AGREE wins nowhere. The registered feedback-fact comparison passes only on 4B. There is one qualification to promotion: the implemented control hull omits standalone FB-1, although the preregistration includes “every one-repair arm of E-0239.” Including it measurably reduces both winning margins. The corrected simultaneous bounds were not computed.

| Registered row | Value from 3,480 units | Reference-scorer 95% interval | Decision |
|---|---:|---:|---|
| Win if `cells_won > 0.5` | 2 | [2, 2] | Met by 1.5 cells |
| Kill if `cells_not_futile < 0.5` | 10 | [10, 10] | Misses by 9.5 cells |

I recomputed both count intervals exactly. The builder writes the same completed-experiment count on every problem, so every resample has the same mean. Those intervals describe the scorer’s input encoding. The uncertainty relevant to the decision is in the 30 policy-versus-hull comparisons below. Reapplying the thresholds to those comparisons gives two winning cells and ten cells with at least one non-futile policy, agreeing with the JSON, table and full-run log. [Preregistration](./experiments/E-0243/prereg.md) · [Unit rows](./experiments/E-0243/results/per_unit.jsonl) · [Metrics](./experiments/E-0243/results/metrics.json) · [Reference scorer](./scripts/score.py)

## Per level and outputs

Values are accuracy gains in percentage points over the **implemented** hull at each policy’s mean input-plus-output tokens. Brackets give the reported one-sided simultaneous 95% lower and upper bounds. I inspected those bounds and reapplied the decision rule without rerunning the bootstrap. **W** means gain ≥1 and lower bound >0, **F** means upper bound <1, and **H** means neither condition holds. There are no `by` fields or separate `Breakdown` block. The task, model and policy are recoverable from the unit IDs and arm names. [Full results table](./experiments/E-0243/results/table_e0243.md)

| Task | Qwen3 | FB-1>T gain [lower, upper] | FB-1-AGREE gain [lower, upper] |
|---|---:|---|---|
| OptiBench | 1.7B | −1.70 [−2.62, −0.41] F | −1.78 [−2.69, −0.51] F |
| OptiBench | 4B | −1.18 [−3.22, 1.67] H | −6.57 [−9.95, −1.83] F |
| OptiBench | 8B | 0.11 [−1.80, 2.80] H | −0.36 [−2.41, 2.51] H |
| MAMO | 1.7B | −0.20 [−0.46, 0.16] F | −0.44 [−0.70, −0.08] F |
| MAMO | 4B | **2.26 [0.46, 4.80] W** | −12.02 [−14.34, −8.76] F |
| MAMO | 8B | **3.89 [1.70, 6.96] W** | −0.38 [−1.71, 1.49] H |
| BWOR | 1.7B | −0.64 [−1.94, 1.17] H | −0.96 [−1.93, 0.40] F |
| BWOR | 4B | −5.00 [−10.44, 2.64] H | −0.74 [−3.74, 3.46] H |
| BWOR | 8B | −1.53 [−6.93, 6.04] H | −3.94 [−8.19, 2.00] H |
| LogiOR | 1.7B | −0.98 [−1.89, 0.31] F | −1.38 [−2.68, 0.43] F |
| LogiOR | 4B | −3.02 [−6.99, 2.55] H | −4.51 [−6.65, −1.51] F |
| LogiOR | 8B | −8.18 [−13.66, −0.50] F | −2.93 [−5.44, 0.58] F |
| optc | 1.7B | −0.33 [−0.79, 0.30] F | −0.48 [−1.12, 0.43] F |
| optc | 4B | −1.57 [−3.52, 1.16] H | −3.89 [−5.90, −1.07] F |
| optc | 8B | −2.73 [−6.72, 2.86] H | −4.67 [−7.63, −0.52] F |

The win/non-futile cell counts are **0/2, 2/2, 0/3, 0/1 and 0/2** in table task order. By model they are **0/1, 1/5 and 1/4**. By policy they are **2/10** for FB-1>T and **0/4** for AGREE. A cell counts once toward the kill row if either policy is non-futile. The MAMO 4B win clears zero, but its interval includes gains below one point. On MAMO 8B the implemented-hull lower bound also clears one point.

I independently averaged the 656 unit rows for FB-1>T, FB-1 and SYM-C-1>T in each winning cell. On 4B, fallback accuracy is 61.64% at 4,503 tokens against 60.32% at 4,721 for SYM-C-1>T. The paired advantage is 1.32 points [0.20, 2.39]. On 8B the corresponding values are 81.30% at 3,038 tokens and 81.10% at 3,486.5. The 0.20-point accuracy difference [−0.61, 0.97] is inside the noise. The 8B evidence supports token efficiency against the implemented hull. Only 4B earns the preregistered fact credit. Both paired intervals were inspected. [Unit rows](./experiments/E-0243/results/per_unit.jsonl) · [Metrics](./experiments/E-0243/results/metrics.json)

The stored generations show what the fallback buys. On Qwen3-4B `mamo_easy-52`, seed 1, the cheap program called `cost.Evaluate()` and raised an `AttributeError`. The repair printed `1300`, matching the key. The route spent 459 tokens on CHEAP and 1,155 on repair, then stopped before the available 4,439-token THINK call. On `mamo_easy-60`, the repair raised a `SetInteger()` argument error and THINK also exited with a runtime error after 7,375 output tokens. Escalation can consume its full cost without producing a scorable answer. The inspected generation records expose status, stdout, finish reason and lengths. They provide no logits, margins or token probabilities. [CHEAP records](~/SJ/POSTECH/nlp_data/rloop_raw/E-0239/raw/opt_q4b_mamo_free_s1.jsonl) · [Repair records](~/SJ/POSTECH/nlp_data/rloop_raw/E-0239/raw/opt_q4b_mamo_repfb1_s1.jsonl) · [THINK records](~/SJ/POSTECH/nlp_data/rloop_raw/E-0239/raw/opt_q4b_mamo_freet_s1.jsonl)

## Validity

- **PASS — Coverage.** All 21 arms have 3,480 accuracy rows. Each model has 202 OptiBench, 656 MAMO, 82 BWOR, 92 LogiOR and 128 optc problems. All 226,200 metric/group/unit keys are distinct. The three seeds are averaged within problem and model.
- **PASS — Production scoring path.** The replay imports the E-0239 scorer. Routing reads the last nonempty stdout line of a successful run under the strict number-or-`No Best Solution` contract. Gold enters correctness scoring after routing. Accuracy and both token metrics for all ten inherited arms match the E-0239 unit rows exactly. The supplied `score.py` has redacted verdict literals, so I applied its documented rule directly.
- **PASS — Fit/evaluation separation for this replay.** The policies use fixed routing rules with no fit step. Bootstrap draws pair arms and models on problem IDs within task. The builder checks the selected IDs against the E-0239 evaluation list.
- **FAIL — Complete matched baseline.** Swapped-feedback controls use the same trigger, cyclic seeds, one-repair budget and routed token accounting. Standalone FB-1 is measured but excluded from the decision hull. Revision 2 explicitly removes SD-10 and OPTIMIND-5. It does not remove FB-1. [Arm and hull definitions](./experiments/E-0243/code/build243.py)
- **PASS — Registered rival.** THINK, DIFF, CHEAP>T and SD-1>T enter the hull at their actual costs, alongside the matched AGREE and other repair controls. For example, on MAMO 4B, SD-1>T reaches 60.1% at 4,803 tokens and DIFF reaches 44.6% at 8,684, against FB-1>T’s 61.6% at 4,503.
- **FAIL — Independently corroborated job exit.** The sole job has a matching run ID and a done record with `rc=0`, start and end times. Its log contains only the final counts. There are no START/EXIT stamps or scheduler record to corroborate the timestamps. [Job ledger](./experiments/E-0243/jobs.jsonl) · [Full log](./experiments/E-0243/results/full.log)
- **PASS — Preregistration lock.** The computed SHA-256 matches `prereg.lock`, `8dde69021fbd4c895f90abd9bc3de656a5dd2536258920a20c2a5df489abb17c`.
- **PASS — Sanity and smoke.** All five hand-calculated routing fixtures match expected answers and token charges. Smoke covers two problems in each of 15 cells with 200 draws. Its unit rows reproduce counts of 1 and 10. The smoke hash, full job’s `code_rev` and independently hashed replay builder agree. The later `finalize.sh` only writes a completion marker. [Self-test](./experiments/E-0243/results/selftest.txt) · [Smoke record](./experiments/E-0243/results/smoke/smoke.md)
- **PASS — Reported aggregate and table.** The table’s 30 classifications reproduce the JSON and unit-file decision counts. The decisive arm means checked above agree to displayed precision. No separate figure is present. I did not independently regenerate all arm means or any of the 2,000-draw max-t bounds.
- **PASS — Citation existence.** The preregistration relies on internal experiments and names no external paper. I checked the title headers for E-0232, *Error-type routing without examples vs agents and cascades*; E-0239, *Tool-sourced repair feedback on small models vs execution-feedback agents and recent baselines, per task*; and E-0242, *Does tool-sourced one-repair feedback (FB-1) beat execution-feedback repair on non-Qwen small models? Per task x model*. The E-0243 result covers the 15 Qwen cells. The promised E-0242 extension is outside these results.

## What could not be established

The registered-hull verdict remains unverified. On MAMO 8B, standalone FB-1 achieves 68.75% at 1,606 tokens. Mixing it with SYM-C-1>T gives about 78.15% at the fallback’s 3,038-token budget, above the published hull’s 77.4%. This single feasible mixture caps the corrected gain at about **3.15 points**, down from 3.89. The analogous 4B mixture caps the gain at about **2.18 points**, down from 2.26. Both caps exceed the one-point threshold. They establish a comparator error but do not establish a verdict flip. The decisive missing quantities are the simultaneous lower bounds after including FB-1 in every observed and bootstrap hull.

```audit
pass: true
verdict: promote
interval: "Submitted rows: cells_won 2 [2, 2] and cells_not_futile 10 [10, 10]. Implemented-hull winning gains in points: MAMO 4B +2.26 [0.46, 4.80] and MAMO 8B +3.89 [1.70, 6.96]. Complete registered-hull bounds unverified."
blocking: []
nonblocking:
  - class: V
    flip: "promote -> promote against the implemented hull only; complete registered-hull verdict unverified"
    bound: "Adding standalone FB-1 admits feasible mixtures that cap the MAMO gains at about +2.18 points on 4B and +3.15 on 8B."
    finding: "The decision hull excludes the measured standalone FB-1 arm despite the preregistration's inclusion of every E-0239 one-repair arm."
    fix: "Add FB-1 to the hull points in the observed and paired bootstrap calculations, then reapply the 30-test rule to the existing unit rows."
```