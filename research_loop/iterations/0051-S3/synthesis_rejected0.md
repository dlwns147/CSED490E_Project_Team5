I merged both hypothesis sets and their cross-reviews. The historical Euler advantage remains unexplained: control flow, submission, answer preservation, execution conditions, and evaluation errors remain viable, but several proposed discriminators do not follow from their models. No mechanism is newly supported, and neither the historical replay nor the fresh panel is ready to justify a causal conclusion as originally proposed. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 1. Convergent

### Target and evidence boundary

This is **Part A—inference-time answering in the standard no-check setting**. Gold answers and correctness judgments are used offline, never to judge candidates during generation.

The focus remains:

- **C-0085 (how hints change Euler attempts):** distinguish changes in generation, submission, and returned-answer handling.
- **C-0088 (execution confounding):** test whether matching execution conditions removes the population accuracy contrast.
- **C-0048 (grading and omitted-cost distortion):** determine whether signed evaluation and accounting corrections remove apparent useful gains. [OBS:knowledge/claims.jsonl]

The target is a historical **multi-round** Progressive-Hint Prompting comparison, not an observed randomized comparison of one hinted and one fresh second attempt. The stored report describes 170 Euler problems with gpt-oss-120b:

| Procedure | Recorded accuracy | Recorded generated tokens per problem | Replication scope |
|---|---:|---:|---|
| ONE: retain one attempt | 51.47% | 10.50 thousand | Six seed rotations |
| ASC-2: adaptive sampling, permitting a third attempt | 54.80% | 27.20 thousand | Six rotations |
| Progressive-Hint Prompting (PHP) | 59.41% | 23.54 thousand | One PHP run |
| ONE on PHP’s first-attempt seed | 51.76% | 9.99 thousand | One seed-5 baseline |

These are recorded-label, recorded-cost descriptions. Candidate A reports PHP minus its seed-5 baseline as +7.65 accuracy points for +13.56 thousand tokens, approximately +0.87 utility units. The report’s seed-5 label identifies the first-attempt baseline; the candidate and previous synthesis identify round seed 73. That distinction needs frozen input provenance before reuse. [OBS:experiment/results/report.json] [OBS:candidates/A.md] [OBS:prev/synthesis.md]

**E-0049 (the stored Euler acquisition diagnostic)** withdrew its failure-partition and fully charged endpoints: retained outputs were truncated and failed-call retries were never logged. Its report still contains incompatible validity language. Missing historical retry costs cannot be reconstructed by rescoring. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

### Shared measurement requirements

Both candidates separate generation from the returned answer and require accuracy–tokens reporting. Define:

- \(S_T\): branch \(T\) submits a parsable answer.
- \(Y_T\): its submitted answer is valid; zero without submission.
- \(B\): validity of the first attempt’s parsed final, whether submitted or not.
- \(R_T\): validity of the answer actually returned after fallback.
- \(K_T\): fully charged policy cost in thousands of tokens.

For each explicitly chosen accuracy estimand,

\[
\Delta U=100\Delta acc-0.5E[K_H-K_F].
\]

Raw-submission accuracy and returned-answer accuracy must not be interchanged. Every purchased stage, failed call, and retry is charged; active parameters multiplied by tokens accompany cross-model comparisons. [OBS:candidates/B.md] [INFER]

The shared prospective requirements are reset sessions, randomized branch order, common generation settings, complete outputs and token records, available logits or log probabilities, finish reasons, truncation, failure kinds, and execution lineage. Offline evaluation must cover disagreements and a probability-sampled concordant component, retaining inclusion probabilities and unresolved labels. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Shared live explanations

**Execution confounding.** Under the restricted execution-only account, validated accuracy satisfies \(\mu_H(x)=\mu_F(x)\) at matched execution conditions \(x\); standardizing both arms therefore gives \(\Delta acc=0\). A precise nonzero matched population contrast contradicts that restriction. Changed matching or opposing conditional effects alone do not. Candidate A assigns low prior plausibility; candidate B assigns medium plausibility. Neither supplies matched evidence settling it. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Evaluation and accounting distortion.** With \(e_T\) denoting recorded-minus-valid correctness and \(m_T\) omitted thousands of tokens,

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{valid}}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

