I reviewed the selected Euler questions and the stored experiment’s validity limits. Five distinct mechanisms remain worth discriminating, but the supplied evidence does not establish which explains the historical hinted-versus-fresh difference. [OBS:knowledge/claims.jsonl] [OBS:experiment/audit_codex.md] The most informative next measurement is a matched, fresh hinted-versus-fresh transition table that separates generated answers, submission, wrapper fallback, and audited correctness; answer matching alone cannot settle the accuracy question. [INFER]

## Scope and evidence boundary

This is **Part A—inference-time answering in the standard no-check setting**. Correctness judgments are offline measurements, never inputs to answer generation or selection.

The targets are:

- **C-0085 (hinted versus fresh Euler attempts):** which part of the answering process changes when a previous answer is supplied.
- **C-0088 (execution confounding):** whether the historical accuracy difference disappears under common generation conditions.
- **C-0048 (evaluation and accounting distortion):** whether grading errors and omitted costs inflate apparent useful headroom. [OBS:knowledge/claims.jsonl]

**E-0049 (the stored Euler acquisition diagnostic)** explicitly withdrew its failure-partition and fully charged endpoints because retained outputs and retry accounting were incomplete. Its machine-readable report still contains contradictory validity language; its estimates cannot establish a mechanism or supply validated prospective costs. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

**G-0006 (the retired adoption-only or closeness-based hint explanation)** remains closed: the supplied material does not establish its required held-out perturbed-hint calibration. None of the hypotheses below revives that mixture model. [OBS:knowledge/graveyard.jsonl]

Progressive-Hint Prompting uses repeated interactions with previous answers as hints; a single hinted branch is therefore a diagnostic component, not the complete baseline. [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

## Common quantities

Let \(H\) denote a hinted second attempt and \(F\) a fresh second attempt. Both follow the same freshly generated first attempt, with matched execution conditions.

Define:

- \(S_T\): branch \(T\) submits a parsable answer.
- \(Y_T\): that submitted answer is specification-valid; \(Y_T=0\) without submission.
- \(R_T\): correctness of the actual returned answer after the existing wrapper’s fallback or selection.
- \(K_T\): fully charged policy cost in thousands of tokens, including the first attempt and failed work.
- \(Z\): first-attempt status—submitted correct, submitted wrong, or no submission—determined offline.

For either a raw-answer or returned-answer estimand, use the corresponding accuracy consistently:

\[
\Delta U=100\,\Delta acc-0.5\,E[K_H-K_F].
\]

An accuracy improvement counts as a utility improvement only when \(100\Delta acc>0.5E[K_H-K_F]\). Report accuracy and tokens separately, and report active-parameter tokens alongside them. [INFER]

The hypotheses below are **restricted causal accounts**, not mutually exclusive explanations of every possible observation. Their joint signatures distinguish the pure accounts; combinations can remain unidentified. [INFER]

## Competing hypotheses

### H1 — Execution conditions create the historical contrast

**Mechanism.** Hinted and fresh attempts were generated under different distributions of serving conditions, session histories, budgets, or tool failures. Hint conditioning need not cause the historical population-accuracy difference. [SPEC]

**Model and distinctive prediction.** Let \(X\) contain execution conditions fixed before branch generation, and let \(\mu_T(x)\) be validated returned-answer accuracy under condition \(x\). The execution-only restriction is

\[
\mu_H(x)=\mu_F(x)=\mu(x).
\]

Consequently,

\[
\Delta acc_{\mathrm{historical}}
=\int\mu(x)\,[dP_H(x)-dP_F(x)],
\qquad
\Delta acc_{\mathrm{standardized}}=0.
\]

The distinctive signature is that common execution weights remove the contrast **without label corrections or a wrapper explanation accounting for that removal**. [INFER]

**Falsifier.** An adequately precise, randomized matched comparison establishes a nonzero validated population-accuracy difference. Changed answer matching alone does not falsify this hypothesis: conditional behavioral changes may cancel in aggregate. [INFER]

**Evidence and prior.** Historical provenance is unmatched, and the ledger explicitly retains execution confounding as unresolved; no supplied matched result contradicts it. **Prior: medium**, because the confound is documented but its signed contribution is unknown. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml]

