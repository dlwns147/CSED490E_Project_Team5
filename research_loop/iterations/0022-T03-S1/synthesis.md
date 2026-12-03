# Synthesis — iteration 22, stage S1 (diagnose), thread T03: C-0053, the "confident shortcut mode" hypothesis

## Summary

Two candidate proposals and two blind reviews were merged. The hypothesis under test, C-0053, says some wrong attempts come from a hidden "confident shortcut" mode, in which the model makes fewer tool calls and writes its answer with higher confidence. Both candidates agree that the tool-call half is unresolved on stored data. E-0040 (the stored-attempt within-pair trace-discrimination experiment) found "more calls = right" at 0.511 [0.389, 0.629] on Euler. Re-reading the stored record changes the confidence half. Whole-trace confidence (tail confidence and mean log-probability) favours the *right* attempt within Euler pairs, at rates of 0.62 to 0.79. The minimum-window statistic ("lowest-group confidence") goes against the right attempt on one Euler seed pair (0.33) and with it on the other (0.59). Only the final-message token log-probabilities are anti-informative when pooled across attempts (AUROC 0.437 and 0.378). We therefore split C-0053 and narrow its confidence half to final-message tokens. The top experiment is a zero-GPU diagnostic on stored Euler rows with explicit gates. It has a feasibility phase, a computed power gate, and a single primary endpoint. It does not run if either gate fails. Confidence is moderate: the main risk is that the stored rows cannot support the analysis, not that the logic is wrong.

This version addresses every issue the faithfulness checker raised (see "Fixes relative to the rejected synthesis" at the end).

---

## 1. Convergent (both candidates)

- **The tool-call half of C-0053 is imprecise, not supported.** E-0040 measured the within-pair "more calls = right" rate: 0.511 with simultaneous interval [0.389, 0.629] on 59 Euler problems that have correctness-discordant pairs, 0.52 on OR (operations-research problems) and 0.44 on MathConstruct. All three intervals contain 0.5. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] Both reviews checked these numbers.
- **Diagnostics should start on stored rows at 0 GPU-hours.** Fresh generation has neither a justified effect size nor a computed power gate. [INFER]
- **The confidence logger is a measurement problem in its own right.** `poc/lp_session.py:49-53` keeps scalar summaries plus at most 64 log-probabilities from the start of the final message. These are not the log-probabilities of the normalized answer span, and a sum over them depends on how many tokens are retained. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- **A pooled AUROC measures difficulty, not selection value.** AUROC is the area under the ROC curve, computed across all attempts. Only within-pair rates on one-right pairs bear on C-0053. A one-right pair is two attempts at the same problem where exactly one is correct. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md line 1881]
- **The setting is standard no-check (setting iii), Part A (inference-time).** This is a diagnostic, not a method. Correctness labels are used for evaluation only. [INFER]

## 2. Divergent (one candidate only, survived review)

**From A:**
- **Two-margin mixture model (A).** Suppose a fraction α of discordant pairs show shortcut separation, with signed effects a, b > 0, and the remaining pairs show none. Then r_N − ½ = αa/2 and r_Q − ½ = αb/2, where r_N is the rate at which more calls identify the right member and r_Q is the rate at which lower answer confidence does. Both margins must be positive on the same eligible population. The model does not identify α, does not prove a discrete mode, and implies no causal effect of tool use. [SPEC][INFER] Both reviews valued this model. R2 adds that two positive margins could arise on different pairs, so "joint signature" means only that both margins are positive on the same panel. [INFER]
- **Evaluation-validity safeguards (A).** Audit the grader, gold answers and specification on a frozen sample of contributing disagreements. Propagate every correction to every occurrence of the affected attempt. Never zero-fill missing fields. Check session lineage. Weight by problem. Keep infeasible, falsified and imprecise as separate outcomes. [INFER]
- **Feasibility-first status (A).** A explicitly marks its proposal as not execution-ready: there is no file manifest, no analysis implementation and no demonstrated token alignment. R2 endorsed this framing. [OBS:candidates/A.md]

