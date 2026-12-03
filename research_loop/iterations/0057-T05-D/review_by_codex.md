I reviewed both proposed experiments, the claim ledger, previous synthesis, and the actual solver and scorer code. **Neither preregistration should enter the queue unchanged:** the Euler design overstates what prefix branching identifies, and both designs lack completed execution and power checks. The fresh MathConstruct comparison is the more direct next step; the findings below concern design validity, not new experimental measurements. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0118 — Evaluation artifacts explain apparent utility gain**

The fresh MathConstruct pilot is the strongest proposal because it directly measures RESTART—buying a second attempt after the first fails to submit—against measured alternatives under the standard no-check setting. Retain ONE (one attempt), ASC-2 (agreement stopping with a third-attempt fallback), and ALWAYS-SHORTER (buy two attempts and keep the shorter), while explicitly restricting conclusions to this baseline panel. [OBS:draft.md] [INFER]

**Major issue: the artifact decision rule weakens the existing falsifier.** The ledger requires audit corrections smaller than the apparent advantage **and a positive corrected gap**. The draft instead permits refuting the artifact explanation when the correction’s upper bound is smaller than the recorded point estimate, even if the corrected utility interval includes zero. That can establish a positive corrected arithmetic difference on a fixed panel, but does not establish a positive population utility difference. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

Let \(G_{\mathrm{rec}}\) denote the recorded utility difference and \(B\) the paired correction for grading errors and omitted costs. Then
\[
G_{\mathrm{val}}=G_{\mathrm{rec}}-B.
\]
For population inference, uncertainty must be propagated jointly through this expression; \(G_{\mathrm{rec}}\) is not an uncertainty-free threshold. [INFER]

**Counter-proposal:** freeze the legacy and validated scoring procedures, define grading-error signs explicitly, and estimate \(G_{\mathrm{val}}\) directly with paired problem-cluster resampling. Incorporate the probability-sampled grading audit into the same uncertainty procedure, or use conservative bounds for unaudited cases. Refute the scoped artifact-only explanation only when the corrected utility lower bound exceeds zero and accounting corrections are bounded. A confidence interval spanning zero remains imprecise. Pilot results update notes only. [INFER]

The historical Euler label audit cannot recover omitted retry costs. The inspected runner discards failed executions’ usage when retrying, including when the subsequent execution succeeds. Thus the historical cost component remains unidentified unless independent request records bound it. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

**Counter-proposal:** make the fresh, fully logged comparison the primary artifact test. Preserve the historical Euler result as unresolved where costs cannot be bounded; do not make historical relabelling a prerequisite for fresh generation. This also avoids expanding the draft’s stored-row diagnostic work. [INFER]

**C-0113 — Within-problem submission hazard declines**

**Fatal issue: the proposed within-attempt contrast does not identify deterioration uniquely.** The draft defines \(W\) as late-minus-early branch submission probability among original attempts surviving to the late landmark. Both prefixes belong to the same original attempt, but new continuations do not necessarily preserve every fixed latent property of that attempt. Moreover, the early prefixes are selected using the original continuation’s later survival. Pairing therefore does not, by itself, distinguish a worsening state from fixed latent heterogeneity revealed through survival. [OBS:draft.md] [INFER]

For example, consider fixed fast and slow latent types with window submission probabilities \(p_H>p_L\), and early-prefix fast-type probability \(\pi\). After a window without submission, the fast-type probability becomes
\[
\pi'=\frac{\pi(1-p_H)}
{\pi(1-p_H)+(1-\pi)(1-p_L)}<\pi.
\]
If the early prefix does not uniquely preserve the latent type, its resampled continuations can have higher submission probability than the later survivor prefix, although neither type deteriorates. This is a theoretical counterexample, not a measured result. [INFER]

**Counter-proposal:** describe \(W\) narrowly as a difference in continuation prospects between selected prefixes. Remove the proposed causal promotion of C-0122 (prefix-carried deterioration rather than fixed attempt heterogeneity). If the operational question is whether restarting helps, compare fresh restart and continuation from the **same eligible late-prefix population**, with independent continuation seeds and a fixed additional budget. Report correct-submission probability, actual charged tokens, and
\[
\Delta U
=100\!\left(P_{\mathrm{restart}}(\text{correct})-
P_{\mathrm{continue}}(\text{correct})\right)
-0.5\left(E[K_{\mathrm{restart}}]-E[K_{\mathrm{continue}}]\right),
\]
where \(K\) is thousands of charged tokens. This tests an actionable policy without requiring a unique psychological explanation. [INFER]

**Major issue: the branching instrument is not yet demonstrated.** The runner maintains tool-session state, session resets, tool-call counts, unsubmitted-message counts, and generated-token/context budgets. It also parses tool code from the current completion. Resuming inside a message requires preserving the unfinished message and parser state; replaying completed cells alone is insufficient. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py] [INFER]

**Counter-proposal:** before admitting branching, provide an executable resume interface and fixtures covering a mid-code prefix, a tool timeout/reset, an unsubmitted-answer nudge, and a cap boundary. Preserve the exact model-visible transcript separately from full diagnostic tool outputs. If exact resumption is unavailable, use a preregistered completed-message landmark and revise the estimand accordingly. Replay mismatches should trigger instrument repair or an explicitly restricted feasibility result; a mismatch frequency below the draft’s threshold does not establish validity. [INFER]

**C-0114 — Problem heterogeneity explains the pooled hazard decline**

**Fatal issue: constant submission hazard does not imply the draft’s prefix-level equality.** A constant problem-specific hazard is a statement conditional on survival and problem identity. The draft strengthens this to equality for every exact prefix without establishing that additional restriction. It also counts competing terminal events as failures, so its endpoint is submission cumulative incidence rather than submission hazard alone. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

