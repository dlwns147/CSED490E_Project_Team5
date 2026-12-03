# S3 — Competing hypotheses for the Euler no-check gap (iteration 12)

## Summary

The target combines four claims. C-0046 is a model of what it is worth to buy a second attempt when attempts are independent. C-0047 says the useful information arrives too late to decide whether to buy. C-0048 says grading or token-accounting defects inflate the measured headroom. C-0057 is the open question of how large the first-attempt partition ceiling is.

Together they ask one thing. On Project Euler (170 problems, stored seeds 1–6), buying a second attempt only when it would have paid, in hindsight, gives 55.5% accuracy at 10.92k tokens. One attempt (ONE) gives 51.5% at 10.50k. Yet the only rule we can actually run, GATE-NC (a token gate with a shorter-attempt selector), falls back to exactly ONE. The question is why.

I propose six hypotheses that rest on different causal mechanisms, two of them deliberately "boring". Every discriminating measurement can be computed from stored rows at 0 GPU-hours. The single most discriminating one is a **failure-kind partition ceiling**: group the first attempts by how they ended, then compute the best acquisition value achievable from that grouping alone. The same computation also yields the paired standard deviation that the minimum-detectable-effect gate needs.

I am moderately confident in the hypothesis set. I have **no** confidence about which hypothesis holds, because none of these measurements exists yet. No new literature was searched in this phase, so I add no citations.

## Shared notation

All quantities are defined in the standard no-check setting: no verifier and no self-built test.

- **Y_j**: validated correctness of attempt j.
- **S**: equals 1 when the selector returns attempt 2.
- **K_2**: the fully charged cost of attempt 2, in thousands of tokens (ktok).
- **D = 100·S·(Y_2 − Y_1) − 0.5·K_2**: the utility change from buying attempt 2. Utility is U = 100·acc − 0.5·ktok.
- **H_D = E[D₊]**: the hindsight ceiling, i.e. the gain if you buy only when D > 0.
- **F1**: the information available before buying attempt 2.
- **A_Z = Σ_z P(z)·max(E[D|z], 0)**: the ceiling for a finite F1-measurable partition Z.

Two identities hold for every partition: max(0, E[D]) ≤ A_Z ≤ H_D. [INFER]

A fixed observation constrains every hypothesis. Under the shorter-attempt selector, H_D ≈ 50.03 − 46.22 = 3.8 U on Euler (computed from recorded utilities, not from validated or fully charged ones), while GATE-NC adds 0 U. [OBS:prev/synthesis.md]

## Hypotheses

### H1 — Information timing (C-0047)

1. **Mechanism.** Signals that tell a correct attempt from a wrong one, such as terminal confidence, exist only after an attempt has been generated. What is known about attempt 1 before buying attempt 2 carries almost no information about whether attempt 2 will rescue it. So any F1 gate is close to "always" or "never". [INFER]
2. **Unique prediction.** The A_Z of every finite partition (failure kind, submission status, token tercile, confidence tercile of attempt 1) has an upper bound below 2 U. At the same time, a terminal selector applied to already-bought pairs (CONF-TAIL, the DeepConf-style tail-confidence selector) picks the right attempt in one-right pairs well above 0.5. H1 alone predicts both halves together.
3. **Falsified by.** A prespecified F1 partition whose cross-fitted held-out value has a lower bound above 2 U.
4. **Evidence.**
   - For: pre-loop records report CONF-TAIL picking the right attempt in 0.70–0.79 of Euler one-right pairs. These are pre-loop rows that were never audited. [OBS:knowledge/claims.jsonl C-0032]
   - For: the token gate fails on Euler. [OBS:prev/synthesis.md E-0047]
   - Against: "finished normally" reaches 0.66 within-pair accuracy on Euler, and it is partly F1-measurable. [OBS:E-0040]
5. **Prior plausibility: medium.** Its terminal half has some support, but the failure of one gate does not bound A_Z.
6. **Opens.** Generate-then-select designs that make the decision after the information arrives, for example a cheap partial second attempt, instead of gating before purchase.

### H2 — Independent sampling luck on a U-shaped difficulty distribution (C-0046)