The hypothesis requires a signed correction large enough to explain the margin, not merely detectable defects. For C-0048’s hindsight-selection claim, selections must also be recomputed after correction. Both candidates consider defects plausible; their differential contribution remains unknown. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Submission change.** Both retain a termination channel, linked to **C-0116 (hints improve restart submission probability)**, owned by **T05 (the inference-time frontier thread)**. A positive hinted-minus-fresh submission contrast is its basic prediction; a sufficiently precise nonpositive contrast rejects that positive channel on the tested population. This thread must not register a duplicate. [OBS:knowledge/claims.jsonl]

**Preservation without better computation.** Both distinguish retaining an existing answer from improving generation. Preserving a correct first answer can beat a destructive replacement comparator, but cannot improve correctness over retaining that same correct answer. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

The verified paper [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797) describes repeated interactions using previous answers as hints. A single-round diagnostic must therefore remain distinct from the complete PHP baseline. [FACT:arXiv:2304.09797]

## 2. Divergent

### A — Hint-free control flow as the comparator

Candidate A retains an important alternative: additional sampling, agreement stopping, and fallback could explain some historical improvement without a beneficial hint effect. [OBS:candidates/A.md]

Its restricted model uses independent attempts with probabilities \(c,w,n\) of correct submission, wrong submission, and non-submission, respectively; it assumes no wrong-answer collisions and no correct unsubmitted finals. For a hint-free replay of PHP’s control flow,

\[
A_{\mathrm{replay}}-A_{\mathrm{ONE}}
=c[(1-c)(1-w)+n^2]\ge0.
\]

This is a conditional mathematical prediction, not an estimate of Euler’s gain. The proposed replay uses the seed-5 base and ordered draws from the other stored seeds, applying the actual stopping and fallback rules. Its transport depends on **C-0038 (exchangeability of stored seeds within problems)**. [OBS:candidates/A.md] [INFER]

The surviving falsifier is a sufficiently precise mismatch between the control-flow-only account and the corresponding comparison under justified transport assumptions. Historical replay alone cannot distinguish hint causation from execution changes. Candidate A’s prior is medium-low. If supported, the relevant opportunity would concern allocation and stopping rather than hint content. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

### A — Selective preservation, with the invalid sign test removed

Candidate A proposes preserving correct first answers with probability \(\alpha_C\), wrong first answers with probability \(\alpha_W\), and otherwise recomputing, where \(\alpha_C>\alpha_W\). [OBS:candidates/A.md]

For submitted first attempts \(S=C\cup W\), its model gives

\[
E[(Y_H-Y_1)\mathbf1_S]
=P(W)(1-\alpha_W)f_W-P(C)(1-\alpha_C)(1-f_C).
\]

Under its common independent fresh-attempt law, this becomes

\[
c\{w(\alpha_C-\alpha_W)-n(1-\alpha_C)\}.
\]

Selective preservation therefore **does not guarantee positive gain**: losses through non-submission can exceed the preservation benefit. A nonpositive result cannot falsify selective preservation generally. Positive gain would reject the restricted blind benchmark, but would not uniquely identify preservation because recomputation or submission changes could also explain it. [OBS:reviews/review_of_A.md] [INFER]

The behavioral decomposition survives within C-0085; the latent adoption account is not newly registered. **G-0006 (the retired adoption-only or closeness-based hint mixture)** remains closed until a two-component model predicts held-out perturbed-hint outcomes within eight percentage points. No supplied result meets that condition. Candidate A assigns selective preservation low prior plausibility. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/claims.jsonl]

