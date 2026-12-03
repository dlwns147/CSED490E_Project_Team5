# Iteration 12 synthesis (stage S3): competing hypotheses for the Euler no-check acquisition gap

**Summary.** Both candidates tried to explain a specific gap on Project Euler. The question is whether buying a second attempt is worth its cost. In hindsight, buying only when it would have paid gives 55.5% accuracy at 10.92k tokens, against 51.5% at 10.50k for a single attempt. Both numbers use recorded labels and recorded tokens. The evaluated no-check token gate, however, falls back to exactly the single attempt. Merged, the candidates propose seven explanations that can coexist:

- late-arriving information;
- an unsuitable selector;
- too few useful disagreements;
- failure-kind heterogeneity;
- evaluation or accounting distortion;
- execution-state confounding;
- statistical imprecision.

All seven are reasoning or speculation. None has been measured. Both reviews found a fatal flaw in Candidate B's headline measurement: it partitioned first attempts by whether their answer was correct, which no rule can know before buying in the no-check setting. Here it is repaired to observable cells only. The next measurements depend on stored records being eligible, and their CPU runtime has not been verified.

This revision addresses every issue the faithfulness checker raised (listed in §0).

---

## 0. Changes in response to the faithfulness check

1. **No claim that every cell value is negative.** The claim that near-chance pooled discrimination by the shorter-attempt selector pushes *every* conditional value E[D | z] below zero has been removed. That conclusion survives only as an additional, explicitly labelled hypothesis inside H3 (§2). Informative first-attempt strata remain possible.
2. **No claim that the observable failure-kind ceiling separates H4 from H2.** The sparse-disagreement model (H2) bounds only decisions based on difficulty. It says nothing about partitions built from trace features. The measurement is now described as discriminating H4 from H1 *for that partition only*, and every hypothesis is stated to be able to coexist with the others.
3. **C-0060 now has one endpoint.** It is the absolute partition ceiling over ONE under the submitted-status partition, compared for two frozen selectors. The same contrast appears in the body, the prediction and the falsifier, and the departure from B's version is explained (§2, H3).
4. **The population ceiling and the held-out learned-policy value are separate quantities.** A_Z (population partition ceiling) and V_CF (held-out learned-policy value) are named and defined separately. The text states which quantity provides which decision interval and which power calculation (§1.3).
5. **Brief and overview qualifications restored.** Both now say that the Euler hindsight comparison uses recorded labels and recorded tokens and still needs validation and full-cost reconciliation. Zero GPU-hours holds only if the stored records are eligible, and the CPU runtime is unverified.
6. **C-0031 restored to its ledger strength.** It is described as "a utility gain was not demonstrated, with discarded failed-attempt costs excluded", not as establishing that no advantage exists.
7. **Every ID, symbol and abbreviation is now defined where it first appears**, including inside each ledger entry.

---

## 1. Convergent points (both candidates)

### 1.1 The target and the observation

The focus covers four ledger claims:

- **C-0046**: a model of when buying a second, independent attempt pays.
- **C-0047**: the hypothesis that decision-relevant information arrives only after the purchase.
- **C-0048**: the hypothesis that grading defects or omitted costs inflate the measured headroom.
- **C-0057**: the open question of how large the first-attempt partition ceilings are on the stored panels.

The observations come from E-0047. E-0047 is the audited stored evaluation of GATE-NC, a no-check gate that decides from the first attempt's token count whether to buy a second attempt and then keeps the shorter of the two. On Euler (170 problems, rotations of stored seeds 1–6), it gives the figures below. [OBS:prev/synthesis.md]

The seed rotations re-evaluate the same problems, so they are not independent population replications. [INFER]

| Recorded arm (Euler, 170 problems) | Accuracy | Mean recorded tokens |
|---|---:|---:|
| ONE: keep the first attempt | 51.5% | 10.50k |
| Always buy a second attempt, keep the shorter | 52.0% | 21.00k |
| GATE-NC: token-based acquisition gate | 51.5% | 10.50k |
| ASC-2: agreement-based continuation | 54.8% | 27.20k |
| Hindsight: buy only when it pays, keep the shorter | 55.5% | 10.92k |

