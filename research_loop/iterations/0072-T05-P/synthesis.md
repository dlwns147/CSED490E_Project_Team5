# T05 · Stage P (iteration 72), final: Stage-0 instrument ticket, revised after review

## Summary

The reviewer raised eight issues against my draft, and I accept all eight, with one change of my own in (4). I re-read `poc/tir_submit.py` to check the code-level ones. The runner checks `finish == "length"` before it looks at a tool call, and it checks `calls > 200` before it executes one. It also seeds each request with `seed + calls`, not with a request index. My draft's finalization rule and seed schedule were therefore wrong, and I fixed both. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

The reviewer also found that C-0149 and C-0150 already exist in the ledger as reader claims. My hazard hypotheses move to C-0152 and C-0153 and are demoted to descriptive diagnostics. [OBS:knowledge/INDEX.md]

The only ticket to queue now is the Stage-0 instrument check, at ≤ 1 GPU-hour. Its passing means "ready for full-bank design review", not full-bank admission. I am confident about the code facts and the corrected policy-level algebra. The efficacy side stays unresolved: the Euler accuracy contrast is probably underpowered, and Stage 0 estimates no effect.

## Responses to the review (summary)

- **Finalization order and retry charging:** accepted.
  - Replay becomes an event-transition table that follows the runner's order.
  - Replay is compared against the unmodified `solve()` driven by a mocked server.
  - Only requests actually reached are charged.
  - The seed schedule is recorded explicitly, and exactness is scoped to the transition logic.
- **DeepConf-6 consensus:** accepted. Both warm-up traces always finish, stopping consensus is computed over all eligible non-empty traces, and percentile filtering applies only to the final vote.
- **Audit unit:** accepted. The unit is the problem plus the exact grader input. Normalized grouping happens only after grade invariance is validated.
- **Futility gate:** accepted. It is rewritten at the level of complete policy outputs, with the assumed 0.3 precision gap kept only as a sensitivity row.
- **Non-inferiority endpoint:** accepted. A precision calibration is required before any efficacy admission, and otherwise accuracy stays descriptive.
- **Hazard controls:** accepted. Both are descriptive diagnostics, with the call-clock model defined per call.
- **ID collision:** accepted. The new ids are C-0152 and C-0153.
- **Coverage as a deterministic test:** accepted. It is split into exact fixtures and a separate repeated simulation.

## Analysis

### 1. Corrected facts about the reference runner

The unmodified `solve()` handles one request in this order:

1. It computes `room = min(CAP − used, ctx − len(ids) − 8)` and ends with `length` if `room < 16`.
2. It issues the request with `seed + calls` and adds `usage.completion_tokens` to `used`.
3. If the response's `finish_reason` is `length`, it ends. The call is not inspected or executed, even if its token is the last one generated.
4. If the call token is not the stop token, it handles a nudge. After more than 3 unsubmitted messages it ends. Otherwise it appends the nudge and continues.
5. It increments `calls`. If `calls > 200`, it ends with `calls` before executing anything.
6. It executes the tool and reads the submission log. A final submission ends the attempt as `submitted`.

At the end, if no submission was final, the answer is the final-channel text of the last response buffer, or the last submission when that text has no `\boxed`. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

**New defect A (PHP code path).**
- E-0026 is the PHP baseline for the OR word problems, so my iteration-68 text citing "the E-0026 code" for Euler was wrong. [OBS:host/rloop/experiments/E-0026/prereg.md]
- The Euler PHP is `poc/php_eul.py`, with at most two hint rounds. `poc/mcst_php.py` is for MathConstraint, not MathConstruct. MathConstruct PHP must be a new labelled adaptation. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [OBS:~/SJ/POSTECH/nlp/poc/mcst_php.py]

**New defect B (early stop near the cap).** A direct run with cap τ stops once `room < 16`, so replay must copy this behaviour.

**New defect C (found by the reviewer, confirmed in code).** The reference seeds requests by `seed + calls`, while a chunked runner has more requests than calls.

### 2. Competing explanations for the submission-hazard pattern (C-0113, C-0114, and two diagnostics)

The question is whether the chance of submitting, per 2,000-token bin, falls as an attempt runs longer, and whether this matters for where to cut.

| ID | Mechanism | Unique prediction | Falsified by | Prior |
|---|---|---|---|---|
| C-0113 (within-problem decline) | Within a problem, an attempt that has run longer is less likely to submit in the next bin. A negative slope can also arise from fixed fast and slow attempt types. It does not uniquely identify deterioration inside an attempt. | Problem-stratified token slope β_W has a 95% upper bound below 0. | β_W lower bound ≥ 0. | Moderate, speculation. |
| C-0114 (heterogeneity only) | Hard problems submit rarely throughout, so pooling creates a decline that is absent within problems. | Pooled β_P < 0 while β_W lies inside ±0.20 log-odds per 8k tokens. | β_W interval entirely outside ±0.20. | Moderate, reasoning only. |
| **C-0152 (new: per-call clock)** | The submission chance belongs to each completed tool call, so a token-scale decline appears only because later calls are longer. | Under a per-call model, tokens add nothing beyond the number of calls. | Not tested as a cause; it is a descriptive diagnostic. | Low to moderate, speculation. |
| **C-0153 (new, boring: runner mechanics)** | The runner's unsubmitted-message nudges produce late second-chance submissions that shape the slope. | The slope changes when the first unsubmitted message is treated as terminal. | The slope shifts by < 0.10 log-odds per 8k tokens. This reports sensitivity only. | Moderate, because 3 nudges are allowed. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] |

