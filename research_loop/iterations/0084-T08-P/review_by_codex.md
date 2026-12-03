The revised depth fixtures, tie classification and stage transition address the previous review’s objections. [OBS:draft.md] I do not pass the combined design yet: the validating reader remains underspecified, and the decision table would change Part B’s reader on evidence that establishes neither reader correctness nor a training benefit. [INFER] These need narrow fixes; no additional generation or broader diagnostic is required.

I reviewed the source without running experiments, extracting measurements or assigning labels.

**C-0155 (reference shape has negligible effect).** The benchmark-object fixtures now match `get_depth`: sets return depth zero, empty lists raise `IndexError`, and heterogeneous depths return `None`. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py] The all-fields-match shortcut is justified if extraction, primitive parsing, depth matching and canonicalization are identical between readers. Exact finite-panel bounds are appropriate here; they do not establish a population effect. [INFER]

**C-0156 (reference shape improves reward alignment).** The positive-contrast criterion is interpretable as a comparison of reward–validity covariance on the fixed panel. It does not establish the proposed mechanism that reference shape preferentially rejects invalid answers; retaining that explanation as an attribution is appropriate. [INFER]

**C-0157 (reference shape merges majority classes).** Separating canonical renaming, changes caused solely by lexical tie resolution, and partition changes fixes the earlier logical error. The structural comparison on commonly parsed attempts tests the registered merging prediction, but cannot certify that merged answers are semantically equivalent. The draft appropriately avoids that stronger conclusion. [OBS:draft.md] [INFER]

**C-0162 (validation versus coercion explains disagreements).** This target still lacks a reproducible comparator. “Validate without joining or reducing” does not completely define accepted nesting, while a fixture explicitly permits singleton wrapping. Different implementations can therefore change the disagreement sets and the registered comparator-sensitivity verdict. [OBS:draft.md] [INFER]

**Counter-proposal:** Freeze the validating reader as the same boxed extraction, normalization and typed `parse_answer` used by the coercing reader, replacing only `match_list_depth`:

- For unspecified depth, retain the parsed object.
- For specified depth, accept an exact depth match.
- Permit precisely the benchmark’s initial one-level wrapping rule when parsed depth equals required depth minus one.
- Reject every other mismatch; perform no joining, unwrapping or recursive repair.
- Record parsing or depth-evaluation exceptions as parse failures.

Restore the previous draft’s explicit public-text-to-primitive-type mapping in this preregistration, and freeze fixtures before inspecting panel disagreements. Define \(D_v\) and \(D_c\) explicitly as rows whose **parse-status Boolean** differs from the reference reader. This makes the intervention and denominator reproducible. These are proposed implementation rules, not measured findings.

**C-0163 (reference shape worsens reward alignment).** Source reading supports the narrow mechanism: a nonempty Python set of integer elements supplies primitive type `int` and depth zero, and a parsed multi-element flat list is rejected at that depth. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py] The broader statements that all set-valued originals reject every multi-element answer are inaccurate: at depth zero, primitive type `str` or `None` permits concatenation. Whether the panel contains the problematic integer-set case remains unknown. [INFER]

**Counter-proposal:** Qualify the set mechanism consistently in the brief, research overview, ledger notes and notification text. Have the preparation report retain primitive type alongside the set-typed flag, distinguishing rejection from concatenation and undefined-reference cases.

A separate, consequential problem is the decision-table instruction “T06 switches to rho_S^coerce.” T06 is the Part B training thread; a negative covariance contrast on this panel does not validate the public reader or identify the effect of training with it. [OBS:draft.md] [INFER] Even under an idealized exponential reweighting model, the local utility derivative for reward \(X\) is

\[
\left.\frac{dU}{d\eta}\right|_{\eta=0}
=
100\,\operatorname{Cov}(Y^*,X)
-
0.5\,\operatorname{Cov}(L_{\mathrm{ktok}},X),
\]

where \(L_{\mathrm{ktok}}\) is token cost in thousands. An accuracy-covariance contrast alone omits the cost term, and this surrogate is not an observed reinforcement-learning outcome. [INFER]

**Counter-proposal:** Replace the automatic switch with: “T06 receives both reward definitions, bounds and audited specification evidence; a public-reader variant becomes a candidate for its matched training comparison.” A demonstrated parser defect may warrant a separately documented repair, but that decision should cite the defect and regression fixtures rather than the covariance sign.

For reproducibility, also define the currently unexplained within-state coefficient as
\[
a^q_{ij}=R^q_{ij}-\overline R^{\,q}_{i,Z^q_{ij}},
\]
where the mean is over attempts in the same reader-defined state. This makes the stated coefficient for the within-state covariance contrast implementable. [INFER]

I verified the cited papers this session: [*TTRL: Test-Time Reinforcement Learning*](https://arxiv.org/abs/2504.16084) motivates majority-derived rewards; [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*](https://arxiv.org/abs/2502.10197) supplies the construction benchmark; and [*From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning*](https://arxiv.org/abs/2505.22203) documents format-related verifier errors. They motivate this audit but do not establish the panel-specific hypotheses. [FACT:arXiv:2504.16084] [FACT:arXiv:2502.10197] [FACT:arXiv:2505.22203] [INFER]

The shortest revision is to freeze the missing reader rules and remove the automatic downstream switch. The preparation stage should retain its existing stop for implementation review before the substantive comparison; no claim promotion is warranted. [INFER]

```verdict
pass: false
issues:
  - issue: "The validating public-schema reader is not specified completely enough to reproduce C-0162, the hypothesis that validation versus coercion explains parse disagreements. The draft permits singleton wrapping but does not define the remaining acceptance rules or restate the primitive-type mapping."
    counter_proposal: "Use identical extraction, normalization and typed parsing for both public readers. For the validating reader, retain unspecified-depth objects, accept exact depth matches, permit only the benchmark's initial one-level wrapping rule, and reject all remaining mismatches without joining, unwrapping or recursive repair. Freeze exception handling, the public primitive-type mapping and fixtures before inspecting disagreements. Define D_v and D_c as parse-status disagreement sets."
    severity: major
  - issue: "The decision table automatically switches T06, the Part B training thread, to the public reader when C-0163's negative alignment contrast is met. A finite-panel accuracy-covariance contrast establishes neither reader correctness nor a training or utility benefit."
    counter_proposal: "Replace the automatic switch with delivery of both reward definitions, identification bounds and audited specification evidence to T06. Treat the public reader as a candidate for T06's matched training comparison. Justify any immediate parser repair separately through a demonstrated specification defect and regression fixtures."
    severity: major
  - issue: "The brief, research overview and some notes overgeneralize the set-depth mechanism to all set-valued reference solutions, although depth-zero parsing can concatenate multi-element answers when the primitive type is str or None."
    counter_proposal: "Restrict the rejection statement to the verified nonempty integer-set reference case and parsed multi-element flat lists. Retain primitive type in the preparation report so rejection, concatenation and undefined-reference cases are distinguished."
    severity: minor
  - issue: "The within-state covariance coefficient uses a^q_ij without defining it, leaving a registered endpoint unnecessarily dependent on interpretation."
    counter_proposal: "Define a^q_ij as R^q_ij minus the mean reward among attempts from the same instance and reader-defined state, and retain the synthetic coefficient-identity check."
    severity: minor
endorse: []
```