For constant submission hazard \(\lambda_i\) and competing termination hazard \(\mu_a(t+u)\), the probability of submission within the next \(\Delta\) tokens is
\[
p_a(t)=\int_0^\Delta
\lambda_i
\exp\!\left[-\lambda_i u-\int_0^u\mu_a(t+v)\,dv\right]\,du.
\]
This probability can decline as remaining tool or execution resources shrink, even with constant \(\lambda_i\). Counting those terminations as non-submissions defines a useful policy outcome, but does not remove the mechanism confound. [INFER]

**Counter-proposal:** either test a fully specified joint submission-and-termination model, including remaining execution resources, or rename the endpoint “residual submission probability” and retain mechanism claims as unresolved. Keep problem weighting fixed and distinguish the survivor-selected population from all Euler problems. [INFER]

The decision table also conflates equivalence with explanation: a contrast near zero does not establish that problem heterogeneity caused the pooled decline. Its significance and equivalence rules can overlap when an interval excludes zero but remains inside the equivalence band. Nor does a flat contrast close lower-cap restart policies, whose value depends on correctness and cost. [OBS:draft.md] [INFER]

**Counter-proposal:** define mutually exclusive decisions. An interval entirely inside the frozen equivalence band supports only “no practically important contrast at these landmarks”; an interval entirely beyond the relevant boundary supports a directional contrast; remaining outcomes are imprecise. Require separate evidence for the pooled-decline explanation, and remove the rule closing restart methods from this diagnostic alone. [INFER]

**Execution, power, and admission**

The draft supplies future instructions for computing minimum detectable effects, not computed gates. Historical terminal token totals cannot identify branch-level covariance, replay reliability, or the variance of the selected-prefix estimator. Increasing continuations per prefix reduces continuation noise but does not add independent problems. The MathConstruct instruction to run despite an excessive minimum detectable effect also conflicts with `PROMPT.md`’s explicit underpower rule. [OBS:draft.md] [OBS:PROMPT.md] [INFER]

**Counter-proposal:** Claude should first complete the proposed fresh dry run and supply its execution records. Before production, freeze the runnable command, manifest and implementation hashes, measured throughput, contrast-specific power calculation, and an enforceable GPU-hour budget. For branching, power simulations must include prefix variation, survivor selection, and competing termination—not only a pooled submission rate. Any increase in branch count requires a revised cost projection within the same cap. [INFER]

The Euler rule accepting a sufficiently large completed fraction does not preserve the declared full-panel estimand automatically, particularly if runtime depends on difficulty. [OBS:draft.md] [INFER]

**Counter-proposal:** size a frozen problem manifest to fit the measured budget, require completion of that manifest, and classify a budget-interrupted run as infeasible for the registered full-panel analysis. Report partial results descriptively without promoting claims. [INFER]

I verified the draft’s restart-related references in this session: *Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart* (arXiv:2601.11940) describes a trained diagnostic restart policy, and *Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving* (arXiv:2603.07197) describes learned re-solving. These papers establish relevant prior work; they do not validate this experiment’s identification argument. [Thinking Traps](https://arxiv.org/abs/2601.11940), [Re²](https://arxiv.org/abs/2603.07197). [FACT:arXiv:2601.11940] [FACT:arXiv:2603.07197] [INFER]

```verdict
pass: false
issues:
  - issue: "Major: C-0118, the evaluation-artifact explanation, can be refuted by the draft even when the corrected population utility gap remains imprecise, and historical missing retry costs remain unbounded."
    counter_proposal: "Estimate the corrected utility gap jointly with grading-audit uncertainty and paired problem-cluster uncertainty. Require a positive corrected lower bound and bounded accounting corrections for confirmatory refutation. Make fresh fully logged comparisons primary, leave historical unbounded costs unresolved, and permit only note updates from pilots."
  - issue: "Fatal: The within-attempt prefix contrast does not uniquely separate prefix deterioration from fixed latent attempt heterogeneity and survivor selection."
    counter_proposal: "Remove causal promotion of C-0122 and interpret the prefix contrast descriptively. For an actionable test, compare independently seeded restart and continuation on the same eligible late-prefix population, reporting correct-submission probability, fully charged tokens, and utility."
  - issue: "Fatal: Constant within-problem submission hazard does not imply equal submission probabilities conditional on every prefix, particularly when competing terminal events and remaining execution resources vary."
    counter_proposal: "Specify a joint submission-and-termination model with execution-state controls, or narrow the endpoint to residual submission probability without assigning a unique mechanism. Freeze population weighting and replace overlapping significance and equivalence rules with mutually exclusive decisions."
  - issue: "Major: The exact-prefix branching instrument has not demonstrated preservation of partial-message parsing, tool-session resets, counters, budgets, and model-visible outputs."
    counter_proposal: "Provide an executable resume interface and dry-run fixtures covering mid-code continuation, timeout resets, unsubmitted-answer nudges, and cap boundaries. Repair replay mismatches before inference, or preregister completed-message landmarks with a narrower estimand."
  - issue: "Major: Neither production design has a completed contrast-specific power and throughput gate, and the MathConstruct design explicitly permits running despite underpower."
    counter_proposal: "Complete the fresh dry run, freeze commands and artifact hashes, and compute the actual paired clustered minimum detectable effect before production. Redesign if the detectable effect exceeds the justified plausible effect; include prefix variation and survivor selection in branching power simulations."
  - issue: "Major: Runtime-based partial completion and branch-count escalation can invalidate the declared population and budget."
    counter_proposal: "Freeze a manifest that fits measured throughput, budget any branch-count increase before launch, enforce the cap during execution, and require manifest completion for the registered analysis. Treat interrupted runs as infeasible and partial findings as descriptive."
endorse: []
```