Two restrictions follow from the review:
- **C-0152:** the model is defined per completed call with hazard h per call. The probability of submitting within a token bin is derived as 1 − ∏ over calls in that bin of (1 − h), without conditioning on future call counts. A token-bin covariate model with call counts is not used.
- **C-0153:** recoding changes the risk set and the estimand. It is reported as sensitivity to the termination definition. A causal nudge claim would need a separately registered randomized intervention at eligible message boundaries. That is parked.

Discrimination table (zero marginal GPU cost, descriptive):

| Hypothesis | Pooled slope | Stratified slope | Per-call model hazard h | Slope under first-unsubmitted-terminal recoding |
|---|---|---|---|---|
| C-0113 | < 0 | < 0 | declines or flat | similar |
| C-0114 | < 0 | ≈ 0 | flat | ≈ 0 |
| C-0152 | < 0 | < 0 | flat per call | similar |
| C-0153 | either | either | either | shifts by > 0.20 |

**Highest information per GPU-hour.** It is the share of first attempts that reach the first policy-divergence event, not a hazard slope. The next section defines it.

### 3. Solution C-0146 and the frontier test (C-0117)

**C-0146 (method, unchanged).** Restart at a problem-fold cross-fitted completed-request cutoff τ*, or immediately after an unsubmitted termination. The fallback is attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's.

**Strongest simple comparators and trivial explanations:**
- Termination-triggered restart with the identical fallback (RESTART-T-FB) controls for the fallback alone.
- A single attempt stopped at the same cutoff (CAP-ONE(τ)) controls for stopping alone.
- Cross-fitting inside every bootstrap replicate controls for a cutoff tuned on evaluation rows.
- Accounting and grading artifacts are covered by C-0118.

**Closest prior work, searched in this session.**
- short-m@k runs k generations in parallel, halts once the first m finish, and majority-votes over those m [FACT:arXiv:2505.17813]. C-0146 stops by elapsed budget and keeps the abandoned attempt's answer as a fallback.
- Online DeepConf stops traces whose windowed group confidence falls below a threshold set from warm-up traces [FACT:arXiv:2508.15260]. It needs many traces and uses confidence rather than elapsed tokens.

The delta is a budget-time restart with an answer fallback, judged against a matched-cost mixture frontier that includes CAP-ONE. Novelty is modest, because fixed-cutoff restart is classical in randomized algorithms. That is an unverified recollection from the earlier ledger and is not cited as a reference.

**Frozen frontier.** Ā(k) = max over λ ≥ 0, Σλ_b = 1, Σλ_b·K_b ≤ k of Σλ_b·A_b.
- The maximum runs over the panel, the abstain point (0, 0), and CAP-ONE(τ) for τ ∈ {8, 12, 16, 24, 38}k.
- The frontier gap is g = A_c − Ā(K_c).
- The LP, gates and τ* are refit inside every problem-clustered bootstrap replicate.
- MDE_g = 2.80 · SE_boot(g). [INFER]

