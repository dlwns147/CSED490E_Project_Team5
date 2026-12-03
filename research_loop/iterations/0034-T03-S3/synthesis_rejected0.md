# Synthesis — S3 competing hypotheses for thread T03 (the "confident shortcut" signals on Euler), iteration 34

## Summary

This merges two independent candidate answers and two blind reviews on why tool-call counts and confidence scores fail to pick, or even reverse on, the correct attempt within Euler attempt pairs. The four target claims are:

- **C-0053:** a latent "confident shortcut" mode (fewer tool calls, higher confidence) produces wrong attempts.
- **C-0082:** among discordant pairs where both members finished with `stop` and submitted, the member with more tool calls is the right one.
- **C-0083:** the retained final-message confidence (at most the first 64 log-probabilities) is higher on the wrong member, while whole-trace confidence is not.
- **C-0084:** minimum-window confidence penalises longer traces.

The candidates jointly offer eight mechanistically distinct explanations. Three of them are "boring": logging composition, a selection effect from the eligibility filter, and no signal plus noise or evaluation error. None has audited experimental support. Neither candidate cites a paper.

Both candidates agree that the most informative next step is a fresh, fully logged Euler panel that compares legacy and content-only confidence on the same attempts. They disagree on how much else that one panel can settle and on its power. One reviewer preferred each candidate. My confidence in any single mechanism is low.

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **A latent shortcut mode is one hypothesis among several, not an established mechanism.** Under the restricted binary-mode model, the wrong member makes fewer calls and has higher content confidence. Within (problem, correctness) cells, calls and confidence covary negatively: Cov(N,Q | i,Y=y) = −a·b·π_y(1−π_y) < 0 in A's derivation, which B states as π(1−π)δ_Nδ_Q. Conditional association alone does not identify the latent state. [INFER] [OBS:prev/synthesis.md]
2. **Logging composition can distort the legacy confidence.** The legacy statistic L averages up to 64 retained final-message log-probabilities, drops missing values and rounds. Near-deterministic structural tokens such as `<|message|>` inside that window shift L by h·(A−Q), where h is the structural-token share, A their mean log-probability and Q the content mean. Short final messages therefore move L more. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] [INFER]
3. **The minimum-window statistic has a mechanical length dependence (C-0084).** More windows give more chances for a low value, so the longer member tends to score lower whatever its correctness. Both reviewers agree that overlapping sliding windows invalidate i.i.d. formulas, so only the direction is secure. [INFER]
4. **The cheapest discriminating measurement is a paired legacy-minus-content confidence contrast on freshly generated, fully aligned attempts.** It reuses identical trajectories. Stored rows lack token identities and cannot answer it. [OBS:prev/decision.yaml] [INFER]
5. **Power is not established.** MDE ≈ 2.80·s_D/√n must be computed over independent problem clusters for each endpoint. Pair counts are not problem counts. [INFER]
6. **Reporting requirements.** Any later report gives accuracy, fully charged ktok (thousands of tokens) and U = 100·acc − 0.5·ktok, next to measured comparators. Infeasible, imprecise and falsified outcomes are reported separately. [INFER]
7. **No method or architecture change is proposed, and no claim status changes.**

## 2. Divergent (one candidate only, survived review)

