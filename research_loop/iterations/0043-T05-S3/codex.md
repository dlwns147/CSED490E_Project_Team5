C-0100 (whether RESTART improves the accuracy–tokens frontier on Euler and MathConstruct) remains unresolved: the supplied claim contains no supporting experiment. [OBS:knowledge/claims.jsonl] A material constraint is that sequential short-m@k already stops attempts once they exceed the length of the retained completed candidates, so the proposed shorter-attempt cutoff is not itself a new mechanism. [FACT:arXiv:2505.17813] The six hypotheses below distinguish redundant computation, correctness information, termination effects, sampling dependence, comparator imbalance, and measurement error; none is established for RESTART. [INFER]

**Scope and evidence**

This analysis concerns Part A, with gpt-oss-120b and no answer-time checker or model judge. The supplied packet names RESTART but does not specify its executable policy, so predictions involving its selector, reset behavior, or cutoff are explicitly conditional. [OBS:knowledge/claims.jsonl]

The closest verified paper is [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/html/2505.17813v2). Section 5.3 describes sequential termination when a generation exceeds the maximum length among the retained shortest completed generations. Its length measure is thinking tokens; equivalence to a project implementation requires matching length, completion, eligibility, and tie semantics. [FACT:arXiv:2505.17813]

[*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/html/2508.15260v1) includes online stopping and per-prompt warmup. A stored terminal-confidence selector is therefore not a measurement of the complete online baseline, and warmup belongs in its charged cost. [FACT:arXiv:2508.15260]

[*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797), supplies the Progressive-Hint Prompting (PHP) baseline, which conditions subsequent generations on earlier answers. Such attempts need not satisfy the exchangeability assumptions used below for fresh sampling. [FACT:arXiv:2304.09797] [INFER]

**Common quantitative model**

Let \(Y_j\in\{0,1\}\) denote offline-validated correctness of attempt \(j\), \(S\) indicate that the policy replaces attempt 1 with attempt 2, and \(K_{\mathrm{extra}}\) denote all additional charged tokens in thousands. Relative to retaining the first attempt,

\[
\Delta A
=\Pr(S=1,Y_1=0,Y_2=1)
-\Pr(S=1,Y_1=1,Y_2=0),
\]

\[
\Delta U=100\Delta A-0.5\,\mathbb E[K_{\mathrm{extra}}].
\]

These are rescue-minus-harm identities; they require neither independent attempts nor a correctness oracle at answer time. [INFER]

For exchangeable pairs, let \(q=\Pr(Y_1\ne Y_2)\) and \(r\) be selection accuracy among discordant pairs. Then

\[
\Delta A=q(r-\tfrac12).
\]

Thus a useful selector must supply enough discordance-weighted discrimination to pay acquisition cost; its conditional accuracy alone is insufficient. This simplification must not be applied automatically to PHP or continuation attempts. [INFER]

The comparison target is the strongest measured baseline mixture at the candidate’s cost:

\[
F(k)=\max_{\substack{w_b\ge0,\;\sum_b w_b=1\\
                         \sum_b w_bK_b\le k}}
             \sum_b w_bA_b,
\qquad
g=A_{\mathrm{candidate}}-F(K_{\mathrm{candidate}}).
\]

Here \(b\) indexes measured baseline configurations and the mixture chooses an arm independently of the problem’s answer. Positive \(g\), with uncertainty accounted for, is stronger evidence than beating a single baseline point. [INFER]

**H1 — The apparent benefit comes from deleting computation that cannot affect selection.**

**Mechanism.** Under strict keep-the-shorter selection, a second attempt becomes irrelevant once its monotonically increasing selection-length reaches the incumbent’s length, provided ties retain the incumbent. Removing that suffix changes cost without changing the selected answer. [INFER]

**Model and unique prediction.** Let \(W\) be the charged suffix tokens saved, in thousands, and \(O\) any additional stopping overhead in the same units. With identical generation prefixes, eligible incumbent, and no later use of the discarded trace,

\[
Y_{\mathrm{cut}}=Y_{\mathrm{full}}\ \text{for every coupled pair},\qquad
\Delta U_{\mathrm{cut-full}}=0.5\,\mathbb E[W-O].
\]

The distinctive prediction is **pathwise answer identity**, rather than merely similar aggregate accuracy. [INFER]

