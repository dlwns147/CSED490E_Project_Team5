I reviewed C-0024 (how answer readers change policy behavior), the draft’s hypotheses, the ledger, and the ASC-2 implementation. The MathConstruct reader comparison is worth pursuing, but the proposal should not pass unchanged: its mathematical model omits an implemented fallback, its collision statistics do not establish several claimed conclusions, and two proposed claim IDs are already occupied. These are derivation and record-review findings; I ran no experiments or new measurements. [OBS:draft.md] [OBS:knowledge/INDEX.md] [INFER]

### C-0024 — Required revisions

**1. Blocking: the model does not describe the implemented baseline.**

The draft defines ASC-2 (stop after two agreeing attempts, otherwise use a third) as always returning the third answer after disagreement. The implementation instead returns the **last parsable answer** among attempts three, two and one. Consequently, the stated accuracy equation requires an additional assumption that the third answer is always parsable, or a separate fallback term. [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py]

**Counter-proposal:** retain the collision equation as an explicitly restricted derivation. For the actual baseline, let \(A_R\) denote agreement under reader \(R\), and \(L_R\) the last-parsable fallback index. Use

\[
a_R=E[\mathbf1_{A_R}Y_2+\mathbf1_{\neg A_R}Y_{L_R}],
\qquad
K_R=E[K_1+K_2+\mathbf1_{\neg A_R}K_3],
\]

where \(Y_j\) is offline correctness and \(K_j\) is fully charged kilotokens. This directly accommodates reader-dependent parseability, heterogeneous costs and fallback selection. [INFER]

The simplification \(K_R=c(3-P(A_R))\) requires suitable independence and equal expected costs within each problem; aggregate token means across heterogeneous problems do not identify the unweighted agreement probability. Remove the inferred agreement rate and token-saving ceiling from the headline, and use them only as conditional illustrations. [INFER]

**2. Blocking: low correct-answer collision is not equivalent to uninformative agreement.**

The draft’s \(\kappa_c\) and \(\kappa_w\) denote collision probabilities conditional on two correct or two wrong attempts. Under its independent-attempt, sound-reader assumptions,

\[
P(\text{correct}\mid\text{agreement})
=\frac{p^2\kappa_c}{p^2\kappa_c+(1-p)^2\kappa_w}.
\]

Low \(\kappa_c\) can make agreement rare while leaving agreement highly informative. Likewise, \(\kappa_w>\kappa_c\) alone does not establish negative reward alignment: even the draft’s ASC-2 gain changes sign at \(p\kappa_c=(1-p)\kappa_w\). Four-attempt plurality also depends on answer-class structure and tie handling beyond these two pairwise quantities. [INFER]

**Counter-proposal:** distinguish three outcomes: agreement frequency, correctness conditional on agreement, and policy accuracy–cost change. Rewrite the genuine-multiplicity hypothesis as predicting **rare useful stopping opportunities**, rather than uninformative agreement. Treat negative plurality-reward covariance as a separate empirical prediction, with frozen tie rules and an explicitly defined denominator; do not derive it from \(\kappa_w>\kappa_c\). [INFER]

**3. Blocking: “validity-blind” does not guarantee a sound canonical reader.**

A parser can avoid gold answers and checker verdicts yet still merge correctness-distinct outputs—for example, by sorting an ordered construction or dropping multiplicities. Such merging invalidates the assumed absence of correct–wrong collisions. [INFER]

**Counter-proposal:** freeze a type-specific reader that preserves sequence order and multiplicity unless the problem specification explicitly makes them irrelevant. Unsupported types should retain the original equality rule. Include a competing evaluation-artifact explanation: apparent agreement gains arise from false merges or altered parseability. Claude should audit changed-equivalence cases against the specification and offline grader before attributing any gain to harmless formatting normalization. [INFER]