### From A
- **A-H2, separate outcome-related signals (restricted observational alternative).** In this model N = n + aY + ε_N and Q = q − cY + ε_Q (renamed from b to avoid a symbol clash), with zero residual covariance given Y. It predicts a negative marginal covariance −a·c·p(1−p), but Cov(N,Q | i,Y) = 0. This is the clean contrast with the shortcut model. Reviewer 1 asked that it be kept as a statistical comparator and not presented as a mechanism, because the model does not explain why the residuals are independent. [INFER]
- **A-H5, execution-state composition (already ledgered as C-0051).** Attempts from different recipes, continuation states or seed blocks differ in both success and trace statistics, and pairing within a problem does not remove this. Under P(Y=1 | i,B,X) = p_iB, any trace ranking gives 1/2 within matched (i,B). Matching must include session lineage, not only a seed id. Reviewer 2 notes that a fresh panel under one frozen recipe mostly controls this by design. [INFER]
- **Exact minimum-of-windows win probability.** Under exchangeable i.i.d. windows, P(right member's minimum > wrong member's minimum) = J_W/(J_R+J_W), where J is the window count. This becomes 1/2 at equal counts. With overlapping windows the formula fails, but monotonicity (adding windows cannot raise a trace's minimum) survives. [INFER]
- **Scoping of the artifact falsifier.** A validated content-confidence reversal falsifies only the *artifact-only* account. A structural-token contribution can coexist with it. [INFER]
- **Prerequisites.** A disagreement audit of outputs, gold answers and specifications comes before any correctness attribution. Logging must keep token identities, aligned probabilities, finish reasons, truncation, full tool outputs, retries and provenance, and must never turn missing probabilities silently into zeros. [INFER]

### From B
- **B-H2, solution-route heterogeneity.** Euler problems allow brute-force (many calls) or closed-form (few calls) routes, and which one is reliable depends on the problem. Per-problem signs of the calls rate then cancel to a pooled rate near 0.5. The prediction is that the per-problem calls rate is overdispersed and its sign follows a preregistered route label. Reviewer 1 requires a sampling model first: pairs reuse attempts, so binomial dispersion is not the right null, and a route label taken from the same attempt is not an independent problem feature. [SPEC]
- **B-H5, a collider from the eligibility filter.** Effort may raise correctness but also the chance of truncation or no answer. C-0082 keeps only pairs where both members finished and submitted, which can bias the filtered calls rate. A precondition holds: finishing normally was itself right 0.66 of the time in E-0040, the within-pair trace-signal diagnostic on stored attempts. [OBS:E-0040] Reviewer 1 notes that the *direction* of the bias needs a joint model of effort, correctness and termination. Reviewer 2 notes that the predicted dependence on the generation cap needs a second cap arm, which the proposed panel lacks. [INFER]
- **B-H6, a null hypothesis.** Within a problem, the features carry no correctness information, and any reversal is small-sample noise. E-0040 found tool calls and tokens near 0.5 on Euler, and C-0083 never had a power gate. [OBS:E-0040] [OBS:knowledge/claims.jsonl] Reviewer 1 asked that this be split from an *evaluation-artifact* hypothesis (grader or gold defects in discordant pairs; E-0004/5/6/11 history). Below they are two claims.
- **E-0040 bears on the shortcut model.** Both restricted behavioural models predict E[N_W − N_R] < 0, i.e. the wrong member makes fewer calls. The near-chance marginal call rate in E-0040 is in tension with this, so B rates the shortcut prior low–medium. [OBS:E-0040] [INFER]
- **Prefix-fork persistence (M5).** This is a candidate measurement for separating the shortcut mode from route heterogeneity. Reviewer 1 notes that persistence also follows from a persistent route, ordinary progress or an early error, so it cannot uniquely identify the mode. It also needs state restoration, which is not yet runnable. [INFER]
- **Instrument check as a gate.** About five attempts check whether structural tokens enter the retained window and what their log-probabilities are. It is useful as an instrumentation check, but it cannot falsify the composite artifact hypothesis (see Conflict 2). Its cost of under 0.5 GPU-h is an unverified allocation.
- **Whole-trace confidence endpoint.** B measures the whole-trace mean T. Reviewer 1 required this so that both halves of C-0083 are tested.
- **Possible relevance to other threads.** T02 uses CONF-TAIL, and T04 studies censoring. Reviewer 1 says these should be notifications only until the implementations are mapped.

## 3. Conflicts (not resolved by argument)

| # | Conflict | Cheapest resolving action | Cost |
|---|---|---|---|
| 1 | **Prior for the shortcut mode.** A says medium. B says low–medium because E-0040's calls rate is near 0.5. | Re-read E-0040's Euler calls rate with its clustered interval, restricted to C-0082's finish/submit filter | ~0 GPU-h, CPU only |
| 2 | **Can a small instrument check kill the logging artifact?** B says it is dead if no structural token enters the window. Reviewer 1 says no: five attempts do not establish absence, and rounding and missing values survive anyway. | Read the logger code to see whether structural tokens can enter the retained slice, i.e. an implementation-level guarantee for that one pathway | ~0 GPU-h |
| 3 | **Scope of the recommended panel.** B says one two-attempt panel separates the logging, length, collider and null hypotheses. A, backed by Reviewer 1, says the panel mainly tests logging composition. The covariance test needs several attempts per (problem, correctness) cell, which a one-right pair cannot supply. Fixed-K windows change both position and aggregation, and the collider test lacks a second cap. | Write the endpoint-by-design table in the S1/S6 prereg: data requirements per endpoint | 0 GPU-h |
| 4 | **Power.** B pre-declares a worst-case MDE of 0.22 (r ≥ 0.72) at about 40 discordant problems. Reviewer 1 says this illustration does not cover a paired L−C contrast, and that estimating s_D from the panel's own first problems is not a prospective gate. | Bootstrap s_D for the L−C contrast from a separate pilot, or bound it analytically for a bounded difference of win indicators | Pilot cost unknown; the analytic bound is free |
| 5 | **Are stored Euler rows enough for a dispersion check?** B says one pair per seed pair is too few. Reviewer 2 notes seeds 1–6 and 14–17 exist. | Count stored Euler attempts per problem with valid labels and finish reasons | ~0 GPU-h |

## 4. Dropped

- **B's sign convention for the calls rate in the table and falsifier.** r_X = P(X_W > X_R) means "more calls is right" predicts r_N < 0.5, yet B predicted r_N > 0.5 for the shortcut model and falsified it at r_N ≤ 0.5. This is a fatal flaw (Reviewer 1). The hypothesis is kept with the direction corrected: the right member makes more calls.
- **"H3 is the only hypothesis that predicts r_L ≠ r_C" and "C-0083 is reclassified as a logger artifact."** Both reviewers dropped these as overclaims, because a content reversal and contamination can coexist.
- **B's quantitative window prediction** (k ≈ len/1024 windows, σ√(2 ln k), the undefined "Φ-shift"). Both reviewers rejected it: the windows overlap and the stride is unknown. Only the direction survives.
- **Claims of unique identification** from bimodality (a mixture need not be bimodal) and from prefix persistence (Reviewer 1).
- **Assertions that T02's ceiling is contaminated and that T04 shares a causal structure.** Not demonstrated; they are downgraded to notifications.
- **Reviewer 2's "near-fatal" objection to A** (it ignores E-0040 and has no null hypothesis). This is resolved by merging B-H6 and E-0040 into the synthesis; nothing from A is dropped for it.

## 5. Ranked shortlist

**Hypotheses, in order of priority to test:**

1. **C-0089, logging composition** (structural tokens, missing values, rounding). It is the cheapest to test, and stored rows cannot test it.
2. **C-0092, no within-problem signal (null).** It is the most consistent with E-0040 and must be excluded before any mechanism is credited.
3. **C-0084, minimum-window opportunity count.** Mechanically certain in direction, unknown in size.
4. **C-0091, eligibility-filter selection.** Its filtered-versus-unfiltered gap costs nothing extra on the same panel.
5. **C-0093, evaluation artifact.** Required by rule 14 before any attribution; CPU audit only.
6. **C-0053 versus C-0088** (shortcut mode versus separate outcome signals) and **C-0090** (route heterogeneity). These need four or more attempts per problem, so they come second, and only if the first panel finds a non-null content-confidence or calls signal.
7. **C-0051, execution-state composition.** Largely controlled by a single frozen recipe; it matters for historical rows.

**Measurements:**

1. **Zero-GPU checks:** the logger code read (Conflict 2), the stored per-problem counts (Conflict 5), the E-0040 filtered calls rate (Conflict 1) and an analytic s_D bound (Conflict 4).
2. **A fresh two-attempt, fully logged Euler panel** with endpoints r_L − r_C, r_C, r_T (whole-trace), the minimum-window rate by longer-member stratum, and the calls rate with and without the filter. Its cost is roughly 6–8 GPU-h by earlier allocation, not measured. A disagreement audit comes first.
3. Later: four or more attempts per problem for the within-cell covariance and dispersion tests.

**Highest discriminative power per GPU-hour:** the paired legacy-minus-content confidence contrast on the fresh panel, preceded by the zero-GPU checks.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0088","kind":"hypothesis","title":"Separate outcome-linked calls and confidence signals","statement":"Within Euler problems in the standard no-check setting, tool-call count and content confidence each differ by correctness but are conditionally independent given correctness, so their negative marginal covariance arises without any shared latent shortcut state.","status":"hypothesized","evidence":[],"parents":["C-0053"],"predictions":["Under N=n+aY+e_N and Q=q-cY+e_Q with independent residuals, the within-problem covariance Cov(N,Q|i) equals -a*c*p(1-p) while Cov(N,Q|i,Y) is zero within a prespecified equivalence margin, measured on panels with at least four attempts per problem."],"falsified_by":"A within-problem, within-correctness calls-versus-content-confidence covariance whose problem-clustered interval lies outside the prespecified equivalence margin around zero.","source":"A"}
{"op":"add","id":"C-0089","kind":"hypothesis","title":"Legacy confidence reversal from logging composition","statement":"The higher legacy final-message confidence of wrong Euler attempts (C-0083) arises at least partly from near-deterministic structural tokens, dropped missing values and rounding in the retained 64-value window rather than from higher confidence on answer-content tokens.","status":"hypothesized","evidence":[{"type":"log","ref":"prev/synthesis.md"}],"parents":["C-0083"],"predictions":["On the same freshly logged Euler attempt pairs, the problem-weighted wrong-higher rate for legacy confidence exceeds that for content-only confidence (paired contrast above zero), and under the artifact-only form the content-only rate is within a prespecified equivalence margin of 0.5."],"falsified_by":"On fully aligned fresh attempts, a paired legacy-minus-content rate contrast within the prespecified equivalence margin of zero; a content-only reversal outside the margin falsifies only the artifact-only form, not a partial contribution.","source":"both"}
{"op":"add","id":"C-0090","kind":"hypothesis","title":"Solution-route heterogeneity cancels calls signal","statement":"On Euler problems, whether the attempt with more tool calls is the right one depends on which solution route (enumeration versus closed-form reasoning) is reliable for that problem, so opposite per-problem signs cancel to a pooled rate near 0.5.","status":"hypothesized","evidence":[],"parents":["C-0082"],"predictions":["With at least four attempts per problem and a sampling model that accounts for pairs sharing attempts, the between-problem variance of the per-problem more-calls-is-right rate exceeds its null expectation, and its sign interacts with a route label preregistered before outcomes are seen."],"falsified_by":"Between-problem dispersion of the per-problem more-calls-is-right rate within the null expectation of the specified sampling model, or no interaction between the preregistered route label and which member is right.","source":"B"}
{"op":"add","id":"C-0091","kind":"hypothesis","title":"Finish-and-submit filter biases calls signal","statement":"Restricting Euler discordant pairs to members that both finished with stop and submitted a parsable answer (the C-0082 eligibility filter) selects on a consequence of both effort and correctness, so the filtered more-calls-is-right rate differs from the rate in all discordant pairs.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0082"],"predictions":["On the same fresh Euler panel, the problem-weighted more-calls-is-right rate computed without the filter (unfinished or unsubmitted members counted as wrong) differs from the filtered rate by more than a prespecified margin, in the direction derived from a stated joint model of effort, correctness and termination."],"falsified_by":"Filtered and unfiltered more-calls-is-right rates equal within the prespecified equivalence margin on a panel powered for that contrast.","source":"B"}
{"op":"add","id":"C-0092","kind":"hypothesis","title":"No within-problem trace signal on Euler","statement":"Within Euler problems in the standard no-check setting, tool-call count, content confidence, whole-trace confidence and fixed-window confidence carry no correctness information, and the logged final-message confidence reversal of C-0083 is small-sample noise.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0053"],"predictions":["On a fresh Euler panel, the problem-clustered intervals of the more-calls-is-right rate and the content-only, whole-trace and fixed-window confidence rates all lie within a prespecified equivalence margin of 0.5."],"falsified_by":"Any of those primary within-pair rates with a problem-clustered interval excluding 0.5 after the grader audit.","source":"B"}
{"op":"add","id":"C-0093","kind":"hypothesis","title":"Grader or gold errors in Euler discordant pairs","statement":"Apparent within-pair trace signals on Euler, including the C-0083 confidence reversal, are partly produced by grader or gold-answer errors that flip correctness labels in discordant pairs.","status":"hypothesized","evidence":[],"parents":["C-0053"],"predictions":["A predetermined audit sample of Euler discordant pairs, checked against complete outputs, gold answers and problem specifications, finds label flips, and recomputing the within-pair rates with corrected labels moves them by more than the prespecified margin."],"falsified_by":"The audit sample finds no label flips, or corrected labels change every within-pair rate by less than the prespecified margin.","source":"B"}
{"op":"update","id":"C-0053","status":"hypothesized","notes":"Iteration 34 S3: competes with separate outcome-linked signals (C-0088), logging composition (C-0089), route heterogeneity (C-0090), filter selection (C-0091), a null (C-0092), evaluation error (C-0093), minimum-window length (C-0084) and execution state (C-0051). E-0040's near-chance Euler calls rate is in tension with its restricted form; the within-cell covariance test needs at least four attempts per problem."}
{"op":"update","id":"C-0051","status":"hypothesized","notes":"Iteration 34 S3: retained as a competing explanation for T03 trace signals; a fresh single-recipe panel largely controls it by design, and matching must include session lineage, not only seed id."}
{"op":"update","id":"C-0084","status":"hypothesized","notes":"Iteration 34 S3: under exchangeable i.i.d. windows the right member wins with probability J_W/(J_R+J_W), where J is the window count; overlapping windows invalidate that formula and any sigma*sqrt(2 ln k) approximation, so only monotone length dependence is secure."}
```

```graveyard-jsonl
```

```threads
threads:
  - problem: C-0053
    key_hypothesis: C-0089
    key_solution: null
    why: "Whether the stored confidence reversal is a logging artifact is the cheapest question to settle, and it decides whether the shortcut idea has any confidence evidence left at all."
