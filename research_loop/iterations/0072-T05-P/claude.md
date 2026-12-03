# T05 · Stage P (iteration 72): split off a Stage-0 instrument experiment, and close the seven reviewer objections that blocked the restart bank

## Summary

I re-read the reviewer's iteration-68 rejection of thread T05's design: a fresh, fully logged bank of six attempts per problem on Euler and MathConstruct for testing restart cutoffs. I checked each objection against the runner code (`poc/tir_submit.py`, `poc/tir_prov.py`, `poc/php_eul.py`, `poc/mcst_php.py`). All seven objections hold, and I found two more defects of my own.
- **PHP code path.** The old prereg tied Progressive-Hint Prompting (PHP) to "the E-0026 code", but E-0026 is the PHP baseline for the OR word problems. The Euler PHP is `poc/php_eul.py`, which allows at most two hint rounds, not four. No PHP implementation exists for MathConstruct on this runner.
- **Early stop near the cap.** The runner stops up to 15 tokens before its cap. Replay at a cutoff therefore does not equal a direct run at that cap unless the finalization rule copies this behaviour.

This answer does three things:
- It splits off the **Stage-0 instrument experiment** as the only ticket to queue now (≤ 1 GPU-hour), as the reviewer asked.
- It writes frozen, executable specifications for every point the reviewer called underspecified.
- It adds two cheap competing explanations for the hazard question, which the same bank can test at no extra cost.

I am confident about the code-level facts. I am also confident that the full bank should not be admitted before Stage 0 passes. A rough variance argument (reasoning only) suggests the Euler accuracy contrast cannot be decided at n = 170 problems, so tokens with an accuracy non-inferiority margin should be the primary decision endpoint.

---

## Analysis

### 1. What blocked the design, and what is new

The reviewer rejected the iteration-68 design for seven reasons:
1. PROV2's flag misreads submissions.
2. DeepConf was underspecified.
3. The frontier omitted CAP-ONE (the single attempt stopped at the same cutoff), and its sanity test was wrong.
4. PHP calibration was ordered after the step that needs it.
5. Cutoff finalization and retry accounting were undefined.
6. Audit units were undefined for averaged policies.
7. No dry-run artifacts existed. [OBS:host/rloop/iterations/0068-T05-D/review_final.md]

I verified the PROV2 point in code. `tir_prov.py:19` sets `flag = not pv or finish != "stop"`, while `tir_submit.py:139` sets `finish = "submitted"` on success. Reusing the flag literally would flag every successful submission. [OBS:~/SJ/POSTECH/nlp/poc/tir_prov.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

**New defect A (PHP code path).**
- E-0026 is "PHP-OR-R, the PHP baseline on OR with a gold-independent answer reader". [OBS:host/rloop/experiments/E-0026/prereg.md]
- The Euler PHP is `poc/php_eul.py`: the S0 arm of `tir_submit` unchanged, the paper's hint sentence, and a stop at two consecutive equal answers or after two rounds. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py]
- `poc/mcst_php.py` is for **MathConstraint** with the OWN arm, not MathConstruct. [OBS:~/SJ/POSTECH/nlp/poc/mcst_php.py]
- The old prereg's "4 rounds, E-0026 code" was therefore wrong for both families. MathConstruct PHP must be a new, labelled adaptation.

**New defect B (early stop near the cap).** The runner computes `room = min(CAP − used, ctx − len(ids) − 8)` and stops with `length` when `room < 16`. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] A direct run with cap τ therefore ends at the first completed message with used ≥ τ − 15, without generating the last few tokens. A bank that keeps generating to the 2k boundary sees a different prefix. The finalization function below copies the rule.

### 2. Competing explanations for the submission-hazard pattern (targets C-0113, C-0114)

The question is whether the chance of submitting, per 2,000-token bin, falls as an attempt runs longer. If so, why, and does it matter for where to cut? Four explanations are on the table. Two are already in the ledger; two are new and cost nothing beyond the bank.

| ID | Mechanism (1–2 sentences) | Unique prediction | Falsified by | Prior |
|---|---|---|---|---|
| C-0113 (within-problem decline) | Within a problem, an attempt that has run longer is less likely to submit in the next bin. | Problem-stratified token slope β_W < 0 (95% upper bound < 0), and it survives the controls of C-0149 and C-0150. | β_W lower bound ≥ 0. | Moderate: long attempts plausibly loop [SPEC]. |
| C-0114 (heterogeneity only) | Hard problems have low submission rates throughout, so pooling creates a decline that is absent within problems. | Pooled β_P < 0 while β_W lies inside ±0.20 log-odds per 8k tokens. | β_W interval entirely outside ±0.20. | Moderate: problem difficulty dominates many attempt-level signals in this project [INFER]. |
| **C-0149 (new: turn clock)** | Submission probability depends on the number of completed tool calls, not on tokens. A token-scale decline appears only because later turns are longer. | In a stratified model with both elapsed tokens and completed calls, the token coefficient's interval lies inside ±0.20 while the call coefficient is negative. | Token coefficient < −0.20 with the call count controlled. | Low to moderate [SPEC]. It matters because it would favour cutting by calls rather than tokens. |
| **C-0150 (new, boring: runner mechanics)** | The runner's nudge after an unsubmitted message produces late "second-chance" submissions. Censoring rules for nudges and the 200-call limit shape the slope, not the model. | Treating the first unsubmitted message as a competing termination moves β_W by more than 0.20, or flips its sign. | β_W shifts by less than 0.10 under that recoding. | Moderate: three nudges are allowed per attempt (`tir_submit.py:120-127`) [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]. |

