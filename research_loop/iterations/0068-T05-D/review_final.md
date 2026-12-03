I reviewed the revised design, the claim ledger, the previous synthesis, and the cited runner implementations. The revision fixes important conceptual problems, but I would **not admit the full experiment to the queue yet**: baseline semantics, cutoff replay, calibration order, and audit sampling remain underspecified in ways that can change the measured frontier. No experiment was run, and no claim-status change is endorsed. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0117 — baseline mixtures explain the apparent restart advantage**

This is the most consequential target because its answer depends on executable comparator definitions, not merely on collecting more attempts. [INFER]

1. **Major: PROV2 still has incompatible termination semantics.** The cited `tir_prov.py` defines its failure flag as `not pv or finish != "stop"`. Successful submissions in `tir_submit.py` instead have `finish == "submitted"`. Literal reuse therefore flags successful submissions regardless of provenance, changing acquisition and selection behavior. Specifying a 300-character output prefix does not resolve this mismatch. [OBS:~/SJ/POSTECH/nlp/poc/tir_prov.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

   **Counter-proposal:** Freeze an explicitly named SUBMIT-runner adaptation with a termination mapping and separate provenance predicate. Require fixtures for submitted, unsubmitted-stop, call-limit, and error outcomes, each with and without printed-answer support. Report the adaptation under its own name rather than claiming literal reproduction of historical PROV2.

   The confidence baseline also needs an executable specification for trace order, short traces, empty votes, ties, confidence weights, and threshold rounding with only two warm-up traces. *Deep Think with Confidence* specifies filtering and aggregation beyond the draft’s abbreviated policy row; its online threshold is the minimum confidence among a retained top-percentile warm-up set. A percentile interpolation over two traces is not automatically the same rule. Freeze the adapted algorithm and label every departure. [FACT:arXiv:2508.15260] [Deep Think with Confidence](https://arxiv.org/html/2508.15260v1)

2. **Major: the frontier excludes an essential control, and its sanity test is mathematically incorrect.** The draft’s enumerated frontier panel omits CAP-ONE, although capped single attempts are generated specifically to distinguish stopping gains from restart gains. Also, an exact mixture of two baseline arms need not lie on the frontier: another baseline can dominate that mixture. Consequently, KA4 cannot generally require its gap interval to cover zero. [OBS:draft.md] [INFER]

   **Counter-proposal:** Include CAP-ONE at every frozen cutoff in the baseline panel. Define the budget frontier explicitly as
   \[
   \bar A(k)=\max_{\lambda_b\ge0}
   \left\{\sum_b\lambda_b A_b:
   \sum_b\lambda_b=1,\quad
   \sum_b\lambda_b K_b\le k\right\},
   \]
   including the abstention arm. Use two deterministic fixtures: a mixture on a known exposed frontier segment must have gap zero; a mixture strictly below a stronger baseline must have a negative gap. Add a planted positive-gap candidate to check the sign convention. [INFER]

3. **Major: calibration requests unavailable measurements.** The pseudocode computes the frontier’s minimum detectable effect (MDE) after generating the calibration attempt bank, but generates Progressive-Hint Prompting (PHP) hint rounds only afterward. The full-panel frontier cannot be computed at that earlier point. PHP’s implementation and revision also remain unresolved. [OBS:draft.md]

   **Counter-proposal:** Resolve the family-specific PHP implementation before generation. Either execute its calibration branches before calculating the full-panel frontier uncertainty, or explicitly defer that calculation and label the initial calibration as covering only fixed restart contrasts. Do not silently substitute a reduced panel. For the selected frontier statistic, define a bootstrap-standard-error calculation rather than assuming that a per-problem difference \(D_i\) has already been specified. [INFER]

**C-0113 — declining within-problem submission hazard**

Narrowing this claim to an observable hazard slope is appropriate. A negative within-problem slope does not by itself distinguish deterioration during an attempt from a mixture of fixed fast and slow attempt types; the revised interpretation acknowledges that limitation. [OBS:draft.md] [INFER]

4. **Major: cutoff replay still lacks a complete terminal-state contract.** The bank normally postpones parsing a length-finished chunk until the assistant message completes, but the proposed runner parses at an absolute cap. Thus a policy stopping at an intermediate boundary needs a terminal operation on the partial buffer that the continuing bank did not perform there. The definition must distinguish extracting a fallback from executing a completed tool call, especially when a stop token coincides with the cutoff. [OBS:draft.md] [INFER]

   **Counter-proposal:** Specify one shared cutoff-finalization function used by direct execution and replay. It must define stop-token precedence, complete versus incomplete tool calls, partial final-channel extraction, fallback precedence, and whether any additional tool execution occurs. Extend the deterministic fixtures to compare these states—not just the final answer.

   Also freeze a bounded infrastructure-retry policy. Replay must charge only failed requests and retries that the evaluated policy would actually reach; a failure after its cutoff cannot be charged merely because the full bank encountered it. Keep complete bank-generation expenditure as a separate resource ledger. [INFER]

These changes also protect C-0144 (the late-submission precision hypothesis), C-0145 (cutoff irrelevance from early terminations), and C-0146 (cross-fitted cutoff restart), whose accuracy and cost contrasts depend on the same terminal semantics. [INFER]

**C-0114 — problem heterogeneity explains the pooled decline**

Separating slope sign from practical negligibility resolves the earlier overlapping decision rules. However, the proposed ledger update changes only the notes: the claim’s statement and prediction still require an exactly constant within-problem hazard, whereas the experiment reports compatibility with a prespecified equivalence band. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

**Counter-proposal:** Update the statement, prediction, and falsifier together to distinguish the exact-zero model from the practical-equivalence result. Retain “compatible with composition” as the interpretation; do not translate equivalence into proof that heterogeneity explains the decline. Also repair C-0144’s existing falsifier, which incorrectly calls a nonnegative lower accuracy bound contrary to its positive-gain prediction. These are minor ledger repairs provided the corrected experimental decision table remains authoritative. [INFER]

**C-0118 — evaluation artifacts explain the apparent utility gain**

5. **Major: the audit sampling unit is undefined for averaged policies.** The design averages policies over ordered attempt tuples, but its audit strata classify CF-RESTART and its comparator as simply “right” or “wrong.” A problem-level average can be fractional, so the proposed binary strata do not yet define a sampling frame. The audit also covers only the identical-fallback restart comparison, although the decision table permits conclusions about the full frontier. [OBS:draft.md] [INFER]

   **Counter-proposal:** Define an audit unit as a problem, policy execution tuple, and selected answer. Freeze its evaluation weight and inclusion probability; audit all units in a stratum smaller than its requested sample. Map corrections back to the actual policy averages while retaining source-problem clustering. Include disagreements involving the fixed cutoff contrast and frontier comparators, or restrict all corrected conclusions to the comparison actually audited. Reader changes must trigger cutoff/gate refitting and frontier recomputation as well as policy replay. [INFER]

**Execution gate**

6. **Major: the full ticket remains operationally blocked.** The draft explicitly says no dry-run artifacts exist, yet proposes advancing to analysis and lists no unresolved fatal issue. A promised later pre-flight is not present evidence that the modified runner is executable. [OBS:draft.md]

   **Counter-proposal:** Separate the bounded Stage-0 implementation and dry run from admission of the full bank. Claude should produce the runner revision, frozen policy specifications, fixture outputs, request accounting, and throughput projection for the already-described dry run. Review those artifacts before releasing calibration or full generation. Keep the full ticket in design until that review passes; this does not require reopening settled conceptual questions or running another historical-data diagnostic. [INFER]

```verdict
pass: false
issues:
  - issue: "The baseline panel is not executable as frozen: historical PROV2 flags every finish other than stop, whereas the proposed runner marks successful submissions as submitted, and the scaled confidence policy leaves consequential algorithm choices unspecified. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_prov.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]"
    counter_proposal: "Freeze and label a SUBMIT-runner PROV2 adaptation with an explicit termination mapping and provenance fixtures. Specify the confidence policy's ordering, short-trace behavior, filtering, weights, threshold rounding, empty-vote behavior, and ties before generation."
    severity: major
  - issue: "The enumerated frontier omits capped single-attempt controls, and KA4 incorrectly assumes every mixture of baseline arms lies on the frontier. [OBS:draft.md] [INFER]"
    counter_proposal: "Include CAP-ONE at every frozen cutoff, define the frontier using an expected-token budget inequality, and test exposed-segment mixtures, dominated mixtures, and a planted positive-gap candidate separately."
    severity: major
  - issue: "Calibration requests full-panel frontier precision before generating PHP calibration branches, so the requested statistic is unavailable at that step. [OBS:draft.md]"
    counter_proposal: "Freeze PHP implementations before execution and generate calibration branches before full-panel uncertainty estimation, or defer that endpoint explicitly. Specify a bootstrap-standard-error calculation for the selected frontier statistic."
    severity: major
  - issue: "Replay lacks a shared terminal-state specification for partial messages at cutoffs and a bounded, policy-specific infrastructure-retry accounting rule. [OBS:draft.md] [INFER]"
    counter_proposal: "Use one cutoff-finalization function in direct execution and replay, covering stop-token precedence, tool execution, partial final-channel extraction, and fallback. Freeze retry limits and charge only the execution prefixes and retries each policy reaches."
    severity: major
  - issue: "Binary audit strata are undefined for policies averaged over execution tuples, and the proposed audit does not support corrected conclusions against the full frontier. [OBS:draft.md] [INFER]"
    counter_proposal: "Define weighted problem-policy-tuple audit units with explicit inclusion probabilities and small-stratum handling. Audit the contrasts used for conclusions, preserve source-problem clustering, and refit selectors and the frontier after reader corrections."
    severity: major
  - issue: "The full experiment lacks dry-run artifacts while the vote advances to analysis and records no unresolved fatal issue. [OBS:draft.md]"
    counter_proposal: "Separate Stage-0 preparation from full-ticket admission. Have Claude supply the implemented runner, frozen policies, fixture results, accounting evidence, and throughput projection; keep the full experiment in design until pre-flight passes."
    severity: major
  - issue: "C-0114 retains an exact-zero statement despite an equivalence-based interpretation, and C-0144 retains a contradictory accuracy falsifier. [OBS:knowledge/claims.jsonl] [OBS:draft.md]"
    counter_proposal: "Align each claim's statement, predictions, and falsifier with the revised decision rules while retaining hypothesized status and distinguishing practical equivalence from exact constancy."
    severity: minor
endorse: []
```