The verified [*Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798](https://arxiv.org/abs/2310.01798) reports failures and occasional degradation under intrinsic self-correction. It motivates measuring breakage; it supplies no Euler-specific effect size or falsification. [FACT:arXiv:2310.01798]

### Review of B — Retain cancellation and stratified matching as benchmarks

The review of B requests retention of the earlier restricted copying benchmark. Let \(p_i\) be fresh submission-required correctness and \(s_i\) the probability that an incorrect fresh attempt nevertheless submits. With blind copying probability \(\alpha\), common attempt laws, conditional independence, and zero hinted-minus-fresh contribution from non-submitted bases,

\[
\Delta a=\alpha E[p_i(1-p_i)(1-s_i)].
\]

For first-answer stratum \(z\),

\[
\Delta match_z=\alpha(1-m_z^F),\qquad
\Delta_C=\alpha(1-f_C),\qquad
\Delta_W=-\alpha f_W.
\]

Here \(m_z^F\) is the fresh branch’s answer-match probability. These restrictions explain how large matching changes can coexist with small net accuracy changes. They are diagnostic benchmarks, not revived adoption claims. [OBS:prev/synthesis.md] [OBS:reviews/review_of_B.md] [INFER]

### A and B — Different restrictions on termination

Candidate A proposes a content-independent submission hazard multiplier \(\kappa>1\):

\[
\sigma_H=1-(1-\sigma_F)^\kappa,\qquad
\Delta acc=q(\sigma_H-\sigma_F).
\]

It predicts comparable responses to actual-first-answer and content-control hints under the restricted content-independent model. Equal multipliers do not imply equal submission gains across strata with different baseline hazards. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

Candidate B supplies a sharper answer-composition restriction. Within the same problem and first-attempt context \(c\),

\[
P(A_T=a,S_T=1\mid c)=s_T(c)v_c(a),
\qquad
\Delta acc_{\mathrm{raw}}=E_c[q(c)(s_H(c)-s_F(c))].
\]

A changed conditional answer distribution contradicts this pure termination account. Pooled conditional accuracy cannot test the restriction reliably because the composition of submitting problems may change. Both candidates assign this mechanism medium prior plausibility. [OBS:candidates/B.md] [INFER]

### A — Relay of an unsubmitted parsed answer

Candidate A distinguishes non-submitted bases with a nonempty parsed final, \(N_f\), from those without one, \(N_0\). If a hinted branch relays the parsed answer with probability \(\beta\), parsed-answer correctness is \(\pi_B\), and fresh accuracy is \(f_N\), then

\[
acc_H=\beta\pi_B+(1-\beta)f_N.
\]

The gain over fresh is \(\beta(\pi_B-f_N)\), whereas the gain over a baseline already crediting the parsed answer is

\[
(1-\beta)(f_N-\pi_B),
\]

which may be negative. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

The distinctive proposed signature is increased submission of the exact parsed first answer in \(N_f\), with no corresponding relay channel in \(N_0\). Equal aggregate rescue rates alone are not a safe falsifier without accounting for different baseline distributions. Candidate A assigns medium prior plausibility. [OBS:candidates/A.md] [INFER]

Candidate A and its reviewer report that `poc/php_eul.py` credits parsed first answers and fallback without requiring submission, while hinted rounds require submission. That source file is not included in this bundle, so this is retained as their reviewed code observation. The supplied E-0049 reader independently shows that historical ONE also credits parsed finals without a submission requirement. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:experiment/results/euler_identification_diagnostic.py]

### B — Deterministic fallback accounting

Candidate B separates output fallback from model-level relay. For a branch whose policy returns its submitted answer or otherwise the parsed base answer,

\[
R_H=Y_H+(1-S_H)B,
\qquad
E[R_H-Y_H]=P(S_H=0,B=1).
\]

If both branches use this fallback, its differential contribution is \(E[(S_F-S_H)B]\). These are exact accounting identities conditional on the specified policy, not evidence that the mechanism explains the historical margin. Full multi-round PHP requires its actual sequential policy. [OBS:candidates/B.md] [INFER]