- The hindsight row uses future outcomes. It is an opportunity bound, not an achievable baseline. [INFER]
- The tokens are recorded counts and have not been reconciled with full cost. [OBS:prev/synthesis.md]
- Candidate B computes the recorded hindsight headroom as 50.03 − 46.22 ≈ 3.8 utility units (U). It is computed from recorded labels and recorded tokens, so it is neither validated nor fully charged. [OBS:prev/synthesis.md]

### 1.2 The shared mathematical model

The project measures utility as U = 100·accuracy − 0.5·(thousands of tokens), with every stage charged. Both candidates use the same notation:

- **Y_j** is the specification-valid correctness of attempt j.
- **K_2** is the fully charged cost of attempt 2, in thousands of tokens.
- **S** is a frozen no-check selector. S = 1 when the selector returns attempt 2.
- **D_S = 100·S·(Y_2 − Y_1) − 0.5·K_2** is the change in utility from buying attempt 2, compared with keeping attempt 1.

A gate g(F_1) ∈ {0,1} uses only F_1, the information available after attempt 1. Relative to ONE, its exact changes are:

- Δacc = E[g·S·(Y_2 − Y_1)]
- ΔK = E[g·K_2]
- ΔU = E[g·D_S]

If the decision itself has a cost, that cost must be added. [INFER]

Two ceilings bound what a gate can achieve:

- **H_S = E[(D_S)₊]** is the hindsight ceiling: the gain from buying exactly when D_S > 0.
- **A_Z(S) = Σ_z P(z)·max{E[D_S | Z = z], 0}** is the population partition ceiling for a finite partition Z of first-attempt information that is fixed in advance.

For every partition, max{0, E[D_S]} ≤ A_Z(S) ≤ H_S. [INFER]

The partition ceiling bounds only decisions that use that partition. It does not bound all first-attempt information. [INFER]

The mechanisms below can coexist. Their distinguishing predictions concern different interventions or conditional contrasts. They are not mutually exclusive global explanations. [INFER]

### 1.3 Two quantities that must not be confused

This distinction was added in response to review R2 and the faithfulness check.

- **Population partition ceiling, A_Z(S).** This is the value of buying in exactly the cells where the true mean E[D_S | z] is positive. It is an oracle at the level of cells, not a policy anyone can run. Estimating it by plugging in sample means and taking the maximum is biased upward.
  - *Role:* the hypothesis tests below (H1, H3, H4) are stated in terms of A_Z.
  - *Decision interval:* a problem-clustered bootstrap interval for A_Z against 2.0 U, with the bias reported.
  - *Power:* a known-answer simulation that plants a ceiling of 3.0 U in a synthetic population with the observed cell sizes and checks the interval width. A simple MDE does not apply to a nonlinear max.
- **Held-out learned-policy value, V_CF.** Cell signs are learned on training folds of problems, the rule is applied to held-out problems, and the mean of g·D_S on the held-out problems is the value. This quantity is achievable and lower-bounds what a real gate can deliver.
  - *Role:* any method claim, and any comparison with measured baselines, uses V_CF.
  - *Decision interval:* a paired bootstrap clustered by problem that **relearns the signs inside each replicate**.
  - *Power:* MDE (minimum detectable effect) ≈ 2.80·s_D/√n. Here s_D is the standard deviation, across problems, of the per-problem paired difference g·D_S for this endpoint, with relearning included.

Neither candidate measured s_D for either endpoint, so numerical power is unknown. If the computed MDE exceeds the plausible effect of about 2 U, the outcome is "imprecise", and the design must be changed rather than run. [INFER]

### 1.4 Hypotheses both candidates proposed

