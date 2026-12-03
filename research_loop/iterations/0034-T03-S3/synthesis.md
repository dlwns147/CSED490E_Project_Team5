# S3 synthesis, iteration 34, thread T03 (confident-shortcut signals on Euler)

## Summary

Both candidates proposed competing explanations for the thread T03 target. The target has four parts. C-0053 is the latent "confident shortcut" mode. C-0082 says the attempt with more tool calls is the right one. C-0083 says stored final-message confidence is higher on the wrong attempt. C-0084 says minimum-window confidence penalises longer traces. This synthesis merges the two candidates. Candidate A contributed explicit restricted models with their assumptions. Candidate B contributed null, eligibility-selection and route-heterogeneity alternatives and a concrete measurement plan. It also repairs every issue the faithfulness checker raised.

No hypothesis has support from an audited experiment. No claim is promoted, and nothing in the graveyard is revived. The merged recommendation is a fresh, fully logged two-attempt Euler panel whose first endpoint is the paired legacy-minus-content confidence contrast. It is declared able to detect only large effects, and no powered launch has been established.

Notation used throughout:
- i is a problem and Y is validated correctness (1 = right).
- N is the tool-call count.
- Q is the unrounded content-only mean log-probability of the retained final message. Higher means more confident.
- L is the exact legacy logger statistic: the mean of at most the first 64 retained final-message log-probabilities, with missing values dropped and the result rounded to 3 decimals.
- T is the whole-trace mean log-probability.
- In a one-right ("discordant") pair, W is the wrong member and R is the right member.

Directions are kept separate, because a shared symbol caused a fatal sign error in candidate B:
- **Wrong-higher rate for confidence X:** r_X = P(X_W > X_R) + ½P(X_W = X_R). Reversed confidence means r_X > 0.5.
- **Right-higher rate for calls:** s_N = P(N_R > N_W) + ½P(tie). C-0082 predicts s_N > 0.5.

Both rates are averaged within problems first and then across problems.

---

## 1. Convergent points (both candidates; agreement is not evidence)

1. **C-0053 is unresolved and must compete with boring alternatives.** Neither candidate treats the shortcut mode as established. Both list a logging artefact and a length artefact among the alternatives. [OBS:knowledge/claims.jsonl] [INFER]

