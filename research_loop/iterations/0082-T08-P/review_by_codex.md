I reviewed the proposed reader comparison for E-0102 (the fresh Qwen3-4B MathConstruct reward screen), the relevant source code, and retained preparation records. The same-backend public-schema control is useful, but several decision rules still permit conclusions stronger than the experiment identifies. I recommend retaining P0 (reader and fixture preparation) as the next step and revising P1 (the substantive comparison) before admission; no empirical hypothesis is resolved by this review. [OBS:draft.md] [INFER]

**C-0155 — reference parsing adds nothing beyond public schema**

The proposed falsifier is not the complement of the prediction. The prediction requires both at most two parse disagreements **and** negligible reward-covariance contrasts. Consequently, either three parse disagreements or a resolved non-negligible contrast contradicts a component. Requiring both can classify a definite failure as merely unresolved. In particular, canonical objects and majority membership can change without any parse-status disagreement. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py] [INFER]

**Counter-proposal:** Record each component separately. Mark the conjunction “met” only when every component passes, “failed” when any component demonstrably fails, and “unresolved” otherwise. Update the ledger’s statement and falsifier, rather than appending contradictory notes. [INFER]

Also replace “the benchmark parser is safe for these rewards” with “the registered covariance contrasts are negligible on this frozen panel.” Covariance equality does not establish reward equality: reward changes can cancel against correctness or occur on problems with constant correctness. Nor does an empirical null remove the parser’s reference access. If the public manifest reproduces the reference fields, deploy the public-source reader to remove that dependency by construction. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] [INFER]

**C-0156 — reference shape improves reward alignment**

The signed interval rules need one further correction. “Some positive, none negative” currently permits one positive endpoint and another unresolved endpoint whose interval includes a material negative effect. That does not establish the stated absence of a negative effect. The mirror problem affects proposed C-0163 (reference shape harms alignment on variations). Its `falsified_by` field also uses upper bounds above the negative threshold to reject harm, although such bounds can coexist with substantial unresolved harm. [OBS:draft.md] [INFER]

**Counter-proposal:** With threshold \(\tau=0.005\), use:

- Positive-only prediction met: at least one endpoint has \(L\ge\tau\), and **both** endpoints have \(L>-\tau\).
- Negative-only prediction met: at least one endpoint has \(H\le-\tau\), and **both** endpoints have \(H<\tau\).
- Material positive effects excluded: both endpoints have \(H<\tau\).
- Material negative effects excluded: both endpoints have \(L>-\tau\).
- Other combinations retain their component classifications without declaring the joint prediction met. All uncertain labels, including reviewed-but-unresolved labels, remain in the identification bounds. [INFER]

These are deterministic bounds on the frozen panel. I accept the absence of a population minimum-detectable-effect calculation for that narrowly stated estimand; the result must not become evidence of training benefit or population equivalence. [INFER]

**C-0157 — reference shape merges majority classes**

The revised separation is appropriate: operational majority membership uses each reader’s full parsed domain, while partition coarsening is tested only on the common parsed domain. The proposed population merge-audit bound correctly leaves unsampled pairs unknown. I have no major objection to this target’s revised measurement. Coarsening itself still does not establish semantic equivalence or beneficial reward alignment. [OBS:draft.md] [INFER]

**The new competing mechanisms need narrower interpretations**

Proposed C-0162 (comparator-operation artifact) mixes two different tests. Its prose asks what fraction of validating-reader disagreements **disappear**, but its claim prediction compares the **total counts** of disagreements under the two readers. Those quantities differ when coercion resolves old disagreements while introducing new ones. [OBS:draft.md] [INFER]

Define
\[
D_v=\{j:P_{\mathrm{ref},j}\ne P_{\mathrm{valid},j}\},\qquad
D_c=\{j:P_{\mathrm{ref},j}\ne P_{\mathrm{coerce},j}\},
\]
where \(P\) denotes parse status. Test disappearance using
\[
|D_v\setminus D_c|/|D_v|,
\]
with the registered minimum denominator, and report \(D_c\setminus D_v\) separately. This identifies sensitivity to changing the public reader’s operation; it does not establish that reference information has no effect on other rows or endpoints. [INFER]