- **Late information (C-0047).** This is A's hypothesis 1 and B's H1. It is detailed in §2.
- **Selector bottleneck.** This is A's hypothesis 2 and B's H3. It is detailed in §2 and recorded as C-0060.
- **Sparse useful disagreement under independent attempts (C-0046).** This is A's hypothesis 3 and B's H2. It is detailed in §2.
- **Evaluation and accounting distortion (C-0048),** the "boring" explanation. This is A's hypothesis 4 and B's H5. Both use the signed correction 100·E[e_π − e_b] + 0.5·E[m_π − m_b]:
  - e is recorded correctness minus validated correctness;
  - m is the omitted cost in thousands of tokens;
  - π is the policy and b is the baseline.

  Both require a blinded audit that weights each pair by its contribution and includes concordant controls. Both require hindsight choices to be **recomputed** after correction, because the identity holds only for fixed policies. [INFER]

  The historical grader defects on OR, MathConstruct and OEIS justify the check but do not estimate the current Euler defect rate or its sign. [OBS:knowledge/claims.jsonl] B adds that Euler has numeric gold answers and an exact-match grader, so a lower defect rate is plausible but unmeasured. [INFER]
- **No new method proposal and no new measurement.** Neither candidate reports a new number. Neither cites new literature. No graveyard entry is revived.

---

## 2. Hypotheses: convergent ones restated, divergent ones that survived review

**H1 — Information arrives too late (C-0047; both candidates).**

- *Mechanism.* Signals that separate correct from incorrect attempts, such as terminal confidence, exist only after an attempt has been generated. What is observable about attempt 1 says little about whether attempt 2 will rescue it.
- *Prediction.* For a frozen terminal selector and a prespecified observable partition Z: H_S > 2 U, A_Z(S) < 2 U, and terminal selection value W_S = 100·E[S·(Y_2 − Y_1)] > 0.
- *Falsifier.* A lower bound of A_Z above 2 U rejects the claim **for that partition**. A powered upper bound of W_S at or below zero rejects the terminal half. Neither outcome settles richer first-attempt information.
- *Evidence for.* GATE-NC collapses to ONE. [OBS:prev/synthesis.md] Pre-loop records, which are not audited, have CONF-TAIL picking the right attempt in 0.70–0.79 of Euler pairs where exactly one attempt is right (C-0032). CONF-TAIL is the DeepConf-style selector that keeps the attempt with higher confidence over the tail of its trace. [OBS:knowledge/claims.jsonl]
- *Evidence against (from B).* E-0040, the audited stored measurement of how well trace signals pick the right attempt within discordant pairs, reports 0.66 for "finished normally" on Euler. That signal is partly observable before purchase. [OBS:knowledge/claims.jsonl]
- *Prior: medium.* The terminal half has some support, but one failed gate does not bound A_Z.
- *Opens.* Theory for decisions made under delayed information.
- *Caveat from R2.* A small submitted-status ceiling alongside positive terminal value is also what you would see if submission status were simply an uninformative feature. The result restricts that partition. It does not demonstrate late information in general.

**H2 — Sparse useful disagreement under independent attempts (C-0046; both candidates).**

- *Model.* Attempts are conditionally independent with success probability p_i on problem i. The selector has symmetric accuracy r_i within a pair, and the expected acquisition cost is c_i in utility units. Then:
  - P(Y_1 ≠ Y_2 | i) = π_i = 2p_i(1 − p_i);
  - E[D_S | i] = 100·π_i·(r_i − ½) − c_i = 100·p_i(1 − p_i)(2r_i − 1) − c_i.
- *Correction from A, endorsed by both reviews.* Writing 100·π_i·(2r_i − 1) would count the correctness term twice.
- *Prediction.* Disagreement is an inverted U in p. The ceiling for difficulty-only decisions, E_i[(100·p_i(1 − p_i)(2r_i − 1) − c_i)₊], is below 2 U. This ceiling applies only to decisions based on difficulty, under the stated selector model.
- *Falsifier.* Validated disagreement rates inconsistent with 2p(1 − p), or a lower bound above 2 U for the restricted ceiling. Either test requires a calibrated predictive comparison that accounts for error in the difficulty estimate.
- *Evidence.* The model is hypothesized. E-0012 did not distinguish the zero-inflated beta-binomial model from the plain one (C-0012). It therefore does **not** establish a U-shaped difficulty distribution. B's "because difficulty is U-shaped" is downgraded to an assumption of the model (both reviews). [OBS:knowledge/claims.jsonl] B adds that seeds continuing the same sessions are correlated and would violate independence. [INFER]
- *Prior: medium.*
- *Opens.* Theory about the distribution of candidate answers, rather than more refinement of difficulty-only allocation.

