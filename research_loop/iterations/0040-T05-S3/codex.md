I reviewed C-0100 (whether RESTART extends the accuracy–tokens frontier), the newer experiment record, and the RESTART evaluation code. RESTART has a reported Euler accuracy gain over one attempt, but superiority to the strongest measured baseline or its matched-cost mixtures remains unestablished. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] Five distinct explanations below separate completion recovery, answer selection, avoidable computation, informative allocation, and evaluation artifacts; none is established as the frontier mechanism. [INFER]

**Evidence and definitions**

E-0100 (fresh-seed Euler evaluation of RESTART) used 170 problems and six seed rotations. Relative to ONE, the single-attempt baseline, it reported **+2.65 accuracy percentage points**, with a paired interval of **[+1.57, +3.82]**, for **+3.75 thousand generated tokens per problem**. Against ASC-2, the recorded agreement-stopping baseline, RESTART saved tokens but failed its registered accuracy non-inferiority criterion. These are repeated samples on the same problems, not independent population replications. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]

The previous review reports an approximate generated-token utility difference of **+0.78 utility units versus ONE**, without a paired utility interval. That estimate does not establish utility under complete accounting of every incurred stage. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/review_codex.md]

Three distinctions govern the hypotheses:

- **RESTART retains the first submitted attempt**, allowing at most two attempts under a per-attempt cap. It does not select the shorter answer. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]
- **GATE-SHORT purchases a second attempt conditionally and selects by length.** A stopping identity for that selector does not automatically apply to RESTART. [OBS:knowledge/INDEX.md] [INFER]
- The verified paper *[Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning](https://arxiv.org/abs/2505.17813)*, arXiv:2505.17813, already proposes parallel generation with cancellation after the first specified number of thinking processes finish. Length selection and cancellation alone therefore do not establish novelty. [FACT:arXiv:2505.17813]

Let \(Y_j\) denote specification-valid correctness, \(S_j\) denote submission within the frozen cap, and \(K\) denote fully charged cost in thousands of tokens. Accuracy is \(A=E[Y]\), and utility is
\[
U=100A-0.5E[K].
\]
Correctness is measured offline and never supplied to a deployed decision rule.

For baseline policies \(b\), define the randomized-mixture frontier at expected cost \(k\):
\[
F(k)=\max_{\substack{w_b\ge0,\ \sum_b w_b=1\\
                         \sum_b w_bE[K_b]\le k}}
                  \sum_b w_b A_b.
\]
A candidate’s frontier gap is \(A_M-F(E[K_M])\). A positive difference against ONE alone does not imply a positive frontier gap. Baseline and mixture selection must use development data or receive appropriate simultaneous uncertainty treatment. [INFER]

**H1 — Recovery of missing submissions explains the gain**

**Mechanism.** RESTART improves accuracy because a fresh attempt sometimes produces a valid answer after the first attempt fails to submit. The strong version predicts that the benefit requires neither residual length–correctness information among completed attempts nor improved correctness conditional on completion. [SPEC]

**Model and unique prediction.** Write \(G=1-S_1\). The recorded selection rule gives
\[
Y_R=S_1Y_1+G S_2Y_2,
\qquad
A_R-A_{\mathrm{ONE}}=E[G(S_2Y_2-Y_1)].
\]
This identity permits harm when ONE contains a correct answer that RESTART rejects because of submission status or the cap. [INFER]

The substantive hypothesis is that \(E[GY_1]=0\), and that, conditional on problem \(i\) and submission, second-attempt correctness does not depend on first-attempt failure. If \(f_i=P(G=1\mid i)\), \(c_i=P(S_2=1\mid G=1,i)\), and \(q_i=P(Y_2=1\mid S_2=1,i)\), it predicts
\[
\Delta A=E_i[f_i c_i q_i],
\qquad
\Delta U=100E_i[f_i c_i q_i]-0.5\Delta K.
\]
Parameters estimated on development problems must predict held-out gains; fitting the decomposition to the same outcomes would merely restate them. [SPEC] [INFER]

**Falsifier.** Adequately precise evidence that rejected first attempts contain valid answers, that the held-out completion model systematically mispredicts gains, or that a claimed gain occurs on paths where RESTART retains the first answer would reject the corresponding completion-only explanation. [INFER]

**Evidence and prior.** The record attributes the observed gain descriptively to replacing unfinished attempts, but also explicitly corrects an earlier conflation of finishing with correctness. **Prior: medium**, because the selection rule supports the mechanism while its validity and conditional-independence assumptions remain untested here. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]

**Solution space if true.** Resource allocation around observable submission failure becomes the relevant opportunity. [INFER]

**H2 — Shorter completed attempts contain residual correctness information**

**Mechanism.** Within a problem, shorter completed attempts more often follow a successful reasoning route, even after accounting for termination. This differs from merely preferring a submitted answer to a truncated or missing answer. [SPEC]