**From B:**
- **Length artifact for lowest-group confidence (B; R1 and R2 both kept it).** Lowest-group confidence is the minimum, over the trace, of the mean confidence in sliding 1,024-token windows (stride 128 tokens). A longer trace contains more windows, so its minimum tends to be lower whatever the correctness. [INFER] R2 notes that the windows overlap, so B's approximation E[min] ≈ μ − σ_w·√(2 ln m), with m = L/1024 treated as independent windows, is not justified. Only the *direction* of the effect is retained (more windows give a lower expected minimum). [INFER]
- **Separating body confidence from answer confidence (B).** Confidence over the reasoning body and confidence over the final answer can behave differently. The stored Euler record supports this: whole-trace measures favour the right attempt, while final-answer log-probabilities are anti-informative when pooled. [OBS:PREREG_DIFF.md lines 1786, 1874] B's explanation, that fabricated numbers are copied fluently, is speculation [SPEC]. Scalar confidence comparisons cannot establish it.
- **Split C-0053 into a calls half and a confidence half (B).** This is B's proposal, and the synthesis adopts it. Neither review explicitly endorsed the ledger change. R1 asked for the confidence half to be narrowed to final-answer tokens. R2 asked that any new endpoint be kept distinct from the ledger's lowest-group falsifier.
- **Calls test in the restricted "silent" stratum (B, proposal 2).** C-0053's own prediction says the calls effect is concentrated among attempts that finished normally and submitted an answer. That restriction has never been tested. [OBS:knowledge/claims.jsonl] It depends on C-0080 (a census of whether the stored MathConstruct rows have the needed fields), because the E-0040 loader collapsed finish reasons and zero-filled token counts. A "printed by own code" condition would depend on T04's censoring question. [OBS:knowledge/claims.jsonl]

**Stored facts surfaced by R1 that neither candidate reported in full:**

| Panel | One-right pairs | Tail confidence | Mean log-prob | Lowest-group | Fewer tokens |
|---|---|---|---|---|---|
| Euler seeds 14/15 | 24 | 0.79 | 0.62 | 0.33 | 0.46 |
| Euler seeds 16/17 | 27 | 0.70 | 0.70 | 0.59 | 0.56 |
| MathConstruct OWN-E seeds 5/6 | 42 | 0.45 | 0.50 | 0.33 | 0.55 |

Each cell is the within-pair rate at which the right member has the higher value (for tokens: the fewer tokens). Chance is 0.5. All numbers are descriptive, with no intervals in the record. [OBS:PREREG_DIFF.md lines 1868, 1874]

On Euler seeds 14/15 (340 attempts), the pooled AUROC of the final-message log-probabilities is 0.437 for the minimum and 0.378 for the sum. These are two statistics on one panel, not two replications (R2). [OBS:PREREG_DIFF.md line 1786]

MathConstruct OWN-E uses the model's own check, so it is setting (ii) (self-built test) and secondary. Its writer `poc/tir_submit_lp.py` stores no final-message log-probabilities (R2). [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_lp.py]

## 3. Conflicts (candidates contradict)

| Conflict | A's position | B's position | Cheapest resolving action and cost |
|---|---|---|---|
| Which confidence endpoint tests C-0053 | Mean log-probability over the normalized answer tokens, on Euler | Lowest-group confidence, raw and length-matched, on Euler and MathConstruct | Field census of stored Euler rows for seeds 14/15 and 16/17. It shows whether `final_lp` exists and whether the stored final text can be re-tokenized to align with it. About 0.5 CPU-hours. |
| Test the calls half on the same small panel (A) or on the large E-0040 rows restricted to the silent stratum (B) | Same panel, about 51 pairs | E-0040 rows (387 Euler pairs over 59 problems; 2,436 MathConstruct pairs over 110 problems) | Compute the MDE (minimum detectable effect) of the calls endpoint on each population from stored rows. About 0.5 CPU-hours. On about 51 pairs the planning MDE is about 0.20, while E-0040's upper bound implies an effect of at most about 0.13, so A's version is likely underpowered. [INFER] |
| Are per-token arrays stored | Not discussed | "Unknown — check one row on gpu-server" | Already resolved by reading code: `poc/tir_dispute2.py:108` writes only `s.summary()`. B's length-matched measurements (b) and (c) are infeasible on stored rows. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] |

