# Audit E-0225

## Recomputed verdict

**TRAINING = KILL. LINK = open.** Across 376 paired problems and three seeds, CHECK-RL answered 269 of 1,128 QUICK evaluations correctly, BASE answered 290, and MAJ-RL answered 259. The CHECK−BASE gain was **−1.862 percentage points**. Its 95% upper bound of **+0.177 points** clears both the +1-point KILL cutoff and the registered +4-point upper-bound requirement. The interval includes zero, so the experiment rules out the registered improvement while leaving the sign of a small effect uncertain.

All table values are percentage points. I recomputed the point contrasts from the per-unit records. The intervals come from the saved reference-scorer output and the saved rebuilt-hull bootstrap. I did not execute the scorer or independently regenerate its bootstrap draws.

| Registered row | Value | 95% interval | Decision and margin |
|---|---:|---:|---|
| WIN · CHECK−BASE QUICK > +3.99 | −1.862 | [−3.812, +0.177] | Miss. The target lies above the interval. |
| WIN · CHECK−MAJ QUICK > +1.99 | +0.887 | [−0.532, +2.305] | Miss. Both zero and the target lie inside the interval. |
| WIN · best CHECK policy−matched hull > +0.01 | −0.432 | [−1.950, +0.975] rebuilt | Miss. Both zero and the target lie inside the interval. The reference scorer’s fixed-mixture interval was [−1.614, +0.816]. |
| KILL · CHECK−BASE QUICK < +1, with upper bound < +4 | −1.862 | [−3.989, +0.177] | Met. The point clears +1 by 2.862 points, and the upper bound clears +4 by 3.823 points. |

The reference scorer resamples the WIN and KILL rows separately, which accounts for the two lower bounds on CHECK−BASE. `metrics.json` agrees on the point estimates and verdict. Its separate bootstrap gives CHECK−BASE [−3.901, +0.089]. The winning CHECK deployment for the hull comparison was GATED at 8,280.45 mean tokens and 45.922% accuracy. The matched mixture of 73.30% GOLD-GATED and 26.70% BASE-THINK reached 46.354%.

For LINK, gating added **20.124 points** to BASE [16.755, 23.493] and **22.074 points** to CHECK. Absorption was **−1.950 points** [−4.078, +0.089], giving **−9.69%** point shrinkage against the required +30%. The interval crosses zero, so the registered refutation condition also misses.

## Validity

