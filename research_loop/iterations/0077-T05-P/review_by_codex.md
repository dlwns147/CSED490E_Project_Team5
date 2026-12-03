I reviewed the proposal against the solver, client, ledger and previous decision. Removing the chunked runner simplifies the instrument, but the replacement does not yet justify exact replay of real executions: the mock assumes prefix consistency, the logger can miss transport retries, and failed requests can leave outcomes—not just costs—unknown. [OBS:draft.md] [INFER] I recommend revising the instrument ticket without expanding its budget; these are implementation and identification issues, not evidence against restart efficacy. [INFER]

**C-0117 — baseline mixtures explain apparent frontier gain.**

The budget-constrained frontier, including capped single attempts and abstention, remains an appropriate comparator. However, its capped-arm coordinates depend on C-0154, the new hypothesis that long-cap logs reproduce shorter capped runs; that dependency is unresolved for real executions. Keep C-0117 hypothesized and defer frontier inference until the replay limitations below are resolved or bounded. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

I independently located [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/abs/2505.17813), which proposes stopping parallel generations after the first \(m\) finish, and [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260), which uses internal confidence to filter reasoning traces. These support retaining the proposed baseline families; neither establishes the draft’s replay equivalence. [FACT:arXiv:2505.17813] [FACT:arXiv:2508.15260] [INFER]

**C-0113 — declining submission hazard within problems.**

No new target-specific objection: the draft correctly limits the slope to a descriptive within-problem association and acknowledges that fixed fast and slow attempt types can produce it. Defer estimator validation as proposed, and retain the termination and tool events needed to construct its risk sets. [OBS:draft.md] [INFER]

**C-0114 — problem heterogeneity explains the pooled decline.**

No new target-specific objection: reporting a negative slope separately from practical equivalence within ±0.20 log-odds per 8,000 generated tokens avoids treating overlapping hypotheses as mutually exclusive. “Compatible with composition” is the appropriate interpretation; Stage 0 cannot establish the mechanism. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

**Major issue 1: the replay claim exceeds what the mock establishes, especially after a lost response.**

The [solver](~/SJ/POSTECH/nlp/poc/tir_submit.py:110) does pass the cap through `room` and seed requests using `seed + calls`. That establishes facts about request construction, not cap independence of the complete server, tool and failure processes. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