A fallback-only account fails if verified policy behavior differs, the eligible cases cannot account for the margin, or a material raw-generation improvement remains. Candidate B assigns medium prior plausibility. [OBS:candidates/B.md]

### B — Computational-route redirection

Candidate B proposes two independently defined computational routes with submission-conditioned correctness \(\theta_1>\theta_0\). If

\[
w_H=\operatorname{sigmoid}(\operatorname{logit}w_F+\beta),\quad
\beta>0,\quad s_H=s_F=s,
\]

then

\[
\Delta acc_{\mathrm{raw}}
=s(w_H-w_F)(\theta_1-\theta_0)>0.
\]

The distinctive restriction is a route-frequency change whose contribution predicts the accuracy change, without increased submission. Route labels must be defined independently of correctness. Without feasible route annotation, a residual accuracy gain remains compatible with this account but cannot establish it. Candidate B assigns low prior plausibility. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

**C-0014 (perturbed-hint correctness contrasts)** did not separate the registered conditions; **C-0013 (adoption-mixture calibration)** failed its calibration requirement. The charter’s failed computational-distance predictor supplies additional weak evidence against a simple route account, without falsifying all computational redirection. [OBS:knowledge/claims.jsonl] [OBS:CHARTER.md]

### A and review of B — Sampling variation

PHP has one recorded run, whereas the reported comparators average six overlapping rotations. Sampling variation or favorable-run selection remains an ordinary explanation. The review predicts regression toward the comparator across independent fresh runs if the historical excess was noise; no specific regression magnitude is established. A paired historical interval is a cheap uncertainty summary, but rotations sharing attempts are not independent replications. [OBS:candidates/A.md] [OBS:reviews/review_of_B.md] [INFER]

## 3. Conflicts

| Unresolved disagreement | Cheapest resolving action and estimated cost |
|---|---|
| **A prioritizes stored replay; B prioritizes a fresh matched panel.** Replay is cheaper, but cannot identify hint effects separately from execution changes. | Check field sufficiency and produce a bounded descriptive replay if usable: zero GPU-hours, CPU minutes estimated by A. Preserve the fresh panel as the causal comparison; do not infer equivalence from an inconclusive replay. |
| **A assigns execution confounding low plausibility; B assigns medium plausibility.** | A randomized matched fresh comparison with endpoint-compatible power. A’s preliminary three-arm estimate is approximately three GPU-hours per 170-problem block; a 10-row dry run must establish applicable throughput and full cost. |
| **The charter shorthand attributes benefits to “any number”; the detailed ledger reports unresolved perturbed-hint contrasts.** | Inspect the original registered contrasts and outcomes at zero GPU cost. Until reconciled, retain the ledger’s non-separation result and label content-independent termination untested. |
| **A’s content-control arm alternates between `unknown` and a random matched-magnitude number.** These interventions test different questions. | Freeze one control and its handling of empty first answers before generation; zero GPU-hours for design. A missing-answer placeholder must remain a separately reported stratum. |
| **The earlier planning scenarios favor matching more than accuracy, but neither supplies definitive prospective power.** | Recalculate endpoint-specific precision using compatible data and assumptions. This is a zero-GPU design calculation; fresh variance collection requires a separately costed, justified pilot. |
| **A’s numerical replay and scoring thresholds are presented more strongly than their derivations allow.** | Treat them as planning thresholds, then test them only after fixing the estimand, equivalence margin, and uncertainty procedure. No hypothesis gains support from choosing a threshold. |

These conflicts remain empirical or design questions; the synthesis does not choose a mechanism by argument. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

### Retained discrimination table

The cells describe restricted models, not established observations. Joint mechanisms can imitate one another. [INFER]

