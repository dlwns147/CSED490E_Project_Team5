# Synthesis — Iteration 22, Stage S1 (Diagnose), thread T03

## Summary

This iteration merges two independent proposals and two blind reviews for thread T03. T03 owns C-0053, the hypothesis that some wrong attempts come from a hidden "confident shortcut" mode, in which the model makes fewer tool calls and is more confident in its answer. Both candidates agree that the tool-call half of C-0053 is still unresolved. E-0040 (the stored-attempt within-pair trace-discrimination experiment) found a "more calls = right" rate of 0.511 on Euler, which is indistinguishable from chance. Both candidates also agree that the next step should run on stored attempts at zero GPU cost.

The reviews add a point that neither candidate made in full. The stored confidence results on the Euler panels already go against the general confidence half of C-0053. On Euler, whole-trace mean and tail confidence favour the right attempt (rates 0.62–0.79). The lowest-window statistic does not replicate: it is 0.33 on seeds 14/15 and 0.59 on seeds 16/17. The stored rows contain only scalar summaries, so neither candidate's body-versus-answer split and neither length-matched recomputation can be run as designed.

The top-ranked diagnostic is therefore a reduced, zero-GPU test on the stored Euler panels. It measures the joint calls and confidence signature using only the scalars that exist, together with a length-stratified test of the order-statistic length artifact. A computed power gate comes first. My confidence that this test can decide anything is low to moderate: at roughly 50 problem clusters the minimum detectable effect is about 0.20 in within-pair rate [INFER].

---

## 1. Convergent (both candidates)

- **The tool-call half of C-0053 is imprecise, not supported.** E-0040 reports a within-pair "more calls = right" rate of 0.511 with simultaneous interval [0.389, 0.629] on 59 Euler problems with correctness-discordant pairs. Both candidates also cite OR at about 0.52, and B cites MathConstruct at 0.44. None of these intervals excludes 0.5 [OBS:host/rloop/experiments/E-0040/results.md].
- **The confidence logger limits what can be measured.** `poc/lp_session.py:49-53` stores only scalar summaries per attempt: token count, mean log-probability, mean confidence, lowest-group confidence and tail confidence. It also stores at most 64 log-probabilities from the start of the final message (`final_lp`), with no token identities. `tir_dispute2.py:108` writes only `s.summary()` per attempt [OBS:poc/lp_session.py] [OBS:poc/tir_dispute2.py].
- **The right next step is a zero-GPU diagnostic on the stored Euler log-probability panels** (seeds 14/15 and 16/17, 170-problem panel). It is a diagnostic in Part A, the inference-time part of the project, in the standard no-check setting. It is not a method [INFER].
- **Required metrics.** The diagnostic uses within-pair rates averaged within each problem first, a paired problem-clustered bootstrap, and MDE ≈ 2.80·s_D/√n, where n is the number of problem clusters [INFER].
- **A known-answer test with planted effects is needed** before any rate is interpreted [INFER].

## 2. Divergent (one candidate only, survived review)

**From A:**
- **Two-margin mixture model.** Suppose a fraction α of discordant pairs has shortcut separation, with signed conditional effects a > 0 (calls) and b > 0 (confidence reversal). The model then predicts r_N − ½ = αa/2 and r_Q − ½ = αb/2, so both margins must be above 0.5 on the same eligible population. Here r_N is the rate at which the member with more calls is right, and r_Q is the rate at which the member with lower confidence is right. Both reviews kept this. R2 adds that two positive margins do not show that both signatures occur in the same pairs, so "joint signature" means "both marginal signatures on one panel" [SPEC] [INFER].
- **Validity safeguards.** Audit the grader, gold answers and specification on a frozen sample of contributing disagreements, and propagate any correction to every occurrence of the affected attempt. Never zero-fill missing fields. Check session lineage. Keep infeasible, falsified and imprecise as separate outcomes [INFER].
- **Eligibility comes first and is defined without outcomes.** Normal finish, a parsable answer, no truncation, and recorded calls and confidence fields. Correctness-discordance then defines the analysis subset. R2 asked for this order to be stated explicitly [INFER].