**Discrimination table.** All four columns come from the same bank at zero marginal GPU cost.

| Hypothesis | Pooled slope β_P | Stratified slope β_W | β_W given completed calls | β_W with nudge recoding | Share of first attempts running at 16k (ρ16) |
|---|---|---|---|---|---|
| C-0113 | < 0 | < 0 | < 0 | ≈ unchanged | no prediction |
| C-0114 | < 0 | ≈ 0 | ≈ 0 | ≈ 0 | no prediction |
| C-0149 | < 0 | < 0 | ≈ 0 | ≈ unchanged | no prediction |
| C-0150 | either | either | either | shifts > 0.20 | no prediction |

**Highest information per GPU-hour.** It is not a hazard slope but ρ16, the share of first attempts still running (no submission, no other termination) at 16,000 tokens, measured on the 40-problem calibration slice.

The reason is a simple bound. Under the two-attempt model,

ΔA16 = E[1{running at 16k} · (ã_fresh − Y_late)], so |ΔA16| ≤ ρ16 · |ã − q_late| [INFER].

Here ã is a fresh attempt's success including its fallback, and q_late is the precision of answers that arrive after 16k. If ρ16 is small, no cutoff policy between 16k and 38k can matter, whatever the hazard does.

The hazard questions are diagnostic. Whether to spend about 12 GPU-hours on the bank depends on ρ16. I therefore make ρ16 a computed futility gate on the calibration slice (section 5).

### 3. Solutions: C-0146, the cross-fitted cutoff restart, and its frontier test (C-0117)

**C-0146 is unchanged as a method.**
- **Mechanism:** restart at a completed-request cutoff τ* chosen by problem-fold cross-fitting, or immediately after an unsubmitted termination.
- **Fallback:** attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's.
- **Strongest simple comparators:** termination-triggered RESTART with the identical fallback (RESTART-T-FB), and CAP-ONE(τ). CAP-ONE(τ) tests whether stopping alone explains the gain.
- **Trivial explanations that could fake a gain:**
  - the fallback alone, controlled by RESTART-T-FB;
  - stopping alone, controlled by CAP-ONE;
  - a cutoff tuned on evaluation rows, controlled by cross-fitting inside the bootstrap;
  - accounting and grading artifacts, covered by C-0118.

**Closest prior work, verified this session.**
- short-m@k runs k generations in parallel, halts once the first m finish, and majority-votes over those m [FACT:arXiv:2505.17813]. It cancels by finishing order. C-0146 instead stops by elapsed budget and keeps the abandoned attempt's answer as a fallback.
- Online DeepConf stops traces whose group confidence falls below a threshold set from warm-up traces [FACT:arXiv:2508.15260]. It uses confidence rather than elapsed tokens and needs many traces.

The precise delta is a budget-time restart with an answer fallback, judged against a matched-cost mixture frontier that includes CAP-ONE. Novelty is modest: fixed-cutoff restart is classical in randomized algorithms. That is my recollection from the earlier ledger (Luby et al.), not re-verified this session.

**Frozen frontier definition (fixes objection 3).**

Ā(k) = max over λ ≥ 0, Σλ_b = 1, Σλ_b·K_b ≤ k of Σλ_b·A_b

The maximum runs over the panel ∪ {abstain (0, 0)} ∪ {CAP-ONE(τ) for τ ∈ {8, 12, 16, 24, 38}k}. The frontier gap is g = A_c − Ā(K_c).
- The linear program, the gate thresholds and τ* are refit inside every problem-clustered bootstrap replicate.
- MDE_g = 2.80 · SE_boot(g), where SE_boot is the bootstrap standard deviation of g over cluster resamples with refitting. This is the "bootstrap standard-error calculation" the reviewer asked for. [INFER]

**Power (rule 11), a derived and speculative planning figure.** Model the per-problem accuracy difference D_i as nonzero only for attempts running at 16k, each with outcome-change variance v ≤ 0.5. Then s_D² ≈ ρ16·v/m_eff plus a between-problem term. For ρ16 = 0.2, v = 0.5 and m_eff ≈ 6, s_D ≈ 0.13, so MDE ≈ 2.80 × 0.13/√170 ≈ 2.8 accuracy points [SPEC]. The plausible effect is 1–2 points.

