Merging both candidates and reviews into the synthesis now.

# Synthesis — iteration 12, stage S3 (competing hypotheses for the Euler no-check acquisition gap)

## Summary

I merged two independent candidate hypothesis sets and two blind reviews for one question. On Project Euler (170 problems, stored seeds 1–6), a hindsight rule gets 55.5% accuracy at 10.92k tokens. That rule buys a second attempt only when doing so would have paid off and keeps the shorter attempt. One attempt (ONE) gets 51.5% at 10.50k tokens. The token-count acquisition gate actually evaluated, GATE-NC, falls back to exactly ONE. Why? [OBS:prev/synthesis.md]

The merged set has seven mechanistically distinct hypotheses. Both candidates propose four of them:
- information arrives too late;
- the shorter-attempt selector is the bottleneck;
- independent resampling gives too few useful disagreements;
- grading or cost accounting inflates the gap.

Three come from only one candidate: execution-state confounding (A), failure-kind heterogeneity (B) and statistical imprecision (B).

Both reviews flag one fatal flaw in B's headline measurement. B's partition uses "wrong answer submitted" versus "correct answer submitted", which needs correctness that is unavailable before purchase. That partition is repaired here with observable cells only.

All hypotheses rest on reasoning only. No new measurement exists, and no claim status changes beyond adding hypotheses.

## Shared notation (common to both candidates)

| Symbol | Meaning |
|---|---|
| Y_j | specification-valid correctness of attempt j |
| S | equals 1 when the frozen no-check selector returns attempt 2 |
| K_2 | fully charged incremental cost of attempt 2, in thousands of tokens (ktok) |
| D_S | 100·S·(Y_2 − Y_1) − 0.5·K_2, the utility change from buying attempt 2, where U = 100·acc − 0.5·ktok |
| F_1 | information available after attempt 1 and before buying attempt 2; never includes correctness in the no-check setting |
| H_S | E[(D_S)₊], the hindsight ceiling |
| A_Z(S) | Σ_z P(z)·max(E[D_S \| z], 0), the population ceiling for a prespecified finite F_1-measurable partition Z |