| Explanation | Matched raw accuracy | First-answer matching | Submission | Returned-answer accounting |
|---|---|---|---|---|
| Control flow alone | No residual hint effect after matching the full policy | No necessary hint-specific change | Governed by unchanged attempt law | Stopping and fallback explain the gain |
| Restricted copying benchmark | Correct-first benefit and wrong-first harm can cancel | Increases according to \(\alpha(1-m_z^F)\) | Depends on copying and fresh-law assumptions | Separate from deterministic fallback |
| Pure termination | Gain equals the submission contribution | Conditional answer composition stays fixed within context | Increases | Raw gain precedes fallback |
| Parsed-answer relay | Depends on parsed-answer quality | Increased exact matching in \(N_f\) | Relayed answers become submitted | May lose against already credited parsed finals |
| Deterministic fallback only | No raw improvement required | Generated matching is not diagnostic | Non-submission activates fallback | Uplift equals the eligible correct-base contribution |
| Route redirection | Positive gain predicted by route shift | No universal matching magnitude | Unchanged under B’s restriction | Raw gain survives fallback separation |
| Execution-only accuracy account | Standardized population contrast is zero | Conditional effects may cancel | No uniform stratum prediction | Must use matched policy semantics |
| Evaluation/accounting distortion | Corrected contrast changes by signed label errors | Strata can change after correction | Reader-dependent patterns may change | Omitted costs and grading corrections remove the margin |
| Sampling variation | Independent repetitions do not sustain the historical excess | No required stable signature | No required stable signature | Uncertainty explains the apparent difference |

### Precision and cost limits

The previous synthesis supplies **planning scenarios**, not measured effect sizes:

| Endpoint | Proposed effect | Approximate minimum detectable effect |
|---|---:|---:|
| Population hinted-minus-fresh accuracy | 1.4–3.6 percentage points | 3.7–5.9 points for 170 problems and four blocks |
| Wrong-first-answer matching | 0.18–0.27 probability units | 0.13–0.20 probability units |

The accuracy comparison is underpowered under those assumptions. Matching may be detectable in some scenarios, but the overlapping ranges do not guarantee adequate power. Submission and small-stratum endpoints require their own calculations; utility power is not established. [OBS:prev/synthesis.md] [OBS:reviews/review_of_B.md]

Use

\[
\mathrm{MDE}\approx 2.80s_D/\sqrt n
\]

for each problem-clustered paired endpoint. Repetitions remain within problem clusters; stratum numerator and denominator must be resampled together. A four-percentage-point contradiction target for C-0088 is provisional, not a predicted effect. [OBS:prev/synthesis.md] [OBS:candidates/B.md]

The retained **single prospective measurement with the broadest discriminating value** is the fresh matched transition panel recording raw answers, submission, matching, fallback, and costs. Its superiority per GPU-hour remains a disputed planning judgment. The replay is retained as cheap descriptive preparation, not as a five-way identification test or a reason to cancel fresh measurement after a nonsignificant result. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| Nonpositive gain falsifies selective preservation | **Fatal mathematical flaw:** non-submission losses can dominate despite \(\alpha_C>\alpha_W\). |
| Uniform historical execution effects across first-answer strata | **Unsupported discriminator:** nonlinear stopping and heterogeneous failures invalidate the claimed uniformity. |
| Replay distinguishes all generation mechanisms | **Fatal identification flaw:** historical replay confounds hinting with execution conditions. |
| Skip fresh measurement when replay and PHP are statistically indistinguishable | **Invalid equivalence inference:** requires a prespecified equivalence margin and an interval contained within it. |
| “PHP spends 2.35 attempts” | **Measurement error:** a token ratio is not an attempt count. |
| Historical ONE’s parsed-final credit is unknown | **Evidence correction:** the supplied reader credits parsed finals without requiring submission. |
| Full historical cost recovery by rescoring | **Infeasible:** discarded retry usage was never recorded. |
| Equal termination gains across empty and nonempty unsubmitted bases | **Unsupported implication:** equal hazard multipliers need not produce equal probability changes. |
| Relay adds approximately zero over parsed-final ONE | **Incorrect comparison:** its difference is \((1-\beta)(f_N-\pi_B)\). |
| A two-point scoring change and specific replay cost follow from the model | **Unsupported numerical predictions:** retain only as proposed planning thresholds. |
| No relevant power calculations were supplied | **Evidence omission:** the previous synthesis contains provisional accuracy and matching ranges. |
| Adoption-only explanation is revived | **Graveyard duplicate:** G-0006’s held-out calibration condition remains unmet. |