**Model and unique prediction.** Among pairs where both attempts finish normally and submit, let \(d_{CC}\) be the probability of correctness disagreement and \(r_{CC}\) the tie-adjusted probability that the shorter member is correct conditional on disagreement. Relative to randomly choosing a member of the same pair,
\[
\Delta A_{CC}=d_{CC}(r_{CC}-0.5).
\]
The distinctive prediction is \(r_{CC}>0.5\) on held-out, termination-matched pairs. Applying the formula to a keep-first comparator additionally requires the relevant exchangeability conditions. [SPEC] [INFER]

A deployment gain must also pay for acquisition:
\[
\Delta U=100\Delta A-0.5\Delta K.
\]
A positive conditional ranking rate is insufficient by itself. [INFER]

**Falsifier.** A sufficiently precise estimate placing \(r_{CC}\) at or below chance rejects the positive residual-shortness hypothesis. An interval spanning chance is imprecise, not falsification. [INFER]

**Evidence and prior.** C-0054 (stored MathConstruct shorter-attempt discrimination) reports a rate of 0.661 versus chance 0.5, with simultaneous interval [0.545, 0.770], on the 276-problem panel with stored seeds 1–12. That result does not establish the termination-matched prediction. **Prior: medium on MathConstruct and low on Euler**, where the corresponding evidence remained imprecise. [OBS:knowledge/INDEX.md]

**Solution space if true.** Answer selection using information remaining after completion controls becomes scientifically justified. [INFER]

**H3 — Computation continues after the selector’s decision is irreversible**

**Mechanism.** A shorter-answer policy spends tokens finishing second attempts that can no longer be selected. Its improvement could therefore come from eliminating unused computation while preserving answers exactly. [SPEC]

**Model and unique prediction.** Consider the already named shorter-answer selector, with ties retaining attempt 1 and a valid first candidate. Let \(L_1,L_2\) be generated lengths. If generation is prefix-consistent and no other decision uses attempt 2 after it reaches \(L_1\), cancellation leaves the selected answer unchanged. Under ideal immediate cancellation, avoided generated tokens are
\[
(L_2-L_1)_+.
\]
With actual fully charged savings \(S_K=K_{\mathrm{full}}-K_{\mathrm{halt}}\), the prediction is
\[
\Delta A=0\quad\text{pathwise},\qquad
\Delta U=0.5E[S_K].
\]
The empirical hypothesis is that these savings are large enough to affect the measured frontier; the answer-preservation identity alone establishes no such magnitude. [INFER] [SPEC]

**Falsifier.** Any changed selected answer under the stated eligibility conditions falsifies the implementation’s invariance claim. Negligible savings, cancellation overhead, or continued domination by baselines rejects material frontier relevance. [INFER]

**Evidence and prior.** The project plan names this stopping candidate, while verified short-m@k literature establishes closely related cancellation prior art. No measured savings for this exact project implementation were supplied. **Prior: high for the conditional identity, unknown for useful savings.** [OBS:~/SJ/POSTECH/nlp/host/rloop/review/MERGED_PLAN.md] [FACT:arXiv:2505.17813] [INFER]

The identity does **not** license stopping RESTART merely because attempt 2 exceeds the length of an unsubmitted first attempt: attempt 2 may still provide the only usable answer. [INFER]

**Solution space if true.** Exact stopping for an already fixed selector becomes relevant, subject to frontier comparison and prior art. [INFER]

**H4 — The purchase decision identifies unusually valuable second attempts**

**Mechanism.** A gate improves efficiency because it purchases second attempts where expected correctness gain per token is unusually high. This is an allocation mechanism, distinct from improving the second-attempt distribution or its selector. [SPEC]

**Model and unique prediction.** Fix a first-attempt policy and second-attempt selector. Let \(X=Y_{\mathrm{selected}}-Y_1\), \(C\) be incremental cost, and \(G\) the existing purchase gate. Compare the gate with purchasing independently at probability
\[
a=\frac{E[GC]}{E[C]}.
\]
The policies have equal expected incremental cost, and their accuracy difference is
\[
\Gamma=E[GX]-aE[X].
\]
The distinctive prediction is **held-out \(\Gamma>0\)** with the generator, selector, first-attempt policy, and cost convention fixed. Their utility difference is then \(100\Gamma\). [SPEC] [INFER]

**Falsifier.** A sufficiently precise nonpositive \(\Gamma\) rejects informative allocation relative to this matched-cost randomized purchase baseline. Positive \(\Gamma\) still does not establish superiority to the full baseline frontier. [INFER]

**Evidence and prior.** C-0058 (stored MathConstruct token-gate improvement) supports a scoped efficiency result, but its reported bootstrap did not refit the gate. No matched-cost mixture victory is established in the supplied ledger. **Prior: medium**, because observable failures plausibly identify opportunities, but baseline mixing may absorb the apparent advantage. [OBS:knowledge/INDEX.md] [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]

**Solution space if true.** Observable information available before purchase becomes a justified basis for compute allocation. [INFER]

**H5 — Evaluation or accounting artifacts explain the apparent frontier advantage**