1. **Mechanism.** Attempts are conditionally independent with per-problem success rate p_i. The value of buying is 100·p(1−p)(2r−1) − c_A, where r is the selector's within-pair accuracy and c_A the acquisition cost. Because difficulty is U-shaped (a plain beta-binomial fit, E-0012), few problems have mid-range p. The hindsight headroom is therefore mostly discordance noise that no difficulty-aware gate can harvest at r ≈ 0.5. [INFER]
2. **Unique prediction.** Take p̂, the per-problem success rate estimated on held-out seeds 3–6 (leave-pair-out). The unconditional rescue mass P(Y1=0, Y2=1 | p̂) traces an inverted U, and the per-problem estimates reproduce the observed H_D within its interval, without any trace variable. The band ceiling G_band(r) < 2 U at the measured r.
3. **Falsified by.** A rescue mass that rises or falls monotonically in p̂, or an observed H_D far above the independence prediction.
4. **Evidence.**
   - For: the beta-binomial fit. [OBS:E-0012]
   - For: within-pair token accuracy is about 0.5 on Euler. [OBS:E-0040]
   - Against: none measured.
   - Caveat: seeds that continue the same sessions are correlated, which would violate the independence assumption.
5. **Prior plausibility: medium-high.** It is the simplest quantitative account consistent with the record.
6. **Opens.** Methods that raise r (selection), not gating. Under H2, gating is pointless.

### H3 — Selector-limited, not acquisition-limited

1. **Mechanism.** The headroom is computed under the shorter-attempt selector S, which is nearly independent of correctness on Euler. Acquisition could pay, but the selector discards a rescue about half the time, so every gate's E[D|z] is pushed below 0 by the 0.5·K_2 cost. [INFER]
2. **Unique prediction.** Keep the same pairs and replace S with a terminal selector (CONF-TAIL, or "finished normally then shorter"). Then H_D and A_Z under the always-buy partition rise by more than 2 U. Under H1, A_Z stays near 0 even with the better selector, because the problem is gating and not selection.
3. **Falsified by.** A_Z (always-buy) under the better selector still has an upper bound below 2 U while the selector's within-pair accuracy exceeds 0.65.
4. **Evidence.**
   - For: tokens give about 0.5 within-pair accuracy on Euler; "finished normally" gives 0.66. [OBS:E-0040]
   - For: ASC-2 (agreement-based continuation) reaches 54.8%, but at 27.2k tokens. [OBS:prev/synthesis.md]
   - Against: CONF-TAIL − PROV2 (provenance-based selection) = −0.87 U [−3.34, +1.53], so a better selector has not yet beaten an existing baseline. [OBS:C-0032]
5. **Prior plausibility: medium.**
6. **Opens.** Selection-side methods with a modelled r, in which the gate becomes secondary.

### H4 — Failure-kind heterogeneity: process failures versus reasoning failures

1. **Mechanism.** First-attempt failures are a mixture of two kinds:
   - **Process failures** (timeout, truncation, no submitted answer, code error): these are stochastic, so a second attempt rescues them at a rate close to p_i.
   - **Reasoning failures** (a confident wrong answer submitted): these are persistent error modes shared across attempts, so rescue is rare.

   The token gate fails because token count only weakly identifies the failure kind. [SPEC]
2. **Unique prediction.** P(Y2=1 | Y1=0, kind=process) is clearly greater than P(Y2=1 | Y1=0, kind=wrong-submitted). The failure-kind partition ceiling A_Z has a lower bound above 2 U, contradicting H1. Wrong-submitted pairs show the same wrong answer repeated more often than an independent model at the same p̂ predicts, which contradicts H2.
3. **Falsified by.** Equal conditional rescue rates across kinds (difference interval within ±5 points), or A_Z(kind) having an upper bound below 2 U.
4. **Evidence.**
   - For: "finished normally" is the strongest Euler signal (0.66). [OBS:E-0040]
   - Against: a 30-minute runtime replay of timed-out Euler sessions gave 0 hits in 84 replays. That is evidence against "timeouts are cheap to rescue" when more runtime is the only change; resampling is untested. [OBS:knowledge/graveyard.jsonl G-0002]
5. **Prior plausibility: medium.**
6. **Opens.** Kind-conditioned acquisition with a derived threshold. This is distinct from the dead runtime-extension idea in G-0002 because it resamples instead of extending.

### H5 (boring) — Evaluation and accounting artifact (C-0048)

1. **Mechanism.** Discordant pairs (exactly one attempt graded correct) are enriched for grader or gold-label defects, or for attempts whose cost was undercharged, for example uncharged tool or execution tokens. Hindsight maximisation selects exactly those pairs, so the corrected H_D shrinks below 2 U and there is nothing real to capture. [INFER]
2. **Unique prediction.** A blinded audit finds a higher defect rate in discordant pairs than in concordant controls. The contribution-weighted correction 100·E[e_π − e_b] + 0.5·E[m_π − m_b] removes at least 1.8 U of the 3.8 U. Here e is recorded minus validated correctness and m is the omitted cost in ktok.
3. **Falsified by.** A contribution-weighted audit that bounds the correction below about 1.8 U, leaving the corrected H_D above 2 U.
4. **Evidence.**
   - For: grader and gold defects carried much of the earlier signal on OR, MathConstruct and OEIS. [OBS:E-0005, E-0006, E-0004, E-0011]
   - Against: Euler has numeric gold answers and an exact-match grader, so the defect rate should be lower than on OR. [INFER] This is unmeasured for the current pairs.
