The draft resolves the previous objections about power claims, audit normalization, hazard definitions, and the forcing bound. [OBS:draft.md] I would still revise it before admission: the grading contract can confuse measurement failure with invalid proofs, its positive controls use a different correctness standard, and its closest-baseline comparison is incomplete. [INFER] These are specific preparation fixes; they do not falsify any method or require a completed main experiment before instrument development. [INFER]

**C-0138 — development-selected restart cutoff for proof generation**

The preparation-only scope is appropriate: fixed-policy estimates, descriptive planning spreads, and no scientific status changes. The normalized audit correction and positive sampling probability for every completed proof address the previous estimator objection. [OBS:draft.md]

**Major: context limits and grading failures can create an artificial length effect.** Generation permits 48,000 output tokens, but no server context limit is specified. The existing gpu-server script defaults to a 40,960-token context. The proposed judge also inherits `min(16000, 34000 − len(prompt)//2 − 500)`, a character-based allowance that can become nonpositive, while exhausted request retries and missing verdicts become `INCORRECT`. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/host/gpu-server/mk.sh] [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] Consequently, longer proofs can receive negative labels because the measuring instrument cannot process them. [INFER]

**Counter-proposal:** freeze server context lengths and tokenize the complete formatted prompts. Require room for each generation prompt plus its registered output allowance, and each complete judge input plus its registered judging allowance. Preserve request failures, truncated grading, and unparsable verdicts as measurement failures. Resolve them through the existing offline audit or report unresolved accuracy bounds; do not silently treat them as mathematical invalidity. Restrict parsing to an explicit final `CORRECT` or `INCORRECT` verdict, rather than the inherited fallback that searches narrative verdict words. These checks belong inside PREP before the attempt bank is generated.