So by rule 11 the Euler accuracy contrast is probably underpowered. The full-bank design therefore makes **tokens (ΔK16) primary, with an accuracy non-inferiority margin of −1.0 point**. Accuracy is descriptive unless the calibrated MDE is ≤ 2.0 points. This replaces the iteration-68 "P1 accuracy" primary.

### 4. Frozen fixes for the reviewer's specification objections

**(a) PROV2-S, an adaptation of the PROV2 gated second attempt to the submit runner.**
- **Termination mapping:** `ok = (finish == "submitted")`.
- **Provenance predicate:** `pv` is true iff the normalized answer value (the submitted s, else the fallback) matches, with the existing `tir_native.provenance` regex, the **full** output of some tool cell executed at or before the terminal event.
- **Flag:** `flag = not ok or not pv`.
- **Acquisition and selection:** buy attempt 2 iff attempt 1 is flagged. Answer with attempt 2 unless it is also flagged, else attempt 1.
- **Labels:** PROV2-S-300, with outputs cut to 300 characters, is a sensitivity row. Neither row is presented as historical PROV2.
- **Fixtures:** 8 cases, {submitted, unsubmitted stop, 200-call limit, error} × {answer printed, not printed}.

**(b) DeepConf-6, an online DeepConf adaptation (every departure labelled).**
- **Traces:** six bank traces in a fixed tuple order. The first 2 are warm-up; the paper uses 16 [FACT:arXiv:2508.15260].
- **Token confidence:** the negative mean log-probability of the top-5 logged tokens.
- **Group confidence:** the mean over a 2,048-token sliding window. A trace's score is its lowest window. A trace shorter than 2,048 tokens forms one window.
- **Threshold s:** the minimum confidence among the top-η% warm-up traces, with the count rounded up.
  - DeepConf-6-low (η = 10%): one trace, so s is the larger warm-up score.
  - DeepConf-6-high (η = 90%): two traces, so s is the smaller warm-up score.
  - Both are panel arms.
- **Online stop:** traces 3–6 are checked at each 2k request boundary and stopped at the first window below s. Stopped traces are charged and do not vote. Checking only at boundaries is a labelled departure; exact-token checking is a sensitivity row.
- **Consensus stop:** after each completed trace, stop if the top weighted-vote share β ≥ 0.95, or after 6 traces.
- **Vote:**
  - keep the top-η% completed traces by confidence, rounded up;
  - weight each trace by its confidence;
  - exclude empty answers;
  - if no votes remain, the answer is empty and scored wrong;
  - ties go to the earliest trace.

**(c) PHP.**
- **Euler:** `php_eul.py` semantics with base = bank attempt j, fresh seeds and at most 2 rounds.
- **MathConstruct:** a new labelled arm, PHP-MC-S0. It applies the same logic to the S0 MathConstruct prompt, with previous answers cut to 1,500 characters as in `mcst_php.py`.
- **Code freeze:** both code paths and commits are frozen in Stage 0.
- **Calibration order:** PHP calibration branches are generated **inside** the calibration slice, before any full-panel precision is computed. This fixes the ordering objection.

**(d) A single `finalize(state, τ)` function, used by both direct execution and replay.**
1. **Stop rule:** τ binds at the first completed message after which used ≥ τ − 15, or at used = τ. This copies `room < 16`.
2. **Completed tool calls:** a tool call whose call token was generated at or before τ is a completed message. It was executed, and a submission it caused counts.
3. **Partial messages:** a message without a stop token by τ is never executed.
4. **Answer:** use `final` = the submission if any. Otherwise take the final-channel text of the **whole current-message buffer**, which is what a direct capped run sees as `text`. If that text contains no `\boxed` and submissions exist, use the last one. This is exactly `tir_submit.py:143-146`.
5. **Context exhaustion:** it is administrative censoring with the same answer rule.

Fixtures cover: a call token exactly at τ; a split final channel; a stop token at τ; used ∈ [τ − 15, τ) at a message boundary; context exit; and a submission in the cell that ends at τ. Each fixture compares the full state (answer, submission flag, used tokens, call and nudge counts), not just the answer.

**(e) Retry accounting.**
- The runner retries `solve()` at most once on an exception (`tir_submit.py:180-184`). This bound is kept.
- If try 1 fails at f generated tokens:
  - a policy with τ ≤ f sees try 1's prefix and is charged τ;
  - a policy with τ > f is charged f plus try 2 capped at τ.
- A failure after the policy's cutoff is never charged to it.
- Total bank spend is a separate resource ledger. Any attempt still unrunnable after the retry is an `error` termination.