**Solution space if true.** Reproducible generation conditions become a prerequisite for identifying useful inference-time behavior. [INFER]

### H2 — Grading and missing costs inflate the apparent gain

**Mechanism.** Differential grading errors or omitted work favor one procedure, while hindsight maximization can preferentially select affected attempts. This is the principal measurement-artifact alternative. [SPEC]

**Model and distinctive prediction.** For a fixed policy, let \(e_T=\widetilde R_T-R_T\) be recorded-minus-valid correctness and \(m_T=K_T-\widetilde K_T\) be omitted thousands of tokens. Then

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{valid}}
=
100E[e_H-e_F]+0.5E[m_H-m_F].
\]

The empirical prediction is that this **signed correction**, rather than merely the existence of defects, removes the useful margin. For C-0048’s hindsight claim, selections must be recomputed after correction; the fixed-policy identity alone is insufficient. [INFER]

**Falsifier.** A contribution-weighted audit and reconciled accounting bound the correction below the apparent margin, leaving corrected headroom above the existing \(2.0\)-utility-unit threshold. A clean, unweighted disagreement sample does not suffice. [OBS:knowledge/claims.jsonl] [INFER]

**Evidence and prior.** E-0049 documents missing costs and incomplete outputs, but neither establishes which arm benefits. **Prior: high that measurement defects exist; medium that they explain the useful margin.** [OBS:experiment/exec_stdout.md]

**Solution space if true.** Corrected evaluation and accounting determine which apparent opportunities remain worth pursuing. [INFER]

### H3 — Wrapper fallback preserves answers without improving generation

**Mechanism.** An existing wrapper returns the first answer when the hinted branch fails to submit. Correct first answers are thereby preserved even if hinted generation itself is no better than fresh generation. This is a deterministic output-policy mechanism, not latent model adoption. [SPEC]

**Model and distinctive prediction.** If the wrapper keeps a submitted hinted answer and otherwise returns the first answer, whose correctness is \(Y_1\),

\[
R_H=Y_H+(1-S_H)Y_1,
\]

so

\[
E[R_H-Y_H]=P(S_H=0,Y_1=1).
\]

Its distinctive signature is exact concentration of the wrapper’s accuracy uplift in **correct-first-answer, non-submitting-branch** cases, with no uplift in wrong-first-answer cases. If both branches use that fallback, their differential wrapper contribution is \(E[(S_F-S_H)Y_1]\). [INFER]

**Falsifier.** Verified wrapper behavior differs from the assumed mapping, the predicted cases cannot account for the returned-answer margin, or a material raw-generation gain survives after separating the wrapper contribution. These outcomes reject the fallback-only account. [INFER]

**Evidence and prior.** The project record identifies fallback copying as a historical concern, while the selected claim warns that preserving a correct first answer cannot improve on retaining that same answer. **Prior: medium**, pending verification of the actual wrapper and its contribution. [OBS:CHARTER.md] [OBS:knowledge/claims.jsonl]

**Solution space if true.** The relevant opportunity concerns output retention and acquisition costs rather than improved mathematical computation. [INFER]

### H4 — Hints change submission probability, not submitted-answer quality

**Mechanism.** Hint conditioning changes whether generation reaches a valid submission interface before termination. Under the restricted account, it does not change the answer distribution conditional on submission within the same problem and first-attempt context. [SPEC]

**Model and distinctive prediction.** For context \(c\), let \(s_T(c)=P(S_T=1\mid c)\) and let \(v_c(a)\) be a common conditional distribution over submitted answers:

\[
P(A_T=a,S_T=1\mid c)=s_T(c)v_c(a).
\]