**Major: positive controls are not certified under the tested rubric.** The draft selects controls using Open Proof Corpus labels, but evaluates a stricter standard requiring every claim to be true and every nontrivial step justified. It acknowledges this mismatch and nevertheless stops when enough controls are rejected. [OBS:draft.md] The corpus permits limited errors under its competition-scoring rubric; its positive labels therefore do not guarantee validity under the proposed strict rubric. See [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*, arXiv:2506.21621](https://arxiv.org/html/2506.21621v3). [FACT:arXiv:2506.21621] A correct strict grader could fail this test. [INFER]

**Counter-proposal:** have Claude assess every proposed positive control against the frozen strict rubric before seeing any judge output. Freeze qualifying positives and consequential negative edits before judge calls, using a deterministic replacement order for unsuitable controls. If strict positive controls cannot be established within the preparation budget, report that prerequisite as unresolved. Re-reading only rejected controls is insufficient because it makes certification depend on the tested grader.

**Major: the claimed distinction from the closest baseline is overstated.** [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/html/2505.17813v2), selects on thinking completion, includes `short-1@k`, and describes sequential execution. [FACT:arXiv:2505.17813] Thus neither absence of a substantive vote at \(m=1\) nor sequential execution alone establishes the draft’s novelty. Its whole-proof-first baseline also makes a different selection decision. [INFER]

**Counter-proposal:** retain whole-proof-first and add thinking-first replay from the same traces. Select the first attempt entering the final channel, cancel competitors, and let the selected attempt finish within its original cap. Charge competitors through cancellation and the selected attempt’s full write-up; specify ties and failed write-ups without hindsight fallback. Describe the proposed contribution as the development-selected, fixed-cutoff, submit-first-completed policy evaluated on full-proof validity. This adds no generation arm.

**C-0107 — long thinking wastes tokens on proof attempts**

The separate whole-proof and thinking-termination hazards repair the previous event/risk-set mismatch. Keeping these measurements descriptive is appropriate. [OBS:draft.md]

**Minor: the discrimination table still conflates yield improvement with declining validity among completions.** Under C-0104, the censoring-only hypothesis, \(G_i(b)=p_iF_i(b)\). With \(M_i(b)\) denoting expected charged tokens, valid-output yield is \(p_iF_i(b)/M_i(b)\), which can vary with the cutoff even when completed-proof validity remains constant. Therefore the yield component of C-0107 can coexist with censoring-only behavior. [INFER]

**Counter-proposal:** give C-0107 a separate descriptive yield row. Assign the negative within-problem late-minus-early validity prediction specifically to C-0120, the late-completion validity hypothesis. Do not describe these as mutually exclusive mechanisms or claim that the preparation sample discriminates them.

**C-0139 — forcing a proof at a thinking cap**

Keeping the forcing bound descriptive, with no population exclusion or parking decision, resolves the previous sparse-event objection. Budget forcing is established prior work in [*s1: Simple test-time scaling*, arXiv:2501.19393](https://arxiv.org/abs/2501.19393); its effect on this proof population remains unknown. [OBS:draft.md] [FACT:arXiv:2501.19393]

**Minor: the existing helper does not implement the registered intervention exactly.** `think_cuts` reconstructs prefixes through text tokenization and inserts an early-answer sentence, whereas this draft requires the original generated token IDs and no added sentence. [OBS:~/SJ/POSTECH/nlp/poc/llm.py]

**Counter-proposal:** add a structural test verifying that the forced request contains the original prompt and exact retained token-ID prefix, followed only by the registered channel transition. Record the intervention separately from the legacy helper and charge all executed generation and offline measurement work.

C-0140 (medium-effort generation), C-0141 (the completion-gated small-to-large cascade), and C-0142 (the valid-proof yield maximum) can remain secondary preparation readouts. No supported, refuted, or killed status change is justified. [INFER]

```verdict
pass: false
issues:
  - issue: "The generation server context limit is unspecified, the judge uses a character-based context allowance, and failed grading becomes INCORRECT. These choices can create length-dependent measurement errors. [OBS:draft.md] [INFER]"
    counter_proposal: "Freeze server context limits and validate complete tokenized inputs against the registered output allowances before generation. Parse explicit final correctness verdicts only. Keep failed, truncated, and unparsable grading separate from proof invalidity; resolve these cases offline or report unresolved accuracy bounds."
    severity: major
  - issue: "Open Proof Corpus positive labels do not certify the stricter correctness rubric used by the preparation grader, so rejecting controls can falsely disqualify a functioning grader. [OBS:draft.md] [FACT:arXiv:2506.21621]"
    counter_proposal: "Have Claude certify every positive control against the frozen strict rubric before judge calls, using a deterministic replacement order. Freeze qualifying positives and consequential negative edits together. Report unavailable strict controls as an unresolved prerequisite rather than grader failure."
    severity: major
  - issue: "The closest-work comparison overlooks short-1@k and sequential short-m@k, while whole-proof-first replay does not implement thinking-first selection. The stated novelty and baseline panel therefore need revision. [FACT:arXiv:2505.17813] [INFER]"
    counter_proposal: "Add thinking-first replay using the existing traces, charging cancellation and the selected attempt's full write-up, with fixed tie and failure rules. Retain whole-proof-first separately and narrow the novelty statement to development-selected fixed-cutoff submission on full-proof validity."
    severity: major
  - issue: "The discrimination table treats cutoff-yield improvement and declining completed-proof validity as equivalent, although censoring-only behavior can produce cutoff-dependent yield. [INFER]"
    counter_proposal: "Report the C-0107 yield curve separately and assign the negative late-minus-early validity prediction to C-0120. Keep preparation outputs descriptive and avoid mutually exclusive mechanism interpretations."
    severity: minor
  - issue: "The cited forcing helper inserts an early-answer sentence and reconstructs token prefixes, unlike the exact token-prefix intervention registered for C-0139. [OBS:~/SJ/POSTECH/nlp/poc/llm.py]"
    counter_proposal: "Add a structural prefix test requiring the original prompt, exact retained generated token IDs, and only the registered channel transition. Log the forced request and account separately for policy cost and all preparation overhead."
    severity: minor
endorse: []
```