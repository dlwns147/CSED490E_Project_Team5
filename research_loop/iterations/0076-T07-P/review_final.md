I reviewed PSCREEN-PREP v5, the proposed preparation run for no-check proof generation. Its revised budget accounting and treatment of interrupted runs address the earlier design objections, but one mandatory sanity test still has its mathematical inequality reversed. I recommend correcting that test before queue admission; this is a specific implementation fix, not a request for a larger experiment. [OBS:draft.md] [INFER]

### C-0138 — Development-selected restart cutoff

The restart model is coherent under independent attempts conditional on the problem:

\[
N_i=\sum_{j=0}^{K-1}(1-F_i(b))^j,\qquad
A_i=N_iG_i(b),\qquad
C_i=N_iM_i(b).
\]

Here \(F_i(b)\) is completion probability, \(G_i(b)\) is valid-completion probability, and \(M_i(b)\) is expected charged tokens per attempt. Separating completion from validity permits incorrect completed proofs to terminate the policy, as the no-check setting requires. [INFER]

The fixed-cap, medium-effort, thinking-first and small-model cascade comparators are appropriate for this preparation run. Keeping thinking-first selection separate from whole-proof-first selection is justified by the verified paper [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*](https://arxiv.org/abs/2505.17813), arXiv:2505.17813, whose method stops on completion of thinking. The paper does not establish an advantage on this project’s proof population. [OBS:draft.md] [FACT:arXiv:2505.17813] [INFER]

The revised allocation accounting and prohibition on population conclusions from a runtime-selected completed prefix are sensible design repairs. Their implementation remains unverified: the draft explicitly says the entry point and watchdog have not yet been written. Retain the registered pre-generation tests; no additional budget machinery is requested in this review. [OBS:draft.md] [INFER]

### C-0107 — Long thinking wastes tokens

**Major issue: the mandatory synthetic test reverses the expected sign.**

Test 3 requires declining validity with completion time to produce \(G_i(b)<p_iF_i(b)\). But the draft defines \(p_i\) as validity among completed proofs. With the observation horizon \(H=48{,}000\) generated tokens made explicit, define

\[
p_i^H=P(V=1\mid T\le H,i),\qquad
p_i(b)=P(V=1\mid T\le b,i).
\]

Then

\[
G_i(b)-p_i^HF_i(b)
=F_i(b)\bigl[p_i(b)-p_i^H\bigr].
\]

If validity decreases with completion time, early completed proofs are more valid on average than all proofs completed by \(H\). Consequently, this difference is **nonnegative** for \(b<H\), strictly positive where early and later completion groups have different validity, and zero at \(H\). A correct implementation could therefore fail the registered test and halt the ticket. [OBS:draft.md] [INFER]

**Counter-proposal:** Define \(p_i^H\) explicitly and replace the synthetic assertion with the identity above. Require positive interior gaps for a planted strictly declining-validity population, negative gaps for increasing validity, and zero gaps for independent validity; require equality at \(H\) in every case. Mark the conditional validity rate undefined where no proofs complete, while retaining the directly estimable \(G_i(b)\). These are analytical expectations for Claude’s test implementation, not new measurements. [INFER]

**Minor issue:** The discrimination table groups C-0142 (yield maximized at the largest cap) with C-0107 under “peaks below 48k,” reversing C-0142’s ledger statement. Split those rows: C-0107 carries its registered waste prediction, while C-0142 predicts the population yield maximum at 48k. Preserve the distinction between a yield curve and an explanation of reasoning quality. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

### C-0139 — Forced proof at a thinking cap

The exact-token-prefix fork remains suitable as a descriptive intervention; it does not identify when useful reasoning occurred. Budget forcing itself is established prior work in [*s1: Simple test-time scaling*](https://arxiv.org/abs/2501.19393), arXiv:2501.19393; transfer to full-proof validity remains untested here. No additional blocking issue is identified for this target. [OBS:draft.md] [FACT:arXiv:2501.19393] [INFER]

No supported, refuted or killed claim status is proposed for endorsement. The preparation run should change no scientific claim status. [OBS:draft.md]

```verdict
pass: false
issues:
  - issue: "The mandatory closed-form sanity test requires declining validity with completion time to give G_i(b) below p_i*F_i(b), but with p_i defined among proofs completed by the observation horizon, the expected inequality is reversed. A correct implementation can therefore fail the test and halt the preparation run. [OBS:draft.md] [INFER]"
    counter_proposal: "Define p_i^H as validity conditional on completion by H=48000 generated tokens. Test G_i(b)-p_i^H*F_i(b)=F_i(b)*(p_i(b)-p_i^H): positive at informative interior cutoffs for planted declining validity, negative for increasing validity, zero for independent validity, and zero at H for every population. Mark conditional validity undefined when no proofs complete."
    severity: major
  - issue: "The discrimination table assigns a below-48k yield maximum to C-0142, although C-0142 states that yield is maximized at 48k. [OBS:draft.md] [OBS:knowledge/claims.jsonl]"
    counter_proposal: "Separate C-0107 and C-0142 into distinct rows and restate their registered predictions accurately; describe both as yield restrictions rather than identified mechanisms."
    severity: minor
endorse: []
```