```

~~~brief
**What changed.** The unexplained "confident shortcut" pattern on Euler now has eight explicit competing explanations, three of them mundane, and the cheapest one to test (a logging artifact) has been identified.

**Question.** Why do tool-call counts and confidence fail to pick the correct of two attempts on Project Euler problems (about 50%, chance level, in the earlier stored-attempt diagnostic E-0040), and why might stored final-message confidence even favour the wrong attempt (C-0083)?

**Result.** The candidates are: a hidden shortcut mode (C-0053); separate correctness-linked differences in calls and confidence with no shared mode (C-0088); the old confidence logger mixing in near-certain formatting tokens, dropped values and rounding (C-0089); different problems rewarding different solution routes, so the signal cancels (C-0090); the "finished and submitted" filter selecting a biased subset (C-0091); no signal at all (C-0092); grading errors (C-0093); a minimum-over-windows length effect (C-0084); and execution-state differences (C-0051).

**Why we think so.** Reasoning only. No explanation has an audited experiment behind it, and no paper was cited.

**What would prove it wrong.** For the logging explanation: on freshly logged attempts, old and content-only confidence rank the pair the same way.

**Disagreements.** How plausible the shortcut mode is given E-0040, whether a five-attempt check can rule out the logging explanation, and how many explanations one two-attempt run can separate. Its detectable effect is not yet computed.

**Next.** Free checks first (logger code, stored attempts per problem, an analytic variance bound). Then a fresh two-attempt Euler run with full token logging and a grading audit, roughly 6–8 GPU-hours by earlier allocation (not measured).
~~~

~~~research-md
# Mathematical computation without a checker — research overview
## Problem
The project seeks methods that improve mathematical computation on the accuracy–tokens trade-off in the standard setting, where only the problem, the attempts and their traces are available, with no external checker or self-built test. Part A changes inference-time generation, selection or stopping. Part B changes the model by reinforcement learning. Accuracy and fully charged tokens are primary, and utility U = 100·accuracy − 0.5·thousands of tokens is the summary. Current threads: label-free reinforcement-learning benefit (C-0070), the limits of the keep-the-shorter selector on Euler (C-0060), censored execution provenance (C-0050), and whether wrong attempts come from a "confident shortcut" mode (C-0053).
## What is established
- C-0042 (recorded hindsight opportunity), tested by audited E-0035 (stored-attempt hindsight analysis): opportunity above the utility threshold exists under recorded labels. No implementable policy follows from it.
- C-0054 (shorter-attempt discrimination), tested by audited E-0040 (stored trace comparison): on MathConstruct problems with discordant attempts, the shorter attempt is right at a rate of 0.661 against chance 0.5, interval [0.545, 0.770]. On Euler, calls and tokens are near chance. The confident-shortcut claim remains imprecise.
- C-0058 (token gate with shorter-answer selection), tested by audited E-0047: it met its MathConstruct efficiency criterion. There is no Euler counterpart.
- C-0031 (corrected hint-prompting comparison), tested by audited E-0026: no utility advantage is shown.
- Verified papers: *TTRL: Test-Time Reinforcement Learning* (arXiv:2504.16084) supplies the majority-vote training baseline. *Tool Verification for Test-Time Reinforcement Learning* (arXiv:2603.02203) uses external tools, so it is a secondary extension only.
## Current hypotheses
Part B (reasoning only, no training experiment yet): reward transfer (C-0071), wrong-mode reinforcement (C-0072), termination explaining shortness (C-0073), evaluation and accounting artifacts (C-0075), degenerate-answer exploitation (C-0076), difficulty limits (C-0077) and underpower (C-0078).

Confident-shortcut thread (all reasoning only). The targets are tool calls identifying right attempts (C-0082), reversed final-message confidence (C-0083) and a length bias in minimum-window confidence (C-0084). The competing explanations are:
- a hidden shortcut mode (C-0053);
- separate correctness-linked calls and confidence differences (C-0088);
- logger composition from formatting tokens, dropped values and rounding (C-0089);
- solution-route heterogeneity cancelling the signal (C-0090);
- selection by the finished-and-submitted filter (C-0091);
- no signal (C-0092);
- grading errors (C-0093);
- execution-state differences (C-0051).

The shortcut-versus-separate-signals test needs four or more attempts per problem.

Selector thread: C-0060 (selector-limited acquisition on Euler).
## Tried and dropped
The graveyard keeps reduction menus, longer timeout replays, operator and witness arms, constraint compilation, unidentified zero-success models, hint-mixture explanations, provenance-gated prompting, proof refutation gates, donor-lemma recombination, single-hole repair, numeric-root hints and the proof resource ladder; their revival conditions stay binding. Rejected inferences: an unrestricted majority ceiling, a universal learning law inferred from selector accuracy, and power clearance taken from inference rows. In this round, claims that a five-attempt check can rule out the logging explanation and that an i.i.d. window formula fits overlapping windows were rejected.
## Open questions and next step
We don't know yet whether the Euler confidence reversal survives removal of formatting tokens. The cheapest way to find out is a set of free checks: read the logger code, count stored attempts per problem, and bound the variance of the paired contrast. These are followed by a grading audit and one fresh two-attempt Euler run with full token logging, roughly 6–8 GPU-hours by earlier allocation (not measured), whose detectable effect must be computed before launch. For Part B, the next step remains a stored-row reward-validity census.
~~~