No citation fabrication was identified. These removals concern assertions and decision rules, not newly falsified scientific mechanisms. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 5. Ranked shortlist

1. **C-0048: evaluation and accounting validity.** Common-reader review and signed corrections determine which apparent gains remain interpretable; unavailable historical costs require bounds or an infeasible designation. [INFER]
2. **C-0088: execution confounding.** A fresh matched accuracy contrast is the direct test, but its current planning scenario requires redesign before an accuracy claim. [INFER]
3. **Termination versus parsed-answer relay.** Their submission and matching restrictions offer a shared diagnostic and directly inform T05’s C-0116 without duplicating ownership. [INFER]
4. **Control flow and deterministic fallback.** Cheap replay and accounting can quantify descriptive contributions while preserving execution and exchangeability caveats. [INFER]
5. **Selective preservation and cancellation.** Retain behavioral rescue, breakage, and matching contrasts; do not promote an internal adoption mechanism or reuse the invalid sign falsifier. [INFER]
6. **Computational-route redirection.** Retain as a lower-priority hypothesis because outcome-independent route measurement and a defensible effect magnitude remain unavailable. [INFER]

Sampling variation accompanies every comparison rather than becoming a separate method proposal. No architecture or answering-method change is introduced in this synthesis. [INFER]

## 6. Knowledge updates

No claim is promoted, refuted, killed, or revived. The following updates preserve the reviewed scope corrections; new mechanisms remain candidate explanations within C-0085 until their operational predictions are fixed.

```claims-jsonl
{"op":"update","id":"C-0085","status":"open","notes":"Iteration 51 retains control-flow imbalance, deterministic fallback, submission change, parsed-answer relay, selective-preservation behavior, computational-route redirection and sampling variation as candidate explanations of the historical multi-round Euler PHP comparison. The historical ONE reader already credits parsed finals without requiring submission. Selective preservation does not imply positive gain over retaining a submitted first answer when fresh recomputation can fail to submit. Historical replay remains descriptive and cannot separate hint effects from execution conditions or establish equivalence from a nonsignificant contrast. The retired adoption mixture remains closed pending its held-out perturbed-hint calibration condition. No new mechanism is supported."}
{"op":"update","id":"C-0088","status":"hypothesized","notes":"Iteration 51 retains the zero standardized population-accuracy contrast under execution-only confounding. Uniform historical effects across first-answer strata are not implied, and changed answer matching alone cannot falsify the population-accuracy restriction. Previous planning scenarios put a 1.4–3.6-percentage-point accuracy effect below a 3.7–5.9-point minimum detectable effect for 170 problems and four blocks; these are speculative design inputs rather than measurements, and the accuracy comparison requires redesign before execution."}
{"op":"update","id":"C-0048","status":"hypothesized","notes":"Iteration 51 retains the signed fixed-policy grading-and-cost correction identity and the requirement to recompute hindsight selections after corrections. E-0049 documents unrecoverable historical failed-call costs but does not establish the sign or magnitude of differential distortion. Common-reader rescoring and contribution-weighted gold validation are separable from unavailable historical full-cost recovery; fresh complete accounting is required for a fully charged comparison."}
```

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
```

The front-page mappings below retain existing ownership. Null entries indicate that this synthesis identifies no justified leading hypothesis or solution for that problem.

```threads
threads:
  - problem: C-0024
    key_hypothesis: null
    key_solution: null
    why: "The corrected-policy evaluation question remains open, and this Euler synthesis supplies no new OR mechanism or solution."
  - problem: C-0070
    key_hypothesis: C-0071
    key_solution: null
    why: "Correctness-aligned reward transfer remains the central training question, now pursued through the fresh-rollout Part B thread."
  - problem: C-0100
    key_hypothesis: C-0116
    key_solution: null
    why: "The matched submission contrast can determine whether hints contribute to the restart frontier through termination."
  - problem: C-0101
    key_hypothesis: C-0081
    key_solution: null
    why: "The reward-covariance screen remains the immediate test before claiming that label-free training improves held-out efficiency."
  - problem: C-0102
    key_hypothesis: C-0111
    key_solution: null
    why: "Length-dependent offline grading errors must be bounded before attributing a proof accuracy–tokens gain to generation."