**H3 — The selector is the bottleneck (C-0060, new; both candidates, endpoint unified here).**

- *Mechanism.* Purchase decisions may be predictable, but keeping the shorter attempt converts acquired candidates into correct answers poorly. On Euler, token-based selection is about 0.5 within a pair (E-0040). [OBS:knowledge/claims.jsonl]
- *Labelled additional hypothesis, not a consequence.* B suggested that this pushes every cell value E[D_S | z] below zero. Near-chance **pooled** discrimination does not imply that conditionally. Informative first-attempt strata remain possible. [SPEC]
- *Frozen endpoint.* The submitted-status partition Z_sub is fixed: "answer submitted" versus "no parsable final answer", defined in advance. On it, compare the absolute partition ceiling over ONE for two frozen selectors on the same eligible pairs: S_conf (CONF-TAIL) and S_short (keep the shorter attempt). Because the acquisition cost is identical, D_conf − D_short = 100·(S_conf − S_short)·(Y_2 − Y_1).
- *Prediction.* A_Z_sub(S_conf) has a lower bound above 2.0 U while A_Z_sub(S_short) has an upper bound below 2.0 U.
- *Falsifier.* The upper bound of A_Z_sub(S_conf) is below 2.0 U.
- *Departure from the candidates.* B framed this as a rise of more than 2 U under always-buy. R2 flagged that B's prediction and falsifier used different contrasts. The absolute ceiling over ONE is used here because the project's threshold of 2.0 U is defined against ONE. A's version already had this form.
- *Evidence against (from B).* CONF-TAIL − PROV2 = −0.87 U [−3.34, +1.53] in pre-loop, unaudited rows, where PROV2 is the provenance-based selection baseline. [OBS:knowledge/claims.jsonl]
- *Prior: medium.*
- *Opens.* Joint theory of acquisition and selection.

**H4 — Failure-kind heterogeneity (C-0059; B only, repaired by both reviews).**

- *Mechanism.* Some first attempts fail through process failures: a timeout, truncation, no parsable submitted answer, or a code error. If these failures are stochastic, a fresh resample rescues them at a rate near p_i. Submitted wrong answers may instead reflect error modes that persist across attempts. [SPEC]
- *Repair.* The acquisition partition uses observable cells only: process failure versus answer submitted, refined by finish reason and truncation. The split between a correct and a wrong submitted answer is allowed **only** as an offline diagnostic of the mechanism, as the rescue rate P(Y_2 = 1 | Y_1 = 0, kind). It never enters a ceiling.
- *Prediction.* The diagnostic rescue rate after a process failure exceeds the rate after a submitted wrong answer by at least 10 points, and the lower bound of A_Z(S_short) on the observable failure-kind partition is above 2 U.
- *Falsifier.* Rescue rates within ±5 points of each other, or an upper bound of A_Z below 2 U.
- *What it does and does not separate.* This measurement separates H4 from H1 for that partition only. It does **not** separate H4 from H2, because H2 bounds only difficulty-based decisions.
- *Distinct from G-0002.* G-0002 was the graveyarded 30-minute runtime extension of timed-out sessions, which got 0 hits in 84 replays. H4 relies on a fresh resample, not on extending the same session. The G-0002 result is weak evidence against cheap rescue when runtime is the only change.
- *Dropped part.* B's "excess repeated wrong answers relative to independence" is dropped as a test for now. Per R2, a success probability does not specify how wrong answers are distributed, so the test needs an explicit wrong-answer model and a comparator with independent lineage.
- *Prior: medium.*
- *Opens.* Acquisition conditioned on failure kind, with a derived threshold.

**H5 — Execution-state confounding (C-0051; A only; both reviews say keep).**

- *Mechanism.* Suppose P(Y = 1 | i, b, X) = p_ib, where b is the execution state (recipe, seed block or continuation state) and X the trace features. Suppose also that features and correctness are jointly independent and exchangeable within (i, b). Then a selector using only trace features has zero expected advantage within a stratum, while a feature that identifies the state can exploit differences in p_ib.
- *Prediction.* Positive pooled selection value that vanishes within matched execution states.
- *Falsifier.* Positive, validated selection value within states, with an interval that excludes zero. Missing matched pairs make the test infeasible, not supportive.
- *Prior: low to medium.* It matters most when historical panels are pooled. The shorter-selector panel was reportedly built from independent seeds, which limits how far the hypothesis can reach.