**How these relate.** For every partition, max(0, E[D_S]) ≤ A_Z ≤ H_S [INFER]. A_Z bounds only decisions that use that partition. It is not a bound on all first-attempt information (A, endorsed by both reviews) [INFER]. It is also a population quantity, not the held-out value of a learned gate (R2's clarity point) [INFER].

**Recorded headroom.** Under the shorter selector, the recorded H_S ≈ 50.03 − 46.22 ≈ 3.8 U. This comes from recorded labels and recorded tokens, not validated or fully charged ones, while GATE-NC adds 0 U [OBS:prev/synthesis.md].

**Not a replication.** The seed-1–6 rotations are repeated evaluations on the same 170 problems, not independent replications [OBS:prev/synthesis.md].

## 1. Convergent (both candidates)

1. **Information timing (C-0047).** Signals that distinguish good answers, such as terminal tail confidence, arrive only after attempt 2 exists. F_1 then poorly predicts whether buying pays [SPEC].
   - **Signature:** H_S > 2 U and positive terminal selection value W_S = 100·E[S(Y_2 − Y_1)] > 0, together with A_Z < 2 U for a prespecified observable partition [SPEC].
   - **For:** the token gate collapses to ONE [OBS:E-0047]. Unaudited pre-loop records report that CONF-TAIL (DeepConf-style tail confidence) picks the right attempt in 0.70–0.79 of Euler one-right pairs [OBS:C-0032].
   - **Against (B, R1):** "finished normally" reaches 0.66 within-pair accuracy on Euler and is partly known after attempt 1 [OBS:E-0040].
   - **Caveat (R2):** a small ceiling on one coarse partition, such as submitted/not-submitted, restricts only that partition. It does not show that information arrives late in general [INFER].
   - **Prior:** medium.

2. **Selector bottleneck.** On Euler the shorter attempt is nearly independent of correctness (within-pair token accuracy ≈ 0.5) [OBS:E-0040]. So acquired rescues are thrown away about half the time, and the cost 0.5·K_2 pushes every E[D|z] below zero [INFER].
   - **Why a matched swap works:** on the same pairs, D_conf − D_short = 100·(S_conf − S_short)·(Y_2 − Y_1), because the acquisition costs cancel (A) [INFER].
   - **Prediction:** swapping only the selector moves A_Z across 2 U under the same partition [SPEC].
   - **Against:** CONF-TAIL − PROV2 (the provenance selector baseline) = −0.87 U [−3.34, +1.53] [OBS:C-0032].
   - **Prior:** medium.
   - **Endpoint fix (R2):** the prediction and its falsifier must use the same contrast. Freeze one: the absolute gain over ONE.

3. **Too few useful disagreements (C-0046).** Assume conditionally independent attempts with success rate p_i and symmetric selector accuracy r_i. Then P(Y_1 ≠ Y_2 | i) = π_i = 2p_i(1 − p_i), and E[D | i] = 100·π_i·(r_i − ½) − c_i = 100·p_i(1 − p_i)(2r_i − 1) − c_i. A notes that writing 100·π_i·(2r_i − 1) would double the correctness term [INFER].
   - **Prediction:** the disagreement and rescue mass is an inverted U in difficulty, and the difficulty-only ceiling E[(·)₊] < 2 U [SPEC].
   - **Evidence caveat (both reviews):** E-0012 (repeated-sampling distribution comparison) did not distinguish zero-inflated from plain beta-binomial models. So "U-shaped difficulty" is an assumption, not evidence [OBS:C-0012].
   - **Estimation caveat (R2):** a curve against a noisy estimate p̂ needs a calibrated predictive comparison before any departure can be read as dependence [INFER].
   - **Seed caveat (R1):** seeds that continue sessions are correlated, which biases independence tests [INFER].
   - **Prior:** medium.

4. **Evaluation or accounting artifact (C-0048; the "boring" hypothesis).** Hindsight maximization picks misgraded or undercharged discordant pairs [SPEC].
   - **Correction for a fixed policy versus baseline:** 100·E[e_π − e_b] + 0.5·E[m_π − m_b], where e is recorded minus valid correctness and m is omitted ktok.
   - **For the hindsight ceiling:** maximization must be redone after correction. The fixed-policy identity is not enough (A; R2) [INFER].
   - **Prediction (B):** a blinded audit finds discordant-pair enrichment, and the correction removes ≥ 1.8 U of the recorded 3.8 U [SPEC].
   - **For:** grader and gold defects carried earlier signal on OR, MathConstruct and OEIS [OBS:E-0005, E-0006, E-0011].
   - **Against:** Euler has numeric gold and exact-match grading, but its defect rate is unmeasured [INFER].
   - **Prior:** low–medium on Euler.

## 2. Divergent (one candidate, survived review)

5. **Execution-state confounding (A; C-0051).** A trace feature may identify a stronger recipe, seed block or continuation state b, with P(Y = 1 | i, b, X) = p_ib, rather than an attempt-level quality difference [SPEC].
   - **Prediction:** pooled selection value vanishes within matched (i, b) [SPEC].
   - **Falsified by:** positive within-state value whose interval excludes zero. If matched pairs are missing, the test is infeasible, not supportive [INFER].
   - **Scope:** this matters mainly when historical panels are combined, such as the seeds 16/17 confidence panel. Independent-seed construction limits it on seeds 1–6.
   - **Prior:** low–medium.

6. **Failure-kind heterogeneity (B, repaired per both reviews).** First-attempt failures mix two kinds [SPEC]:
   - stochastic *process failures* (timeout, truncation, no or unparsable submitted answer, code error), which a fresh resample rescues at a rate near p_i;
   - persistent *reasoning failures*, where a wrong answer is submitted and rarely rescued.

   Token count only weakly identifies the kind [SPEC].
   - **Achievable test:** the ceiling A_Z must use only observable cells: process-failure versus answer-submitted, crossed with finish reason and truncation. Correctness-conditioned rescue rates P(Y_2 = 1 | Y_1 = 0, kind) may appear only as an offline mechanism diagnostic.
   - **Repetition test (R2):** testing "excess repeated wrong answers" needs an explicit wrong-answer distribution model and an independent-lineage comparator. It relates to parked C-0052 (shared-lineage wrong-answer concentration).
   - **Relation to C-0049:** it overlaps parked C-0049 (visible versus silent wrong attempts). It does not revive G-0002 (extending runtime for timed-out sessions, 0/84 hits), because it resamples rather than extends.
   - **Against:** G-0002's 0/84 result covers runtime extension only [OBS:knowledge/graveyard.jsonl].
   - **Prior:** medium.

7. **Statistical imprecision (B, scoped per R2; also "boring").** At n = 170, a gate worth about 2 U may be undetectable: MDE ≈ 2.80·s_D/√n [INFER].
   - **Example:** s_D ≈ 25 U would give an MDE ≈ 5.4 U, but that s_D is assumed, not measured [SPEC].
   - **Precedent:** G-0007 (provenance-gated progressive-hint prompting) was imprecise with an MDE ≈ 4.7 U at n = 170 [OBS:G-0007].
   - **R2 correction:** the variance of the always-buy D_i does not determine the variance of a gated g(F_1)·D_i, a nonlinear ceiling, or a learned gate. So power must be computed for each declared endpoint, not generalized to "every Euler contrast".
   - **Prior:** high as a co-occurring explanation.

## 3. Conflicts

| Conflict | A | B | Cheapest resolving action and cost |
|---|---|---|---|
| Which measurement comes first | Submitted-status A_Z with CONF-TAIL on seeds 16/17 | Observable failure-kind A_Z under the shorter selector on seeds 1–6, plus s_D and MDE | Stored-row eligibility check of whether CONF-TAIL fields exist on seeds 1–6 and how seeds 16/17 were run. 0 GPU-hours, under 1 CPU-hour (unverified). |
| Audit order | Blinded audit must come before attribution | Audit only if a ceiling above 2 U appears | Not resolved by argument. R2 says label and cost errors can hide value as well as inflate it. Cheapest action: a small stratified audit of about 40 discordant and concordant pairs, done by Claude, at 0 GPU-hours. |
| Preferred candidate | — | — | R1 prefers B (same population, power hypothesis). R2 prefers A (no correctness leakage). Recorded as an open disagreement, not resolved. |

## 4. Dropped

- **B's three-cell partition** ("process / wrong submitted / correct submitted") as an achievable ceiling. Both reviews call it fatal: it leaks correctness, so the ceiling is partly hindsight and inflated. It is replaced by observable cells.
- **B's inference "under H2, gating is pointless".** R2 calls it fatal: a correctness-only independence model cannot rule out informative trace features, and the iteration-11 decision rejected this inference.
- **B's claim that "every measurement costs 0 GPU-hours".** It is reduced to "0 GPU-hours only if stored fields suffice".
- **B's phrase "the only rule we can run".** It is replaced by "the evaluated token-based gate", because ASC-2, PROV2 and CONF-TAIL also exist.

## 5. Ranked shortlist (measurements)

1. **Stored-field eligibility check plus endpoint-specific s_D and MDE on seeds 1–6.** It decides feasibility for every other test and tests hypothesis 7. Cost: 0 GPU-hours.
2. **Observable failure-kind and submitted-status partition ceiling A_Z under the shorter selector, cross-fitted, with a known-answer test (planted 3.0 U).** It separates hypothesis 6 (lower bound > 2 U) from hypotheses 1 and 3 (upper bound < 2 U). Cost: 0 GPU-hours.
3. **Matched selector swap (CONF-TAIL or finished-normally-then-shorter) on the same pairs, if eligible.** It isolates hypothesis 2 because the costs cancel.
4. **Blinded stratified audit of discordant and concordant pairs, with H_S recomputed.** It tests hypothesis 4 and should precede any attribution.
5. **Within-execution-state contrast.** It tests hypothesis 5, and only if historical panels are combined.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0059","kind":"hypothesis","statement":"On stored Euler attempt pairs in the no-check setting, first-attempt failures mix stochastic process failures (timeout, truncation, no or unparsable submitted answer, code error), which a fresh second attempt rescues at a rate near the problem's success probability, with persistent reasoning failures (a submitted wrong answer), which a second attempt rarely rescues, so an observable failure-kind partition of the first attempt carries acquisition information that a token-count gate only weakly captures.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"},{"type":"experiment","ref":"E-0047"}],"parents":["C-0047","C-0057"],"predictions":["The population ceiling A_Z of a prespecified partition of Euler first attempts using only observable cells (process failure versus answer submitted, crossed with finish reason and truncation), with D = 100*S*(Y2-Y1) - 0.5*K2 under the shorter-attempt selector, has a problem-clustered bootstrap lower bound above 2.0 utility units.","As an offline diagnostic only, the Euler rescue rate P(Y2=1 | Y1=0) after a process-failure first attempt exceeds the rate after a submitted wrong first attempt by at least 10 percentage points."],"falsified_by":"The observable failure-kind partition ceiling on Euler has an upper bound below 2.0 utility units, or the diagnostic rescue rates after process failures and after submitted wrong answers differ by less than 5 percentage points with an interval inside plus or minus 5 points.","source":"B","notes":"Repaired per both reviews: correctness may not define acquisition cells. Distinct from G-0002 (runtime extension of timed-out sessions) because it uses fresh resampling; overlaps parked C-0049."}
{"op":"add","id":"C-0060","kind":"hypothesis","statement":"The Euler acquisition gap under the shorter-attempt selector is limited by the selector rather than the acquisition decision: on the same stored pairs, replacing the shorter-attempt selector with a terminal selector (CONF-TAIL tail confidence, or finished-normally-then-shorter) changes only the selection term, since acquisition costs cancel, and raises the acquisition value over one attempt above 2.0 utility units.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0046","C-0057"],"predictions":["On the same eligible stored Euler pairs, the always-buy or prespecified-partition acquisition value over one attempt under the terminal selector has a lower bound above 2.0 utility units, while under the shorter-attempt selector it stays below 2.0 utility units."],"falsified_by":"With a terminal selector whose measured Euler within-pair accuracy exceeds 0.65, the acquisition value over one attempt on the same pairs has an upper bound below 2.0 utility units.","source":"both","notes":"Requires an eligibility and execution-lineage check of stored confidence fields first; one endpoint (absolute gain over one attempt) is used throughout."}
{"op":"add","id":"C-0061","kind":"hypothesis","statement":"A first-attempt acquisition gate on Euler worth about 2 utility units over one attempt is not detectable on the 170 stored problems, because the endpoint-specific problem-clustered paired standard deviation makes the minimum detectable effect 2.80*s_D/sqrt(170) exceed 2.0 utility units.","status":"hypothesized","evidence":[],"parents":["C-0057"],"predictions":["For each declared Euler acquisition endpoint (gated payoff or partition ceiling, including any gate-learning step), the measured minimum detectable effect from a problem-clustered paired bootstrap exceeds 2.0 utility units."],"falsified_by":"The measured endpoint-specific minimum detectable effect on Euler is at or below 2.0 utility units.","source":"B","notes":"Precedent G-0007 (MDE about 4.7 U at n=170). Power of always-buy payoff does not transfer to gated or learned endpoints."}
{"op":"update","id":"C-0046","status":"hypothesized","notes":"Iteration 12: U-shaped difficulty is an assumption, not evidence from E-0012. Equivalent form 100*pi_i*(r_i-1/2)-c_i with pi_i=2p_i(1-p_i). A difficulty-only ceiling cannot rule out trace-informed gates."}
{"op":"update","id":"C-0051","status":"hypothesized","notes":"Iteration 12: retained as a competing explanation for any trace-selector advantage that pools execution states, for example when the seeds 16/17 confidence panel is combined with seeds 1-6."}
```

~~~brief
**What changed.** The Euler acquisition gap now has seven explicit competing explanations, each with a test that runs on stored records. Before, there were four loosely stated ones.

**Question.** The gap: buying a second attempt only when it would have paid (keeping the shorter one) gives 55.5% at 10.9 thousand tokens. One attempt gives 51.5% at 10.5 thousand. Yet the token-count gate we evaluated always falls back to one attempt. Why?

**Result.** Both models propose four explanations:
- useful signals appear only after the second attempt;
- "keep the shorter" picks the wrong answer half the time;
- independent attempts rarely disagree usefully;
- grading or token-cost errors inflate the gap.

Each model also adds its own:
- one model: signals that mark a stronger run setting rather than a better answer;
- the other model: two failure kinds, crashes or timeouts (cheap to rescue) versus confidently wrong answers;
- the other model: 170 problems may be too few to detect a 2-point gain.

**Why we think so.** The gap and the gate's failure come from audited experiments. All seven explanations are reasoning only.

**What would prove it wrong.** A grouping of first attempts by how they ended, using only what is visible without knowing correctness, that clearly yields more than 2 utility points would refute "information arrives too late."

**Disagreements.** One model would first test a confidence-based selector on a different stored panel. The other would first compute power and the failure-kind grouping on the original panel. The models also disagree on whether the grading audit should come first.

**Next.** Check which stored fields exist, compute detectable effect sizes, then compute the failure-kind ceiling. No GPU time; a few CPU-hours.
~~~

~~~research-md
# Execution checking for mathematical reasoning — research overview
## Problem
We look for inference-time methods for mathematical computation that improve accuracy while paying for their tokens. Utility is U = 100 × accuracy − 0.5 × thousands of tokens, with every stage charged. The standard setting has no checker of any kind. Results must be shown as accuracy–token trade-offs next to measured baselines: one attempt (ONE), agreement-based continuation (ASC-2), Progressive-Hint Prompting (PHP), provenance selection (PROV2) and tail-confidence selection (CONF-TAIL).

The current focus is Project Euler (170 problems). Buying a second attempt only when it would have paid in hindsight gives 55.5% at 10.92 thousand tokens, versus 51.5% at 10.50 thousand for ONE. The only acquisition gate evaluated so far, a token-count gate with a shorter-attempt selector, collapses to ONE.
## What is established
- C-0042 (recorded hindsight opportunity), from audited E-0035 (the stored hindsight-headroom experiment): headroom above 2.0 utility points exists on recorded labels and tokens. No achievable rule is established.
- C-0054 (within-pair trace discrimination), from audited E-0040 (the stored trace-signal experiment): "keep the shorter attempt" discriminates correctness on MathConstruct (0.66). On Euler, token-based discrimination is about 0.5.
- C-0058 (token gate results), from audited E-0047 (the stored token-gate evaluation): the gate helps on MathConstruct (+1.87 points for +1.88 thousand tokens) but falls back to ONE on Euler and OR.
- C-0031 (corrected OR baseline), from audited E-0026: PHP shows no utility advantage on OR.
## Current hypotheses
All are reasoning only, status hypothesized.
- C-0047 (information arrives too late): signals that tell good answers apart appear only after the second attempt exists.
- C-0060 (selector bottleneck): swapping the shorter-attempt selector for a terminal-confidence selector on the same pairs would push value over one attempt above 2 points.
- C-0046 (sparse useful disagreement): under independent attempts, value is 100·p(1−p)(2r−1) − cost. The U-shaped difficulty it assumes is not established.
- C-0048 (grading or cost errors): such errors inflate the gap.
- C-0051 (execution-state confounding): trace signals may identify a stronger run setting rather than a better answer.
- C-0059 (failure-kind heterogeneity): crash or timeout failures may be cheaply rescued by resampling, while confidently wrong answers are not. It must be tested only with cells observable without correctness.
- C-0061 (imprecision): 170 problems may not detect a 2-point gain.
## Tried and dropped
- Reduction menus: no gain.
- Longer runtime for timed-out Euler sessions: 0 of 84 hits.
- Construction interventions and constraint compilation: failed their gates.
- Hint-adoption mixture models: failed calibration.
- Provenance-gated hinting: imprecise, with a minimum detectable effect of about 4.7 points.
- Proof-refutation gates, donor-lemma recombination, single-hole repair, numerical-root hints: each failed its registered gate.
- The proof-track resource ladder: parked after instrument failures, not falsified.
- Self-written checkers (setting ii): dominated by PHP.

No revival condition is met.
## Open questions and next step
We don't know yet whether the stored Euler records have the confidence and failure-kind fields needed, or whether 170 problems give enough power.

The cheapest next step costs no GPU time:
1. Check field eligibility.
2. Compute endpoint-specific detectable effects.
3. Compute the cross-fitted ceiling of a failure-kind grouping that uses only observable cells, after a planted-value known-answer test.

The models disagree on two points: whether a selector swap on another stored panel should come first, and whether a grading audit must precede any attribution.
~~~

## Parking lot
- Pooling Euler with fresh OEIS or AIME problems to raise n, if C-0061 holds.