- **PASS — Coverage.** The decision rows contain 376 problems per arm, comprising 202 OptiBench, 82 BWOR and 92 LogiOR. The full-run logs cover primary seeds 1–3 and partner seeds 11–13. The QUICK totals agree across the per-unit records, deployment logs and aggregate.
- **PASS — Production scorer.** `eval_form.py` extracts the last value from successful sandbox output and calls `run_nlopt.correct()`. A missing value scores wrong. The smoke reproduced the correctness flags, predictions within numerical tolerance, and fact sources on all 20 stored BASE cases.
- **FAIL — Corrected-key provenance.** The OptiBench loader takes the last objective in the source record. The `--clean` analysis filters IDs after scoring. The package contains no corrected-key mapping with which to verify the registered “corrected keys where available” condition. On the 301 retained problems, the reported CHECK−BASE estimate is −2.879 points, in the same direction as the full result.
- **FAIL — Fit/evaluation disjointness unverified.** Training reads the designated decontaminated OptMATH file, and fact retrieval excludes the target ID. The selected training texts and decontamination record are absent, so cross-dataset overlap cannot be checked independently.
- **PASS — Matched deployment baseline.** Arms use the same model family, fact selector, prompt and decoding policy. GATED charges both quick samples and charges the shared BASE-THINK fallback on rejection. The hull includes all seven registered baseline policies and is rebuilt for the registered interval.
- **FAIL — Exact training-token match.** All trained arms use 32 rounds, 2,048 problems, eight samples per problem and the same 1,536-token cap. Logged rollout totals are 12,269,431 for CHECK, 12,238,990 for GOLD and 12,450,727 for MAJ. The largest difference is 1.73%. This qualifies the equal-token comparison between trained arms. The decisive KILL row compares CHECK with untrained BASE.
- **PASS — Registered rival.** CHECK uses the deployment gate with a uniformly drawn distinct partner. MAJ rewards the plurality of printed values, with ties resolved by sample order. Neither reward receives gold labels. The observed CHECK−MAJ interval leaves the rival’s predicted ordering unresolved.
- **PASS — Job exits.** All eight run IDs in `jobs.jsonl` have matching START, EXIT, timestamps and return codes. The first smoke exited 1 during adapter copying. Its replacement and all six production jobs exited 0.
- **PASS — Preregistration lock.** The SHA-256 of the supplied preregistration matches `prereg.lock`, `d11e67c29f0c0c8549b76ff622f201f98f2a6e167a41db983a081f462d2b437e`.
- **PASS — Smoke under the amended rule.** All 53 planted reward cases passed. Each arm completed two rounds. CHECK’s mixed-group rates were 26.56% and 25.00%, below the original 30% floor and above the amended 20% floor. GOLD and MAJ cleared both. The two-problem smoke produced every decision row. The amendment also raised the budget from 12 to 24 GPU-hours.
- **FAIL — Smoke-to-production code identity.** The successful smoke records revision `e34fc8ab95e22ce3`. All production jobs record `42a9d781cf011f16`, which matches the supplied code bundle. The smoke revision is unavailable for a file-level comparison.
- **PASS — Aggregate and figures.** The decision means agree with `metrics.json` and the finalization log. The stored outputs distinguish fixed-mixture and rebuilt-hull uncertainty. There is no figure under `results/`. Raw per-seed programs and predictions were unavailable for an independent full regrade.
- **PASS — External citations.** Both arXiv identifiers resolve to the cited work. [Solver-Informed RL: Grounding Large Language Models for Authentic Optimization Modeling](https://arxiv.org/abs/2505.11792) · [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084)
- **FAIL — Internal citations unverified.** The cited FINDINGS entries and the underlying WP-RL/CV-1, GRLLF/GRLV, GCLF, DT-14, HO-PA, SIZE-CHK and E-0223 records were unavailable for independent title and result checks. “Self-verification rewards” identifies no specific paper.

## Code

`wp_train.grade()` returns two fields when a sample contains no code. Its caller always reads a third field, the prediction. One such training sample would raise `IndexError` and stop the arm. Returning `(False, False, None)` fixes that branch. All three production arms logged round 32 and completed deployment, so this bug did not silently change their reported scores.

```audit
pass: true
verdict: kill
interval: "CHECK−BASE QUICK −1.862 pp, reference KILL-row 95% CI [−3.989, +0.177] pp. LINK open."
blocking: []
nonblocking:
  - class: D
    flip: "kill -> hold if corrected scoring raises the point estimate past the kill cutoff"
    bound: "The observed deficit is 21 net correct outcomes. A correction worth 32 net outcomes leaves +11/1128 = +0.975 pp. A correction worth 33 gives +12/1128 = +1.064 pp and defeats KILL."
    finding: "The held-out key is the weakest link in the numerical verdict. The logs independently confirm the counts, and the 301-problem clean subset also favors BASE, but filtering IDs does not verify corrected objectives on the 376 registered problems. No observed discrepancy establishes a flip."
    fix: "Join the authoritative corrections to the existing predictions by problem ID and recompute the paired QUICK contrast for affected problems."
  - class: V
    flip: "kill -> kill at the tested dose; the cause of the flat transfer remains unresolved"
    bound: "GOLD−BASE is +0.266 pp [−1.596, +2.128]. Its logged training correctness is 17.97% in round 1 and 49.80% in round 32 on different batches. Substantial training-set learning can coexist with flat held-out performance."
    finding: "The registered action attributes a flat GOLD result to insufficient dose. A single dose cannot distinguish that explanation from poor transfer between OptMATH training prompts and held-out prompts containing a retrieved fact."
    fix: "Record that CHECK missed the target and GOLD showed no clear held-out gain at this dose. Leave the limiting mechanism unresolved."
```