The reviews themselves disagree on preference: R1 prefers B and R2 prefers A. That is not resolved by argument here. The shortlist below combines A's gated framework with B's length-artifact alternative.

## 4. Dropped

| Item | Source | Reason (review) |
|---|---|---|
| Length-matched lowest-group confidence (b) and order-statistic residual (c) | B | Infeasible: per-token confidence arrays are not stored (R1, R2). Recorded as *infeasible*, not falsified. |
| Joint-sign null of 0.25 for "fewer calls *and* higher confidence" | B | Assumes the call and confidence directions are independent, which the difficulty-only null does not imply. Ties also change the probability (R2). A permutation that shuffles confidence independently of calls would destroy that dependence too. The joint table is kept as **description only, with no test**. |
| Two-class mixture with BIC (Bayesian information criterion) model selection on fresh generation (proposal 3) | B | Two fitted classes can come from continuous heterogeneity or misspecification. One class does not falsify every shortcut mechanism (R2). Underpowered by B's own numbers (MDE ≈ 0.25). |
| "Rate near 0.5 after adjustment means artifact" and "excluding 0.55 refutes calls" decision rules | B | Confuse non-detection with explanation (R2). |
| Pooling MathConstruct OWN-E into a headline standard-setting result | B | That panel is setting (ii) (R2). |
| "Execution-state-only" row as a distinct explanation | A | Predicts the same outcome as the difficulty-only null (R1). Merged into the null. |

## 5. Ranked shortlist (experiments)