If \(q(c)\) is the correctness probability under \(v_c\), then

\[
\Delta acc_{\mathrm{raw}}
=E_c[q(c)(s_H(c)-s_F(c))].
\]

The distinctive restriction is **proportional expansion of submitted-answer probabilities**, with unchanged conditional answer composition. A submission increase without this restriction supports a broader mixed mechanism, not termination alone. [INFER]

**Falsifier.** A sufficiently precise conditional answer-composition change contradicts the common-\(v_c\) model, or the measured submission contribution is too small to explain the raw-accuracy difference. Pooled conditional accuracy is insufficient because changes in the submitting-problem mixture can create apparent quality changes. [INFER]

**Evidence and prior.** Submission is unresolved in C-0085; historical trace limitations prevent a reliable decomposition. **Prior: medium**, because submission is a plausible channel but no supplied matched measurement establishes its magnitude. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md]

**Solution space if true.** Generation completion becomes a potential efficiency target. The unfinished-first-attempt extension belongs to **T05 (the inference-time frontier thread)** and is not a separate proposal here. [OBS:knowledge/claims.jsonl] [INFER]

### H5 — Hints redirect computation toward more reliable solution routes

**Mechanism.** A previous candidate changes which computational route the model follows, increasing the probability of a mathematically reliable route. The resulting answer can differ from the supplied candidate; this account concerns changed computation, not copying or wrapper preservation. [SPEC]

**Model and distinctive prediction.** In a fixed problem and first-attempt context, suppose two computational routes have submission-conditioned correctness probabilities \(\theta_1>\theta_0\). Let \(w_T\) be the probability of route 1, with

\[
w_H=\operatorname{sigmoid}(\operatorname{logit}(w_F)+\beta),
\quad \beta>0,
\qquad s_H=s_F=s.
\]

Holding route-specific answer laws fixed gives

\[
\Delta acc_{\mathrm{raw}}
=s(w_H-w_F)(\theta_1-\theta_0)>0.
\]

The distinctive joint prediction is a route-frequency shift, unchanged submission probability, and an accuracy change matching that shift. On wrong-first-answer cases, correct outputs necessarily differ from the hint. Route definitions must describe computational behavior independently of eventual correctness; otherwise the model is circular. [INFER]

**Falsifier.** A powered comparison excludes the required route-frequency increase, contradicts the fixed route-specific outcome laws, or finds no predicted raw-accuracy improvement. Improved accuracy without an identifiable route shift does not establish this mechanism. [INFER]

**Evidence and prior.** **C-0014 (the perturbed-hint comparison)** did not separate its registered correctness contrasts, and the prior adoption model failed calibration; neither establishes computational redirection. **Prior: low**, because the proposed causal route remains unobserved. [OBS:knowledge/claims.jsonl]