**Policy-level algebra (replaces my draft's late-precision bound).**
- Let E be the event of reaching the first decision where the two compared cutoff policies differ, under the actual finalization rule.
- Let Y_τ be the correctness of the *complete* policy output, including its restart and fallback.
- Let C_τ be the fully charged remaining cost.
- Then ΔA = P(E)·E[Y_τ1 − Y_τ2 | E], so |ΔA| ≤ P(E).
- Likewise ΔK = P(E)·E[C_τ1 − C_τ2 | E].
- Both identities include downstream attempts of both policies. They hold only for the pair of cutoffs evaluated. A survival number at 16k says nothing about 8k or 12k cutoffs, so each pair gets its own P(E). [INFER]

The earlier assumed gap |ã − q_late| ≤ 0.3 is now only a sensitivity row. It is not a bound.

**Futility gate for the full bank (per family and cutoff pair, on the calibration slice).** Stop the pair if both hold:
- P(E)'s upper 95% bound is below the calibrated paired accuracy MDE for the registered margin.
- The upper 95% bound of |ΔK| is below 1k tokens.

**Endpoint.**
- Before any efficacy admission, calibrate the paired accuracy standard error on the slice.
- Plan power using the distance between the assumed true accuracy difference and the −1.0-point margin.
- If that precision is inadequate, report accuracy descriptively and leave maintained-accuracy and superiority conclusions unresolved.
- Efficacy needs the lower confidence bound of the accuracy difference to exceed −1 point together with the token-saving criterion.
- This does not replace the positive-accuracy predictions of C-0144 and C-0146. Those keep their own falsifiers and are untested if the calibrated MDE exceeds 2 points.

An earlier rough planning figure put the Euler accuracy MDE near 2.8 points at 170 problems. That figure is reasoning only and not an estimate. [SPEC]

### 4. Frozen specifications, revised

**(a) PROV2-S.** This is an adaptation of PROV2 to the submit runner.
- Termination mapping: `ok = (finish == "submitted")`.
- The provenance predicate `pv` holds iff the normalized answer value (the submission, else the fallback) matches, with the existing `tir_native.provenance` regex, the full output of a tool cell executed at or before the terminal event.
- `flag = not ok or not pv`.
- Buy attempt 2 iff attempt 1 is flagged. Answer with attempt 2 unless it is also flagged, else attempt 1.
- PROV2-S-300, with outputs cut to 300 characters, is a sensitivity row.
- Fixtures: 8 cases, {submitted, unsubmitted stop, 200-call limit, error} × {answer printed, not printed}.

**(b) DeepConf-6, an online DeepConf adaptation (every departure labelled).**
- Six bank traces are generated in a fixed order. Both warm-up traces (the first 2) always finish before any consensus check. The paper uses 16 warm-up traces [FACT:arXiv:2508.15260].
- Token confidence is the negative mean log-probability of the top-5 logged tokens. Group confidence is the mean over a 2,048-token window, and a trace's score is its lowest window.
- The threshold s is the minimum score among the top-η% warm-up traces, rounded up: DeepConf-6-low uses η = 10% (one trace) and DeepConf-6-high uses η = 90% (two traces). Both are panel arms.
- Traces 3–6 are stopped at the first 2k request boundary where the window falls below s. Stopped traces are charged and do not vote. Boundary-only checking is a labelled departure.
- **Stopping consensus** is computed after each completed trace beyond warm-up, over **all** eligible completed non-empty traces before percentile filtering. Stop if the top weighted-vote share ≥ 0.95, or after 6 traces.
- **Final selection** applies the percentile filter, confidence weights, earliest-trace tie-break, and an empty answer (scored wrong) when no votes remain.
- Fixtures: disagreeing warm-up answers must reach adaptive sampling; agreeing warm-ups stop at 2 traces; zero-vote case.
- If a filtered-consensus variant is also reported, its low-η degeneracy (one retained vote) is stated and it is not treated as a substantive online-stopping comparator.

**(c) PHP.**
- Euler: `php_eul.py` semantics with base attempt j, fresh seeds and at most 2 rounds.
- MathConstruct: PHP-MC-S0, a new labelled arm on the S0 prompt, with previous answers cut to 1,500 characters as in `mcst_php.py`.
- Both paths and commits are frozen in Stage 0.
- PHP calibration branches are generated inside the calibration slice, before any full-panel precision is computed.

**(d) Event-transition finalization.**
- **Runner name:** `tir_submit_chunked` (TSC) is a new named runner. It generates in requests of at most 2,000 tokens with a persistent message buffer. It is not claimed to be the reference runner.
- **Transition table:** `finalize(state, τ)` implements the six-step order of section 1. A call token at the end of a response whose `finish_reason` is `length` is not executed. `calls > 200` ends the attempt before execution. The terminal event of a message is decided by the logged finish reason of the request in which it ended, not by token position alone. The binding rule `room < 16` is applied at the loop top.
- **Differential test:** deterministic mocked responses are fed to the **unmodified** `solve()` and to replay, including conflicting `finish_reason`, `stop_reason` and terminal-token cases. Full state is compared. Any intended departure from `solve()` defines a newly named behaviour.
- **Exact-cutoff probe (I7):** if the server could return `stop` or `length` when the stop token is the last allowed token, the real behaviour is measured with a controlled request on the server and written into the table.
- **Seed schedule:** the reference seeds each request with `seed + calls`. TSC uses `seed + calls` on the first chunk of a message and `seed + calls + 1,000,003·j` on chunk j of that message. Both schedules are logged per request.
- **Scope of exactness:** exact replay is established for the transition logic only. Distribution-level equivalence with the reference runner is not claimed. The real dry run compares them descriptively, at n = 15, which is too small to detect distribution differences.

**(e) Retry accounting.**
- The runner retries `solve()` at most once on an exception. This bound is kept.
- A policy is charged for the requests it actually reached before its own finalization. A failure after that point is never charged to it.
- A failed request whose client response is lost is charged from server-side usage when the server reports it, and otherwise is marked **unresolved** and counted in a separate unresolved-accounting ledger. Unresolved tokens are bounded and reported, never dropped.
- Total bank spend is a separate resource ledger. An attempt still unrunnable after the retry is an `error` termination.

**(f) Audit units.**
- **Unit:** a distinct pair of (problem identity, exact grader input). The raw text and each policy's selection weight (the sum of 1/|tuples_i| over tuples selecting it) are retained, so a grading correction δ_u maps to Σ_u w_πu·δ_u.
- **Grouping:** normalized-string equivalents are merged only after grade invariance is validated by running the grader over every raw variant that the normalizer collapses (a zero-GPU fixture in Stage 0, checked again on the full bank).
- **Strata:** the strata are (units with a non-zero weight difference in any concluding contrast, including the comparators that bind the frontier at K_c) × current grade.
- **Sampling:** every potentially relevant unit gets a positive inclusion probability. Stratum sample sizes are frozen **before** full-bank admission. Small strata are censused. Estimation is Horvitz–Thompson with source-problem-clustered bootstrap.
- **Reader defects:** a defect that changes agreement, provenance or gate decisions triggers replay and refitting of τ*, the gates and the frontier. PHP branches are regenerated.

**(g) Validation of estimators.**
- Deterministic correctness uses exact small examples with known answers.
- Interval coverage is a separate repeated simulation, with 200 replicates per planted scenario, fixed seeds and a preregistered tolerance: coverage within [0.90, 0.99] for nominal 95%.
- A failing scenario is never rerun until it passes. It is reported as a failure and investigated.

### 5. Full bank: design text, not queued

The full bank adopts specifications (a)–(g), the policy-level gate, the calibrated noninferiority precision, the hazard diagnostics and the frozen audit strata. It goes to the queue only after Stage 0 passes and Codex has reviewed Stage 0's artifacts, via stage A then D. Success at Stage 0 means "ready for full-bank design review".

## Open questions

- **Does TSC pass the transition-table differential test, the exact-cutoff probe and the accounting and logprob fixtures?** We don't know yet. Prereg 1 answers it for under 1 GPU-hour.
- **What is P(E) for each evaluated cutoff pair?** Unknown. The cheapest check is a zero-GPU tabulation of first-attempt termination position and cause in the fresh E-0100 rows (seeds 21–26). That conflicts with the "no stored-row diagnostics" directive, so I ask the PI (non-blocking). Otherwise the calibration slice measures it.
- **Do the 120b endpoints return top-5 logprobs together with `return_token_ids`?** DeepConf-6 depends on it, and Stage 0 checks it.
- **How many MathConstruct source clusters exist?** The Stage-0 manifest will say.

## Ranked shortlist

1. **Prereg 1, Stage-0 instrument and dry run (queue now).** It is the only thing blocking the thread, and it costs ≤ 1 GPU-hour.
2. **Policy-level P(E) gate per cutoff pair.** It bounds every cutoff contrast in C-0144, C-0145 and C-0146.
3. **Calibrated paired accuracy precision plus token saving** as the efficacy endpoint.
4. **Frontier gap with the LP, CAP-ONE and the frozen panel (C-0117).** Descriptive at pilot tier.
5. **Hazard diagnostics (C-0113, C-0114, C-0152, C-0153).** Zero marginal cost and descriptive.
6. **C-0118 audit on grader-input units.**

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0152","kind":"hypothesis","title":"Submission hazard follows per-call clock","statement":"On fresh Euler attempts with gpt-oss-120b in the standard no-check setting, the chance of submitting a final answer is a property of each completed tool call, so a token-scale decline in the within-problem submission hazard arises because later calls are longer.","status":"hypothesized","evidence":[],"parents":["C-0100","C-0113"],"predictions":["Under a per-call hazard model whose token-bin submission probability is derived from the calls occurring in that bin, the fitted per-call hazard has a 95% interval compatible with a constant, and a token-bin model using derived probabilities shows a within-problem token slope inside plus or minus 0.20 log-odds per 8,000 tokens; this is reported as a descriptive diagnostic only."],"falsified_by":"A per-call hazard whose 95% interval excludes a constant (for example declining with the call index across problems) while the derived token-bin model matches the observed token slope rejects a pure per-call constant; no causal conclusion is drawn either way.","source":"A"}
{"op":"add","id":"C-0153","kind":"hypothesis","title":"Nudge protocol shapes submission hazard","statement":"On fresh Euler attempts with gpt-oss-120b, part of the observed shape of the problem-stratified submission hazard in elapsed tokens is produced by the runner's reminder messages after unsubmitted answers, which allow late second-chance submissions, rather than by the model's progress within an attempt.","status":"hypothesized","evidence":[{"type":"code","ref":"~/SJ/POSTECH/nlp/poc/tir_submit.py"}],"parents":["C-0100","C-0113"],"predictions":["Treating the first unsubmitted final message as a terminal event changes the problem-stratified token slope by more than 0.20 log-odds per 8,000 tokens or flips its sign; this is reported as sensitivity to the termination definition, not as a causal attribution."],"falsified_by":"A recoded-minus-original slope difference whose 95% interval lies inside plus or minus 0.10 log-odds per 8,000 tokens rejects a practical dependence on the termination definition; a causal nudge claim would require a separately registered randomized intervention at eligible message boundaries.","source":"A"}
{"op":"update","id":"C-0114","statement":"On fresh Euler attempts with gpt-oss-120b, a declining pooled submission hazard in elapsed generated tokens coexists with a problem-stratified within-problem slope that is practically negligible, meaning its 95% interval lies inside plus or minus 0.20 log-odds per 8,000 tokens, which is compatible with variation in problem-specific submission propensity producing the pooled decline.","predictions":["The pooled slope has a 95% upper bound below zero while the problem-stratified slope's 95% interval lies inside plus or minus 0.20 log-odds per 8,000 tokens; this is reported as compatible with composition, not as proof of an exactly constant within-problem hazard."],"falsified_by":"A problem-stratified slope whose 95% interval lies entirely outside plus or minus 0.20 log-odds per 8,000 tokens rejects practical negligibility; an interval overlapping the band edge is imprecise; exact constancy of the within-problem hazard is not testable and is not claimed.","notes":"Iteration 72: statement, prediction and falsifier aligned with the equivalence-band decision rule requested in the iteration-68 review; the reviewer found no further target-specific issue."}
{"op":"update","id":"C-0113","notes":"Iteration 72: the narrow reading is kept (a negative within-problem slope can coexist with fixed fast and slow attempt types and does not uniquely identify deterioration during an attempt). Descriptive diagnostics C-0152 (per-call clock) and C-0153 (nudge protocol sensitivity) are tested in the same bank at no extra generation cost; neither is a causal test."}
{"op":"update","id":"C-0144","falsified_by":"A paired problem-clustered 95% interval for restart accuracy at the 16,000-token cutoff minus accuracy at 38,000 tokens with upper bound at or below zero, at an endpoint-specific minimum detectable effect of at most 2 accuracy points, rejects the hypothesis; an interval spanning zero is imprecise; a calibrated minimum detectable effect above 2 points means the accuracy side is untested.","notes":"Iteration 72: falsifier repaired (the iteration-68 text wrongly called a nonnegative lower bound contrary to the prediction). Policy-level identity: accuracy difference equals the probability of reaching the first policy-divergence event times the expected difference in complete-policy correctness given that event, so it is bounded by that probability for the evaluated cutoff pair only. Any efficacy admission requires calibrating the paired accuracy standard error for the minus 1.0-point margin; otherwise accuracy stays descriptive and neither superiority nor maintained accuracy is concluded."}
{"op":"update","id":"C-0117","statement":"On matched Euler or MathConstruct evaluations with gpt-oss-120b in the no-check setting, a RESTART-family policy's accuracy is at most the budget frontier of the frozen measured panel, defined as the maximum accuracy of any randomized mixture of panel arms, capped single attempts at every frozen cutoff, and abstention whose expected fully charged tokens do not exceed the candidate's.","predictions":["The frontier gap, candidate accuracy minus the linear-programming budget frontier at the candidate's expected tokens with cutoffs, gates and frontier refit inside each problem-clustered bootstrap replicate, has a 95% upper bound at or below zero."],"falsified_by":"A frontier gap whose 95% lower bound lies above zero, with the frontier's minimum detectable effect computed as 2.80 times the bootstrap standard error of the refit gap, rejects the mixture explanation for that frozen panel and family.","notes":"Iteration 72: frontier redefined as a budget-inequality linear program including capped single attempts at every cutoff and abstention; sanity tests are an exposed-segment mixture with gap exactly zero, a dominated mixture with negative gap and a planted positive-gap candidate."}
{"op":"update","id":"C-0146","notes":"Iteration 72: comparator semantics are frozen as an event-transition table that preserves the reference runner's order (length termination before tool-call handling, call-limit check before execution, submission detection, then the room check), checked against the unmodified runner with deterministic mocked responses; the chunked runner is a newly named runner whose seed schedule differs from the reference and is logged; retry charging follows only the requests a policy actually reached, with unresolved failed-request usage reported separately."}
{"op":"update","id":"C-0118","notes":"Iteration 72: the audit unit becomes the problem identity plus the exact grader input, with raw text and each policy's selection weight retained; normalized-string grouping is allowed only after grade invariance is validated; strata cover every contrast used for a conclusion and every comparator that could bind the frontier after correction, with positive inclusion probabilities, frozen sizes before full-bank admission, censuses of small strata, Horvitz-Thompson estimation and refitting of cutoffs, gates and frontier after any reader correction."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

```concept
flowchart LR
  P[15 dry-run problems: 10 Euler + 5 MathConstruct] --> R["TSC chunked runner, 2k requests (changed)"]
  M[mocked server responses] --> U[unmodified solve]
  M --> F["finalize: event-transition table (changed)"]
  R --> L[full log: ids, top-5 logprobs, tool outputs, retries, seed schedule]
  L --> F
  U --> K[state-equality and accounting checks]
  F --> K
  K --> S[policy and estimator fixtures + coverage simulation]
  S --> T[throughput projection and Codex pre-flight]
```

~~~prereg
# Preregistration — T05 Stage 0: chunked runner TSC, event-transition finalization and frozen policy panel (dry run)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation; success means "ready for full-bank design review", not admission)
- Target claims: C-0146, C-0117, C-0118 (instrument validity only; no claim status can change), C-0113 / C-0114 / C-0152 / C-0153 (hazard estimator validation)
- Question: does replay through an event-transition `finalize(state, τ)` reproduce the unmodified reference runner's transition logic state-for-state on deterministic mocked responses? Are every request, retry, seed and logprob logged and charged? And what full-bank cost does measured throughput project?
- Execution: Claude implements and runs. Codex reviews the artifacts (pre-flight for the full bank) and never measures.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true (instrument valid) | Predicted outcome if false |
|---|---|---|
| I1: replay equals the unmodified `solve()` in transition logic | 100% full-state equality (answer, submitted flag, finish reason, used tokens, calls, nudges) on every mocked fixture at every τ ∈ {8,12,16,24,38}k, including conflicting finish_reason / stop_reason / terminal-token cases | any mismatch |
| I2: full accounting | server `usage.completion_tokens` equals logged generated-id counts on every request (0 mismatches); every failed try is present; requests whose response was lost are charged from server usage or listed in the unresolved ledger | any mismatch or silent omission |
| I3: logprob logging is available | top-5 logprobs present for ≥ 99.9% of generated tokens | below 99.9%, so DeepConf-6 is reported infeasible |
| I4: frozen policy code computes the specified quantities | PROV2-S 8/8; DeepConf-6 fixtures (disagreeing warm-ups reach adaptive sampling, agreeing warm-ups stop at 2, zero-vote case); LP-frontier 3 cases; extraction fixtures; grader-invariance fixture over normalizer-collapsed variants | any fixture fails |
| I5: estimators are correct and well calibrated | exact small examples give the known answers; repeated simulation (200 replicates per scenario, fixed seeds) has 95% interval coverage within [0.90, 0.99] and recovers planted policy-level ΔA, ΔK, P(E) and hazard slopes | any exact example wrong, or coverage outside the tolerance (reported, never rerun until passing) |
| I6: cost | projected full-bank cost ≤ 14 GPU-hours | > 14 GPU-hours |
| I7: terminal-token behaviour | the server's finish reason for a stop token at exactly the last allowed position is measured and written into the transition table | not measurable, reported and fixtures cover both outcomes |

No effect size is estimated, so no MDE applies (rule 11 concerns effect estimates). The full bank's MDEs come from its own calibration slice, and efficacy admission needs the paired accuracy standard error calibrated for the −1.0-point margin.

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
I5_exact_examples_pass: all
I5_coverage_range: [0.90, 0.99]
I6_projected_full_bank_gpu_h_max: 14
claim_promotion: none
```

## Design
- **Manipulated variable:** how generation requests are cut. TSC uses requests with `max_tokens = min(room, 2000·ceil((used+1)/2000) − used)` and a persistent buffer for the current message. The reference is the unmodified `solve()` with cap τ.
- **Controlled variables:** model, S0 prompt and TAIL text; T = 1.0, top-p 0.95; tool driver and `submit` sandbox; 3 nudges and the 200-call limit; 64k context; grader and normalizer (`ma_effort.ans`, `run_compute.norm`).
- **Seed schedule (recorded for both runners):**
  - The reference seeds request k with `seed + calls`.
  - TSC uses `seed + calls` on the first chunk of a message and `seed + calls + 1,000,003·j` on chunk j. Real stochastic equivalence between the two is not claimed.
- **Strongest simple baseline:** the unmodified runner. Exact token identity is descriptive only, since vLLM batching is not bitwise reproducible.
- **Frozen in the manifest:**
  - `finalize(state, τ)` as the six-step transition table of the analysis (accounting, length termination, message classification and nudges, call-limit check, tool execution and submission detection, room check at the loop top), with the answer rule of `tir_submit.py:143-146`.
  - The retry rule and charging rule of Analysis §4(e).
  - PROV2-S and PROV2-S-300.
  - DeepConf-6-low and DeepConf-6-high as in Analysis §4(b).
  - The LP frontier with CAP-ONE at every cutoff and abstention.
  - Euler PHP = `php_eul.py` semantics at its git commit; PHP-MC-S0 as a new labelled adaptation.
  - The audit unit of Analysis §4(f).
  - Extraction fixtures (nested braces, equals signs, fractions, digit grouping), agreed with thread T08.
  - The policy-level gate: the first policy-divergence event E per evaluated cutoff pair, with ΔA = P(E)·E[Y1 − Y2 | E] and ΔK = P(E)·E[C1 − C2 | E] over complete policy outputs.
- **Model / data:** 10 Euler problems (the first 10 in SHA-256 order of `T05-72|<id>`) and 5 MathConstruct source problems. Each runs 3 seeds under TSC, and seed 141 also runs direct with an 8k cap. Seeds 141–143 are checked to be unused in `results/` and are not bank seeds.
- **Seeds:** 3 real seeds. Mock and synthetic tests use 3 RNG seeds each, and coverage simulation uses 200 fixed seeds per scenario.
- **Known-answer and sanity tests:**
  - **KA1 (differential):** deterministic mocked server responses are fed to the unmodified `solve()` and to replay. Cases include a call token at the end of a `length` response (not executed), `calls > 200` before execution, a stop token at τ, used ∈ [τ − 15, τ) at a message boundary, conflicting `finish_reason` and `stop_reason`, a split header, a split code block, a split final channel, nudges, error terminations and context exhaustion. 100 synthetic attempts × 5 cutoffs, full-state comparison.
  - **KA2 (exact):** a small synthetic bank where P(E), ΔA and ΔK are computable by hand must be reproduced exactly. A planted null gives 0.
  - **KA3 (exact):** constant within-problem hazard with heterogeneous problem rates gives β_P < 0 and a β_W estimate whose planted value is recovered. A planted per-call constant hazard gives a flat per-call fit.
  - **KA3b (exact):** the competing-termination simulation with planted slope and planted nudge sensitivity is recovered by the cause-specific estimator.
  - **KA4 (exact):** a mixture on an exposed frontier segment gives g = 0, a mixture below a dominating arm gives g < 0, and a planted dominating candidate gives g > 0.
  - **KA5:** accounting (I2).
  - **KA6:** reader, PROV2-S and grader-invariance fixtures (I4).
  - **KA7 (coverage):** the repeated-simulation check of I5, separate from the exact examples, with no selective reruns.

## Metrics
- **Primary:** pass or fail of I1–I7, each reported separately with failing cases listed.
- **Secondary (descriptive only, no inference from n = 15):**
  - per-attempt accuracy, generated, prefill and tool tokens;
  - active-parameter tokens (5.1B × generated);
  - U = 100·acc − 0.5·ktok;
  - termination-cause table by 2k bin;
  - preview of P(E) for each evaluated cutoff pair, per family;
  - re-prefill overhead of chunking;
  - throughput in generated tokens per GPU-second.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| I1–I7 all pass and Codex pre-flight passes | Instrument valid; ready for full-bank design review | none | A (record), then D: design the full bank with calibration, paired-precision check and policy-level gate |
| I1 or I2 fails | Replay or accounting invalid as built (infeasible as designed) | none | D: repair the runner, then rerun Stage 0 |
| I3 fails only | DeepConf-6 infeasible on this server | none | D: full bank without DeepConf-6, reported infeasible and not dropped silently |
| I4 or I5 fails | Policy or estimator code wrong | none | D: fix the code, rerun the failing fixtures only |
| I6 fails (> 14 GPU-h) | Full bank too expensive as designed | none | D: reduce to Euler only or 4 seeds, with the MDE recomputed |
| I7 not measurable | Terminal behaviour unresolved | none | D: add both outcomes to fixtures and carry the uncertainty |

## Budget
- **Max GPU-hours:** 1.0 (about 15 × 4 attempts × ≤ 38k tokens, under 2.3M generated tokens in the worst case).
- **Max wall-clock:** 2 hours.
- **On reaching either ceiling:** stop, save artifacts, release GPUs, and remove sandboxes and temporary files.

## Pseudocode
```text
freeze manifest: transition table, finalize(), retry/charging rule, seed schedules, policy specs (PROV2-S, DeepConf-6, LP frontier,
  PHP paths+commits), reader fixtures (with T08), audit unit, problem order sha256('T05-72|id'), seeds 141-143 (check unused)
run KA1 (mock differential vs unmodified solve), KA2, KA3, KA3b, KA4, KA6 as exact tests; record pass/fail
run KA7 coverage simulation (200 replicates per scenario, fixed seeds); record coverage, never rerun selectively
start gpt-oss-120b server; check top-5 logprobs + return_token_ids together (I3); run exact-cutoff probe (I7)
for p in 10 Euler + 5 MathConstruct: for s in 141..143: TSC attempt with full logging
for p in same: direct attempt via unmodified solve, seed 141, cap 8k
KA5: usage vs logged ids per request; failed tries charged or listed unresolved
compare replay(finalize at 8k) vs direct 8k (state fields; descriptive token identity only)
project full-bank GPU-h from measured throughput incl. chunk re-prefill (I6)
write artifacts: diff, manifest, fixture report, accounting report, coverage report, throughput projection, descriptive table
release GPUs; clean temporary files; hand artifacts to Codex pre-flight
```
~~~

~~~brief
**What changed.** The Part A restart experiment is now split into a small instrument check, ready to run, and a full experiment whose design waits for that check. The reviewer's eight objections are all accepted.

**Question.** Can a solver that generates in 2,000-token pieces stand in for runs stopped at a cutoff, with every request, retry and log-probability recorded and charged? And what would the full experiment cost?

**Result.** The reviewer found that my replay rule had the wrong order of events: the original solver ends on a length stop before it looks at a tool call, and it seeds requests differently. I rewrote the rule and test it against the unmodified solver using scripted server replies. Other fixes:
- The confidence-based baseline now always finishes two warm-up runs before any early stop.
- Grading is audited on the exact grader input.
- The question of whether a cutoff can matter is now a probability of reaching the first point where two policies differ.
- Accuracy must meet a calibrated one-point non-inferiority bound, or it stays descriptive.
- Two submission-rate diagnostics moved to new ids C-0152 and C-0153, since the earlier ids were taken.

**Why we think so.** The code order was checked in the source file and by the reviewer. The power argument is reasoning only.

**What would prove it wrong.** Any mismatch between replay and the unmodified solver, any uncharged request, or a projected cost above 14 GPU-hours.

**Disagreements.** None open. One minor point, interval-coverage testing, was handled by splitting it into its own simulation.

**Next.** Run the instrument check: 15 problems, under 1 GPU-hour. Then the reviewer checks its outputs before any roughly 12 GPU-hour bank.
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

Failed-run costs were not charged and the baseline panel was incomplete. The plan is a fresh, fully logged bank of six attempts per problem, generated in 2,000-token pieces so that any cutoff can be replayed. The first ticket is an instrument check (15 problems, under 1 GPU-hour). It must show that replay follows the reference solver's order of events (length stop first, then call limit, then tool execution), checked against the unmodified solver with scripted replies, and that every request and retry is charged.

For any pair of cutoffs, the accuracy difference is the probability of reaching the first point where the two policies differ, times the average difference between their complete outputs, so it is bounded by that probability. That probability, measured per cutoff pair, gates the full run. A rough variance estimate suggests 1–2-point accuracy effects may not be resolvable on 170 Euler problems. Efficacy therefore requires a calibrated one-point non-inferiority bound on accuracy together with token savings, and otherwise accuracy stays descriptive. Live hypotheses, all reasoning only:
- C-0144: late Euler answers are less precise than restarts;
- C-0145: failed attempts stop early, so the cutoff hardly matters;
- C-0113 and C-0114: a within-problem decline in the submission hazard versus pooling across problems of different difficulty;
- C-0152 and C-0153: descriptive diagnostics, namely whether the submission chance is a per-tool-call property and whether the solver's reminder messages shape the rate;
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
- **Part A.** We don't know yet whether the chunked solver reproduces the reference solver's event order, whether every request is charged, or how often first attempts reach the point where cutoff policies differ. Next: the Stage-0 check (under 1 GPU-hour). Passing it means ready for design review of the full bank (about 12 GPU-hours), not automatic admission. A zero-GPU tabulation of the existing fresh E-0100 rows could answer the reach-probability question sooner, if the PI allows it.
- **Parts B and P** proceed in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0145
    key_solution: C-0146
    why: "Whether failed first attempts stop early (C-0145) decides if any cutoff restart (C-0146) can matter, and the Stage-0 check followed by a per-cutoff-pair reach probability settles it cheaply."
```

## Response to the review

```response
- issue: "Cutoff finalization does not follow the reference runner's order (length termination before tool-call handling, call-limit before execution); retry charging does not follow reachable events; chunking changes the seed schedule"
  decision: accept
  reason: "I confirmed in tir_submit.py that length termination and the calls>200 check precede execution and that seeds use seed+calls; finalization is now an event-transition table checked against the unmodified solve() with mocked responses, charging covers only reached requests with unresolved failed-request usage listed separately, and exactness is scoped to the transition logic with both seed schedules logged."
- issue: "DeepConf-6 consensus can stop before warm-up completes and the top-10% filtered consensus degenerates to one vote"
  decision: accept
  reason: "Both warm-up traces always finish, stopping consensus uses all eligible non-empty traces before filtering, filtering applies only to the final vote, and fixtures cover disagreeing warm-ups and the zero-vote case."
- issue: "Normalized-answer audit units are not shown to preserve the raw-input grader's output"
  decision: accept
  reason: "The unit becomes the problem identity plus the exact grader input with policy weights retained; normalized grouping is allowed only after grade invariance is validated, and stratum sizes with positive inclusion probabilities, including frontier-binding comparators, are frozen before full-bank admission."
- issue: "The futility bound substitutes late-submission precision for the complete continuation policy and extends a 16k argument beyond its range"
  decision: accept
  reason: "The gate is rewritten with the first policy-divergence event E and complete-policy outcomes (accuracy difference is P(E) times the conditional difference, bounded by P(E), with the analogous cost identity), evaluated per cutoff pair, with the assumed 0.3 precision gap kept only as a sensitivity row."
- issue: "A one-point non-inferiority endpoint cannot be established by descriptive accuracy and does not test the positive-accuracy predictions"
  decision: accept
  reason: "Efficacy admission now requires calibrating the paired accuracy standard error for the minus 1.0-point margin and a lower-bound criterion alongside token savings; otherwise accuracy stays descriptive with no superiority or maintained-accuracy conclusion, and the existing positive predictions of C-0144 and C-0146 keep their own falsifiers."
- issue: "The call-count adjustment and nudge recoding do not identify the causal mechanisms asserted"
  decision: accept
  reason: "Both are narrowed to descriptive diagnostics: the call-clock uses a per-call hazard with the token-bin probability derived from the calls in that bin, and nudge recoding is reported only as sensitivity to the termination definition; a causal nudge claim would need a separate randomized intervention, which is parked."
- issue: "The new hazard claims reuse the ids C-0149 and C-0150, which already hold reader claims"
  decision: accept
  reason: "I verified both ids in the ledger index; the diagnostics are now C-0152 and C-0153 everywhere, and the existing reader claims are untouched."
- issue: "Requiring every planted 95% interval to cover confuses stochastic coverage failure with an implementation bug"
  decision: accept
  reason: "Deterministic correctness now uses exact small examples, and interval coverage is a separate 200-replicate simulation with fixed seeds and a preregistered tolerance of [0.90, 0.99], with no selective reruns."
```

## Vote

The thread's only blocker is still the missing dry run, and the revised Prereg 1 provides it for at most 1 GPU-hour. Stage A then analyses its artifacts and Codex pre-flights them. If they pass, stage D designs the full bank with the corrected policy-level gate and precision calibration. Priority stays high because this cheap step unblocks C-0144, C-0145 and C-0146 together. I escalate, non-blocking, on one question about a zero-GPU tabulation of the E-0100 rows.

```vote
next: A
focus: [C-0146, C-0145, C-0144, C-0117, C-0118, C-0113, C-0114, C-0152, C-0153]
reason: "Analyse the Stage-0 instrument check (15 problems, under 1 GPU-hour: chunked solver with event-order finalization checked against the unmodified solver, full accounting, frozen baselines) before designing the roughly 12 GPU-hour restart bank."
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
escalate_reason: "Please decide whether a zero-GPU tabulation of where and why first attempts end in the already generated fresh E-0100 Euler rows (seeds 21-26, which record finish cause and tokens per attempt) is allowed despite the 'no more stored-row diagnostics' directive; it could show cheaply how often a restart cutoff can change the outcome at all."
```