5. **Prior plausibility: low-medium on Euler** (higher on OR and MathConstruct).
6. **Opens.** Nothing method-wise. It would redirect the target to another family.

### H6 (boring) — Statistical imprecision: the gap is real but undetectable at n = 170

1. **Mechanism.** D per problem takes values in roughly {−100, 0, +100} minus cost, so its paired standard deviation s_D is large. Any partition-based gate worth about 2 U has an MDE (minimum detectable effect) ≈ 2.80·s_D/√170. If s_D is near 25 U, the MDE is about 5.4 U. [SPEC: the s_D value is assumed, not measured] The rule then looks like ONE because the noise swamps it, not because information is missing.
2. **Unique prediction.** The measured s_D gives an MDE above 2 U, and the cross-fitted gate's interval contains both 0 and 2 U. That is the outcome "imprecise", not "falsified".
3. **Falsified by.** A measured MDE at or below 2 U with a decisive interval in either direction.
4. **Evidence.** P-PHP (provenance-gated progressive-hint prompting) had an MDE of about 4.7 U at n = 170, so the same family has failed for exactly this reason before. [OBS:G-0007]
5. **Prior plausibility: high** as a co-occurring explanation. It is not exclusive of H1–H4.
6. **Opens.** A larger population (pooling with fresh OEIS or AIME) or higher-variance-reduction designs before any Euler method claim.

## Discrimination table

Every measurement uses stored Euler rows at 0 GPU-hours. "PE" means point estimate.

| | M1: failure-kind partition ceiling A_Z(kind) | M2: H_D and A_Z with a terminal selector instead of shorter | M3: rescue mass vs leave-pair-out p̂; repeated-wrong-answer rate | M4: blinded discordant-vs-concordant audit plus cost reconciliation | M5: measured s_D and MDE |
|---|---|---|---|---|---|
| **H1** timing | upper bound < 2 U | H_D rises, A_Z stays below 2 U | not diagnostic | no enrichment | MDE ≤ 2 U possible |
| **H2** sampling luck | below 2 U | small rise; r near 0.5 for every selector | inverted U; repetition matches independence | no enrichment | — |
| **H3** selector-limited | below 2 U under shorter | A_Z(always) rises by more than 2 U | not diagnostic | no enrichment | — |
| **H4** failure kind | lower bound > 2 U; rescue rate process ≫ wrong-submitted | rises | excess repeated wrong answers in wrong-submitted pairs | no enrichment | — |
| **H5** artifact | collapses after correction | collapses after correction | — | enrichment; correction ≥ 1.8 U | — |
| **H6** imprecision | interval crosses 0 and 2 | interval crosses 0 and 2 | wide | — | MDE > 2 U |

## Most discriminating measurement per GPU-hour

**M1, the failure-kind partition ceiling, with M5 computed from the same rows.** It costs 0 GPU-hours and an estimated under 1 CPU-hour, though that has not been verified.

Why M1 comes first:
- It is the only measurement that separates H4 from H1 and H2 in opposite directions.
- Its per-problem D vector directly gives s_D, so it settles whether H6 makes every later Euler contrast imprecise.
- It does not need the logprob or confidence fields required by M2. Those fields may exist only for seeds 16/17 and still need an eligibility check.

How it must be run:
- Partition cells (process failure / wrong answer submitted / correct submitted) and their definitions are frozen before any row is read.
- Cross-fitting is across problems.
- Intervals come from a paired bootstrap clustered by problem.
- A known-answer test plants A_Z = 3.0 U in a synthetic population and must recover it.
- Results are reported per stratum with finish reason, truncation and execution provenance.