Published work also reports that intrinsic self-correction can degrade reasoning, supporting explicit measurement of breakage but providing no Euler-specific effect size. [*Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798](https://arxiv.org/abs/2310.01798). [FACT:arXiv:2310.01798]

**Solution space if true.** Informative conditioning of generation becomes worth investigating, subject to the measured cost frontier. [INFER]

## Discrimination table

These are predictions of the restricted accounts, not observed results. “Unrestricted” means that endpoint alone cannot distinguish the explanation. [INFER]

| Hypothesis | Common execution conditions | Audited labels and full costs | Raw versus wrapper output | Submission and conditional answer law | Computational-route evidence |
|---|---|---|---|---|---|
| H1: execution confounding | Validated population contrast becomes zero. | Correction need not explain the historical margin. | Unrestricted. | Changes may cancel in population accuracy. | Unrestricted. |
| H2: measurement distortion | Matching alone need not remove the recorded margin. | Signed correction removes the useful margin. | An invalid scoring convention is corrected; legitimate fallback remains policy behavior. | Recorded patterns may change after validation. | No true route improvement is required. |
| H3: fallback preservation | Returned-answer uplift can remain. | Legitimate fallback survives correction. | Uplift equals the correct-first/no-submission fallback contribution. | Raw-generation improvement is unnecessary. | No route change is required. |
| H4: submission change | A raw-accuracy difference remains. | Difference survives validation. | Raw improvement precedes wrapper fallback. | Submission changes; conditional answer law remains fixed. | No conditional route-quality change is required. |
| H5: computational redirection | A raw-accuracy difference remains. | Difference survives validation. | Improvement exists before fallback. | Submission is unchanged; submitted-answer quality improves. | Route-frequency shift predicts the accuracy change. |

H1’s zero population contrast can coexist with compensating conditional effects. Therefore, no matching statistic or single conditional contrast uniquely identifies an internal mechanism. [INFER]

## Highest-value measurement

**My choice is one fresh, paired hinted-versus-fresh transition panel, preserving both raw submissions and actual returned answers.** It addresses the most hypotheses with the same generated attempts; this is a qualitative information-per-GPU-hour judgment because endpoint-compatible runtime and variance estimates are not supplied. [INFER]

For Claude’s subsequent design:

1. Generate a fresh first attempt, then matched \(H\) and \(F\) branches in reset sessions with randomized branch order. Retain all first-attempt strata; keep any no-answer placeholder stratum explicit. [INFER]
2. Preserve full outputs, token identities, available logits or log probabilities, finish reasons, truncation, tool failures, session lineage, wrapper actions, and every incurred token cost. Missing fields remain unknown. [INFER]
3. Audit specification, gold, and grading on disagreements plus a probability-sampled concordant component before attributing accuracy changes. Preserve inclusion probabilities and unresolved judgments. [INFER]
4. Report paired accuracy, tokens, utility, and active-parameter tokens for retaining the first attempt and each purchased-branch policy. A single hinted branch must not be reported as complete Progressive-Hint Prompting. [INFER]
5. Treat route annotation as a secondary measurement only if an outcome-independent route definition is feasible. Failure to identify routes leaves H5 unresolved. [INFER]

For a problem-level paired endpoint \(D_i\), the required minimum detectable effect is

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

using whole-problem paired bootstrap uncertainty. Repetitions remain inside problem clusters; conditional-stratum ratios require resampling their numerators and denominators together. Historical utility variance cannot substitute for matched-accuracy or answer-matching variance. [INFER]

The previous decision retains a provisional \(0.04\) accuracy-fraction contradiction target for execution confounding; that is a planning target, not a predicted hint effect. No supplied calculation establishes that the fresh design can detect it. If endpoint-specific MDE exceeds the defensible effect, redesign before running that scientific comparison. [OBS:prev/synthesis.md] [INFER]

Missing execution or accounting prerequisites mean **infeasible**; precise contradiction means **falsified for the restricted model**; wide intervals mean **imprecise**. A nonsignificant contrast does not establish equivalence. [INFER]

No experiment, labeling, extraction, or new numerical measurement was performed here. No claim status changes or new method designs are proposed.

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
```

~~~brief
The historical Euler hint advantage remains unexplained. C-0085 (how hints change Euler attempts), C-0088 (execution differences as the explanation), and C-0048 (grading and missing-cost distortion) require different measurements; answer matching alone cannot resolve them.

Five explanations remain distinguishable in principle: execution conditions, measurement errors, wrapper fallback, changed submission probability, and changed computation. Their quantitative predictions are reasoning only. The stored experiment’s audit documents incomplete traces and accounting, but does not establish which explanation causes the apparent advantage. The retired adoption-mixture explanation remains closed.

The most useful next measurement is a fresh matched hinted-versus-fresh panel that preserves generated submissions and wrapper-returned answers separately, with offline correctness validation and complete costs. We do not know yet whether its accuracy endpoint has adequate precision; the cheapest check is an endpoint-specific power calculation using compatible execution and variance evidence. No experiments were run and no claims were promoted.
~~~