This is materially relevant because *MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197, evaluates constructed objects using programmatic checks; answer validity cannot be inferred from formatting alone. [Paper](https://arxiv.org/abs/2502.10197). [FACT:arXiv:2502.10197]

**4. Major: replay needs coverage and invariance, not merely independent seeds.**

The draft’s offline-identification claim omits sufficient pool depth, complete outputs, fixed generation settings and execution-state invariance. A finite pool permits exact evaluation of a policy on those realized draws; it does not reveal population utility exactly. Same seeds also do not guarantee identical regenerated traces under execution nondeterminism. [INFER]

**Counter-proposal:** replace the hypothesis with a conditional replay lemma: a reader-only stopping/selection intervention can be evaluated on a complete exogenous attempt pool when generation is invariant to that intervention and every reachable attempt is available. Require exact action and answer agreement when replaying identical recorded inputs. Treat live-run discrepancies as an implementation diagnostic, rather than a falsification of the conditional lemma. [INFER]

For feedback policies, define divergence by the **first changed policy action on a shared prefix**, including hints, stopping and fallback decisions. The ledger already records this restriction for C-0024. The frequency of changed initial reads in OR cannot substitute for the probability of any action divergence across the complete policy. [OBS:knowledge/claims.jsonl] [INFER]

**5. Major: the proposed sample cannot support all advertised interpretations.**

The draft alternates between needing two and four attempts per problem. Its conditional collision estimates exclude problems without enough valid attempts, and its proposed use of a small-model pool does not test hypotheses explicitly about gpt-oss-120b. Those distinctions affect the estimand, not merely precision. [OBS:draft.md] [INFER]

**Counter-proposal:** use a prospective, fully logged four-attempt gpt-oss-120b panel for the proposed joint screen, or explicitly rewrite the hypotheses for the available model. Report conditional collision statistics with their eligibility definition, alongside full-panel policy accuracy and costs that retain failures and unparseable outputs. Separate small-model findings rather than pooling them. Have stage D compute precision for the actual paired endpoint and declared clustering; the draft’s illustrative interval width is not sufficient to say one pass “decides” all hypotheses. [INFER]

**6. Blocking for ledger application: claim identifiers collide.**

The draft assigns C-0131 to offline identification and C-0132 to reader granularity. The existing index assigns C-0131 to forced-proof validity and C-0132 to late restarting on Euler; Run info identifies C-0133 as the next free ID. [OBS:knowledge/INDEX.md] [OBS:PROMPT.md]

**Counter-proposal:** allocate fresh IDs from C-0133 after checking the current ledger, and update every parent, focus, thread and prose reference consistently. Keep the replay lemma as a methodological condition rather than consuming an empirical-hypothesis slot.

**7. Major: keep this work attached to a concrete baseline decision.**

The draft proposes an additional diagnostic track and escalation to revisit historical rows, although its question can be attached to prospective baseline evaluation. The existing supported C-0058 (token-gated shorter-attempt selection) is scoped to its registered comparison against one attempt; uncertainty about ASC-2 does not itself overturn that claim. [OBS:draft.md] [OBS:knowledge/INDEX.md] [INFER]

**Counter-proposal:** make T08 supply a frozen reader specification and paired original-reader versus canonical-reader ASC-2 comparison to T05, the inference-time frontier thread. Report accuracy, fully charged tokens, active-parameter tokens and secondary utility \(U=100a-0.5K\). Supply the corresponding reward diagnostic to T06, the training thread, without duplicating its experiments. Park the OR feedback hypothesis without another run or historical-data exception request.

The simplest comparator is the existing agreement policy with representation-preserving parsing. *Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning*, arXiv:2401.10480, already studies agreement-based sampling termination; *Latent Self-Consistency for Reliable Majority-Set Selection in Short- and Long-Answer Reasoning*, arXiv:2508.18395, already studies alternatives to exact-string consistency. Their verified abstracts support treating this proposal as baseline validation, with broader novelty still unestablished. [ESC](https://arxiv.org/abs/2401.10480), [Latent Self-Consistency](https://arxiv.org/abs/2508.18395). [FACT:arXiv:2401.10480] [FACT:arXiv:2508.18395]

```verdict
pass: false
issues:
  - issue: "The ASC-2 accuracy model omits the implemented last-parsable-answer fallback, and aggregate token means do not identify agreement rates under heterogeneous costs."
    counter_proposal: "Model the actual agreement and fallback branches explicitly, charge realized attempt costs, and restrict the simplified collision equations to their stated assumptions."
  - issue: "Low correct-answer collision does not imply uninformative agreement, and higher wrong-answer collision alone does not establish negative plurality-reward alignment."
    counter_proposal: "Separate agreement frequency, agreement precision and policy value; state negative plurality covariance as an independent prediction with frozen tie rules."
  - issue: "A validity-blind canonical reader can still merge correctness-distinct constructions and invalidate the sound-reader assumption."
    counter_proposal: "Freeze specification-preserving type-specific normalization, retain original equality for unsupported types, and have Claude audit changed-equivalence cases offline before attributing gains."
  - issue: "The offline-identification claim omits pool coverage and generation invariance and confuses realized-pool replay with exact population utility."
    counter_proposal: "Replace the claim with a conditional replay lemma, require exact replay on identical recorded inputs, and define feedback divergence by the first changed policy action."
  - issue: "The proposed data requirements alternate between two and four attempts, condition on observed validity, and permit model substitution without changing the claims."
    counter_proposal: "Specify a prospective four-attempt panel for the named model, retain full-panel policy endpoints, report conditional eligibility separately, and compute endpoint-specific precision in stage D."
  - issue: "The draft reuses C-0131 and C-0132, which already identify different hypotheses in the shared ledger."
    counter_proposal: "Allocate unused identifiers beginning at C-0133 after checking the current ledger and update all references consistently."
  - issue: "The proposed diagnostic track and historical-data escalation are unnecessary for the immediate baseline decision, and reader uncertainty does not overturn the registered one-attempt comparison."
    counter_proposal: "Attach the reader comparison to T05's prospective baseline evaluation, share model-specific reward diagnostics with T06, retain existing supported statuses, and park the OR rerun."
endorse: []
```