The mock generates a fixed sequence from `(prompt ids, seed)` and truncates it. Passing that mock tests the replay implementation **conditional on the mock’s prefix-consistency assumption**. Determinism alone does not imply prefix consistency, and default serving reproducibility is not guaranteed by [vLLM’s documentation](https://docs.vllm.ai/en/latest/usage/reproducibility/). Neither exact equality nor equality in distribution follows merely by attributing disagreements to batching. [OBS:draft.md] [INFER]

More concretely, suppose a long request loses its response after the server has generated beyond the shorter cutoff. The client has neither the missing prefix nor evidence that the shorter request would also have failed. The draft’s rule—use the retry if the exception occurred before the cutoff—cannot identify that counterfactual from `try_index` and a token-cost interval. Bounding usage does not recover an answer. [INFER]

**Counter-proposal.** State the lemma conditionally: before policy divergence, generation and tool transition kernels must be cap invariant, the necessary events must be observed, and terminal-token and usage semantics must match. Establish mock transition correctness separately from real-server equivalence. Classify each replay as either reconstructable under those assumptions or unresolved; never silently exclude unresolved policies or assign their retry output to the missing counterfactual. [INFER]

For a policy contrast, let \(m\) be the evaluation weight of unresolved outcomes and \(d_{\mathrm{known}}\) the weighted accuracy difference contributed by resolved outcomes. A conservative identification interval is
\[
\Delta A\in[d_{\mathrm{known}}-m,\ d_{\mathrm{known}}+m].
\]
Propagate cost bounds separately into utility. Add a lost-crossing-response fixture whose correct result is “unresolved,” and require direct capped evaluation before an efficacy conclusion if these bounds cannot decide it. This needs no larger Stage-0 run. [INFER]

**Major issue 2: the proposed request inventory is above the transport retry layer.**

The [client constructor](~/SJ/POSTECH/nlp/poc/llm.py:9) does not specify `max_retries`. The [official Python client documentation](https://github.com/openai/openai-python#retries) describes automatic retries for selected failures. Consequently, one wrapped `completions.create` invocation can represent multiple HTTP attempts; the proposed wrapper does not establish that every generation request was inventoried. The effective installed configuration still needs to be recorded. [OBS:~/SJ/POSTECH/nlp/poc/llm.py] [INFER]

A successful outer call can therefore conceal an earlier failed transport attempt, and `[0, max_tokens]` for one outer call is not a valid total upper bound when multiple requests may have generated tokens. [INFER]

**Counter-proposal.** Preserve the reference retry behavior and log each transport attempt beneath the client retry layer, recording attempt identity, request body, response or exception, and server request identifier when available. Freeze the client version and effective retry setting. Apply usage bounds to each transport attempt, while distinguishing transport retries from the solver’s whole-attempt retry. Add a fixture where a transport failure is followed by a successful retry and require both to remain in the inventory. Include all retries in resource accounting and budget enforcement. [INFER]

**Major issue 3: completion-request logs do not contain the complete replay state.**

The [solver’s terminal answer](~/SJ/POSTECH/nlp/poc/tir_submit.py:133) depends on executed tool outputs and the `subs.jsonl` submission records. Its cleanup deletes the temporary tool directory, while [`main()`](~/SJ/POSTECH/nlp/poc/tir_submit.py:178) replaces failed-attempt state and truncates successful output records. A completion wrapper containing response tokens and prompt lengths cannot reconstruct all of these events, particularly a terminal submission with no subsequent model request. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

**Counter-proposal.** Extend the passive logger to preserve input prompt token IDs, tool-call inputs and solver-visible outputs, session restart events, submission records, and attempt return or exception events before cleanup or truncation. Retain generated-token usage separately from returned token-ID counts and validate their correspondence. Replay recorded tool events rather than re-executing generated code. Add fixtures for a terminal submission without a subsequent request and an exception after tool execution. [INFER]

The existing small dry run can remain an instrument-only pilot, with no efficacy claim or claim promotion. Passing its mock should mean “transition implementation validated under stated assumptions,” not “real-server replay equivalence established.” [INFER]

```verdict
pass: false
issues:
  - issue: "C-0154, the long-cap replay hypothesis, asserts real-server equivalence that the prefix-consistent mock assumes rather than establishes. A lost response spanning a cutoff can leave the shorter policy's answer and retry behavior unidentified even when usage is bounded. [OBS:draft.md] [INFER]"
    counter_proposal: "Rewrite C-0154 as a conditional replay statement requiring cap-invariant generation and tool transitions, observed events, and matching terminal and usage semantics. Separate mock correctness from real-server validation. Mark missing counterfactual outcomes unresolved, retain their evaluation weight, propagate worst-case accuracy and cost bounds, and add a lost-crossing-response fixture whose expected result is unresolved. Require direct capped evaluation before efficacy conclusions when the bounds cannot decide the contrast. [INFER]"
    severity: major
  - issue: "The proposed completions.create wrapper does not inventory HTTP attempts inside client-library retries, so successful calls can conceal failed generation costs and the per-call max_tokens bound can understate total usage. The effective retry configuration is not frozen. [OBS:~/SJ/POSTECH/nlp/poc/llm.py] [INFER]"
    counter_proposal: "Preserve reference retry behavior while logging each transport attempt beneath the retry layer. Freeze the client version and effective retry setting; record request identity, body, response or exception, and available server identifiers. Bound usage separately per transport attempt, distinguish transport retries from whole-solver retries, and add a failed-then-successful transport fixture. Charge all attempts to the resource budget. [INFER]"
    severity: major
  - issue: "The completion-wrapper schema omits tool outputs, submission records and attempt state needed for replay. The reference runner deletes temporary tool state, overwrites failed attempts and truncates returned records, so terminal answers and full-state equality cannot be recovered from the proposed logs alone. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]"
    counter_proposal: "Passively persist prompt token IDs, tool inputs and solver-visible outputs, session restarts, submission records, and attempt return or exception events before cleanup and truncation. Validate returned token counts against usage and replay recorded tool events without re-execution. Add fixtures for terminal submission without another model request and exception after tool execution. [INFER]"
    severity: major
endorse: []
```