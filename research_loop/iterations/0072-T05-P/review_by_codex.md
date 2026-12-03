I reviewed the draft, shared ledger, previous rejection, runner source, and cited baseline papers. Splitting out Stage 0—the bounded instrument-validation run—is appropriate, but the revised specification still has defects that could validate the wrong execution process or change the scientific conclusions. I recommend revision before admission; I ran no experiments and endorse no claim-status changes. [OBS:draft.md] [OBS:knowledge/INDEX.md] [INFER]

**C-0117 — baseline mixtures explain the apparent restart advantage**

The revised budget frontier correctly includes capped single attempts and abstention, and its three deterministic frontier fixtures repair the previous mathematical error. The explicitly named PROV2-S adaptation also fixes the mismatch between successful `submitted` terminations and historical PROV2’s `stop` convention. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_prov.py] [INFER]

1. **Major: cutoff finalization still does not reproduce the reference runner.** The draft executes a completed tool call at or before the cutoff. However, `tir_submit.solve()` checks `finish_reason == "length"` and exits **before** inspecting or executing the tool call. It also checks the call limit before execution. A terminal token’s position alone therefore does not determine whether its tool call executes. Comparing two implementations that share the proposed finalizer could conceal this discrepancy. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

   **Counter-proposal:** Freeze an event-transition table preserving the reference ordering: response accounting, length termination, message classification, call-limit check, tool execution, submission detection, and next-request room check. Feed deterministic mocked responses to the unmodified runner and compare its output with replay, including conflicting `finish_reason`, `stop_reason`, and terminal-token cases. Any intentional departure must define a newly named runner.

   Retry charging should likewise follow reachable events. The shortcut “charge τ when τ ≤ failure position” conflicts with finalization before τ under the remaining-room rule. Charge the requests actually reached before finalization; include server-side usage for requests whose client response is lost, or mark their accounting unresolved. [OBS:draft.md] [INFER]

   Chunking also changes the seed schedule: the proposed runner increments seeds by request index, whereas the reference increments by tool-call count. Exact replay within the chunked process does not establish equivalence to the original stochastic process. Scope the validation accordingly and record both schedules explicitly. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

2. **Major: DeepConf-6’s consensus rule can stop before meaningful adaptive sampling.** The draft checks consensus after each completed trace without explicitly protecting the two-trace warm-up. With one nonempty vote, the weighted share is one. Moreover, if consensus uses the specified top-10% filtered set, rounding up retains just one trace throughout the six-trace budget, again giving consensus one whenever that retained answer is nonempty. [OBS:draft.md] [INFER]

   *Deep Think with Confidence*, arXiv:2508.15260, separates warm-up, confidence filtering, and adaptive sampling; those operations need an unambiguous ordering in this small-budget adaptation. [FACT:arXiv:2508.15260] [Paper](https://arxiv.org/html/2508.15260v1)

   **Counter-proposal:** Always finish both warm-up traces. For an explicitly labelled adaptation, compute stopping consensus over all eligible completed, nonempty traces before percentile filtering, and apply percentile filtering only to final selection. Specify zero-vote behavior and add a fixture with disagreeing warm-up answers that must reach adaptive sampling. If filtered consensus is retained instead, report the low variant’s degeneracy explicitly rather than treating it as a substantive online-stopping comparator.

3. **Major: the revised grading-audit unit assumes normalization preserves grading.** C-0118—the hypothesis that grading or accounting artifacts explain a utility gain—now groups answers by `(problem, normalized string)`. But the MathConstruct grader receives the full answer text through `parse_and_check`; the draft does not establish that every raw answer collapsed by its normalizer receives the same grade. This matters especially when reader defects are themselves under investigation. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py] [INFER]

   **Counter-proposal:** Deduplicate by problem identity and the exact grader input, retaining raw text and policy-selection weights. Aggregate normalized equivalents only after validating grade invariance. Before full-bank admission, also freeze stratum sample sizes and give every potentially relevant answer unit positive inclusion probability; a grading correction can change which comparator binds the frontier.

**C-0113 — declining within-problem submission hazard**