2. **The restricted shortcut model and what it predicts (stated as in A, with the same structure as B's H1).**
   - **Model.** An attempt carries a binary latent state M (shortcut = 1) with probability π. Calls are N = n − αM + ε_N and content confidence is Q = q + βM + ε_Q, where α, β > 0 are the loadings of the state on calls and confidence.
   - **Assumptions.**
     - The residuals have zero conditional mean given (M, Y).
     - The residuals have **zero conditional covariance given (M, Y)**. This assumption is what makes the prediction sharp.
     - The shortcut state lowers success: p_s = P(Y=1 | M=1) < p_d = P(Y=1 | M=0).
   - **Derived quantities.** Bayes' rule gives d = P(M=1 | Y=0) − P(M=1 | Y=1) = π(1−π)(p_d − p_s)/(p(1−p)) > 0, where p is overall success.
   - **Predictions.**
     - E[N_W − N_R] = −αd.
     - E[Q_W − Q_R] = βd.
     - Cov(N, Q | i, Y=y) = −αβ·π_y(1−π_y), with π_y = P(M=1 | Y=y).
   - **Limits on falsifiability.** The within-cell covariance is strictly negative only while α, β and the mode overlap π_y(1−π_y) are bounded away from zero. A near-zero covariance therefore cannot exclude an arbitrarily weak mixture. A falsification test needs independently justified lower bounds on α, β and π_y(1−π_y), and neither candidate supplies them. Numerical restrictions are **explicitly deferred** to S4/S1. They must be fixed before any covariance test counts as a falsifier. A negative covariance would reject candidate A's zero-covariance alternative (point 3 of the Divergent section), but it remains compatible with shared influences other than a binary state. [INFER]

3. **The legacy confidence statistic may carry a logging artefact.**
   - **Logger facts.** The ledger records that the logger keeps at most 64 values, drops missing values, rounds to 3 decimals and stores no token identities. Structural tokens such as `<|message|>` may open the retained slice. This is a reported code-review finding; this synthesis did not verify it against the implementation. [OBS:knowledge/claims.jsonl C-0083] [OBS:prev/synthesis.md]
   - **Model.** Write k_c and Q for the count and mean of the content values, and k_s and μ_s for those of the structural values, with h = k_s/(k_c + k_s). Then the unrounded legacy value is L_raw = Q + h(μ_s − Q).
   - **Consequence.** Since μ_s ≈ 0 > Q, a shorter content portion raises L_raw. A wrong final message that is merely shorter could look more confident. [INFER]

4. **Minimum-window confidence (C-0084) has a mechanical length component.** Both candidates expect some length dependence. Its size on real traces is unknown. [OBS:knowledge/claims.jsonl C-0084] [INFER]

5. **The legacy-versus-content contrast on freshly logged attempts is the first measurement.** Both rank it first. It reuses identical trajectories, so it needs no extra model continuation. [INFER]

6. **No method or architecture change is proposed.** Any later report must give accuracy and fully charged thousands of tokens (ktok), with U = 100·accuracy − 0.5·ktok as a secondary summary. [OBS:CHARTER.md]

## 2. Divergent points (only one candidate; survived review, repaired where reviewers required)

1. **(A) Separate outcome-linked call and confidence signals (new C-0089).**
   - **Model.** N = n + α′Y + ε_N and Q = q − β′Y + ε_Q, with α′, β′ > 0 and zero conditional residual mean and covariance. This is an outcome-conditioned **statistical** alternative, not a causal claim that later correctness causes earlier calls. Reviewer R1 asked that it not be presented as a mechanistic consequence. [INFER]
   - **Predictions.**
     - E[N_W − N_R] = −α′.
     - E[Q_W − Q_R] = β′.
     - Cov(N, Q | i) = −α′β′p(1−p), but Cov(N, Q | i, Y) = 0.
   - **Directional falsifiers (restored).**
     - An absent or reversed mean contrast contradicts the directional model. That means E[N_W − N_R] ≥ 0 or E[Q_W − Q_R] ≤ 0, with intervals excluding the prespecified material effect.
     - Reproducible residual covariance outside a prespecified equivalence region contradicts conditional independence. [INFER]
   - **Tension with E-0040 (raised by reviewer R2).** E-0040 is the audited stored-attempt trace diagnostic. It reported Euler calls and tokens near 0.5 within pairs. [OBS:E-0040] Both this model and the shortcut model predict E[N_W − N_R] < 0 in their restricted forms. A near-chance call rate is therefore in tension with both, unless the effect is small or the E-0040 population differs from the C-0082 eligible population. Neither candidate resolved this, and both priors are lowered accordingly.

2. **(A) Execution-state composition (existing C-0051, no new claim).**
   - **Model.** Write G for the execution state (recipe, continuation, seed block, session lineage) and X = (N, Q, L). If P(Y=1 | i, G, X) = p_iG, then Cov(X, Y | i) = Cov_G(E[X | i, G], p_iG). For exchangeable attempts matched on (i, G), any fixed ranking has rate 0.5.
   - **Prediction.** Apparent discrimination disappears within genuinely matched states. Matching must include session lineage; a seed ID alone is not enough.
   - **Effect on the panel.** A fresh panel generated under one frozen recipe largely controls this by design, as reviewer R2 noted. [OBS:knowledge/claims.jsonl C-0051] [INFER]

3. **(A) Exact minimum-window formula, narrowed as the checker required.**
   - **Within one trace** (this follows from the definition): adding windows cannot raise the minimum of that trace. [INFER]
   - **Across independent traces** (this is hypothesized and conditional): suppose window values are **continuous, independent, and identically distributed both within and across the two traces**, with cumulative distribution F_i. Then P(Z_J > z) = [1 − F_i(z)]^J and P(Z_R > Z_W | J_R, J_W) = J_W/(J_R + J_W). Equal counts give 0.5. [INFER]
   - **Caveat.** The project's sliding windows overlap, so the formula need not hold. Within-trace monotonicity does **not** establish that an independently generated longer trace has lower confidence. That across-trace length effect remains C-0084's hypothesis. Failure of the independent-window approximation does not falsify every length effect. [OBS:knowledge/claims.jsonl C-0084] [INFER]

4. **(A) Scoping of the artefact falsifier.**
   - A validated content reversal (r_Q > 0.5, outside a prespecified equivalence region) falsifies only the **artefact-only** account. A structural-token contribution can coexist with it. [INFER]
   - Reviewer R1's repair: "identical wrong/right content distributions ⇒ r_Q = 0.5" also requires exchangeability or conditional independence of the pair, not only equal marginal distributions. [INFER]

5. **(B) Route heterogeneity (new C-0091).** Euler problems admit brute-force (many calls) or closed-form (few calls) routes, and which route is reliable varies by problem. Opposite-signed problem effects could therefore cancel to a pooled s_N ≈ 0.5. [SPEC] Reviewer R1 required two repairs:
   - The dispersion test must model pair dependence, because pairs reuse attempts, rather than compare against a naive binomial variance.
   - The route label must be defined before outcomes are seen. A label taken from the same attempt is not an independent problem characteristic.

6. **(B) Collider from the eligibility filter (new C-0092).** C-0082 keeps only pairs where both members finished with raw reason `"stop"` and submitted. If effort raises both correctness and the risk of truncation or non-submission, the filter can distort s_N. [INFER] "Finished normally" is itself about 0.66 right on Euler, which is the precondition for this mechanism. [OBS:E-0040] Reviewer R1's repair: **the direction of the bias is not determined** without a joint model of effort, correctness and termination. The prediction is therefore that filtered and unfiltered s_N **differ**, not that one exceeds the other. B's prediction that s_N depends on the generation cap needs a second cap arm, which the recommended panel does not include. [INFER]

7. **(B) No within-problem information (new C-0093).** Given the problem, (N, Q, L, T) are independent of correctness. The C-0083 reversal would then be small-sample noise on Euler seeds 14–17. C-0083 has never passed a power gate. [OBS:knowledge/claims.jsonl C-0083] Reviewer R1's repair: this is a **feature–correctness independence** null. It is separated from evaluation errors (point 8) and is not implied by exchangeability alone.

8. **(B) Grader or gold errors in Euler discordant pairs (new C-0094; restricted as the checker required).** Earlier apparent signals on other families came from grader defects (E-0004, E-0005, E-0006, E-0011). [OBS:CHARTER.md] Euler's exact-integer gold makes this less likely, but it is unchecked.
   - **Falsifier.** A representative (or appropriately weighted) audit of discordant pairs whose uncertainty bound excludes a prespecified material contribution.
   - **What a finite sample shows.** Finding no flips in a fixed, unweighted sample supports only a claim about that fully audited sample. An insufficiently informative audit is reported as **imprecise**, not as a falsification.

9. **(B) Prefix-fork persistence (measurement M5).** Forking continuations from about the first 2,000 tokens of an attempt tests whether the (N, Q) pair persists. Reviewer R1's repair: persistence can also come from a persistent route, ordinary progress or an early error, so it **does not uniquely identify** a shortcut state. The fork state restoration is also not yet runnable.

10. **(B) Explicit reporting comparators (restored).** Every arm is reported as an (accuracy, mean ktok) point next to three baselines, each charged for its own requests and retries:
    - **ONE:** keep the first attempt.
    - **CONF-TAIL:** the existing tail-confidence selector.
    - **ASC-2:** the project's two-attempt agreement baseline.

    U is a secondary summary.

11. **(B) Notifications to other threads, downgraded from "contamination" per reviewer R1.**
    - **T02** (the selector-ceiling thread) uses CONF-TAIL. Whether CONF-TAIL shares the legacy or minimum-window statistic has not been mapped.
    - **T04** (C-0050, censored execution provenance) studies a different censoring mechanism.

    Both threads are notified of possible relevance only.

## 3. Conflicts (not resolved by argument)

| Conflict | A's position | B's position | Cheapest resolving action and cost |
|---|---|---|---|
| Can a five-attempt instrument check kill the logging-artefact hypothesis? | No: rounding and missing values remain, and five attempts say nothing about the population. Reviewer R1 agrees. | Yes, if no structural token enters the window. | Read the logger implementation (`poc/lp_session.py` and the writer) for whether structural tokens can enter the slice. This is CPU-only. The five attempts then serve as an instrument check, not a falsifier. B's cost of under 0.5 GPU-hours is an **unverified estimate**. |
| Is r_L ≠ r_C unique to the artefact hypothesis? | No: an artefact and a genuine content reversal can coexist. | Yes. | Settled by the logic of the models, recorded here: a nonzero contrast alone cannot establish the artefact-only account. Measurement: report r_L, r_Q and the exact structural term together. |
| Prior for the shortcut mode | Medium. | Low–medium, because E-0040 calls are near chance. | Measure filtered and unfiltered s_N on the fresh panel, at no extra cost beyond the panel. |
| Scope of the first measurement | Legacy-versus-content contrast only. | One panel computing M1 to M3. | No conflict about the first endpoint. Whether M2 and M3 add enough is settled by the panel's own preregistration, CPU only. |
| Are there enough stored pairs per problem for a dispersion check? | — | Too few. | Reviewer R2 says Euler seeds 1–6 and 14–17 may give several pairs per problem. Run a zero-GPU count of discordant pairs per problem in stored Euler rows. |

## 4. Dropped items

- **B's fatal sign error** (shared r_X with "s_N > 0.5" written as r_N > 0.5, and a falsifier at r_N ≤ 0.5). It is repaired by separate notation, not kept as written. Reason: fatal flaw (R1).
- **B's bimodality prediction for the shortcut mixture.** A mixture need not be bimodal. Reason: unsupported (R1).
- **B's claim that a five-attempt check "kills" the artefact hypothesis.** Reason: fatal flaw (R1). It is kept only as an instrument check.
- **B's "C-0083 is reclassified as a logger artefact if true".** Reason: overclaim (R1, R2, and the previous synthesis).
- **B's σ√(2 ln k) Φ-shift with k ≈ length/1,024.** It assumes independent windows and a stride of 1,024. Reason: wrong arithmetic (R1, R2). The direction of the length effect is kept.
- **B's "fixed-K windows remove the length effect".** A fixed count changes both the aggregation rule and the window positions. Reason: not isolating (R1). The fixed-count comparison is kept only with positions controlled.
- **Reviewer R2's objection that A misstated C-0053 as "imprecise".** The ledger's C-0054 statement does record C-0053 as "imprecise in all three families", so A's wording is faithful to the ledger. The objection is dropped.

## 5. Ranked shortlist

**Hypotheses** (with prior):
1. **C-0090, logging artefact, partial contribution.** Prior medium–high for some contribution, low for a complete explanation. It has the cheapest and most direct test.
2. **C-0093, no within-problem information.** Prior medium–high. It is consistent with E-0040's near-chance calls and tokens.
3. **C-0084, minimum-window length effect.** Prior high that some effect exists, unknown that it matters. It follows from the definition.
4. **C-0092, eligibility-filter selection.** Prior medium. It can be tested on the same panel at no extra cost.
5. **C-0091, route heterogeneity.** Prior medium. It needs at least 4 attempts per problem, or the stored-row count.
6. **C-0051, execution-state composition.** Prior medium as a historical confound. A fresh panel largely controls it.
7. **C-0089, separate signals,** and **C-0053, shortcut mode.** Prior low–medium, because of the tension with E-0040. Separating them needs repeated attempts within (problem, correctness) cells.
8. **C-0094, evaluation errors.** Prior low on Euler. It is a prerequisite audit (rule 14), not a competitor to rank.

**Measurements:**
1. **Paired legacy-minus-content contrast.** D_i is the mean over eligible pairs in problem i of [win(L_W, L_R) − win(Q_W, Q_R)], with win(x, y) = 1[x > y] + ½·1[x = y]. Report it with r_L, r_Q, r_T (whole trace, retained as reviewer R1 required) and the exact structural term.
2. **Filtered versus unfiltered s_N on the same panel.**
3. **Minimum-window rate by "right member longer?" stratum, plus a position-controlled fixed-count comparison.**
4. **Dispersion and conditional covariance.** These need at least 4 attempts per problem, so a different sampling design. Their data requirements differ from the paired endpoints.
5. **Prefix forks.** Not runnable yet.

**Prerequisites:**
- A predetermined disagreement audit against complete outputs, gold answers and specifications (rule 14).
- Full logging: token identities, aligned probabilities with no missing value silently turned into zero, finish reasons, truncation, complete tool outputs, retries and execution provenance.

**Precision.** MDE ≈ 2.80·s_D/√n over n problem clusters.
- B's worst case, s_D ≤ 0.5 at about 40 discordant problems, gives MDE ≈ 0.22. It is an illustration for a bounded rate. It does **not** establish precision for D_i, the filter contrast or a covariance (R1).
- Estimating s_D after the panel starts is not a prospective gate unless a separate pilot and decision rule are preregistered.
- Pair counts cannot substitute for problem counts.
- B's figure of up to about 8 GPU-hours for the panel is an unmeasured allocation from iteration 31.

### Discrimination table (merged from both candidates; cells are predictions of the restricted models; "—" = no prediction from that model)

| Hypothesis | M1: r_L vs r_Q on the same attempts (and r_T) | M2: minimum-window strata and position-controlled fixed count | M3: s_N filtered vs unfiltered | M4: dispersion / Cov(N, Q given i, Y), ≥4 attempts per problem | M5: prefix-fork persistence | M6: matched execution state |
|---|---|---|---|---|---|---|
| C-0053 shortcut | r_Q > 0.5 (artefact may add) | — | s_N > 0.5 in both | Cov = −αβπ_y(1−π_y) < 0 given overlap; common sign | persists (not unique) | differences remain |
| C-0089 separate signals | r_Q > 0.5 | — | s_N > 0.5 in both | Cov given Y = 0; marginal Cov < 0 | — | differences remain |
| C-0090 artefact-only | r_L > 0.5, r_Q = 0.5 under pair exchangeability; structural term accounts for the shift | — | — | — | — | artefact remains |
| C-0084 window-only | — | strata differ; 0.5 at equal counts under the exchangeable model | — | — | — | effect remains |
| C-0092 eligibility selection | — | — | filtered ≠ unfiltered (direction unspecified) | — | — | — |
| C-0091 route heterogeneity | — | — | pooled ≈ 0.5 | overdispersion beyond the pair-dependence model; sign tracks the pre-defined route | route persists, Q not linked | — |
| C-0093 no information | r_L ≈ r_Q ≈ r_T ≈ 0.5 | ≈ 0.5 | ≈ 0.5 in both | no excess dispersion | not persistent | — |
| C-0051 state composition | need not vanish | — | — | — | — | all rates → 0.5 |

No single cell proves a causal mechanism. The highest discriminative power per GPU-hour comes from one fresh two-attempt panel computing M1 to M3, gated by the logger-implementation reading. It separates the artefact-only, window-only, eligibility-selection and null hypotheses. Separating the shortcut model, the separate-signals model and route heterogeneity needs M4 or M5 later.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0089","kind":"hypothesis","title":"Separate outcome-linked call and confidence signals","statement":"Within standard no-check Euler attempts, tool-call count and content-only final-message confidence each differ by correctness (right attempts make more calls, wrong attempts are more confident) but are conditionally uncorrelated given problem and correctness, so their marginal negative association needs no shared latent shortcut state.","status":"hypothesized","evidence":[],"parents":["C-0053"],"predictions":["On a freshly logged Euler panel, the mean within-pair call difference wrong-minus-right is negative and the mean content-confidence difference wrong-minus-right is positive, while the covariance of calls and content confidence within problem-and-correctness cells lies inside a prespecified equivalence region around zero."],"falsified_by":"A mean wrong-minus-right call difference at or above zero or a mean content-confidence difference at or below zero with intervals excluding the prespecified material effect, or a reproducible within-cell calls-confidence covariance outside the prespecified equivalence region.","source":"A"}
{"op":"add","id":"C-0090","kind":"hypothesis","title":"Logger composition inflates legacy final-message confidence","statement":"The legacy Euler final-message confidence (mean of at most 64 retained log-probabilities, missing values dropped, rounded to 3 decimals) includes near-deterministic structural tokens whose weight grows as the content portion shrinks, so part or all of any wrong-higher legacy confidence rate reflects message composition rather than content confidence.","status":"hypothesized","evidence":[{"type":"log","ref":"knowledge/claims.jsonl"}],"parents":["C-0083"],"predictions":["On freshly logged Euler pairs with aligned token identities, the problem-averaged paired contrast between the legacy wrong-higher rate and the content-only wrong-higher rate is positive, and the exact structural-token term accounts for the mean legacy-minus-content shift."],"falsified_by":"The artifact-only version is falsified by a content-only wrong-higher rate above 0.5 outside a prespecified equivalence region; a material legacy contribution is excluded only by a paired legacy-minus-content contrast whose interval lies inside a prespecified equivalence margin; a small instrument sample without structural tokens does not falsify either version.","source":"both"}
{"op":"add","id":"C-0091","kind":"hypothesis","title":"Problem-dependent route reverses the call signal","statement":"On Euler, whether more tool calls marks the right attempt depends on the problem's reliable solution route (enumeration versus closed form), so opposite-signed problem effects cancel to a pooled more-calls-is-right rate near 0.5 even though calls carry within-problem information.","status":"hypothesized","evidence":[],"parents":["C-0082"],"predictions":["With at least four attempts per Euler problem, the between-problem variance of the per-problem more-calls-is-right rate exceeds the variance expected under a common rate given a model of pair dependence, and its sign tracks a route label defined before outcomes are inspected."],"falsified_by":"Between-problem dispersion of the per-problem more-calls-is-right rate within the dependence-adjusted expectation under a common rate, or no interaction between the pre-defined route label and which member is right.","source":"B"}
{"op":"add","id":"C-0092","kind":"hypothesis","title":"Finish-and-submit filter distorts the call signal","statement":"Because tool-call effort on Euler may raise both correctness and the risk of truncation or non-submission, restricting discordant pairs to members that finished with raw reason stop and submitted an answer changes the more-calls-is-right rate relative to the unfiltered population, in a direction set by the joint effort-correctness-termination law.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0082"],"predictions":["On a fresh Euler panel, the problem-weighted more-calls-is-right rate computed with the finish-and-submit filter differs from the rate computed without it (non-finishing members counted as wrong) by more than a prespecified margin."],"falsified_by":"Filtered and unfiltered more-calls-is-right rates whose paired difference interval lies inside a prespecified equivalence margin on an adequately powered panel.","source":"B"}
{"op":"add","id":"C-0093","kind":"hypothesis","title":"No within-problem trace information on Euler","statement":"Given the problem, Euler attempts' tool calls, legacy, content-only and whole-trace confidence are independent of correctness, so the C-0083 confidence reversal is small-sample noise on seeds 14 to 17.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0053"],"predictions":["On a fresh Euler panel, the more-calls-is-right rate and the legacy, content-only and whole-trace wrong-higher rates all have clustered intervals inside a prespecified equivalence margin around 0.5."],"falsified_by":"Any of these problem-weighted rates with a clustered bootstrap interval excluding 0.5, or between-problem dispersion beyond the dependence-adjusted common-rate expectation.","source":"B"}
{"op":"add","id":"C-0094","kind":"hypothesis","title":"Evaluation errors in Euler discordant pairs","statement":"Part of the apparent within-pair trace signal on Euler discordant pairs may come from grader or gold-answer errors that flip which member is recorded as right.","status":"hypothesized","evidence":[],"parents":["C-0083"],"predictions":["A representative or appropriately weighted audit of Euler discordant pairs against complete outputs, gold answers and problem specifications finds label flips at a rate whose interval includes a prespecified material contribution."],"falsified_by":"A representative or appropriately weighted audit whose uncertainty bound on the label-flip contribution excludes the prespecified material contribution; finding no flips in a fixed unweighted sample supports only a claim about that audited sample, and an uninformative audit is reported as imprecise.","source":"B"}
{"op":"update","id":"C-0053","status":"hypothesized","notes":"Iteration 34: the restricted model (binary state with call loading alpha and confidence loading beta, zero residual covariance given state and correctness) predicts within-cell covariance -alpha*beta*pi_y(1-pi_y); it is falsifiable only with independently justified lower bounds on alpha, beta and mode overlap, which are deferred to S4/S1. Its negative mean call contrast is in tension with E-0040's near-chance Euler call rate."}
{"op":"update","id":"C-0084","status":"hypothesized","notes":"Iteration 34: within one trace adding windows cannot raise its minimum; the across-trace win probability J_W/(J_R+J_W) holds only for continuous windows that are independent and identically distributed within and across traces, which overlapping sliding windows violate, so the across-trace length effect stays hypothesized."}
{"op":"update","id":"C-0083","status":"hypothesized","notes":"Iteration 34: the test must report legacy, content-only and whole-trace wrong-higher rates together; a nonzero legacy-minus-content contrast alone cannot establish an artifact-only account (see C-0090)."}
```

```threads
threads:
  - problem: C-0070
    key_hypothesis: C-0071
    key_solution: null
    why: "Whether a trace reward keeps correctness information after controls decides whether label-free training is worth testing at all."
  - problem: C-0024
    key_hypothesis: null
    key_solution: null
    why: "Policy utility with a changed reader remains unidentified; no live hypothesis targets it this iteration."