**Falsifier.** A selected-answer difference under those conditions falsifies the implementation-equivalence claim. Correct equivalence but insufficient net savings falsifies the claim that suffix deletion explains a useful efficiency improvement. [INFER]

**Evidence and prior.** Sequential short-m@k already implements the relevant stopping principle, making this a **high-plausibility explanation of savings against uncapped shorter selection**, but weak evidence of an advance over the required baseline. [FACT:arXiv:2505.17813] [INFER]

**Solution space if true.** Exact elimination of decision-irrelevant computation becomes relevant; this result would establish implementation efficiency, not a new correctness mechanism. [INFER]

**H2 — Length distinguishes correctness even among normally completed answers.**

**Mechanism.** Within a problem, some attempts reach a correct solution more directly, while unsuccessful reasoning produces longer completed answers. Length is an indicator of trajectory quality; the hypothesis does not assert that forcibly shortening an attempt makes it correct. [SPEC]

**Model and unique prediction.** For normally terminated, parsable attempts on problem \(i\), suppose

\[
\operatorname{logit}\Pr(Y=1\mid i,L,T=\mathrm{normal})
=\alpha_i-\beta L,\qquad \beta>0,
\]

where \(L\) is length in thousands of tokens. Under conditional independence, a discordant pair with lengths \(L_s<L_\ell\) obeys

\[
\Pr(Y_s=1\mid Y_s\ne Y_\ell,i,L_s,L_\ell,T_s=T_\ell=\mathrm{normal})
=\sigma\!\left(\beta(L_\ell-L_s)\right).
\]

The distinctive prediction is increasing shorter-is-correct probability with the length gap **within normally completed discordant pairs**. [INFER]

**Falsifier.** A sufficiently precise nonpositive length slope, or a prospective failure of the frozen length-gap prediction, rejects this model for the evaluated family. A wide interval is imprecision. [INFER]

**Evidence and prior.** C-0054 (stored shorter-attempt discrimination) reports a problem-weighted rate of 0.661 versus chance 0.5, with simultaneous interval [0.545, 0.770], from E-0040 (stored trace discrimination) on 276 MathConstruct problems and inference seeds 1–12. That evidence does not establish the termination-restricted prediction, and the corresponding Euler result remained imprecise. [OBS:RESEARCH.md] Prior plausibility is **medium for MathConstruct and low-to-medium for Euler**. [INFER]

**Solution space if true.** Generation-side trajectory selection could retain useful correctness information beyond termination status. [INFER]

**H3 — Length is useful only because it identifies termination failures.**

**Mechanism.** Long attempts accumulate truncation, timeout, or non-submission failures. The apparent shorter-is-better signal therefore reflects whether an answer was successfully delivered, rather than correctness discrimination between completed solutions. [SPEC]

**Model and unique prediction.** Let \(T\) denote the recorded termination/submission category:

\[
\Pr(Y=1\mid i,L,T)=p_{iT}.
\]

Under exchangeability within a termination category, shorter selection has rate \(1/2\) among normally completed discordant pairs. Overall accuracy differences instead arise through changes in selected termination-category frequencies:

\[
\Delta A
=\mathbb E_i\sum_t p_{it}
\left[\Pr(T_{\mathrm{selected}}=t\mid i)
-\Pr(T_1=t\mid i)\right].
\]

The distinctive prediction is disappearance of length discrimination within the normal-completion stratum despite an aggregate shorter-attempt advantage. [INFER]

**Falsifier.** A precise residual length-gap effect among normally completed pairs rejects this termination-only model. Conditioning on completion is a diagnostic restriction, not proof that completion causally mediates the whole policy effect. [INFER]

**Evidence and prior.** C-0080 (whether historical MathConstruct rows support termination matching) records unresolved concerns about missing tokens, duplicate handling, and collapsed finish information. The historical shorter-attempt finding consequently does not exclude this explanation. [OBS:knowledge/INDEX.md] Prior plausibility is **medium**. [INFER]

**Solution space if true.** Reliable completion and preservation of an available answer become the relevant targets, rather than interpreting shortness as mathematical quality. [INFER]

**H4 — Resetting execution state increases useful diversity between attempts.**

**Mechanism.** Attempts sharing execution or continuation state may repeat a common failure. A genuine reset could increase rescue opportunities by reducing dependence, even if marginal single-attempt accuracy remains unchanged. [SPEC]