4. **Major: the proposed futility bound is not the contrast between the registered policies.** C-0144—the hypothesis that late submissions are less precise than restarts—and C-0146—the cross-fitted cutoff-restart solution—compare two policies that can both buy a second attempt. Continuing the first attempt can end without submission and trigger its own restart. Late-submission precision alone therefore does not represent the continuation policy’s accuracy. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

   **Counter-proposal:** Let \(E\) denote reaching the first decision where the two cutoff policies differ, and let \(Y_\tau\) be the correctness of the **complete policy output**, including its restart and fallback. For accuracy expressed as a fraction,

   \[
   \Delta A
   =P(E)\,\mathbb E[Y_{16}-Y_{38}\mid E],
   \qquad |\Delta A|\le P(E).
   \]

   For fully charged remaining cost \(C_\tau\),

   \[
   \Delta K
   =P(E)\,\mathbb E[C_{16}-C_{38}\mid E].
   \]

   These identities include both policies’ downstream attempts. The event must follow the actual finalization rule, including termination shortly before the nominal cutoff. [INFER]

   Replace the current synthetic recovery target and futility gate with these policy-level quantities. Treat the assumed precision gap of 0.3 as a sensitivity assumption, not a bound. Restrict conclusions to the evaluated cutoff range: survival at 16,000 tokens cannot bound gains from the candidate’s 8,000- or 12,000-token cutoffs. [OBS:draft.md] [INFER]

5. **Major: changing the endpoint to noninferiority does not solve inadequate accuracy precision.** The draft proposes token savings with accuracy maintained within one percentage point, while permitting accuracy to remain descriptive when its minimum detectable effect exceeds two points. Descriptive accuracy cannot establish that noninferiority requirement. Moreover, noninferiority would not establish C-0144’s or C-0146’s existing positive-accuracy predictions. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

   **Counter-proposal:** Keep Stage 0 free of efficacy decisions. Before admitting the full bank for an efficacy objective, calibrate the paired accuracy standard error for the one-point margin and require the registered lower confidence bound to exceed −1 percentage point, alongside the token-saving criterion. Plan power using the distance between the assumed true accuracy difference and that margin. If precision is inadequate, retain descriptive pilot reporting and leave superiority and maintained-accuracy conclusions unresolved.

6. **Major: the new hazard controls do not identify their stated mechanisms.** A call-count covariate in a token-bin logistic model does not establish that longer turns cause the token-scale decline: a bin’s submission probability also depends on how many submission opportunities occur within it. Recoding the first unsubmitted message as terminal changes the risk set and estimand; a slope shift alone does not establish that nudges caused the original slope. [OBS:draft.md] [INFER]

   **Counter-proposal:** Initially record both additions as descriptive diagnostics. For the call-clock explanation, define submission probability per completed tool call and explicitly derive the token-bin probability from the calls occurring in that bin; avoid conditioning on future call counts. For nudges, report sensitivity to stopping at the first unsubmitted message without causal attribution. A causal nudge claim would require a separately registered randomized intervention at eligible message boundaries.

   Preserve C-0113’s existing narrow interpretation: a negative within-problem slope can coexist with fixed fast/slow attempt types and does not uniquely identify deterioration during an attempt. [OBS:knowledge/claims.jsonl] [INFER]

**C-0114 — problem heterogeneity explains the pooled decline**

The proposed statement, prediction, and falsifier now consistently describe practical negligibility and compatibility with composition, rather than proof of exact constancy. That repairs the previous ledger objection. No additional target-specific issue is needed beyond correcting the hazard diagnostics above. [OBS:draft.md] [INFER]

**Shared ledger and Stage-0 admission**

7. **Major: the new claim IDs collide with existing claims.** The shared index already assigns C-0149 to the reader-comparison hypothesis and C-0150 to the observation that OWN-EF feeds reference-derived format errors to the model. The draft reuses both IDs for hazard hypotheses, although Run info provides C-0152 as the next free ID. Applying these additions would collide with another thread’s records. [OBS:knowledge/INDEX.md] [OBS:draft.md] [OBS:PROMPT.md]

   **Counter-proposal:** Allocate C-0152 and C-0153 to the revised hazard diagnostics, subject to the ledger’s allocation check, and replace every corresponding reference in claims, preregistration, overview, and vote. Preserve the existing reader claims.