M4 (the audit) should follow only if M1 or M2 shows a ceiling above 2 U, because a correction matters only where there is something to correct.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0059","kind":"hypothesis","statement":"On stored Euler attempt pairs in the no-check setting, first-attempt failures mix stochastic process failures (timeout, truncation, no submitted answer, code error), which a second attempt rescues at a rate near the problem's success probability, with persistent reasoning failures (a wrong answer submitted), which a second attempt rarely rescues; the failure kind of attempt 1 is therefore pre-acquisition information that a token-count gate only weakly identifies.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"},{"type":"experiment","ref":"E-0047"}],"parents":["C-0047","C-0057"],"predictions":["The rescue rate P(Y2=1 | Y1=0) among Euler first attempts that ended in a process failure exceeds the rescue rate among first attempts that submitted a wrong answer by at least 10 percentage points.","The cross-fitted ceiling of a three-cell failure-kind partition of first attempts (process failure, wrong answer submitted, correct answer submitted), with D = 100*S*(Y2-Y1) - 0.5*K2 under the shorter-attempt selector, has a problem-clustered bootstrap lower bound above 2.0 utility units.","Second attempts after a submitted wrong first answer repeat the same wrong answer more often than an independent-attempt model at the same leave-pair-out success estimate predicts."],"falsified_by":"Euler rescue rates after process failures and after submitted wrong answers differ by less than 5 percentage points with an interval inside plus or minus 5 points, or the failure-kind partition ceiling has an upper bound below 2.0 utility units.","source":"claude","created_iter":12,"updated_iter":12,"notes":"Distinct from G-0002 (extra runtime for timed-out sessions, 0/84), because the rescue here comes from a fresh resample, not from extending the same session."}
{"op":"add","id":"C-0060","kind":"hypothesis","statement":"The Euler hindsight headroom of about 3.8 utility units under the shorter-attempt selector is limited by the selector rather than by the acquisition decision: the shorter attempt is nearly independent of correctness on Euler, so a gate cannot make buying pay, whereas a terminal selector with within-pair accuracy above 0.65 would raise the always-buy acquisition value by more than 2.0 utility units on the same stored pairs.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"},{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0046","C-0057"],"predictions":["Replacing the shorter-attempt selector with a terminal selector (DeepConf-style tail confidence, or finished-normally-then-shorter) on the same stored Euler pairs raises the always-buy expected utility change by more than 2.0 utility units."],"falsified_by":"With a terminal selector whose measured Euler within-pair accuracy exceeds 0.65, the always-buy expected utility change still has an upper bound below 2.0 utility units.","source":"claude","created_iter":12,"updated_iter":12,"notes":"Requires an eligibility and lineage check of stored confidence fields before measurement."}
{"op":"add","id":"C-0061","kind":"hypothesis","statement":"Any first-attempt gate on Euler worth about 2 utility units is statistically undetectable at 170 problems, because the per-problem utility change of buying a second attempt has a paired standard deviation large enough that the minimum detectable effect 2.80*s_D/sqrt(170) exceeds 2.0 utility units.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0016"}],"parents":["C-0057"],"predictions":["The measured problem-clustered paired standard deviation of the per-problem utility change on stored Euler pairs gives a minimum detectable effect above 2.0 utility units."],"falsified_by":"The measured minimum detectable effect is at or below 2.0 utility units.","source":"claude","created_iter":12,"updated_iter":12,"notes":"Not exclusive of the other Euler hypotheses; it determines whether their tests can be decisive."}
```

~~~brief
**What changed.** There are now six competing explanations for why Project Euler shows room for improvement in hindsight (55.5% accuracy at 10.9 thousand tokens if a second attempt is bought only when it would have paid, versus 51.5% at 10.5 thousand for a single attempt), while the only rule we can actually run, a token-count gate, falls back to a single attempt.

**The explanations.**
1. Useful information arrives only after the second attempt is bought.
2. The room is just luck from sampling independent attempts, on problems that are mostly very easy or very hard.
3. The answer selector is the bottleneck, not the decision to buy.
4. First attempts fail in two different ways. Process failures (timeouts, no answer) are cheap to rescue; confidently wrong answers are not.
5. Grading or token-accounting errors inflate the room (a "boring" explanation).
6. 170 problems are too few to detect a 2-point gain at all (also "boring").

All six are reasoning only. None has been tested.

**Next step.** One measurement on stored runs, using no GPU time: group first attempts by how they ended (process failure, wrong answer submitted, correct) and compute the best gain any rule could get from that grouping. It is the only check that pulls explanations 1, 2 and 4 in different directions. The same numbers also tell us whether explanation 6 makes every Euler test inconclusive.

**What would change our mind.** A grouping ceiling clearly above 2 utility points supports the failure-kind explanation. One clearly below 2 points supports the timing or luck explanations. If the minimum detectable effect comes out above 2 points, Euler alone cannot settle the question, and we would need more problems before any method claim.
~~~

## Parking lot
- Pooling Euler with fresh OEIS or AIME to raise n, if the detectability check fails. This becomes a design question only after M5.