```

~~~brief
**What changed.** We retained several explanations for the historical hint advantage but removed invalid tests that would have falsely distinguished them.

**Question.** C-0085 (how hints change Euler attempts) asks whether hints improve generation, submission, or answer retention, rather than merely reflecting execution or evaluation differences.

**Result.** One historical Progressive-Hint Prompting run scored 59.41% at 23.54 thousand recorded tokens per problem; its seed-5 single-attempt baseline scored 51.76% at 9.99 thousand. These records do not identify the effect of one hinted round. A fresh matched panel should separate raw submissions, answer matching, fallback, and complete costs.

**Why we think so.** The hypotheses are reasoning only. The audit of E-0049 (the stored Euler diagnostic) documents incomplete traces and missing retry costs. Earlier planning estimates predict an accuracy effect of 1.4–3.6 percentage points against a detectable range of 3.7–5.9 points, so that accuracy design is underpowered.

**What would prove it wrong.** Adequately precise matched results can reject the restricted execution, termination, fallback, or answer-composition predictions. No current result does so.

**Disagreements.** One model favors a zero-GPU historical replay; the other favors fresh generation. Replay cannot resolve execution confounding.

**Next.** Move to diagnostic design. We do not know yet which prospective endpoints are adequately powered; the cheapest check is an endpoint-specific calculation. The proposed fresh panel costs roughly three GPU-hours per 170-problem block, subject to a charged dry run.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem

The project seeks methods that maintain or improve mathematical accuracy while reducing computation. Part A studies inference-time answering, Part B reinforcement learning, and Part P hard natural-language proofs.

The standard setting excludes external verification, self-built tests, and model judging at answer time. Correctness is measured offline. Reports show accuracy and fully charged tokens, with utility \(U=100\,accuracy-0.5\,thousands\ of\ tokens\) as a secondary summary. Cross-model comparisons also report active parameters multiplied by tokens.

## What is established

- C-0042 (stored hindsight opportunity), supported by audited E-0035 (priced hindsight evaluation), establishes more than 2.0 utility units of recorded-label, recorded-cost headroom on the specified panels. It does not establish an achievable policy.
- C-0054 (shorter-attempt discrimination), supported by audited E-0040 (within-problem signal comparison), reports a 0.661 success rate against chance 0.5 on discordant MathConstruct pairs, with simultaneous interval 0.545–0.770, using 276 problems and stored seeds 1–12. Euler and OR remained imprecise.
- C-0058 (token-gated shorter selection), supported by audited E-0047 (GATE-SHORT evaluation), met its scoped MathConstruct efficiency criterion against one attempt. No Euler advantage was established.
- C-0031 (corrected OR hint evaluation), supported by audited E-0026, found no demonstrated utility advantage over agreement sampling. Discarded failed-attempt costs remained excluded.
- C-0002 (stored Lean proof baseline), supported by E-0002, records 17 of 120 G1 and zero of 116 G2 statements solved with eight attempts and a 16,000-token cap.
- The verified paper [Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning, arXiv:2505.17813](https://arxiv.org/abs/2505.17813) establishes shorter-chain selection and early stopping as existing methods, constraining novelty claims.
- The audit of E-0049 (stored Euler acquisition diagnosis) establishes that its historical failure and full-cost endpoints were infeasible because outputs were truncated and retry costs were missing.

## Current hypotheses

C-0085 (how hints change Euler attempts) remains open. Historical Progressive-Hint Prompting scored 59.41% at 23.54 thousand recorded tokens per problem in one run, compared with its seed-5 first attempt at 51.76% and 9.99 thousand tokens. This is a multi-round comparison, not a measured single-round hint effect.

Live candidate explanations include extra sampling and stopping, deterministic fallback, increased submission, relay of an unsubmitted parsed answer, selective-preservation behavior, changed computational routes, and sampling variation. These remain reasoning-only candidates within the open question.

C-0088 (execution confounding) remains hypothesized: a properly matched population accuracy contrast should be zero under its restricted account. C-0048 (evaluation and accounting distortion) remains hypothesized: signed grading and omitted-cost corrections must explain the apparent useful margin. Missing historical costs establish neither their sign nor magnitude.

C-0116 (hint-assisted restart submission), owned by T05 (the inference-time frontier thread), remains hypothesized. A fresh matched submission comparison tests it. Pure termination additionally predicts unchanged answer composition within the same problem and first-attempt context.

C-0100 (the Part A accuracy–cost frontier) remains open. E-0100 (fresh Euler RESTART evaluation) descriptively reports 53.3% accuracy at 14.28 thousand generated tokens versus 50.7% at 10.53 thousand for one attempt, across 170 problems and six overlapping rotations. These records are not a new independent audit or proof of frontier superiority. Within-problem runaway, difficulty composition, completed-answer shortness, comparator mismatch, and evaluation artifacts remain live hypotheses.

C-0101 (fresh-rollout label-free training) remains open in T06 (the Part B thread). Reward transfer, wrong-mode reinforcement, termination, artifacts, and generalization remain untested explanations. The current Qwen3-4B screen must retain its distinct scope from the earlier Qwen3-8B problem statement.

C-0102 (efficient natural-language proof generation) remains open in T07 (the Part P thread). Capability, cap censoring, route lock-in, accumulated errors, wasted computation, difficulty composition, and offline grading validity remain unresolved.

## Tried and dropped

The graveyard retains reduction menus, timeout extensions, operator/witness arms, constraint compilation, zero-inflated explanations, adoption mixtures, provenance-gated hints, proof refutation gates, donor recombination, single-hole repair, numerical-root hints, and the infeasible resource ladder.

G-0006 (adoption-only or closeness-based hint mixtures) remains closed pending held-out perturbed-hint calibration within eight percentage points. Selective preservation does not guarantee positive accuracy gain when recomputation can fail to submit.

## Open questions and next step

We do not know which mechanism explains the Euler hint comparison. The next step is a fresh matched diagnostic design separating generated answers, submission, matching, fallback, and complete costs.

Existing planning scenarios predict 1.4–3.6 accuracy points against a detectable range of 3.7–5.9 points for 170 problems and four blocks. That accuracy design requires revision. Matching and submission need their own power checks. A preliminary estimate is three GPU-hours per 170-problem block, subject to a charged dry run.

Historical replay is optional descriptive preparation. Infeasible execution, falsified predictions, and imprecise results remain distinct.
~~~

Calibration has passed, and the main thread has no results inbox or pending experiment warranting S8. [OBS:STATE.yaml]  
S1 can turn the reviewed hypotheses into an executable diagnostic without assuming a supported mechanism. [INFER]  
The design must address the accuracy power shortfall, freeze the hint control, and retain complete costs; historical replay cannot substitute for the matched contrast. [INFER]  
No independent split is warranted because the principal mechanisms share the same discriminating panel. [INFER]

```vote
next: S1
focus: [C-0085, C-0088, C-0048]
reason: "Design a fresh matched Euler diagnostic for how hints change attempts (C-0085), execution confounding (C-0088), and grading or missing-cost distortion (C-0048), with endpoint-specific power and separate raw-answer, submission, fallback, and cost measurements."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The existing 170-problem, four-block accuracy planning scenario is underpowered for its proposed effect and cannot be launched as a decisive accuracy comparison."
  - "The prospective panel lacks a frozen content-control intervention and a validated runtime and full-cost estimate."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```