**From B:**
- **H-L, the order-statistic length artifact.** Lowest-group confidence is a minimum over sliding 1,024-token windows, so a longer trace has a lower minimum by order statistics alone. The rough form is E[min] ≈ μ − σ_w·√(2 ln m). R2 points out that the logger uses overlapping windows with stride 128, so m is not a count of independent windows. Only the direction of the effect (lower with length) is retained, not the residual formula. A second detail favours keeping H-L: traces shorter than 1,024 tokens report mean confidence as their "lowest-group" value [OBS:poc/lp_session.py:49] [INFER].
- **H-F, answer-level fabrication.** Only the final-answer tokens are anti-informative, because wrong numbers are copied fluently at the end. Pooled final-answer log-probability on Euler seeds 14/15 (340 attempts) has AUROC (area under the ROC curve) 0.437 using the minimum and 0.378 using the sum [OBS:docs/prereg/PREREG_DIFF.md]. R2 notes that these are two statistics on one panel, not two replications, and that they do not establish fabrication as the cause.
- **Silent-stratum test of the calls half (B's proposal 2).** C-0053's own prediction says the calls effect is "concentrated in the silent stratum". That stratum is pairs where both members finished normally and submitted an answer, without visible failure. This is a test the ledger requires. It depends on fields that C-0080 (the MathConstruct field census) and T04 (the provenance-censoring thread) have not yet established.
- **Split C-0053** into a calls half and a confidence half, so that each can be decided on its own. Both reviews endorse this, and it is done in §6.

## 3. Conflicts

| Conflict | Position A | Position B | Cheapest resolving action | Cost |
|---|---|---|---|---|
| Which confidence endpoint operationalizes C-0053 | Mean sampled log-probability over the normalized answer tokens | Lowest-group confidence (the ledger's falsifier), plus body and answer splits | Read one stored Euler row and check whether the `final` text tokenizes to a span covered by `final_lp`'s 64 values. If not, the answer-token endpoint is infeasible and only the summary scalars remain | Minutes of CPU |
| Whether the motivating anomaly is real | Not cited | "0.33 on two families" | Already resolved by the record: Euler 16/17 gives 0.59, so the anomaly holds on Euler 14/15 and MathConstruct OWN-E only. Pooling the two Euler panels with the frozen code settles the Euler estimate | Under 1 CPU-hour |
| Reviewer preference | R2 prefers A as the base | R1 prefers B as the base | Not resolved by argument. The shortlist uses A's validity framework and B's alternative hypotheses, each restricted to what can be measured | — |
| Whether MathConstruct OWN-E (seeds 5/6) can be pooled | — (Euler only) | Pooled as standard no-check | R2 reports that OWN-E uses the model's own check. Read the recipe definition in `poc/tir_submit_lp.py`. If confirmed, the panel is a secondary extension of type (ii), a self-built test, and is never pooled into the headline | Minutes |

## 4. Dropped

- **B's length-matched recomputation (b) and order-statistic residual (c):** infeasible as designed. They need per-token confidence arrays, and the stored rows hold only `summary()` (R1 and R2, confirmed in `tir_dispute2.py:108`).
- **B's body-versus-answer split on stored rows (d):** infeasible. No stored field separates body confidence from final-message confidence, and the MathConstruct writer stores no `final_lp` (R2). Only the Euler final-message log-probabilities remain, subject to the alignment check in §3.
- **B's joint-sign null of 0.25:** unjustified. Chance marginals do not imply that the call and confidence directions are independent, and ties change the baseline (R2). A permutation null within problems replaces it.
- **B's proposal 3 (fresh 4–8 GPU-hour panel with a two-class mixture and BIC selection):** dropped. Two classes can arise from continuous heterogeneity or misspecification, and one class does not falsify every shortcut mechanism (R2). It is also underpowered by B's own estimate (MDE ≈ 0.25). It can return only after a stored-row effect of 0.17 or more and with an identifiable likelihood.
- **B's decision rules** "adjusted rate ≈ 0.5 ⇒ artifact" and "rate excludes 0.55 ⇒ falsified": dropped. Failing to detect an effect is not evidence of an explanation without an equivalence margin and a precise raw-to-adjusted contrast (R2).
- **A's "execution-state-only" row as a separate prediction:** merged into the difficulty or execution-state null. After matching it predicts the same rate of 0.5 and so does not discriminate (R1).
- **A's "plausible effect unknown":** replaced by a computed gate, as rule 11 requires (R1).

## 5. Ranked shortlist (S1 experiments)

1. **Stored Euler joint-signature and length-stratified confidence diagnostic (0 GPU).** On the eligible Euler 14/15 and 16/17 discordant pairs, compute the within-pair calls rate r_N and confidence-reversal rates r_Q for lowest-group, mean and tail confidence, plus the answer-span log-probability if alignment is feasible. Stratify lowest-group by which member is longer: H-L predicts below 0.5 only when the right member is longer. A permutation joint null is used. This is the only design that decides between C-0053's confidence half and H-L with data that exist. Power gate first.
2. **Silent-stratum calls test on the E-0040 rows (0 GPU).** This is C-0053's own required prediction, but it is blocked on the C-0080 field census and the T04 provenance question, so it ranks second.
3. **Fresh full-trace panel:** parked until item 1 shows an effect of at least 0.17 and a mixture likelihood with identifiable alternatives is specified.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0082","kind":"hypothesis","title":"Shortcut calls half: wrong attempts call less","statement":"Within correctness-discordant attempt pairs on the same problem in the standard no-check setting, the wrong attempt makes fewer tool calls than the right attempt, especially among pairs where both attempts finished normally and submitted an answer.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0053"],"predictions":["The problem-weighted, tie-adjusted within-pair rate at which the member with more tool calls is right exceeds 0.5, and is larger among pairs where both members finished normally with a submitted answer than in all discordant pairs."],"falsified_by":"A validated, problem-clustered interval for the 'more calls is right' rate lying wholly at or below 0.5 on a no-check family; an interval containing 0.5 is imprecise, not falsifying.","source":"both"}
{"op":"add","id":"C-0083","kind":"hypothesis","title":"Shortcut confidence half: wrong attempts more confident","statement":"Within correctness-discordant attempt pairs on the same problem in the standard no-check setting, the wrong attempt has higher recorded confidence than the right attempt, on a confidence statistic declared before analysis (lowest-group, mean, tail, or answer-span log-probability).","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0053"],"predictions":["For the declared statistic, the problem-weighted rate at which the lower-confidence member is right exceeds 0.5 on the stored Euler seeds 14/15 and 16/17 panels; existing records already show mean and tail confidence favouring the right member at 0.62 to 0.79, so the claim can survive at most for lowest-group or answer-span statistics."],"falsified_by":"A validated, problem-clustered interval for the declared statistic's 'lower confidence is right' rate lying wholly below 0.5; for lowest-group confidence, a reversal confined to pairs where the right member is the longer trace instead supports the order-statistic length artifact C-0084.","source":"both"}
{"op":"add","id":"C-0084","kind":"hypothesis","title":"Lowest-window confidence falls with trace length","statement":"Lowest-group confidence (minimum mean confidence over sliding 1,024-token windows with stride 128, or the whole-trace mean for traces under 1,024 tokens) falls with trace length by order statistics alone, so its within-pair anti-informativeness reflects which member is longer rather than correctness.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/lp_session.py"}],"parents":["C-0083"],"predictions":["Among discordant pairs where the right member is longer, the rate at which the right member has the higher lowest-group confidence is below 0.5; among pairs where the right member is shorter it is above 0.5; mean confidence shows no such length-stratum reversal."],"falsified_by":"On eligible stored Euler discordant pairs, the lowest-group reversal is equally present in both length strata (stratum difference interval containing 0 with half-width below 0.15), or lowest-group confidence shows no negative within-attempt association with log trace length.","source":"B"}
{"op":"add","id":"C-0085","kind":"hypothesis","title":"Answer-token log-probability fluent for wrong answers","statement":"In the standard no-check setting, the sampled log-probabilities of the final-answer tokens are higher for wrong attempts than for right attempts on the same problem, because wrong answers are copied fluently, while whole-trace confidence is not anti-informative.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0083"],"predictions":["On Euler pairs where the answer span is recoverable within the stored 64 final-message log-probabilities, the rate at which the member with lower mean answer-span log-probability is right exceeds 0.5, while the mean-confidence rate stays at or above 0.5."],"falsified_by":"A validated, problem-clustered interval for the answer-span rate lying wholly at or below 0.5; if the answer span cannot be aligned to stored log-probabilities, the test is infeasible, not falsifying.","source":"B"}
{"op":"update","id":"C-0053","status":"hypothesized","notes":"Iteration 22: split into C-0082 (calls half) and C-0083 (confidence half), with C-0084 (lowest-window length artifact) and C-0085 (answer-token fluency) as rival explanations of the confidence half. Stored Euler mean and tail confidence already favour the right member (0.62 to 0.79), and lowest-group confidence does not replicate (0.33 on seeds 14/15, 0.59 on seeds 16/17). The MathConstruct OWN-E panel may use the model's own check and must not be pooled into no-check results."}
```

```graveyard-jsonl
{"claim_ids":["C-0053"],"summary":"A fresh 4 to 8 GPU-hour full-trace log-probability panel on Euler, fitting a two-class mixture over tool calls and confidence with problem fixed effects and choosing classes by BIC to identify a latent shortcut mode.","reason":"A two-class fit can arise from continuous heterogeneity, execution-state differences or misspecification, and a one-class fit cannot falsify every shortcut mechanism; the proposer's own estimate put the minimum detectable effect near 0.25 in within-pair rate, which is underpowered.","revive_if":"A stored-row within-pair confidence or calls effect of at least 0.17 is observed on validated labels, and a mixture likelihood is specified whose alternatives (continuous heterogeneity, execution state) make distinguishable predictions with computed power."}
```

---

~~~prereg
# Preregistration — E-TBD: Stored Euler joint shortcut signature and length-stratified confidence diagnostic

- Type: diagnostic (discriminative between C-0083, C-0084 and C-0085, plus a margin test of C-0082). Run as a PILOT under the 12-03 directive unless the Phase 0 power gate passes, in which case results may update claims after audit.
- Target claims: C-0082 (calls half), C-0083 (confidence half), C-0084 (lowest-window length artifact), C-0085 (answer-token fluency); parent C-0053; null C-0044 / C-0051 (difficulty or execution state only).
- Question (one sentence): On eligible correctness-discordant stored Euler attempt pairs in the no-check setting, does the wrong member make fewer tool calls and carry higher confidence, and is any lowest-group confidence reversal confined to pairs where the right member is longer?

## Hypotheses under test & predictions
Rates are problem-weighted, tie-adjusted within-pair rates (ties = 0.5 contribution).
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0082 calls half | r_N (more calls is right) > 0.5 | r_N interval ≤ 0.5 or containing 0.5 |
| C-0083 confidence half (declared statistic: lowest-group) | r_Q,low (lower lowest-group is right) > 0.5 in BOTH length strata | r_Q,low ≈ 0.5 or stratum-dependent |
| C-0084 length artifact | r_Q,low > 0.5 only in the stratum where the right member is longer, < 0.5 where it is shorter; stratum difference > 0; mean-confidence shows no such reversal | Stratum difference interval contains 0 with half-width < 0.15 |
| C-0085 answer-token fluency | r_Q,ans (lower answer-span mean log-prob is right) > 0.5 while r_Q,mean ≤ 0.5 | r_Q,ans ≤ 0.5 |
| C-0044/C-0051 null | all rates = 0.5 | — |
| Shortcut mixture (A's model) | r_N − ½ = αa/2 > 0 AND r_Q − ½ = αb/2 > 0 on the same eligible panel | either margin ≤ 0.5 |

## Design
- Manipulated variable: none (observational on stored rows); the stratifier is which member of the pair is longer (out_tokens).
- Controlled variables: same problem; same model (gpt-oss-120b), same harness `poc/tir_dispute2.py`, same LP logger `poc/lp_session.py`; only initial attempts (no referee, judge or continuation outputs); independent session lineage per member.
- Eligibility (decided before looking at correctness): finish == "stop", parsable final answer, no truncation, non-missing calls, out_tokens, mean_conf, lowest_group_conf, tail_conf. Missing fields stay missing (never zero-filled). Correctness-discordance then defines the analysis subset.
- Strongest simple baseline: the null rate 0.5, and the existing within-pair reference rates on the same panels (mean log-prob 0.62/0.70, tail 0.79/0.70, lowest-group 0.33/0.59, fewer tokens 0.46/0.56). Phase 1 must reproduce these to ±0.02.
- Model / data: Euler `tirdis2` stored rows, seeds 14/15 and 16/17 (170-problem panel; recorded 24 + 27 one-right pairs). MathConstruct OWN-E seeds 5/6 are excluded from the headline. If `tir_submit_lp.py` confirms the model's own check, they are reported only as a labelled secondary extension (ii).
- Seeds: two independent seed pairs (14/15, 16/17), reported separately and pooled, with both seed blocks of a problem kept together when resampling. Fewer than 3 seed blocks: the diagnostic cannot claim replication beyond these panels.
- Known-answer / sanity tests: (1) synthetic pairs with i.i.d. per-token confidences, no correctness link, lengths drawn from the observed length distribution, passed through the exact `summary()` code: the lowest-group rate must show the length-stratum reversal and the mean-confidence rate must be 0.5 ± interval; (2) planted joint effect (wrong member: −1 call, +1 SD confidence) must give r_N and r_Q interval lower bounds above 0.5; (3) planted confidence-only reversal must leave r_N at 0.5; (4) ties handled as 0.5; (5) answer-span alignment fixtures: multi-token numbers, formatting tokens, finals longer than 64 tokens (must return missing).

## Metrics
- Primary: r_N; r_Q,low overall and per length stratum; the stratum difference D_L = r_Q,low(right longer) − r_Q,low(right shorter).
- Secondary: r_Q,mean, r_Q,tail; r_Q,ans if answer-span alignment is feasible in ≥ 80% of eligible pairs; joint rate P(wrong has fewer calls AND higher declared confidence) against a within-problem permutation null (shuffle confidence across members independently of calls), not 0.25; per-attempt association of lowest_group_conf with log(out_tokens).
- Panel reporting (rules 10, 13): accuracy, mean fully charged ktok, U = 100·acc − 0.5·ktok of the underlying attempt panel; finish-reason, truncation, tool-failure and confidence-coverage counts; eligibility attrition table. No policy utility is claimed.
- Precision: paired problem-clustered bootstrap (10,000 resamples), 95% intervals; Holm correction across the three primary endpoints.

## Phase 0 gates (before computing any primary endpoint)
1. Feasibility: open one stored row per seed pair; confirm fields; test answer-span alignment. If eligible discordant pairs come from fewer than 30 problems, the experiment is recorded as INFEASIBLE as designed.
2. Label validity: audit grader, gold and specification on all contributing disagreements (≤ 60 pairs, so the audit is complete, not sampled); propagate any correction to every occurrence.
3. Power: compute s_D of the problem-level contribution for each primary endpoint from the known-answer null simulation at the observed cluster sizes; MDE = 2.80·s_D/√n. The plausible effect is declared as 0.17 (the smallest reversal consistent with the recorded 0.33 being a real, partly diluted effect). If MDE > 0.17 for r_Q,low or D_L, the run is labelled an UNDERPOWERED PILOT: numbers are reported, no claim status changes. Planning estimate: about 50 clusters gives MDE ≈ 0.20, so this outcome is likely.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Phase 0 feasibility fails | infeasible as designed | none; note on C-0083 | S1 redesign (full-trace logging) |
| Power gate fails | underpowered pilot | none | report; queue a full-trace pilot only if a point estimate is ≥ 0.17 from 0.5 |
| r_N and r_Q,low intervals both wholly > 0.5, no length-stratum dependence | restricted joint signature present | C-0082, C-0083 → supported (after audit); C-0084 → refuted | S2 |
| D_L interval wholly > 0, r_Q,mean ≤ 0.5 | lowest-window reversal is a length artifact | C-0084 → supported; C-0083 (lowest-group form) → refuted | S2; inform DeepConf-baseline users (main, T02) |
| r_Q,ans interval wholly > 0.5, r_Q,mean ≤ 0.5 | answer-token fluency only | C-0085 → supported | S2; notify T04 |
| Any primary interval wholly < 0.5 | that component falsified on this panel | corresponding claim → refuted | S2 / graveyard review |
| Intervals contain 0.5 | imprecise | no change | report as imprecise |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 4 CPU-hours (including known-answer simulations and audit)

## Pseudocode
```
rows = load_tirdis2(seeds=[14,15,16,17], fields=[problem,seed,calls,out_tokens,finish,trunc,ans,final,lp.*])
manifest = freeze(paths, sha256, reader_version)
elig = [r for r in rows if r.finish=="stop" and r.ans and not r.trunc and all_present(r)]
labels = audit(grade(elig))                      # full audit of discordant pairs
pairs = [(a,b) for problem, seedpair in panel if one_right(a,b)]
for each pair: R,W = right,wrong
    A_N  = sgn(R.calls - W.calls)
    A_low = sgn(W.lowest - R.lowest); A_mean, A_tail analog
    A_ans = sgn(W.ans_lp - R.ans_lp) if aligned(R) and aligned(W) else NA
    stratum = "right_longer" if R.out_tokens > W.out_tokens else "right_shorter"
