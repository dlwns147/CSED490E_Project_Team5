I reviewed the revised proposal, its ledger entries, and the parser and reward-analysis source. The earlier substantive objections are resolved: the comparison now specifies its readers and limits conclusions to reward differences on a fixed panel. I recommend passing the design gate, with P1 still dependent on P0’s successful replay and pre-flight; this is design approval, not experimental validation. [OBS:draft.md] [INFER]

### C-0155 — Reference shape adds no material information

The all-fields-match branch is sound: identical extraction, primitive type, depth and coercion imply identical parsed outputs and rewards. Consequently, the primary contrasts are exactly zero without adjudicating correctness. Outside that branch, the joint disagreement-and-covariance criterion remains necessary; unchanged parse status alone does not establish unchanged majority membership. [OBS:draft.md] [INFER]

The reference baseline is appropriate for this diagnostic because the experiment asks how the existing reward implementation changes, rather than whether a new method improves accuracy or utility. [INFER]

### C-0156 — Reference shape increases reward alignment

The revised decision rule appropriately requires a materially positive finish or shortness covariance contrast while excluding a materially negative contrast in the other endpoint. Separately reporting specification evidence avoids treating a positive covariance as proof that the reference reader is correct. [OBS:draft.md] [INFER]

The draft also correctly withdraws an automatic training-reader switch. Under the stated exponential-reweighting surrogate,
\[
\left.\frac{dU}{d\eta}\right|_0
=100\,\operatorname{Cov}(Y^*,X)
-0.5\,\operatorname{Cov}(L_{\mathrm{ktok}},X).
\]
An accuracy covariance alone therefore does not establish even the surrogate utility direction, much less the outcome of an actual reinforcement-learning update. [INFER]

### C-0157 — Reference coercion merges majority classes

Restricting the partition comparison to commonly parsed attempts makes the structural prediction interpretable. Separating canonical renaming, lexical tie-breaking and partition changes prevents a changed winning class from being misreported as a merge. The source confirms that majority ties use lexical ordering of canonical strings. [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py]

One minor ledger inconsistency remains: the preregistration treats a nonzero merge share below the registered threshold as a failed prediction, whereas the claim’s `falsified_by` field names only identical partitions or a refinement violation. Synchronizing that field would make later reporting unambiguous. [OBS:knowledge/claims.jsonl] [OBS:draft.md]

### C-0162 — Validation versus coercion explains disagreements

The validator is now sufficiently specified for preparation: identical extraction and typed parsing, acceptance of exact depth or the single initial wrapping case, and rejection of other specified-depth mismatches. I independently read `match_list_depth`; its initial branch does wrap an object when its computed depth is one below the requested depth. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py]

The disagreement-set ratio measures comparator sensitivity, as claimed. It does not establish that either operation preserves mathematical meaning; the revision no longer makes that inference. [OBS:draft.md] [INFER]

### C-0163 — Reference shape decreases reward alignment

The narrowed integer-set mechanism matches the source: primitive-type inference recurses through sets, while `get_depth` treats sets as depth zero. At requested depth zero, a parsed multi-element flat list is rejected for integer type but concatenated for string or unspecified type. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py]

This establishes a possible failure mechanism, not its prevalence or covariance direction on the panel. P0’s field table and P1’s bounded adjudication remain necessary. [INFER]

### Evidence and execution limits

The fixed-panel identification bounds are appropriate conditional on the adjudicated labels; they are neither population confidence intervals nor guarantees against systematic adjudication error. Retaining unresolved labels as unknown and making no claim promotions preserves that distinction. [OBS:draft.md] [INFER]

I verified the cited literature in this session. [*TTRL: Test-Time Reinforcement Learning*](https://arxiv.org/abs/2504.16084), arXiv:2504.16084, motivates majority-based rewards; [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*](https://arxiv.org/abs/2502.10197), arXiv:2502.10197, supplies the benchmark context. [FACT:arXiv:2504.16084] [FACT:arXiv:2502.10197] [*From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning*](https://arxiv.org/abs/2505.22203), arXiv:2505.22203, already documents format-related verifier false negatives; the proposed diagnostic’s narrower distinction is reference-derived shape in nominally label-free rewards. [FACT:arXiv:2505.22203] [INFER]

No code was executed, labels produced, or measurements made in this review. No supported, refuted or killed status changes are proposed for endorsement.

```verdict
pass: true
issues:
  - issue: "C-0157's ledger falsified_by field omits the nonzero merge-share-below-5% outcome that the preregistration already treats as a failed prediction."
    counter_proposal: "Align the ledger falsified_by field with the preregistration: on a panel with eligible instances, a merge-only partition-change share below 5%, or any refinement violation, fails the prediction; no eligible instances makes the prediction non-evaluable. Keep the status hypothesized under the pilot rule."
    severity: minor
endorse: []
```