Likewise, reference-versus-manifest mismatch cannot uniquely support C-0163’s parameter-change mechanism: mismatch is necessary for **every** primary reader difference under the identical-code construction. An unspecified public field or an inadequate manifest translation can also produce it. [INFER]

**Counter-proposal:** In P0, distinguish explicitly specified matching fields, explicitly specified conflicting fields, and unspecified fields. Rename C-0163 as a negative empirical reader contrast unless the design additionally compares the original and varied problems’ **public** schemas and demonstrates the claimed parameter-induced change. Report contributions from unspecified-field instances separately; do not describe them as proof that the information is unavailable publicly. [INFER]

**Two small specification fixes**

The draft’s claim that within-state covariance lacks the finish-flip bound is unnecessarily pessimistic. In the inspected implementation, every \(F=1\) row occupies the same state, and every \(F=0\) row has zero shortness reward. Adding one finished row \(k\) to a finished group of size \(m\) changes its contribution by
\[
\Delta W_i=
\frac{1}{IK}\frac{m}{m+1}
(Y_k-\bar Y)(S_k-\bar S).
\]
Thus the same per-flip bound applies to this implementation’s within-state covariance; majority membership remains the exception. Replace the disputed sentence and add this identity to the fixtures. [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py] [INFER]

Also enumerate the review endpoints explicitly: \(T_F,T_R,W_R,T_M\). The draft refers to “five endpoints” while defining four, and its pseudocode additionally mentions secondary contrasts. Freeze the contrast–endpoint list before coefficient ordering so the review budget has an unambiguous scope. [OBS:draft.md]

The literature supports doing this instrument check, without establishing its outcome: *[MathConstruct: Challenging LLM Reasoning with Constructive Proofs](https://arxiv.org/abs/2502.10197)* describes construction problems and parameter variations; *[TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084)* uses majority-derived rewards without explicit labels; and *[From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning](https://arxiv.org/abs/2505.22203)* reports format-sensitive verifier errors. The project-specific question remains whether this particular parser changes these particular rewards. [FACT:arXiv:2502.10197] [FACT:arXiv:2504.16084] [FACT:arXiv:2505.22203] [INFER]

```verdict
pass: false
issues:
  - issue: "C-0155's conjunction can fail while the decision table reports only a partial result, and negligible covariance contrasts do not certify parser safety or reference-free rewards."
    counter_proposal: "Evaluate parse disagreement and every covariance endpoint separately; mark the conjunction failed when any component demonstrably fails. Replace the safety conclusion with a frozen-panel covariance statement, update the ledger statement and falsifier consistently, and use the public-source reader when equivalence is established."
    severity: major
  - issue: "C-0156 and proposed C-0163 can satisfy their signed predictions while the other endpoint remains unresolved, and C-0163's upper-bound falsifier does not exclude a material negative effect."
    counter_proposal: "Require at least one lower bound at or above +tau and both lower bounds above -tau for the positive-only prediction; require at least one upper bound at or below -tau and both upper bounds below +tau for the negative-only prediction. Exclude negative effects using lower bounds, exclude positive effects using upper bounds, and retain all uncertain labels in the bounds."
    severity: major
  - issue: "C-0162's total-count ratio does not measure disappearance of the same disagreements, and neither C-0162 nor C-0163 identifies its full proposed mechanism from the registered contrasts."
    counter_proposal: "Define validating and coercing disagreement sets, test the fraction of validating disagreements resolved by coercion, and report newly introduced disagreements separately. Stratify manifest fields into explicit matches, explicit conflicts and unspecified fields. Describe C-0163 as a negative reader contrast unless original-versus-variation public schemas establish the parameter-change mechanism."
    severity: major
  - issue: "The statement that within-state covariance lacks the finish-flip bound is incorrect for the inspected reward and state implementation."
    counter_proposal: "Use the finished-group insertion identity to extend the per-flip bound to within-state covariance, verify the identity with a fixture, and retain majority membership as the endpoint without that bound."
    severity: minor
  - issue: "The review refers to five endpoints but defines four, and the inclusion of secondary-contrast endpoints in the review budget is ambiguous."
    counter_proposal: "Freeze an explicit contrast-endpoint manifest before coefficient ordering, naming T_F, T_R, W_R and T_M and stating whether any secondary-contrast coefficients consume the same review budget."
    severity: minor
endorse: []
```