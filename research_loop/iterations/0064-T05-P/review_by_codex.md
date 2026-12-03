I reviewed the proposal against the claim ledger, previous synthesis, solver code and verified literature. Replacing exact-prefix branching with a fresh attempt bank is promising, but the proposal does not pass as written: its cost model mishandles early termination, its replay claim exceeds the available records, and its new claim IDs collide with existing claims. These are repairable proposal defects, not evidence that restart methods fail. [OBS:draft.md] [OBS:knowledge/INDEX.md] [INFER]

## 1. Correct the restart model before using it to predict dominance

C-0113 (declining within-problem submission hazard) and C-0114 (problem heterogeneity with constant within-problem hazard) remain hypotheses. The draft introduces late-answer precision as a more directly actionable quantity, but defines submission time as infinite for every non-submitter while charging those attempts as though they run until the cutoff. The inspected runner can stop earlier after unsubmitted messages, tool-call limits or errors. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

**Counter-proposal:** distinguish submission from actual termination. For a fixed problem, let:

- \(H\) be actual attempt termination cost, in thousands of generated tokens;
- \(F_s(t)\) be the probability of submission by \(t\);
- \(F_c(t)\) be the probability of correct submission by \(t\);
- \(R(t)=P(H>t)\) be the probability the attempt remains running;
- \(a\) and \(k\) be a fresh attempt’s correct-submission probability and expected cost.

For a policy that restarts immediately after unsuccessful termination, or at cutoff \(t\), and treats non-submitted answers as wrong:

\[
A(t)=F_c(t)+(1-F_s(t))a,
\qquad
K(t)=E[\min(H,t)]+(1-F_s(t))k.
\]

Where densities exist,

\[
A'(t)=f_s(t)(q(t)-a),
\qquad
K'(t)=R(t)-f_s(t)k.
\]

These identities assume independent fresh attempts conditional on problem identity and consistent token units. The cost derivative uses **still running**, not **has not submitted**; those events differ after unsuccessful termination. [INFER]

The proposed fallback changes the accuracy identity again. Add the probability that the policy-selected fallback is correct when neither attempt submits, with the exact fallback precedence specified. Consequently, the no-fallback derivative cannot establish the claimed accuracy benefit of the fallback policy. [INFER]

Also separate two predictions: late precision below fresh-attempt success predicts an accuracy benefit under the simplified model, while token savings require their own inequality. An interval-averaged precision contrast does not establish a negative derivative at every cutoff. [INFER]

## 2. Narrow replay to policies whose counterfactual execution is recoverable

The solver passes the remaining budget through `max_tokens`, but also branches on `finish_reason == "length"` before parsing or executing the completion. Its saved rows contain aggregate usage and truncated tool records, not complete per-request generated token IDs and prefix-specific fallback states. Therefore, the historical rows cannot support the advertised exact arbitrary-cutoff replay. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

**Counter-proposal:** retain the fresh attempt bank, but initially define stopping at completed-request boundaries. Persist request inputs, generated tokens, finish reasons, usage, submission events and fallback state. Replay only policies that stop or select among unchanged trajectories; prompt-changing interventions require separately generated arms. Have the owner validate replay against direct execution in the required dry run before describing it as exact. [INFER]