1. **E-0052: confidence-reversal diagnostic on stored Euler no-check rows (seeds 14/15 and 16/17), with a feasibility phase and a power gate (0 GPU-hours).** It decides the narrowed confidence half (C-0083) if the stored final-message log-probabilities can be aligned. Otherwise it records infeasibility cheaply. It also describes the length artifact (C-0084) at no extra cost.
2. **Calls half in the restricted stratum on E-0040 rows (0 GPU-hours).** This has the larger sample. It waits on the C-0080 census for MathConstruct, so Euler goes first.
3. **Fresh full-trace log-probability generation: deferred.** It is justified only if E-0052 is infeasible or imprecise *and* a redesigned power calculation passes.

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0053","status":"hypothesized","notes":"Iteration 22 split C-0053 into C-0082 (calls half, restricted population) and C-0083 (confidence half narrowed to final-message tokens). Stored Euler within-pair rates show whole-trace confidence favouring the right attempt (tail 0.79 on 24 pairs, seeds 14/15; 0.70 on 27 pairs, seeds 16/17), so the original whole-answer confidence half is not supported there; the lowest-group falsifier is superseded by C-0083's endpoint and C-0084."}
{"op":"add","id":"C-0082","kind":"hypothesis","title":"More tool calls identify right attempts (restricted)","statement":"Among correctness-discordant pairs of standard no-check attempts in which both members finished normally and submitted a parsable final answer, the member with more tool calls is the correct one at a problem-weighted, tie-adjusted rate above 0.5.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0053"],"predictions":["On E-0040 Euler rows restricted to normally finished, submitted pairs, the problem-weighted more-calls-is-right rate has a clustered bootstrap interval lying above 0.5."],"falsified_by":"The restricted-population rate on an adequately powered panel (computed MDE no larger than the declared effect) has an interval lying wholly at or below 0.5.","source":"B"}
{"op":"add","id":"C-0083","kind":"hypothesis","title":"Final-message confidence reversed within Euler pairs","statement":"Within one-right pairs of standard no-check Euler attempts, the wrong member's final message has higher mean sampled-token log-probability over its retained tokens (at most the first 64) than the right member's, at a problem-weighted rate above 0.5, whereas whole-trace confidence does not show this reversal.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0053"],"predictions":["On Euler seeds 14/15 and 16/17 one-right pairs, the rate at which lower final-message mean log-probability identifies the right member has a clustered bootstrap interval lying above 0.5."],"falsified_by":"On the same pairs, with the power gate passed, the interval of that rate lies wholly at or below 0.5.","source":"both"}
{"op":"add","id":"C-0084","kind":"hypothesis","title":"Lowest-group confidence penalizes longer traces","statement":"Because lowest-group confidence is a minimum over sliding 1,024-token windows, a longer attempt tends to have a lower value regardless of correctness, so the within-pair lowest-group rate depends on whether the right member is the longer one.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/lp_session.py"}],"parents":["C-0053"],"predictions":["Descriptively, among one-right Euler pairs with strictly unequal lengths, the right member has the higher lowest-group confidence more often when it is the shorter member than when it is the longer member."],"falsified_by":"Only a discriminating design with per-token arrays and a justified equivalence margin can test the order-statistic cause; a stratum contrast on stored scalars is descriptive and cannot support or refute it.","source":"B"}
```

No new papers were cited, so there is no refs block. No graveyard entries: the dropped items are design elements, not claims.

---

~~~prereg
# Preregistration — E-0052: Final-message confidence reversal on stored Euler no-check pairs

- Type: diagnostic (Part A, standard no-check setting iii; offline correctness labels used only for evaluation)
- Target claims: C-0083 (primary); C-0084 (descriptive only); C-0082 and C-0053 (context only, no status change from this experiment)
- Question: Within one-right pairs of stored Euler attempts, does lower final-message mean log-probability identify the correct member more often than chance (0.5)?
- Status at writing: NOT EXECUTION-READY. Phase 0 must pass before any endpoint is computed. Pilot policy applies: nothing from Phase 0, and nothing that would count as a pilot, promotes a claim.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0083 final-message confidence reversal | r_F > 0.5, interval above 0.5 | r_F ≤ 0.5, interval wholly ≤ 0.5 (or imprecise if the interval spans 0.5) |
| Difficulty-only null (scoped C-0044) | r_F = 0.5 | — |
| C-0084 length artifact (descriptive) | Lowest-group rate higher in the "right is strictly shorter" stratum than in the "right is strictly longer" stratum | No difference in the strata. This is descriptive only and cannot refute or support the cause. |

r_F is the problem-weighted, tie-adjusted rate at which the member with the LOWER mean sampled-token log-probability over its retained final-message tokens is the correct one. Ties count as 0.5. Pairs are averaged within each problem, then problems are averaged.

## Design
- Manipulated variable: none (observational, on stored rows).
- Controlled variables: same model (gpt-oss-120b), same S0 harness, same problem; pairs are formed only within a seed pair (14 with 15, 16 with 17). Each member must have finish = normal, a parsable final answer, no truncation, and non-empty `final_lp`. Eligibility is fixed from these fields BEFORE correctness is joined. Correctness discordance then selects the analysis subset. Missing fields stay missing (no zero-fill).
- Strongest simple baseline: chance rate 0.5. For context, the whole-trace mean log-prob within-pair rate on the same pairs is reported.
- Model / data: stored Euler `tirdis2` initial attempts, seeds 14/15 and 16/17, 170-problem panel. MathConstruct OWN-E is excluded: it is setting (ii) and lacks `final_lp`.
- Seeds: two independent seed pairs only (fewer than the template's 3). This is a stated limitation; results are reported per seed pair and pooled. Seed pairs are separate sessions, not continuations; lineage is checked in Phase 0.
- Known-answer / sanity test:
  (1) Synthetic pairs with no effect give r_F within its interval of 0.5. A planted effect (wrong-member final mean log-prob shifted up by 1 within-panel SD) gives r_F ≥ 0.70. Ties map to 0.5.
  (2) Reproduction: the UNRESTRICTED historical within-pair rates (lowest-group 0.33 and 0.59; tail 0.79 and 0.70 on 24 and 27 pairs) are recomputed with the historical eligibility and labels and must match within 0.02. Results after the new eligibility restrictions and label corrections need not match.
  (3) Token-alignment fixtures: multi-token numbers, formatting tokens, finals longer than 64 tokens, absent log-probs.

## Phases (strictly gated)
- Phase 0 (feasibility, at most 2 CPU-hours, no endpoint computed):
  - Write a file manifest with sha256 checksums for every input file.
  - Run a field census across ALL rows (not one row per seed pair): presence and distinctness of finish reason, truncation, final text, `final_lp` length, call count, token count and lineage.
  - Demonstrate on fixtures and on 20 random rows that `final_lp` re-aligns to the re-tokenized stored final text.
  - Fail on any of these → record E-0052 INFEASIBLE and stop.
- Phase 1 (evaluation validity): audit the grader, gold answers and specification on a frozen random sample of 20 contributing discordant pairs. Corrections propagate to all occurrences. If unresolved labels could flip the decision, report the recorded-label estimate and the conservative bounds separately.
- Phase 2 (power gate, before r_F is looked at):
  - Compute s_D, the SD of problem-level paired contributions, from eligibility counts and tie structure only, using a bootstrap that resamples whole problems with both seed blocks kept together.
  - MDE = 2.80·s_D/√n, where n is the number of contributing problem clusters.
  - Declared plausible effect: |r_F − 0.5| = 0.20 (rate 0.30 or 0.70). This is motivated only by the pooled final-answer AUROC of 0.378 on seeds 14/15 and is speculation about the within-pair rate.
  - If the MDE is above 0.20 → report UNDERPOWERED and stop. No endpoint is computed and no generation is authorized.
- Phase 3 (analysis): only if Phases 0–2 pass.

## Metrics
- Primary (the tested family contains exactly ONE endpoint, so no multiplicity correction): r_F with a 95% problem-clustered paired bootstrap interval (10,000 resamples, seed blocks kept together).
- Secondary, descriptive only, no inference: per-seed-pair r_F; whole-trace tail, mean and lowest-group rates on the same pairs; lowest-group rate in three length strata (right strictly shorter / right strictly longer / equal-length ties as a separate category excluded from the contrast) and the difference between the first two; the 2×2 table of call direction × final-confidence direction (no null, no p-value); accuracy, mean fully charged ktok and U = 100·acc − 0.5·ktok of the underlying panel; finish reasons, truncation, tool failures, `final_lp` coverage.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Phase 0 fails | Infeasible as designed | None; note on C-0083 | Decide whether fresh full-trace generation passes a redesigned power gate (S1) |
| Phase 2 MDE > 0.20 | Underpowered | None | Stop; redesign (S1) |
| Interval of r_F wholly above 0.5 | Final-message confidence is reversed within pairs on this panel (observational; mechanism unknown) | C-0083 → supported (evidence E-0052 after audit) | S2 observation and gap review |
| Interval wholly ≤ 0.5 | Prediction failed | C-0083 → refuted (after audit) | S2; C-0053 confidence half toward the graveyard |
| Interval spans 0.5 | Imprecise | None | S2 notes imprecision |
| Length-stratum contrast (any value) | Descriptive only | No status change for C-0084 | Informs whether to design a discriminating test |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 6 hours CPU in total (Phase 0 at most 2)

## Pseudocode
```
rows = load_manifest(EULER_TIRDIS2, seeds=[14,15,16,17]); assert checksums
census(rows)                                    # all rows, every field; stop -> INFEASIBLE
assert align_ok(fixtures) and align_ok(sample(rows,20))
elig = [r for r in rows if r.finish=="normal" and r.parsable and not r.trunc and r.final_lp]
pairs = [(a,b) for seedpair in [(14,15),(16,17)] for a,b in match_by_problem(elig, seedpair)
         if correct(a) != correct(b)]