rate(x) = 0.5 + 0.5*mean_over_problems(mean_within_problem(x))
known_answer_tests()                             # must pass before primary
gate = mde(bootstrap_null) <= 0.17
report rates, D_L, joint vs permutation null, CIs (clustered by problem, Holm), panel acc/ktok/U, attrition
```
~~~

---

~~~brief
**What changed.** The "confident shortcut" hypothesis has been split into a tool-call half and a confidence half. Stored Euler data already weaken the confidence half: whole-trace confidence favours the right attempt, and the one anomalous statistic does not replicate.
**Question.** Within pairs of attempts on the same problem where exactly one is right, does the wrong attempt make fewer tool calls and look more confident? Or is the one reversed confidence statistic an artifact of trace length?
**Result.** The top proposal is a zero-GPU, roughly 4 CPU-hour diagnostic on stored Euler attempts (seeds 14/15 and 16/17). It measures both halves on the same pairs and tests whether the "lowest-window confidence" reversal appears only when the right attempt is the longer one. A long trace has more windows, so its minimum is lower by chance alone.
**Why we think so.** Reasoning plus stored records, not an audited experiment. On Euler, mean and tail confidence pick the right attempt 62–79% of the time. Lowest-window confidence picked it 33% of the time on one seed pair and 59% on the other. The tool-call rate was 51%, which is at chance and imprecise.
**What would prove it wrong.** A lowest-window reversal that is equally strong whether the right attempt is longer or shorter would rule out the length artifact.
**Disagreements.** The two reviewers preferred different candidates. One model's proposal pooled a MathConstruct panel that seems to use the model's own check. That panel is excluded from the headline.
**Next.** A power check first. With about 50 problems, the smallest detectable effect is around 0.20, so the run will probably be reported as an underpowered pilot with no claim changes. Cost: 0 GPU-hours.
~~~