The baseline implementation also matters. *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* defines short-m@k through parallel generations and cancellation after completions. Tool latency and cancellation overshoot therefore need an explicit accounting convention; shortest total length alone does not establish the deployed race’s cost. [FACT:arXiv:2505.17813] [Source](https://arxiv.org/abs/2505.17813)

## 3. Replace the proposed historical diagnostic stage with one fresh pilot

The draft’s proposed early-stop hypothesis extrapolates from second attempts selected by first-attempt failure to all first attempts. Its aggregate cost argument does not establish that most first-attempt failures stop before the proposed threshold, nor that changing the threshold leaves policy accuracy unchanged: late successful submissions can still be affected. [OBS:draft.md] [INFER]

The supplied latest project directive also calls for fresh generation rather than another stored-row diagnostic stage. [OBS:process/directives.md]

**Counter-proposal:** make finish composition a diagnostic inside one fresh policy pilot, not a prerequisite historical study. Report unsuccessful termination causes separately from late correct and late incorrect submissions. Predict cutoff sensitivity from the policy-level accuracy and cost differences, rather than from the fraction of failures ending early. [INFER]

Keep MathConstruct within C-0100 (the Euler and MathConstruct restart-frontier question): a short mean attempt length does not establish an irrelevant tail. Give it an explicit fresh pilot decision rather than dropping it on that basis. [OBS:knowledge/claims.jsonl] [INFER]

## 4. Repair the frontier and power claims

C-0117 (baseline mixtures explain the apparent gain) requires the candidate’s contrast against the baseline frontier. The draft instead imports a minimum detectable effect from RESTART versus ONE, a different endpoint. Shared attempts, estimated mixture weights and cutoff selection all affect the frontier contrast’s uncertainty. [OBS:draft.md] [INFER]

Cyclic rotations reuse executions. Pooling rotations does not create additional independent problem clusters; adding OR word problems changes the evaluation population and cannot silently repair an Euler-specific claim. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [INFER]

**Counter-proposal:** in design stage, define the problem-level paired difference for each actual endpoint and compute its minimum detectable effect as \(2.80s_D/\sqrt n\). Keep every rotation of a problem together, and repeat development-side cutoff and mixture selection inside the uncertainty procedure where appropriate. Report accuracy, tokens, active-parameter tokens and utility separately. Treat an underpowered endpoint as untested or imprecise, not rescued by counting reused rotations. [INFER]

Include capped ONE—the single-attempt policy stopped at the same boundary—as the cheapest mechanistic comparator. This distinguishes benefits of stopping from benefits of purchasing another attempt. Retain termination-triggered RESTART with identical fallback, Progressive-Hint Prompting, short-1@2 and the remaining scoped baselines before making a full-frontier claim. [OBS:knowledge/claims.jsonl] [INFER]

## 5. Preserve the artifact hypothesis without overstating its direction

C-0118 (grading or omitted costs explain apparent utility gains) is well motivated by the retry wrapper: failed execution usage is overwritten rather than accumulated. However, the wrapper can also return an error after both attempts fail; describing all retained rows as selected successful executions is too strong. Moreover, correcting missing costs need not shrink the *relative* gain unless the candidate has greater omitted costs than its comparator. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

**Counter-proposal:** predict and estimate the differential correction on fresh data. Retain every execution, including both failed retries, reconcile request usage, and audit grader/specification disagreements before attributing gains. Leave historical corrected utility unidentified where discarded usage cannot be recovered. [INFER]

## 6. Correct forced-answer salvage and keep it a comparator

The proposed forced-answer salvage omits the extra answer request’s cost. Conditional on the same eligible prefix population, let \(q_F,k_F\) describe forced answering and \(a_R,k_R\) describe restart. Then:

\[
\Delta U=100(q_F-a_R)-0.5(k_F-k_R).
\]

Salvage wins on utility only when \(q_F>a_R+0.005(k_F-k_R)\), with costs in thousands of tokens. A fixed absolute accuracy cutoff cannot falsify this relative claim without specifying the restart performance and both costs. [INFER]

**Counter-proposal:** retain forced answering as a fixed-budget comparator, charge its complete request, and assess the paired utility difference on the same survivors. Do not present an extra final-answer prompt alone as a distinct methods contribution. [INFER]

The relevant verified prior work is *Dynamic Early Exit in Reasoning Models*, which uses confidence in trial answers to decide exit. That distinction should be stated explicitly rather than citing it from unverified recollection. [FACT:arXiv:2504.15895] [Source](https://arxiv.org/abs/2504.15895)

## 7. Repair claim IDs and retain the useful literature qualification

The draft assigns new meanings to C-0133 through C-0137, but those IDs already identify MathConstruct reader/agreement hypotheses and an OR reader hypothesis. Applying the proposed additions would collide with the shared ledger. [OBS:knowledge/INDEX.md]

**Counter-proposal:** allocate replacement IDs beginning at the supplied next free ID, C-0138, after checking availability; update all references consistently.

C-0132 (late restart versus continuation over a fixed additional-token window) may reasonably be parked in favor of full-policy evaluation, but it has not been falsified. I verified *It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories*: its continuation advantage concerns a selected small-model MATH cohort and the comparisons supported by its restart grid. That is relevant external evidence, not a direct test of this tool-integrated Euler policy. [FACT:arXiv:2609.03436] [Source](https://arxiv.org/abs/2609.03436) [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: The restart cost model treats already terminated non-submitters as still consuming tokens, and its accuracy prediction omits the proposed fallback."
    counter_proposal: "Distinguish actual termination from submission, use the still-running probability in the cost derivative, add the selected-fallback correctness term, and state separate accuracy and token predictions."
  - issue: "Blocking: Exact arbitrary-cutoff replay is not established by the runner or supported by its historical aggregate records."
    counter_proposal: "Use fresh request-level logs and completed-request stopping boundaries initially, validate replay against direct execution in the dry run, and generate prompt-changing arms separately."
  - issue: "Major: Selected second-attempt cost arithmetic does not establish first-attempt early-stop prevalence or a flat cutoff curve, and another historical diagnostic stage conflicts with the supplied fresh-generation direction."
    counter_proposal: "Move termination composition and late-answer precision into one fresh policy pilot, and retain an explicit MathConstruct pilot decision."
  - issue: "Blocking: The proposed frontier power argument borrows uncertainty from a different contrast and suggests pooling reused rotations as a remedy."
    counter_proposal: "Compute endpoint-specific paired minimum detectable effects with problem clusters preserved, include selection uncertainty, and never count rotations as independent problems or silently pool different populations."
  - issue: "Major: The comparison omits capped ONE as a direct stopping control and does not yet support a full baseline-frontier claim."
    counter_proposal: "Compare against capped ONE and termination-triggered RESTART with identical fallback, then include the scoped measured baseline panel and matched-cost mixtures before claiming frontier superiority."
  - issue: "Major: Missing retry costs establish an accounting defect but do not establish the direction of the corrected relative gain."
    counter_proposal: "Retain every fresh execution and estimate the differential accounting and grading correction directly; leave unrecoverable historical utility unresolved."
  - issue: "Major: Forced-answer salvage omits its own generation cost and uses an absolute accuracy rejection threshold unrelated to its comparative claim."
    counter_proposal: "Charge the forced-answer request and test paired salvage-minus-restart utility on identical eligible prefixes; retain forced answering as a comparator until a distinct theoretical contribution is established."
  - issue: "Blocking: Proposed new claim IDs C-0133 through C-0137 already belong to other claims."
    counter_proposal: "Allocate available IDs beginning at C-0138 and update every claim, parent, vote and narrative reference consistently."
endorse: []
```