**H6 — Statistical imprecision (C-0061; B only, restricted by R2).**

- *Mechanism.* The per-problem payoff takes values near {−100, 0, +100} minus cost, so a gate worth about 2 U may not be detectable at n = 170.
- *Repair.* Per R2, the standard deviation of the always-buy payoff does not determine the variance of a gated or learned payoff. Power is therefore claimed only for each declared endpoint and learning procedure (§1.3). It is not claimed for "every later Euler contrast".
- *Prediction.* For the V_CF endpoint on the submitted-status partition, MDE > 2.0 U.
- *Speculation.* B's s_D ≈ 25 U, which would give an MDE of about 5.4 U, is assumed, not measured. [SPEC]
- *Precedent.* G-0007 (provenance-gated Progressive-Hint Prompting) was dropped as imprecise, with an MDE of about 4.7 U at n = 170. [OBS:knowledge/graveyard.jsonl]
- *Prior: high* as an explanation that co-occurs with the others.

---

## 3. Conflicts

| Conflict | Candidate A | Candidate B | Cheapest resolving action and cost |
|---|---|---|---|
| Which measurement to run first | CONF-TAIL ceiling on seeds 16/17, conditional on eligibility | Observable failure-kind ceiling on seeds 1–6, the population behind E-0047 | Check eligibility of seeds 16/17: do their confidence fields, lineage and costs exist, and do they match the seeds 1–6 problems? Inspection of stored files only. 0 GPU-hours; CPU time unverified, plausibly under one hour. |
| Whether to audit first or screen first | Audit before attributing anything | Audit only if a ceiling exceeds 2 U | R2 sides with auditing first, because errors can hide value as well as inflate it. Resolve with a small blinded contribution-weighted audit of discordant pairs together with the first measurement. Cost is Claude labelling time; 0 GPU-hours. |
| Strength of the "finished normally" evidence against H1 | Not used | Counted as evidence against H1 | Within-pair accuracy (0.66) does not determine acquisition value. Resolve by computing A_Z on the finish-reason partition. 0 GPU-hours if records are eligible. |

---

## 4. Dropped

- **B's original M1 cells "wrong answer submitted / correct answer submitted"** as acquisition features. Both reviews judged this fatal: the cells require correctness, which is unavailable before purchase in the no-check setting, so the resulting ceiling is partly a hindsight ceiling and inflated. It is kept only as an offline diagnostic.
- **"Under H2, gating is pointless."** R2 judged this fatal. A correctness-only independence model cannot exclude information carried by traces, and the previous decision had already rejected this inference.
- **The claim that one s_D settles imprecision for every Euler contrast.** R2: power belongs to each endpoint separately.
- **The repeated-wrong-answer independence test,** until a model of the wrong-answer distribution exists (R2).
- **The framing "GATE-NC is the only rule we can run".** R2 called it misleading, because ASC-2, PROV2 and CONF-TAIL were also recorded. It is replaced by "the evaluated token-based acquisition gate".
- **B's unused abbreviation "PE".** Clarity only.

---

## 5. Ranked shortlist (measurements; none approved for execution)

1. **Eligibility, accounting and power on Euler seeds 1–6.** Reconcile full costs. Freeze the observable partitions (submitted status, failure kind with finish reason and truncation). Run the known-answer test with a planted A_Z of 3.0 U. Compute s_D and the MDE for each endpoint (A_Z and V_CF), with blinded audit samples of discordant pairs drawn at the same time. *Why first:* every later test depends on it. It costs 0 GPU-hours if the records suffice; CPU runtime is unverified.
2. **The observable failure-kind or submitted-status ceilings A_Z(S_short) and V_CF on seeds 1–6.** These test H4 against H1 for those partitions. Run only if item 1 passes.
3. **The C-0060 selector contrast A_Z_sub(S_conf) vs A_Z_sub(S_short).** This is the sharpest test of H3 against H1. It requires seeds 16/17, or any panel with stored confidence, to pass the eligibility check, and a lineage match for H5.
4. **The contribution-weighted audit with hindsight choices recomputed (H5 / C-0048),** wherever a ceiling exceeds 2 U.
5. **Disagreement against difficulty with a calibrated predictive comparison (H2).** This is lowest priority, because it bounds only decisions based on difficulty.