**Mechanism.** Policies differ in which outputs they expose to the parser, which submission states they accept, or which incurred tokens they charge. Those differences can create apparent improvement without improving valid answers per fully charged token. [SPEC]

**Model and unique prediction.** Let recorded correctness be \(\widetilde Y=Y+e\), and recorded cost be \(\widetilde K=K-m\), where \(e\) is grading error and \(m\) is omitted cost. For candidate \(M\) and baseline \(B\),
\[
\Delta\widetilde U-\Delta U
=100E[e_M-e_B]+0.5E[m_M-m_B].
\]
The strong artifact hypothesis predicts that common specification-valid grading and complete accounting remove the apparent advantage, with the change attributable to these terms. [SPEC] [INFER]

**Falsifier.** An adequately precise positive frontier gap and utility gain that survive common grading, complete cost accounting, and matched execution conditions reject the artifact-only explanation. [INFER]

**Evidence and prior.** The inspected RESTART evaluator grades ONE from its parsed final answer, but requires RESTART’s selected answer to have `finish == "submitted"` within the cap. It charges recorded `out_tokens`, with capped costs for RESTART; that code alone does not certify complete incurred costs or an exactly realizable online cap. These are audit questions, not established result-invalidating bugs. **Prior: medium**, given these observable asymmetries and the project’s documented evaluation corrections. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:CHARTER.md] [INFER]

**Solution space if true.** Validated evaluation and comparable accounting become prerequisites for deciding whether a method opportunity exists. [INFER]

**Discrimination table**

These hypotheses can coexist. Each makes a distinct diagnostic prediction; the table does not assume that rejecting one proves another. [INFER]

| Hypothesis | Completion-conditioned rescue | Ranking among two normal submissions | Cancellation replay | Gate versus matched-cost random purchase | Common grading and full costs |
|---|---|---|---|---|---|
| H1: Completion recovery | Held-out gain follows the completion model. | No residual shortness effect is required. | No specific prediction. | Can benefit if failures identify recoverable cases. | Completion-based gain survives. |
| H2: Residual shortness | Completion alone leaves unexplained selection benefit. | \(r_{CC}>0.5\). | Retains the same ranking benefit. | No necessary allocation advantage. | Residual ranking survives. |
| H3: Unused continuation | No additional rescue is needed. | No particular ranking rate is required. | Identical selected answers; positive, material savings. | No necessary allocation advantage. | Savings survive complete accounting. |
| H4: Informative allocation | Rescue value varies with observable purchase information. | Selector is held fixed. | No necessary cancellation effect. | \(\Gamma>0\). | Allocation advantage survives. |
| H5: Artifacts | Rescue changes after status/parser reconciliation. | Recorded discrimination can disappear. | Claimed savings can shrink or become unidentified. | Apparent advantage can disappear. | Corrections explain the apparent gain. |

**Highest-value next measurement**

The best expected discriminative return is **one audited, paired outcome-and-cost decomposition for the frozen policies on a common panel**, reporting submission transitions, selected-answer changes, actual incurred costs, and the matched-cost baseline contrast. That measurement separates the mechanisms above while directly addressing C-0100; a scalar accuracy comparison cannot do so. Its ranking by information per GPU-hour is a reasoned recommendation, not a measured efficiency result. [INFER]

Claude should first make one bounded completeness check of the existing fresh Euler panel. Exact policy replay can require no additional generation GPU-hours when the necessary traces exist; missing online confidence, cancellation timing, or retry costs must remain unknown rather than being reconstructed as zero. Otherwise, the cheapest valid continuation is fresh shared generation with complete logging. [INFER]

The comparison must include the required existing baselines, especially short-m@k and online DeepConf. *[Deep Think with Confidence](https://arxiv.org/abs/2508.15260)*, arXiv:2508.15260, uses confidence during or after generation, so a terminal-confidence selector alone is not an implementation-equivalent substitute. [FACT:arXiv:2508.15260]

Before any new run, the detectable effect remains **unknown**. The cheapest check is for Claude to estimate the variance of paired problem-level differences from eligible pilot records and report
\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n
\]
for the intended endpoint, clustering all rotations of a problem together. The minimum detectable effect must be compared with a model-derived plausible effect; an underpowered proof of concept must be redesigned. [INFER]

The hinted-restart candidate also needs an explicit eligibility definition: ordinary RESTART triggers after non-submission, which may leave no answer to supply as a hint. *[Progressive-Hint Prompting Improves Reasoning in Large Language Models](https://arxiv.org/abs/2304.09797)*, arXiv:2304.09797, conditions on previously generated answers. Until the project specifies what information is actually available, the hinted variant has no well-defined contrast here. [FACT:arXiv:2304.09797] [INFER]

No graveyard hypothesis is revived, no new measurements were performed, and no claims are promoted. The termination-controlled shortness result would inform the training threads, while provenance validation remains with its existing thread. [OBS:knowledge/graveyard.jsonl] [INFER]