**(f) Audit units.**
- **Unit:** a distinct (problem, normalized final-answer string) pair, because grading is a function of that pair.
- **Weight:** each unit's weight in policy π is the sum of the tuple weights (1/|tuples_i|) that select it. A grading correction δ_u therefore maps exactly to Σ_u w_πu·δ_u.
- **Strata:** units with a nonzero weight difference in any contrast used for a conclusion (the cutoff contrasts, C-0146 vs RESTART-T-FB, and the comparators that bind the frontier at K_c), crossed with their current grade.
- **Sampling:** known inclusion probabilities, and a census of any stratum smaller than its requested size. Horvitz–Thompson estimation, with source-problem-clustered bootstrap uncertainty.
- **Reader defects:** a defect that changes agreement, provenance or gate decisions triggers replay **and** refitting of τ*, the gates and the frontier. PHP branches are regenerated.

**(g) Dry run.** This stage is text-only (prompt rule 7), so I queue Stage 0 as its own experiment (Prereg 1). The full bank stays in design until Codex reviews Stage 0's artifacts.

### 5. Full-bank design: kept as design text, not queued

The full bank is the iteration-68 design with these changes:
- the frozen specifications (a)–(f) above;
- CAP-ONE at every cutoff, plus abstention, in the frontier;
- the LP frontier with the three KA4 fixtures;
- PHP calibration inside the slice;
- **ΔK16 primary with a −1.0-point accuracy non-inferiority margin**;
- a **ρ16 futility gate** on the calibration slice: stop a family if 0.3 · ρ16 < the calibrated accuracy MDE **and** ρ16 · (E[min(H, 38k)] − 16k − k_fresh) cannot reach a 1k-token change. Here 0.3 is the assumed largest plausible precision gap |ã − q_late|, H is the attempt's termination point and k_fresh is a fresh attempt's cost;
- the C-0149 and C-0150 hazard controls.

It goes to the queue after Stage 0 passes, via stage A then D.

---

## Open questions

- **Does the instrumented runner pass the finalization, accounting and logprob-logging fixtures?** We don't know yet. Prereg 1 answers it for under 1 GPU-hour.
- **What is ρ16?** It decides whether any cutoff policy can matter. The cheapest check would be a zero-GPU tabulation of first-attempt termination position and cause in the already-generated fresh E-0100 rows (seeds 21–26): those rows record `finish`, `out_tokens` and `unsubmitted_messages` per attempt. This conflicts with the operator's "no more stored-row diagnostics" line, so I ask the PI (escalation, non-blocking). Otherwise the calibration slice measures it.
- **MathConstruct source-cluster count:** read from the manifest in Stage 0.
- **Do the 120b vLLM endpoints return top-5 logprobs alongside `return_token_ids`?** DeepConf-6 depends on it. Stage 0 checks.

## Ranked shortlist

1. **Prereg 1, Stage-0 instrument and dry run (queue now).** It is the only thing blocking the whole thread, and it costs ≤ 1 GPU-hour.
2. **ρ16 futility gate.** This one number bounds every cutoff contrast (C-0144, C-0145, C-0146).
3. **ΔK16 with accuracy non-inferiority (C-0144, C-0145).** It is the decision endpoint once ρ16 shows room.
4. **Frontier gap g with the LP frontier, CAP-ONE and the frozen panel (C-0117).** Descriptive at pilot tier.
5. **Hazard battery (C-0113, C-0114, C-0149, C-0150).** Zero marginal cost and diagnostic only.
6. **C-0118 audit on answer-string units.**