**Model and unique prediction.** In a restricted exchangeable Bernoulli model for problem \(i\), let accuracy be \(p_i\), correctness correlation be \(\rho_i\), and discordant-pair selection accuracy be \(r_i\). Then

\[
q_i=2p_i(1-p_i)(1-\rho_i).
\]

Holding \(p_i\) and \(r_i\) fixed, the predicted accuracy change between shared-state and reset pairs is

\[
\Delta A_i
=2p_i(1-p_i)
(\rho_{i,\mathrm{shared}}-\rho_{i,\mathrm{reset}})
(r_i-\tfrac12).
\]

The distinctive prediction is more correctness discordance after reset at unchanged marginal accuracy, with benefit scaling by selector discrimination. Increased diversity gives no accuracy benefit when \(r_i=1/2\). [INFER]

**Falsifier.** Adequately estimated dependence that does not decrease, or increased discordance without the predicted selection benefit, rejects this restricted explanation. Changes in marginal accuracy invalidate the fixed-\(p_i\) attribution and require a broader model. [INFER]

**Evidence and prior.** C-0052 (shared-lineage dependence) is parked, not supported, and C-0051 (execution-condition confounding) remains hypothesized. [OBS:knowledge/INDEX.md] Prior plausibility is **medium**, but attribution is currently weak. [INFER]

**Solution space if true.** Execution independence becomes a resource affecting sampling value. [INFER]

Two attempts per problem cannot reliably separate problem difficulty from within-problem dependence without additional assumptions; this mechanism needs repeated independent blocks or an appropriate randomized lineage comparison. It is not identifiable merely from different answer strings. [INFER]

**H5 — The apparent frontier improvement is a comparator-budget mismatch.**

**Mechanism.** RESTART may occupy an intermediate spending level between existing baselines. Comparing it only with cheaper or more expensive individual configurations can create apparent superiority that disappears when measured baselines are mixed at matching expected cost. [SPEC]

**Model and unique prediction.**

\[
A_{\mathrm{candidate}}\le F(K_{\mathrm{candidate}}),
\qquad g\le0.
\]

The distinctive prediction is that an apparent win against individual arms disappears against the baseline mixture frontier, while labels and token accounting remain unchanged. [INFER]

**Falsifier.** A positive lower confidence bound for the prospective matched-cost frontier gap rejects this explanation for the registered population and baseline set. Baseline selection and mixture-weight uncertainty must be included or resolved on separate development data. [INFER]

**Evidence and prior.** C-0100 explicitly asks about matched-cost mixtures but supplies no measured comparison establishing a positive gap. [OBS:knowledge/claims.jsonl] Prior plausibility is **high as a competing explanation to exclude**, without implying that the candidate is already known to fail. [INFER]

**Solution space if true.** Further work would require a source of conditional advantage beyond choosing a different average spending level. [INFER]

**H6 — Grading or incomplete cost accounting creates the gain.**

**Mechanism.** A policy can appear superior if its answers are preferentially misgraded or its discarded work is omitted. Stopped attempts, retries, hint generation, and baseline warmup can all affect the cost contrast. [SPEC]

**Model and unique prediction.** For arm \(b\), let \(\epsilon_b=A_b^{\mathrm{recorded}}-A_b^{\mathrm{validated}}\) and \(m_b=K_b^{\mathrm{full}}-K_b^{\mathrm{recorded}}\). Then

\[
\Delta U^{\mathrm{recorded}}-\Delta U^{\mathrm{validated}}
=100(\epsilon_{\mathrm{candidate}}-\epsilon_{\mathrm{baseline}})
+0.5(m_{\mathrm{candidate}}-m_{\mathrm{baseline}}).
\]

The distinctive prediction is that the claimed gain shrinks by the independently audited label-and-cost correction, without changing generation or selection. [INFER]

**Falsifier.** Audit bounds too small to explain the gain reject the artifact-only explanation. Auditing only favorable disagreements cannot supply that bound. [INFER]

**Evidence and prior.** C-0024 (reader changes can alter the policy itself) and C-0031 (a corrected comparison still excluded discarded failed-attempt costs) document relevant historical failures. [OBS:knowledge/INDEX.md] Prior plausibility is **high enough to require evaluation audit before mechanism attribution**. [INFER]

**Solution space if true.** A valid evaluation instrument becomes the prerequisite; the artifact itself supports no new answering method. [INFER]