audit(sample(pairs, 20)); propagate_corrections()
sD = cluster_sd(pairs, by="problem", keep_seed_blocks=True); n = n_problems(pairs)
if 2.80*sD/sqrt(n) > 0.20: report("UNDERPOWERED"); stop
def score(p):  # 1 if lower final mean logprob is the right member; 0.5 on tie
    fw, fr = mean(p.wrong.final_lp), mean(p.right.final_lp)
    return 0.5 if fw == fr else float(fw > fr)
rF = mean_over_problems(mean_within_problem(score))
ci = cluster_bootstrap(rF, B=10000, by="problem", keep_seed_blocks=True)
strata = {"right_shorter": L_r < L_w, "right_longer": L_r > L_w, "tie": L_r == L_w}  # tie excluded from contrast
describe(lowest_group_rate per stratum, contrast(right_shorter - right_longer), table(call_dir, conf_dir))
report(rF, ci, per_seedpair, acc, ktok, U, finish, trunc, coverage)
```
~~~

~~~brief
**What changed.** The "confident shortcut" idea was split in two: the tool-call half stays unresolved, and the confidence half shrinks to one narrow claim. That claim is that the final message of a wrong attempt is written with more confidence than that of the right one. Whole-trace confidence already favours the right attempt within Euler pairs.

**Question.** Within two attempts at the same Euler problem where exactly one is right, does the model's confidence in its final message point to the wrong one?

**Result.** We propose one zero-GPU diagnostic (E-0052) on stored Euler pairs from seeds 14/15 and 16/17: 24 and 27 one-right pairs, chance rate 0.5. It runs in steps:
- check that the stored final-message probabilities are complete and line up with the answer text;
- audit the grading;
- compute the smallest detectable effect;
- only if that is at most 0.20, measure how often lower final-message confidence picks the right attempt.

**Why we think so.** The support is stored observations only, without intervals. Pooled across 340 attempts, final-answer probabilities favour wrong attempts (area under the ROC curve 0.38–0.44, chance 0.5). Within pairs, tail confidence favours the right attempt (0.79 and 0.70). The window-minimum confidence, the lowest average confidence over any 1,024-token stretch, went 0.33 and then 0.59, so it is not stable. Why any reversal happens is unknown.

**What would prove it wrong.** A rate with its interval at or below 0.5, after both gates pass.

**Disagreements.** One model tests on a small joint panel and the other on the large earlier data; one reviewer favoured each. Whether longer traces mechanically lower the window minimum can only be described, not tested, without per-token data.

**Next.** About 6 CPU-hours, 0 GPU-hours. The test of the tool-call half on the earlier, larger data comes after.
~~~

### Fixes relative to the rejected synthesis

- **C-0084 (length artifact)** now produces descriptive results only, with no automatic status change.
- **The joint-sign test** was removed; the call × confidence table is description only.
- **Power and endpoints:**
  - There is one primary endpoint, so the correction family is trivial.
  - The power gate is computed before the endpoint, with a declared effect of 0.20 and a cluster-preserving variance estimate.
  - The calls endpoint was moved out of this experiment because it is underpowered here. That removes the joint-power requirement instead of ignoring it.
- **Gates actually stop the run.** Failing a gate stops execution, and there is no pilot-to-confirmation promotion.
- **Execution readiness:** the experiment is explicitly marked not execution-ready until Phase 0 passes. The census covers all rows, not one row per seed pair.
- **Narrower claims:**
  - C-0082 is restricted to the population it is tested on.
  - C-0083 has no copying-fluency mechanism.
  - Decisions use intervals, not point estimates.
- **Ties and reproduction:** length ties form a separate stratum. Reproducing the historical rates is required only for the unrestricted rows.
- **The brief** defines lowest-group confidence, gives denominators and the chance baseline, calls the evidence observational, and says the mechanism is unknown.
- **The split of C-0053** is attributed to candidate B and the synthesis, not to the reviewers.