---

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0149","kind":"hypothesis","title":"Submission hazard follows tool-call count","statement":"On fresh Euler attempts with gpt-oss-120b in the standard no-check setting, the problem-stratified hazard of submitting a final answer depends on the number of completed tool calls rather than on elapsed generated tokens, so any token-scale decline in that hazard arises because later turns are longer.","status":"hypothesized","evidence":[],"parents":["C-0100","C-0113"],"predictions":["In a problem-stratified discrete-time hazard model per 2,000-token bin with both elapsed generated tokens and completed tool calls as covariates, the 95% interval of the token coefficient lies inside plus or minus 0.20 log-odds per 8,000 tokens while the call coefficient has a 95% upper bound below zero."],"falsified_by":"A 95% interval of the token coefficient lying entirely below minus 0.20 log-odds per 8,000 tokens with completed calls controlled rejects it; intervals overlapping the band edge are imprecise.","source":"A"}
{"op":"add","id":"C-0150","kind":"hypothesis","title":"Nudge protocol shapes submission hazard","statement":"On fresh Euler attempts with gpt-oss-120b, the shape of the problem-stratified submission hazard in elapsed tokens is produced by the runner's unsubmitted-message nudges, which create late second-chance submissions, rather than by the model's progress within an attempt.","status":"hypothesized","evidence":[{"type":"code","ref":"~/SJ/POSTECH/nlp/poc/tir_submit.py"}],"parents":["C-0100","C-0113"],"predictions":["Recoding the first unsubmitted final message as a competing termination changes the problem-stratified token slope by more than 0.20 log-odds per 8,000 tokens or flips its sign."],"falsified_by":"A recoded-minus-original stratified slope difference whose 95% interval lies inside plus or minus 0.10 log-odds per 8,000 tokens rejects it.","source":"A"}
{"op":"update","id":"C-0114","statement":"On fresh Euler attempts with gpt-oss-120b, a declining pooled submission hazard in elapsed generated tokens coexists with a problem-stratified within-problem slope that is practically negligible, meaning its 95% interval lies inside plus or minus 0.20 log-odds per 8,000 tokens, which is compatible with variation in problem-specific submission propensity producing the pooled decline.","predictions":["The pooled slope has a 95% upper bound below zero while the problem-stratified slope's 95% interval lies inside plus or minus 0.20 log-odds per 8,000 tokens; this is reported as compatible with composition, not as proof of an exactly constant within-problem hazard."],"falsified_by":"A problem-stratified slope whose 95% interval lies entirely outside plus or minus 0.20 log-odds per 8,000 tokens rejects practical negligibility; an interval overlapping the band edge is imprecise; exact constancy of the within-problem hazard is not testable and is not claimed.","notes":"Iteration 72: statement, prediction and falsifier aligned with the equivalence-band decision rule, as requested in the iteration-68 review."}
{"op":"update","id":"C-0144","falsified_by":"A paired problem-clustered 95% interval for restart accuracy at the 16,000-token cutoff minus accuracy at 38,000 tokens with upper bound at or below zero, at an endpoint-specific minimum detectable effect of at most 2 accuracy points, rejects the hypothesis; an interval spanning zero is imprecise; a calibrated minimum detectable effect above 2 points means the accuracy side is untested.","notes":"Iteration 72: falsifier repaired (the iteration-68 text wrongly called a nonnegative lower bound contrary to the prediction). Planning model: |accuracy difference| is at most the share of first attempts still running at 16,000 tokens times the gap between fresh-attempt success and late-answer precision, so a share-at-16k futility gate is computed on the calibration slice; tokens with a minus 1.0-point accuracy non-inferiority margin become the primary decision endpoint because a rough variance model gives an Euler accuracy MDE near 2.8 points at 170 problems."}
{"op":"update","id":"C-0117","statement":"On matched Euler or MathConstruct evaluations with gpt-oss-120b in the no-check setting, a RESTART-family policy's accuracy is at most the budget frontier of the frozen measured panel, defined as the maximum accuracy of any randomized mixture of panel arms, capped single attempts at every frozen cutoff, and abstention whose expected fully charged tokens do not exceed the candidate's.","predictions":["The frontier gap, candidate accuracy minus the linear-programming budget frontier at the candidate's expected tokens with cutoffs, gates and frontier refit inside each problem-clustered bootstrap replicate, has a 95% upper bound at or below zero."],"falsified_by":"A frontier gap whose 95% lower bound lies above zero, with the frontier's minimum detectable effect computed as 2.80 times the bootstrap standard error of the refit gap, rejects the mixture explanation for that frozen panel and family.","notes":"Iteration 72: frontier redefined as a budget-inequality linear program including capped single attempts at every cutoff and abstention; the sanity tests are an exposed-segment mixture with gap exactly zero, a dominated mixture with negative gap and a planted positive-gap candidate."}
{"op":"update","id":"C-0113","notes":"Iteration 72: competing explanations C-0149 (hazard follows tool-call count) and C-0150 (nudge protocol shapes the hazard) are added and are tested in the same bank at no extra generation cost; whether the cutoff can matter at all is bounded by the share of first attempts still running at 16,000 tokens, which is the gating measurement."}
{"op":"update","id":"C-0146","notes":"Iteration 72: comparator semantics frozen through a single cutoff-finalization function shared by direct execution and replay (stop at the first completed message with used tokens at least the cutoff minus 15, copying the runner's room-below-16 rule; completed tool calls count; partial messages never execute; the answer rule copies tir_submit.py lines 143-146 on the whole current-message buffer) and a bounded retry-charging rule (a failure after the cutoff is never charged to the policy)."}
{"op":"update","id":"C-0118","notes":"Iteration 72: the audit unit becomes a distinct problem and normalized-answer-string pair weighted by the tuple weights that select it in each policy, stratified by nonzero weight difference in any concluding contrast (including frontier-binding comparators) crossed with current grade, with censuses of small strata, Horvitz-Thompson estimation and refitting of cutoffs, gates and frontier after any reader correction."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

```concept
flowchart LR
  P[15 dry-run problems: 10 Euler + 5 MathConstruct] --> R["tir_submit S0 runner with 2k chunking and message buffer (changed)"]
  R --> L[full log: token ids, top-5 logprobs, full tool outputs, retries]
  L --> F["finalize(state, tau) shared by replay and direct run (changed)"]
  D[direct 8k-capped run, same problems] --> F
  M[mock LLM fixtures] --> F
  F --> K[KA checks: state equality, accounting, PROV2-S, DeepConf-6, LP frontier]
  K --> T[throughput projection and Codex pre-flight]
```

~~~prereg
# Preregistration — T05 Stage 0: instrumented chunked runner, shared cutoff finalization and frozen policy panel (dry run)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation, gates admission of the full restart bank)
- Target claims: C-0146, C-0117, C-0118 (instrument validity only; no claim status can change), C-0113 / C-0114 / C-0149 / C-0150 (hazard estimator validation)
- Question: does a 2,000-token chunked version of `poc/tir_submit.py`, with a persistent message buffer and a single `finalize(state, τ)` function, reproduce direct capped execution state-for-state on fixtures? Are every request, retry and logprob logged and charged? And what full-bank cost does measured throughput project?
- Execution: Claude implements and runs. Codex reviews the artifacts (pre-flight for the full bank) and never measures.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true (instrument valid) | Predicted outcome if false |
|---|---|---|
| I1: replay through `finalize` equals direct capped execution | 100% state equality (answer, submitted flag, used tokens, calls, nudges) on all mock fixtures at every τ ∈ {8,12,16,24,38}k | any mismatch |
| I2: full accounting | server `usage.completion_tokens` equals logged generated-id counts on every request (0 mismatches); every failed try is present and charged | any mismatch or missing try |
| I3: logprob logging is available | top-5 logprobs present for ≥ 99.9% of generated tokens | below 99.9%, so DeepConf-6 is reported infeasible |
| I4: frozen policy code computes the specified quantities | PROV2-S 8/8, DeepConf-6, LP-frontier (3 cases) and extraction fixtures all pass | any fixture fails |
| I5: estimators recover planted effects | KA2 / KA3 / KA3b recover planted ΔA16, ΔK16 and hazard slopes within their 95% intervals; planted nulls cover 0 | otherwise |
| I6: cost | projected full-bank cost ≤ 14 GPU-hours | > 14 GPU-hours |

No effect size is estimated, so no MDE applies (rule 11 concerns effect estimates). The full bank's MDEs come from its own calibration slice.

```predictions
setting: no_check
tier: pilot
kind: instrument_validation
model: gpt-oss-120b (reasoning medium, S0 prompt)
real_dry_run: {euler: 10, mathconstruct: 5, seeds: [141, 142, 143]}
I1_state_equality_rate: 1.0
I2_accounting_mismatches: 0
I3_logprob_coverage_min: 0.999
I4_fixtures_pass: all
I5_planted_recovery: all_within_95ci
I6_projected_full_bank_gpu_h_max: 14
claim_promotion: none
```

## Design
- **Manipulated variable:** how generation requests are cut. Chunked: `max_tokens = min(room, 2000·ceil((used+1)/2000) − used)`, with a persistent buffer for the current assistant message, parsed only at message end. Direct: the unmodified runner with cap τ.
- **Controlled variables:**
  - model, S0 prompt and TAIL text;
  - T = 1.0, top-p 0.95;
  - the tool driver and the `submit` sandbox;
  - 3 nudges and the 200-call limit;
  - 64k context;
  - grader and normalizer (`ma_effort.ans`, `run_compute.norm`).
  - Request seed = 1000·s + crc(id)%997 + request index.
- **Strongest simple baseline:** the unmodified runner (direct capped run). Exact token identity with it is descriptive only, because vLLM batching is not bitwise reproducible.
- **Frozen in the manifest:**
  - `finalize(state, τ)`:
    - binding at the first completed message with used ≥ τ − 15, or at used = τ;
    - a completed call at or before τ counts, including its submission;
    - partial messages are never executed;
    - answer rule = `tir_submit.py:143-146` applied to the whole current-message buffer;
    - context exit is administrative censoring.
  - Retry rule: at most one retry of `solve()`; a policy is charged a failed try only if the failure occurs before its cutoff.
  - PROV2-S and PROV2-S-300.
  - DeepConf-6-low and DeepConf-6-high, exactly as written in Analysis §4(b).
  - LP frontier with CAP-ONE at every cutoff and abstention.
  - Euler PHP = `poc/php_eul.py` semantics at its git commit; PHP-MC-S0 is a new labelled adaptation.
  - Extraction fixtures (nested braces, equals signs, fractions, digit grouping), agreed with thread T08.
- **Model / data:** 10 Euler problems (the first 10 in SHA-256 order of `T05-72|<id>`) and 5 MathConstruct source problems. Each runs 3 seeds chunked, and seed 141 also runs direct with an 8k cap. Seeds 141–143 are checked to be unused in `results/` and are not bank seeds.
- **Seeds:** 3 real seeds; mock and synthetic tests use 3 RNG seeds each.
- **Known-answer and sanity tests:**
  - **KA1:** a deterministic mock LLM plants submissions, nudges, call-limit and error terminations, a call token exactly at τ, a stop token at τ, used ∈ [τ − 15, τ) at a message boundary, a split header, a split code block, a split final channel, and context exhaustion. Replay must equal direct execution in full state for 100 synthetic attempts × 5 cutoffs.
  - **KA2:** a synthetic bank of 170 × 6 attempts with post-16k precision 0.2 and fresh success 0.5 must recover the analytic ΔA16 and ΔK16. A planted null must cover 0.
  - **KA3:** constant within-problem hazard with heterogeneous problem rates must give β_W covering 0 and β_P < 0. A planted β_W = −0.5 per 8k must be recovered. A planted call-clock hazard (C-0149) must give a token coefficient covering 0.
  - **KA3b:** simulate the runner's competing terminations with a planted slope. The cause-specific estimator must recover it, and the nudge-recoding contrast (C-0150) must recover a planted nudge effect.
  - **KA4:**
    - a mixture on an exposed frontier segment must give g = 0;
    - a mixture strictly below a dominating arm must give g < 0;
    - a planted dominating candidate must give g > 0.
  - **KA5:** accounting (I2).
  - **KA6:** reader and PROV2-S fixtures (I4).

## Metrics
- **Primary:** pass or fail of I1–I6, each reported separately with failing cases listed.
- **Secondary (descriptive only, no inference from n = 15):**
  - per-attempt accuracy, generated, prefill and tool tokens;
  - active-parameter tokens (5.1B × generated);
  - U = 100·acc − 0.5·ktok;
  - termination-cause table by 2k bin;
  - share of attempts running at 16k (ρ16, a descriptive preview only);
  - re-prefill overhead of chunking;
  - throughput in generated tokens per GPU-second.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| I1–I6 all pass and Codex pre-flight passes | Instrument valid; full bank admissible | none | A (record), then D: queue the full bank with calibration and ρ16 futility gate |
| I1 or I2 fails | Replay or accounting invalid as built | none (infeasible as designed) | D: repair the runner, then rerun Stage 0 |
| I3 fails only | DeepConf-6 infeasible on this server | none | D: full bank without DeepConf-6, reported infeasible, not dropped silently |
| I4 or I5 fails | Policy or estimator code wrong | none | D: fix the code, rerun the failing fixtures only |
| I6 fails (> 14 GPU-h) | Full bank too expensive as designed | none | D: reduce to Euler only or 4 seeds, with the MDE recomputed |

## Budget
- **Max GPU-hours:** 1.0 (about 15 × 4 attempts × ≤ 38k tokens, under 2.3M generated tokens in the worst case).
- **Max wall-clock:** 2 hours.
- **On reaching either ceiling:** stop, save artifacts, release GPUs, and remove sandboxes and temporary files.

## Pseudocode
```text
freeze manifest: runner diff, finalize(), retry rule, policy specs (PROV2-S, DeepConf-6, LP frontier, PHP paths+commits),
  reader fixtures (with T08), problem order sha256('T05-72|id'), seeds 141-143 (check unused)
run KA1 (mock), KA2, KA3, KA3b, KA4, KA6 on synthetic data; record pass/fail
start gpt-oss-120b server; check top-5 logprobs + return_token_ids are returned together (I3)
for p in 10 Euler + 5 MathConstruct: for s in 141..143: chunked attempt with full logging
for p in same: direct attempt, seed 141, cap 8k
KA5: usage vs logged ids per request; failed tries present and charged
compare replay(finalize at 8k) vs direct 8k (state fields; descriptive token identity)
project full-bank GPU-h from measured throughput incl. chunk re-prefill (I6)
write artifacts: diff, manifest, fixture report, accounting report, throughput projection, descriptive table
release GPUs; clean temporary files; hand artifacts to Codex pre-flight
```
~~~

~~~brief
**What changed.** The Part A restart experiment is now split. A small instrument check is ready to run first, and the full experiment's open specification problems now have written fixes.

**Question.** Can a modified solver that generates in 2,000-token pieces stand in exactly for runs stopped at any cutoff, with every request, retry and log-probability recorded and charged? And what would the full experiment cost?

**Result.** Both models agree on all seven of the reviewer's objections, and I fixed each one in writing. I also found two mistakes of my own:
- The earlier plan pointed the hint-prompting baseline at the word-problem code. The Euler version allows two rounds, not four, and MathConstruct has no version yet.
- The solver stops up to 15 tokens before its cap, so the replay rule must copy that.

A rough calculation suggests accuracy differences of 1–2 points cannot be resolved on 170 Euler problems. Token savings, with accuracy held within 1 point, become the main test. A new gate stops the full run if too few first attempts are still running at 16,000 tokens for any cutoff to matter.

**Why we think so.** The code facts are checked in the source files. The power figure is reasoning only.

**What would prove it wrong.** Any mismatch between replayed and directly stopped runs, any uncharged request, or a projected cost above 14 GPU-hours.

**Disagreements.** None open. The reviewer has not yet seen these fixes.

**Next.** Run the instrument check: 15 problems, under 1 GPU-hour. The reviewer then checks its outputs before the roughly 12 GPU-hour bank.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts:
- Part A: inference-time answering.
- Part B: reinforcement-learning training.
- Part P: hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- **C-0042 (stored hindsight opportunity).** The audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. It is an opportunity, not an implementable policy.
- **C-0054 (the shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct (audited E-0047). It falls back to one attempt on Euler and word problems.
- **C-0031.** On corrected word-problem evaluation, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Verified papers:**
  - preferring shorter thinking chains (short-m@k: stop once the first m of k parallel chains finish, then vote);
  - Deep Think with Confidence (stop traces whose windowed confidence falls below a warm-up threshold).
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** An unaudited fresh run (E-0100, C-0143) recorded:
- one attempt at 50.7% for 10.5 thousand tokens;
- the existing restart rule at 53.3% for 14.3 thousand;
- ASC-2 (stop when two answers agree, otherwise buy a third) at 54.1% for 27.1 thousand.

Failed-run costs were not charged and the baseline panel was incomplete. The plan is a fresh, fully logged bank of six attempts per problem, generated in 2,000-token pieces so that any cutoff can be replayed exactly. A first instrument check (15 problems, under 1 GPU-hour) must show that replay equals a directly stopped run and that every request is charged.

A simple model shows that a cutoff between 16,000 and 38,000 tokens can change accuracy by at most the share of first attempts still running at 16,000 tokens. That share is the gating measurement. A rough variance estimate suggests 1–2-point accuracy effects are not resolvable on 170 Euler problems, so token savings with accuracy held within 1 point is the main test. Live hypotheses, all reasoning only:
- C-0144: late Euler answers are less precise than restarts;
- C-0145: failed attempts stop early, so the cutoff hardly matters;
- C-0113 and C-0114: a within-problem decline in the submission hazard versus pooling across problems of different difficulty;
- C-0149: the hazard follows tool-call count, not tokens;
- C-0150: the solver's reminder messages after unsubmitted answers shape the hazard;
- C-0117 and C-0118: mixtures of baselines at matched cost, or grading and accounting errors, explain any gain.

The method candidate is C-0146, a cross-fitted cutoff restart with a fixed answer fallback. It is compared with:
- single attempts stopped at the same cutoff;
- the existing restart rule with the same fallback;
- Progressive-Hint Prompting (Euler code with two rounds; a new labelled MathConstruct version);
- short-1@2;
- a six-trace DeepConf adaptation;
- ASC-2;
- a provenance-gated second attempt adapted to the submit runner.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 (reasoning only) cover finish-only and shortness rewards, early forced answering, a frozen-policy null, shuffled-reward controls and continuation of capped attempts.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138, a restart at a cutoff chosen on half the problems. Its rivals are C-0140 (lower reasoning effort is as good) and C-0141 (a gpt-oss-20b-first cascade). No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Part A dropped exact-prefix branching and further stored-row recomputation. C-0132 (restart beats continuing over a fixed window) is parked. The stored-row threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** We don't know yet whether the instrumented runner reproduces direct runs, or what share of first attempts is still running at 16,000 tokens. Next: the Stage-0 check (under 1 GPU-hour), then the reviewed full bank (about 12 GPU-hours) with a futility gate on that share. A zero-GPU tabulation of the existing fresh E-0100 rows could answer the share question sooner, if the PI allows it.
- **Parts B and P** proceed in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0145
    key_solution: C-0146
    why: "Whether failed first attempts stop early (C-0145) decides if any cutoff restart (C-0146) can matter at all; the Stage-0 check and the share-at-16k gate settle it cheaply."
```

## Vote

The thread's only blocker is the missing dry run, and Prereg 1 provides it for at most 1 GPU-hour. Once it is queued, stage A analyses its artifacts. If they pass, D admits the full bank with the specifications written here. Priority stays high because this cheap step unblocks C-0144, C-0145 and C-0146 together. I escalate, non-blocking, on one question: may the zero-GPU tabulation of first-attempt termination position in the fresh E-0100 rows run despite the "no stored-row diagnostics" directive? It could show cheaply that cutoffs cannot matter.

```vote
next: A
focus: [C-0146, C-0145, C-0144, C-0117, C-0118, C-0113, C-0114, C-0149, C-0150]
reason: "Analyse the Stage-0 instrument check (15 problems, under 1 GPU-hour: chunked runner, shared cutoff finalization, full accounting, frozen baselines) before admitting the roughly 12 GPU-hour restart bank."
est_cost_gpu_h: 1
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "Please decide whether a zero-GPU tabulation of where and why first attempts end in the already generated fresh E-0100 Euler rows (seeds 21-26, which record finish cause and tokens per attempt) is allowed despite the 'no more stored-row diagnostics' directive; it could show cheaply that no restart cutoff between 16,000 and 38,000 tokens can matter."
```