**Discrimination table**

These hypotheses can coexist. The table identifies distinctive restrictions, not signatures that uniquely establish a latent cause. “Unconstrained” means the hypothesis makes no necessary prediction for that measurement. [INFER]

| Hypothesis | Coupled cutoff/full comparison | Normal-completion length-gap test | Repeated lineage comparison | Matched-cost frontier gap | Label/cost audit |
|---|---|---|---|---|---|
| H1: irrelevant suffix | Identical selected answers; savings equal deleted charged suffix | Unconstrained | Unconstrained | No advantage from the same cutoff already present in the baseline | Savings survive full charging |
| H2: completed-answer quality | Can coexist with exact identity | Positive, increasing shorter-is-correct probability | Reset effect not required | Positive gap possible, not guaranteed | Residual signal survives |
| H3: termination only | Can coexist with exact identity | Shorter-is-correct rate equals \(1/2\) | Reset effect not required | Any gain is explained by selected termination categories | Termination signal survives |
| H4: state dependence | Unconstrained | Useful diversity still requires an informative selector | Lower dependence at unchanged marginal accuracy | Advantage requires a baseline dependence disadvantage | Dependence contrast survives |
| H5: comparator mismatch | Unconstrained | Unconstrained | Unconstrained | Gap is nonpositive | Original labels and costs may be correct |
| H6: measurement artifact | Recorded equivalence or savings can fail audit | Apparent signal may disappear after correction | Apparent differences may reflect provenance imbalance | Apparent positive gap disappears after correction | Corrections explain the reported gain |

**Highest discrimination per GPU-hour**

The strongest next measurement is **one fresh, fully logged, paired outcome–cost table for first attempts and fresh second attempts, with the existing shorter selector and sequential short-1@2 evaluated on the same coupled traces**. It should retain the full second-attempt suffix for diagnostic comparison and distinguish actual diagnostic expenditure from the counterfactual cost of stopping. This is a proposed measurement for Claude, not a run or extraction performed here. [INFER]

That table jointly exposes pathwise selection equivalence, redundant suffix cost, rescue and harm, and whether shorter-is-correct survives normal completion. It offers more discrimination per generated pair than another aggregate accuracy comparison; it will not, by itself, identify H4 or establish superiority over the complete baseline frontier. [INFER]

Before attribution, the table needs offline disagreement review of specification, gold labels, and grading. Its traces must retain token accounting, required log-probabilities, raw finish reasons, truncation, failure kinds, tool outputs, session lineage, and execution provenance. A cutoff replay establishes an idealized policy cost; actual cancellation savings still require execution validation. [INFER]

For each proposed stochastic contrast, the executor must compute the minimum detectable effect before the target run:

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

where \(D_i\) is the problem-level paired contrast and \(s_D\) is calibrated using a paired, problem-clustered bootstrap. The supplied packet provides no suitable variance estimate for this fresh comparison, so a numerical MDE, sample size, or GPU-hour estimate would be invented. If calibrated MDE exceeds the plausible effect, redesign before running. [INFER]

The eventual frontier comparison must include measured PHP, short-m@k, online DeepConf, PROV2 (the project’s provenance selector), GATE-SHORT (its token gate with shorter selection), and the project’s ASC/ESC agreement-stopping baselines, using frozen executable definitions. Report accuracy and fully charged tokens alongside utility; a gain bought with extra tokens must also improve utility. [OBS:knowledge/claims.jsonl] [INFER]

No graveyard proposal is revived. In particular, these hypotheses do not restore the rejected hint-adoption mixture or provenance-gated PHP policy. Termination evidence would inform the existing training threads, while lineage and provenance findings should be shared with their owning threads without repeating their stored-data investigations. [OBS:knowledge/graveyard.jsonl] [INFER]

```brief
C-0100 (whether RESTART improves the measured accuracy–tokens frontier) remains open. A paper verified in this session already describes the proposed shorter-attempt stopping rule, so that rule alone does not establish a distinct contribution.

Six explanations remain plausible: removing irrelevant computation, useful length information among completed answers, termination failures, execution dependence, unmatched baseline budgets, and evaluation errors. We do not know yet which matters; the most informative next measurement is a fresh paired outcome–cost table with full traces, audited grading, and a direct comparison against sequential short-1@2. The hypotheses are reasoning only, and no experiment or claim promotion was performed.
```