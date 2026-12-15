# Audit E-0248

## Recomputed verdict

**HOLD.** M1 wins on Qwen3-4B × MAMO. No other model wins with M1, and M2 wins no cell. Promotion requires the same method to win on at least two models, including a non-Qwen model. KILL also fails because 65 of the 80 method-by-cell tests remain above the futility cutoff or unresolved.

| Registered row | Recomputed value | Reference scorer’s 95% interval | Decision |
|---|---:|---:|---|
| WIN · `models_winning` | 1 | [1, 1] | Below 1.5 by 0.5. Zero non-Qwen winners. |
| KILL · `cells_not_futile` | 65 | [65, 65] | Above 0.5 by 64.5. M1 contributes 35 and M2 contributes 30. |

I recomputed both row intervals directly from the unit values. Each of the 9,280 records for a given metric contains the same global count, so every resample has exactly the same mean. Neither row threshold lies inside its reported interval. **Those intervals measure no sampling uncertainty in the counts.** The uncertainty relevant to the decision enters through the cell tests. I inspected their stored simultaneous bounds and applied the locked thresholds. I did not rerun the 2,000 paired hull bootstraps or the mechanism-contrast bootstraps.

On the winning cell, M1 accuracy was 0.44512 at 1,489.90 input-plus-output tokens, against hull accuracy 0.41963. The gain was **+0.02549**, with simultaneous bounds **[+0.00532, +0.05736]**. The lower bound clears zero and the point estimate clears +0.01, as registered. The interval still includes gains smaller than +0.01. The cell decisions, `metrics.json`, the published table and the two decision rows agree on HOLD. [Cell results](experiments/E-0248/results/table_e0248.md) · [Unrounded metrics](experiments/E-0248/results/metrics.json)

## Per level and outputs

The table gives the actual decision in every cell, in **M1 / M2** order. **W** means win, **F** means futile, and **U** means unresolved. The totals count W and U. I used unrounded bounds at the cutoff. For example, the M1 upper bound for Llama × MAMO is 0.010335, which makes it unresolved.

| Model | OptiBench | MAMO | BWOR | LogiOR | optc | Non-futile M1 / M2 |
|---|---|---|---|---|---|---:|
| Qwen3-1.7B | F/F | F/F | U/U | U/F | U/U | 3 / 2 |
| Qwen3-4B | U/U | **W**/U | U/U | U/U | U/U | 5 / 5 |
| Qwen3-8B | U/U | U/U | U/U | U/U | U/U | 5 / 5 |
| Granite-8B | U/U | U/F | U/U | U/U | U/U | 5 / 4 |
| Nemotron-4B | U/U | U/F | U/U | U/U | U/U | 5 / 4 |
| Gemma-3B | F/F | F/U | U/U | U/U | U/F | 3 / 3 |
| Phi-4-mini | U/U | U/F | F/U | U/U | U/F | 4 / 3 |
| Llama-8B | U/U | U/U | U/U | U/F | U/U | 5 / 4 |
| **Non-futile M1 / M2** | **6 / 6** | **6 / 4** | **7 / 8** | **8 / 6** | **8 / 6** | **35 / 30** |

The reference scorer mechanically returns `1 [1,1]` and `65 [65,65]` at **every** model and task level because it groups the repeated global counts. The cell reconstruction above gives the meaningful breakdown. Across the 80 tests, one won, 15 were futile and 64 were unresolved. [Reference scorer](scripts/score.py) · [Decision-row construction](experiments/E-0248/code/build248.py)

**M1.** On Qwen3-4B × MAMO, targeted bans beat random bans by 0.057 on 1,192 attempts with a ban, with a problem-clustered 95% interval of [0.036, 0.079]. Parser acceptance on all triggered attempts was 0.46 for M1, 0.39 for M1-RANDOM and 0.42 for FRESH+FB. On `mamo_complex-162`, seed 3, both programs ended in `main()` and printed a parseable number. M1 printed the correct 240385 in 711 output tokens, while the control printed 2806 in 658. Their mean token log probabilities were −0.035 and −0.046. On `mamo_complex-73`, M1 avoided the banned `solver.BooleanVar` but generated the equally invalid `solver.Boolean_var` and crashed after 569 tokens. The control returned the correct 158. This is a direct instance of the registered rival. Across triggered M1 generations, runtime errors accounted for 79% on Gemma, 72% on Phi and 77% on Llama. [Paired examples](experiments/E-0248/results/exec5/examples.json) · [Failure types](experiments/E-0248/results/exec5/failure_types.md)

**M2.** The additional-fact contrast depends on the cell. On Qwen3-8B × MAMO, ALL beat FIRST by 0.171 [0.070, 0.268] on 152 eligible attempts. Its full-cell hull gain was −0.009 [−0.023, +0.014]. On Gemma × OptiBench the additional-fact contrast went the other way, −0.088 [−0.155, −0.026]. On Llama × MAMO it was −0.004 [−0.033, +0.027]. Lint recall also varied materially, from 0.28 on Phi × MAMO and Qwen3-8B × optc to 0.99 on Qwen3-1.7B × MAMO. In the paired Qwen3-4B examples, ALL returned the correct 60 on `mamo_easy-112` while FIRST called the nonexistent `SetObjectiveValue`. On `mamo_easy-101`, ALL itself crashed on `SetMinimize` while FIRST returned the correct 340000. [Cell contrasts and lint validity](experiments/E-0248/results/table_e0248.md) · [Paired outputs](experiments/E-0248/results/exec5/examples.json)

## Validity