```

~~~brief
**What changed.** The confident-shortcut puzzle on Project Euler is now framed as eight competing explanations with explicit predictions, instead of one untested story.
**Question.** On Euler, why do tool-call counts and response length pick the correct attempt only about half the time (the audited E-0040 trace diagnostic), and is the stored final-message confidence really higher on wrong attempts (C-0083, never tested with enough power)?
**Result.** The leading alternatives to a hidden "shortcut mode" (C-0053) are:
- a logging artefact in the old confidence statistic, which includes formatting tokens and is rounded;
- a length artefact in minimum-window confidence;
- a selection effect from keeping only attempts that finished and submitted an answer;
- no information at all;
- different solution routes per problem;
- differences in execution state;
- separate call and confidence signals.

Grader errors are a prerequisite check.
**Why we think so.** Reasoning only. No explanation has experimental support.
**What would prove it wrong.**
- A content-only confidence reversal kills the pure-logging account. It does not kill a partial logging contribution.
- A precise equivalence result on the paired old-versus-content ranking contrast excludes a material logging effect on ranking.
- A near-zero call–confidence covariance cannot rule out a weak shortcut mixture unless strength bounds are fixed first.

**Disagreements.** One model thinks a five-attempt logging check could kill the logging explanation; the other does not. The two models also differ on how plausible the shortcut mode is.
**Next.** First read the logger code (CPU only). Then run one fresh, fully logged two-attempt Euler run that compares old versus content-only confidence, minimum-window strata, and the call rate with and without the finish filter. It is budgeted at up to about 8 GPU-hours, which is not a measured figure, and it can detect only large effects (about 22 percentage points in the worst case).
~~~

~~~research-md
# Mathematical computation without a checker — research overview

## Problem
The project seeks methods that improve mathematical computation on the accuracy–tokens trade-off.
- **Part A** changes inference-time generation, selection or stopping.
- **Part B** changes the model through reinforcement learning.

The standard setting gives only the problem, the attempts and their traces. There is no external checker and no assumed self-built test. Accuracy and fully charged thousands of tokens are primary. Utility, U = 100·accuracy − 0.5·thousands of tokens, is the secondary summary.

C-0070 (label-free training benefit) is the Part B question. It is compared against the untrained model, gold-answer reinforcement learning with verifiable rewards, and majority-vote test-time reinforcement learning on the same problems.

Thread T03 asks whether wrong Euler attempts come from a confident shortcut mode (C-0053) that makes effort and confidence signals misleading.

## What is established
- **C-0042 (recorded hindsight opportunity),** supported by the audited experiment E-0035 (stored-attempt hindsight analysis). It shows opportunity above the 2.0-utility-unit threshold under recorded labels and tokens. It does not establish an implementable policy.
- **C-0054 (shorter-attempt discrimination),** supported by the audited experiment E-0040 (stored trace comparison). Under recorded labels and the registered null assumptions, the shorter attempt is the correct one at a rate of 0.661, against chance 0.5 (simultaneous interval 0.545 to 0.770). This holds on MathConstruct problems with observed discordance (276 problems, stored seeds 1–12). The same analysis left the question imprecise on Euler and OR, and left C-0053 imprecise in all three families. On Euler it found tool calls and tokens near chance.
- **C-0058 (token gate with shorter-answer selection),** supported by the audited experiment E-0047 (stored evaluation of the token gate and shorter-attempt policy). It met its scoped MathConstruct efficiency criterion. No Euler improvement is established.
- **C-0031 (corrected hint-prompting comparison on OR),** supported by the audited experiment E-0026. It shows no utility advantage over the agreement baseline.
- **Verified paper:** *TTRL: Test-Time Reinforcement Learning* (arXiv:2504.16084) supplies the majority-vote training baseline. This is external evidence, not a project result.

## Current hypotheses
**Part B.** All of these are untested by any project training run.
- C-0071: reward transfer.
- C-0072: wrong-mode reinforcement by agreement rewards.
- C-0073: termination explains shortness.
- C-0074: cross-problem gradient interference in shared parameters.
- C-0075: evaluation and accounting artefacts.
- C-0076: degenerate-answer reward exploitation.
- C-0077: difficulty limits the correctness signal.
- C-0078: training comparison underpowered.

**Part A, thread T03.** All are hypothesized, by reasoning only:
- C-0053: shortcut mode. Its strength bounds still need fixing.
- C-0089: separate call and confidence signals.
- C-0090: logger composition inflates the old confidence statistic.
- C-0084: minimum-window length effect.
- C-0092: the finish-and-submit filter distorts the call signal.
- C-0093: no within-problem information.
- C-0091: problem-dependent solution routes.
- C-0051: execution-state composition.
- C-0094: grader or gold errors in Euler discordant pairs. This is a prerequisite audit.

**Part A, other threads.** These cover late-arriving information (C-0047), the shorter-attempt selector ceiling (C-0060, thread T02) and censored execution provenance (C-0050, thread T04).

## Tried and dropped
The graveyard holds the following, each with binding revival conditions:
- reduction menus;
- longer timeout replays;
- operator and witness arms;
- constraint compilation;
- zero-inflated failure models;
- hint-adoption mixtures;
- provenance-gated hint prompting (imprecise);
- proof refutation gates;
- donor-lemma recombination;
- single-hole repair;
- numeric-root hints;
- the infeasible proof resource ladder.

For thread T03, two claims are dropped as unsupported: that a five-attempt logging check can rule out the logging artefact, and that prefix persistence uniquely identifies a shortcut mode.

## Open questions and next step
We don't know yet whether the old confidence reversal survives content-only measurement, or whether any Euler trace signal exists within problems.

The cheapest next steps are:
1. Read the logger code (CPU only).
2. Run one fresh, fully logged two-attempt Euler run. It compares old, content-only and whole-trace confidence, minimum-window strata, and the call rate with and without the finish filter. It is budgeted at up to about 8 GPU-hours (not measured) and is declared able to detect only large effects.

Its baselines are keep-the-first-attempt, the tail-confidence selector and the two-attempt agreement baseline. A disagreement audit of the grader comes first.
~~~