Any later method claim must show accuracy and fully charged tokens beside ONE, ASC-2, PHP (Progressive-Hint Prompting), PROV2 and CONF-TAIL on matched eligible populations. U is a secondary summary. If required evidence is missing, the result is **infeasible**. If a powered prediction fails, it is **falsified**. If the interval spans 2 U, it is **imprecise**.

---

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0059","kind":"hypothesis","statement":"On stored Euler attempt pairs (170 problems, seeds 1-6) in the no-check setting, first attempts that end in an observable process failure (timeout, truncation, no parsable submitted answer, or code error) are rescued by a fresh second attempt more often than first attempts that submit an answer which turns out wrong, so an observable failure-kind partition of first attempts carries acquisition value that the token-count gate GATE-NC does not capture.","status":"hypothesized","evidence":[],"parents":["C-0047","C-0057"],"predictions":["Offline diagnostic only (conditions on correctness and is never an acquisition feature): among Euler first attempts that are wrong, the fraction whose second attempt is correct is at least 10 percentage points higher after an observable process failure than after a submitted wrong answer.","Writing Y1 and Y2 for validated correctness of attempts 1 and 2, K2 for the fully charged cost of attempt 2 in thousands of tokens, S=1 when the shorter attempt is attempt 2, and D=100*S*(Y2-Y1)-0.5*K2, the population partition ceiling sum_z P(z)*max(E[D|z],0) over the observable cells {process failure, answer submitted} has a problem-clustered bootstrap lower bound above 2.0 utility units, where utility is 100*accuracy-0.5*thousands of tokens."],"falsified_by":"The offline rescue-rate difference between process failures and submitted wrong answers lies within plus or minus 5 percentage points with its interval inside that band, or the observable failure-kind partition ceiling on Euler has an upper bound below 2.0 utility units; a negative result restricts only this partition and does not bear on difficulty-only decisions.","source":"B","notes":"Repaired per both reviews: the original cells split submitted answers by correctness, which is unavailable before purchase. Distinct from graveyard G-0002 (extra runtime for timed-out sessions, 0 hits in 84 replays) because rescue here comes from a fresh resample, not from extending a session. The repeated-wrong-answer test is withheld until a wrong-answer distribution model exists."}
{"op":"add","id":"C-0060","kind":"hypothesis","statement":"On eligible stored Euler attempt pairs in the no-check setting, the acquisition opportunity is limited by the keep-the-shorter-attempt selector rather than by the purchase decision: under the prespecified submitted-status partition (answer submitted versus no parsable final answer), the population partition ceiling over keeping the first attempt exceeds 2.0 utility units with the existing tail-confidence selector CONF-TAIL but not with the shorter-attempt selector.","status":"hypothesized","evidence":[],"parents":["C-0046","C-0047","C-0057"],"predictions":["Writing Y1 and Y2 for validated correctness of attempts 1 and 2, K2 for the fully charged cost of attempt 2 in thousands of tokens, S=1 when a frozen selector returns attempt 2, D_S=100*S*(Y2-Y1)-0.5*K2, and A(S)=sum_z P(z)*max(E[D_S|z],0) over the two submitted-status cells, the problem-clustered bootstrap lower bound of A(CONF-TAIL) exceeds 2.0 utility units while the upper bound of A(shorter-attempt selector) is below 2.0 utility units, on the same eligible pairs; utility is 100*accuracy-0.5*thousands of tokens."],"falsified_by":"On the same eligible Euler pairs and the same submitted-status partition, the upper bound of the partition ceiling A(CONF-TAIL) over keeping the first attempt is below 2.0 utility units; if confidence fields, lineage or full costs are missing the test is infeasible, not falsified.","source":"both","notes":"A single endpoint (absolute partition ceiling over keeping the first attempt) replaces B's 'always-buy rise of more than 2 U', because R2 found that B's prediction and falsifier used different contrasts. B's further claim that near-chance pooled shorter-attempt discrimination makes every cell value negative is kept only as an untested additional hypothesis. Pre-loop unaudited records (C-0032) show CONF-TAIL picking the right attempt in 0.70-0.79 of Euler pairs with exactly one correct attempt, and CONF-TAIL minus PROV2 utility of -0.87 [-3.34, +1.53]."}
{"op":"add","id":"C-0061","kind":"hypothesis","statement":"On Euler (170 problems), the held-out value of a gate whose cell signs on the submitted-status partition are learned on training folds of problems and applied to held-out problems cannot be distinguished from a 2.0-utility-unit effect, because its minimum detectable effect exceeds 2.0 utility units.","status":"hypothesized","evidence":[],"parents":["C-0057"],"predictions":["Writing s_D for the standard deviation across problems of the per-problem paired utility change of the learned gate relative to keeping the first attempt, with signs relearned inside every problem-clustered bootstrap replicate, the minimum detectable effect 2.80*s_D/sqrt(170) exceeds 2.0 utility units, where utility is 100*accuracy-0.5*thousands of tokens."],"falsified_by":"The computed minimum detectable effect for this held-out learned-gate endpoint on Euler is at or below 2.0 utility units; the result applies only to this endpoint and learning procedure, not to other Euler contrasts.","source":"B","notes":"Restricted per R2: the standard deviation of the always-buy payoff does not determine power for gated or learned endpoints or for the nonlinear partition ceiling. B's assumed s_D of about 25 utility units (MDE about 5.4) is speculation. Precedent: graveyard G-0007 was imprecise with an MDE of about 4.7 utility units at n=170."}
{"op":"update","id":"C-0047","notes":"Iteration 12: a submitted-status ceiling below 2 utility units together with positive terminal selection value restricts that partition only; it could also arise because submission status is uninformative. E-0040 reports 0.66 within-pair accuracy for 'finished normally' on Euler, a partly pre-purchase signal, which counts against the strong form."}
{"op":"update","id":"C-0046","notes":"Iteration 12: payoff written 100*pi_i*(r_i-1/2)-c_i with pi_i=2p_i(1-p_i); 100*pi_i*(2r_i-1) would double-count. U-shaped difficulty is an assumption, not established by E-0012 (C-0012). A difficulty-only bound cannot exclude trace-based gates."}
{"op":"update","id":"C-0048","notes":"Iteration 12: hindsight choices must be re-optimised after correction; reviews favour auditing before attribution, since errors can hide as well as inflate value. The 3.8-utility-unit Euler headroom is recorded, not validated or fully charged."}
{"op":"update","id":"C-0051","notes":"Iteration 12: retained as the execution-state hypothesis for any pooled confidence panel; test is selection value within matched execution states, infeasible without matched pairs."}
{"op":"update","id":"C-0057","notes":"Iteration 12: separates the population partition ceiling A_Z (oracle cell signs; hypothesis tests; known-answer power check) from held-out learned-policy value V_CF (signs learned on training folds; method claims; MDE with relearning per replicate). Partitions must use observable cells only."}
```

---

~~~brief
**What changed.** The unexplained Euler gap now has seven competing explanations that can coexist, and the measurement that would have leaked answer correctness into the buying decision has been repaired.

**Question.** In hindsight, buying a second attempt only when it pays gives 55.5% accuracy at 10.9 thousand tokens, against 51.5% at 10.5 thousand for one attempt. Why does the evaluated token-count gate fall back to one attempt? These figures use recorded grades and recorded tokens. They still need validation and full-cost reconciliation.

**Result.** The seven candidate explanations:
- useful information arrives only after buying;
- keeping the shorter answer is a poor selector;
- independent attempts rarely disagree usefully;
- process failures such as timeouts may be easier to rescue than submitted wrong answers;
- grading or cost errors inflate the gap;
- confidence signals may reflect execution state;
- 170 problems may be too few.

**Why we think so.** Reasoning only. The gate's failure comes from an audited experiment. Confidence-selector numbers come from unaudited early records.

**What would prove it wrong.** For each grouping of first attempts by observable features, a ceiling clearly above or below 2 utility points supports or rejects that explanation, but only for that grouping.

**Disagreements.** The two models differ on whether to start with the stored seeds 1–6 failure-kind grouping or with the confidence selector on seeds 16/17, and on whether auditing must come first.

**Next.** Check record eligibility, reconcile costs, and compute power for each endpoint. This needs no GPU time if the stored records qualify. CPU runtime is unverified.
~~~

~~~research-md
# Inference-time methods for mathematical reasoning without an external check — research overview

## Problem
We look for inference-time methods for mathematical computation that improve the trade-off between accuracy and tokens in the standard no-check setting, where no verifier or self-built test is used. Methods are judged by paired accuracy and fully charged tokens against measured baselines. Utility (U = 100 × accuracy − 0.5 × thousands of tokens) is a secondary summary. The current target is Project Euler. On 170 problems, buying a second attempt only when it would pay, in hindsight, gives 55.5% at 10.9 thousand tokens, against 51.5% at 10.5 thousand for one attempt. The evaluated token-count gate falls back to one attempt. The hindsight figures use recorded grades and recorded tokens, and still need validation and full-cost reconciliation.

## What is established
- C-0042 (recorded hindsight opportunity), from audited experiment E-0035 (stored hindsight headroom): opportunity above 2 utility points exists on recorded labels and tokens. No implementable rule is established.
- C-0054, from audited experiment E-0040 (within-pair accuracy of stored trace signals): shorter attempts discriminate on MathConstruct. On Euler, token count is near chance and "finished normally" reaches 0.66.
- C-0058, from audited experiment E-0047 (stored evaluation of the token gate with shorter-answer selection): the gate improves MathConstruct by 1.87 points for 1.88 thousand extra tokens, but falls back to one attempt on Euler and on OR (the 2,596-problem computation panel).
- C-0031, from audited experiment E-0026 (re-grading the OR panel with a reader independent of the gold answers): Progressive-Hint Prompting gains 0.96 accuracy points, but a utility gain was not demonstrated, and its costs exclude discarded failed-attempt work.

## Current hypotheses
All are reasoning only and untested.
- C-0047, late information: useful signals exist only after the second attempt is bought.
- C-0060, selector bottleneck: under the answer-submitted grouping, the confidence selector would clear 2 points over one attempt where keeping the shorter attempt does not.
- C-0046, sparse disagreement: independent attempts rarely differ usefully. This limits only decisions based on difficulty.
- C-0059, failure kind: observable process failures may be rescued more often than submitted wrong answers. This must use observable groupings only.
- C-0048, evaluation and cost distortion: grading or cost errors inflate the gap. It requires a blinded audit weighted by each pair's contribution, with hindsight choices recomputed after correction.
- C-0051, execution-state confounding: confidence signals may identify execution state rather than answer quality.
- C-0061, imprecision: the held-out learned gate may have a minimum detectable effect above 2 points at 170 problems.

Two quantities stay separate. The population grouping ceiling (an oracle per group) is used for hypothesis tests. The held-out learned-policy value (signs learned on training folds) is used for method claims and for power.

## Tried and dropped
The graveyard covers the following, each with a revival condition:
- reduction menus;
- extra runtime for timed-out sessions;
- operator and witness arms;
- constraint compilation;
- zero-inflated failure models;
- hint-mixture mechanisms;
- provenance-gated hint prompting (imprecise, minimum detectable effect about 4.7 points);
- proof refutation gates;
- donor-lemma recombination;
- single-hole repair;
- numeric-root hints;
- the parked proof resource ladder.

This iteration also dropped two inferences. Grouping by answer correctness was dropped because it is not observable before buying. The claim that independence alone makes gating pointless was dropped because it cannot exclude trace-based gates.

## Open questions and next step
We don't know yet whether the stored records allow any of these tests. The cheapest step is to check eligibility, reconcile costs, and compute power for each endpoint on Euler seeds 1–6. This needs no GPU time if the records qualify; CPU runtime is unverified. The two models disagree on whether the confidence selector panel (seeds 16/17) or the failure-kind grouping comes first.
~~~

## Parking lot
- If the minimum detectable effect turns out above 2 U on Euler, pool Euler with fresh OEIS or AIME problems to raise n. This becomes a design question only after the power computation in shortlist item 1.