- **PASS — coverage.** Each new arm has 9,280 problem × model accuracy records. Per model the task counts are 202 OptiBench, 656 MAMO, 82 BWOR, 92 LogiOR and 128 optc. Three CHEAP seeds give 27,840 source attempts. The final completeness check records 480/480 model × task × arm × seed files and zero incomplete units. [Coverage record](experiments/E-0248/results/exec5/row_audit_final.txt)
- **PASS — production scorer.** Generation executes the extracted Python block. Grading reparses the final nonempty stdout line after a successful run, accepting a full-line number or the exact `No Best Solution` sentinel. No exported new-arm row marked correct had `parser_accepts=false`. The hull uses three-seed problem means, charges reached calls, includes the null point and mixtures, and compares each method with the reused arms plus its own control. [Parser](experiments/E-0248/code/feedback.py) · [Production builder](experiments/E-0248/code/build248.py)
- **FAIL — separation of method development and evaluation.** Revision 2 extended the lint rules after inspecting stored failing calls across the evaluation IDs. The recorded procedure then measured the revised rules on those IDs. This limits the interpretation of M2 lint validity. I found no indication that a gold answer was placed in a repair prompt. [Miss inspection](experiments/E-0248/code/miss_dump.py) · [Locked revisions](experiments/E-0248/prereg.md)
- **PASS — matched baselines and registered rival comparisons.** M1 and M1-RANDOM use the same repair prompt, seed and block grammar. M2 and FIRST share the trigger and seed. Identical requests reuse one generation for both arms. The matched comparisons test displacement to another wrong call and the incremental value of additional flags. The scope of the actual ban is qualified below. [Arm logic](experiments/E-0248/code/gen248.py)
- **PASS for executed jobs; incomplete independent verification for cancellations.** All 145 numerical terminal records, comprising 133 done and 12 failed, match the corresponding log’s START time, EXIT time and return code. The other 16 have pre-start cancellation records with null return codes. The supplied bundle contains their submission and reconciliation records but no independent scheduler termination record. [Job ledger](experiments/E-0248/jobs.jsonl)
- **PASS — lock.** The independently calculated SHA-256 of `prereg.md` is `204ae634e1b2f29bdf788daa122da107e5a0c7014128d34c5dd747331586f8b5`, matching `prereg.lock`.
- **PASS — revised sanity checks.** The lint self-test passed 15/15. Correcting the first call in the two-error sandbox fixture exposed the second. The revised lint reproduced 12,384/13,122 stored flagged A failures, or 94.4%, and 92.8% under the stricter matching rule. The final grammar smoke closed 20/20 checked blocks with zero leaks. Two of 125 generations reached the length cap. [Sanity and smoke record](experiments/E-0248/results/smoke/smoke.md)
- **FAIL — registered end-to-end smoke.** The eight-model smoke stopped before the production scorer because reused Phi × optc `fsym2` inputs were missing. The final grammar smoke covered three models. Its code hash matches the initial full M1 launch, while later replacement jobs record a different whole-code hash. The full production build subsequently succeeded. I could verify the stale-row purge criteria and final coverage, but could not establish identical generation code for every replacement from the hashes alone. [Smoke record](experiments/E-0248/results/smoke/smoke.md) · [Purge criteria](experiments/E-0248/code/purge_stale.py)
- **PASS — numerical exhibit.** The supplied results table agrees with the unrounded test classifications and the two aggregate unit values. No separate plotted figure was supplied.
- **Unverified — citations and upstream dependency.** The prereg cites internal experiments E-0239, E-0243, E-0245, E-0246 and E-0247. It supplies no external citation titles. The upstream preregistrations were unavailable for title verification. In particular, the code reads E-0247 v2 facts, but this bundle does not establish whether E-0247 passed the gate authorizing v2. That determines whether the measured extractor was the registered choice. The exported attempt file also omits FRESH+FB, so its per-attempt stdout and final statements could not be independently checked against its reported parser rates. [Fact preparation](experiments/E-0248/code/prep.py) · [Output export](experiments/E-0248/code/build248.py)

```audit
pass: true
verdict: hold
interval: "WIN 1 [1,1]; KILL 65 [65,65]. These are exact intervals for replicated aggregate fields. The sole winning cell is M1, Qwen3-4B × MAMO, gain +0.02549 [0.00532,0.05736]."
blocking: []
nonblocking:
  - class: V
    flip: "hold -> hold"
    bound: "Every model's exported breakdown says 65 non-futile tests although each model has only 10 tests. The reconstructed model totals range from 5 to 10."
    finding: "Copying global decisions into every problem record produces invalid subgroup interpretations and zero-width count intervals."
    fix: "Report decision counts from the cell classifications at each level. Label the count intervals as mechanical and use the simultaneous cell bounds for inference."
  - class: V
    flip: "hold -> hold"
    bound: "The original lint matched 10,008/11,683 flagged A failures. After evaluation-set miss inspection and rule changes, the revised lint matched 12,384/13,122 on the same problem pool."
    finding: "The 94.4% sanity result describes a lint pass developed using failures from these evaluation problems."
    fix: "Label lint validity and M2 performance as measured on the method-development problem pool."
  - class: V
    flip: "hold -> hold"
    bound: "1,566 M1 generations had the sole banned string `pywraplp`, including 939 Nemotron generations. This also prohibits the valid import `from ortools.linear_solver import pywraplp`. No Qwen3-4B × MAMO M1 row had that sole ban."
    finding: "A failed import can generate a bare-name substring ban across the whole reply, excluding valid uses. Weak-model results therefore cover a broader intervention than suppressing only the erroneous call or import path."
    fix: "Describe the tested intervention as whole-reply substring bans plus block structure, and restrict conclusions about call-specific suppression accordingly."
```