8. **Minor: stochastic interval coverage is treated as a deterministic correctness test.** A correct estimator can produce a 95% confidence interval that misses its generating parameter. Requiring every planted interval to cover, then diagnosing any miss as incorrect code, can reject a correct instrument. [OBS:draft.md] [INFER]

   **Counter-proposal:** Use exact small examples for deterministic correctness checks. Validate interval coverage through a separately specified repeated-simulation check with Monte Carlo tolerance and fixed seeds; do not rerun selected failures until they pass.

The Stage-0 split resolves the previous objection to admitting a full experiment without dry-run evidence. After the instrument-specific revisions, Claude can execute the bounded validation ticket; its success should mean **ready for full-bank design review**, not automatic full-bank admission. The remaining efficacy and audit requirements can stay in that later review. [OBS:draft.md] [INFER]

```verdict
pass: false
issues:
  - issue: "Cutoff finalization does not preserve the reference runner's precedence among length termination, tool-call handling and call-limit checks, and retry charging does not consistently follow the actual stopping event. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]"
    counter_proposal: "Freeze the reference event-transition ordering and compare replay against the unmodified runner using deterministic mocked responses. Charge only reachable requests and retries, resolve failed-request usage, and scope exactness to the declared chunked process with its explicit seed schedule."
    severity: major
  - issue: "DeepConf-6 permits consensus checking before warm-up completes, and top-10-percent filtered consensus degenerates to a single retained vote within the six-trace budget. [OBS:draft.md] [INFER]"
    counter_proposal: "Complete both warm-up traces before checking consensus. Freeze an explicitly labelled adaptation using all eligible completed nonempty traces for stopping consensus and percentile filtering for final selection, with zero-vote and disagreeing-warm-up fixtures."
    severity: major
  - issue: "Normalized-answer audit units are not shown to preserve the raw-input grader's output, so their pooled correction weights may be invalid. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py]"
    counter_proposal: "Use problem identity plus exact grader input as the audit unit. Retain policy-selection weights, freeze stratum sizes before full-bank admission, and provide audit coverage for comparators that could become frontier-binding after correction."
    severity: major
  - issue: "The futility formula substitutes late-submission precision for the complete continuation policy, omitting its possible restart and fallback, and extends a 16,000-token survival argument beyond its valid cutoff range. [OBS:draft.md] [INFER]"
    counter_proposal: "Define the first policy-divergence event and derive accuracy and cost differences from complete downstream policy outcomes conditional on that event. Replace the synthetic target and futility gate accordingly, and treat the assumed precision gap as a sensitivity assumption."
    severity: major
  - issue: "The proposed one-percentage-point accuracy noninferiority requirement cannot be established by descriptive accuracy, and it does not test the existing positive-accuracy predictions. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]"
    counter_proposal: "Before full-bank efficacy admission, calibrate paired accuracy precision for the registered noninferiority margin and require its confidence-bound criterion alongside token savings. Otherwise retain descriptive reporting without maintained-accuracy or superiority conclusions."
    severity: major
  - issue: "The call-count adjustment and nudge recoding do not identify the causal mechanisms asserted by the new hazard hypotheses. [OBS:draft.md] [INFER]"
    counter_proposal: "Narrow both additions to descriptive diagnostics. Derive token-bin probabilities from an explicit per-call model, and interpret nudge recoding only as sensitivity to the termination definition unless a separate randomized intervention is registered."
    severity: major
  - issue: "The proposed additions reuse C-0149 and C-0150, which already identify reader-related claims in the shared ledger. [OBS:knowledge/INDEX.md] [OBS:draft.md]"
    counter_proposal: "Allocate C-0152 and C-0153 after checking availability, replace all references to the proposed hazard additions, and preserve the existing reader claims."
    severity: major
  - issue: "Requiring every planted 95-percent interval to cover its parameter confuses stochastic coverage failure with incorrect implementation. [OBS:draft.md] [INFER]"
    counter_proposal: "Separate deterministic known-answer fixtures from repeated-simulation coverage validation with fixed seeds and a prespecified Monte Carlo tolerance."
    severity: minor
endorse: []
```