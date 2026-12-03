```brief
I reviewed C-0102, the question of whether self-judged proof selection or stopping can improve valid-proof accuracy per token. The supplied ledger contains no supporting experiment, and verified papers establish relevant baselines rather than a demonstrated advantage for our setting. Five mechanisms deserve discrimination: useful correctness information, problem-difficulty confounding, persistent judging errors, insufficient valid candidates, and evaluation artifacts. The cheapest next check is a problem-matched comparison of judgments against existing human labels, with complete token accounting wherever the stored records support it.
```

**Scope and evidence**

C-0102 (self-judged selection and stopping for hard natural-language proofs) remains an open problem with an empty evidence list; the supplied packet contains neither candidate-level judge traces nor an active proof experiment. Consequently, the hypotheses below explain possible outcomes, not an already established local gain. [OBS:knowledge/claims.jsonl] [OBS:PROMPT.md]

The standard setting permits only the problem, generated attempts, and their traces. Human judgments are offline evaluation evidence; reference solutions, human feedback, external graders, and executable checks must not enter the policy’s decisions. Stored Open Proof Corpus (OPC) calls require an input and model-provenance audit before they can represent this setting. [OBS:PROMPT.md] [INFER]

Relevant literature located in this session establishes the following boundaries:

- [*GenSelect: A Generative Approach to Best-of-N*, arXiv:2507.17797](https://arxiv.org/abs/2507.17797), already studies generative selection among candidate solutions; selecting through additional reasoning is therefore established prior art. [FACT:arXiv:2507.17797]
- [*Scaling Generative Verifiers For Natural Language Mathematical Proof Verification And Selection*, arXiv:2511.13027](https://arxiv.org/abs/2511.13027), directly studies proof selection using GenSelect and model judgments, and reports sensitivity to evaluation setup. [FACT:arXiv:2511.13027]
- [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*, arXiv:2506.21621](https://arxiv.org/abs/2506.21621), provides human-evaluated proofs and selection experiments. Its version 2 explicitly reports a ranking implementation bug and exclusions, making implementation/version provenance a concrete audit concern. [FACT:arXiv:2506.21621]
- [*Reliable Fine-Grained Evaluation of Natural Language Math Proofs*, arXiv:2510.13888](https://arxiv.org/abs/2510.13888), introduces ProofBench and ProofGrader; ProofGrader uses reference solutions and marking schemes, so its published configuration is suitable as an offline evaluator or secondary external-checker comparison, not the standard policy. [FACT:arXiv:2510.13888] [INFER]
- [*DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning*, arXiv:2511.22570](https://arxiv.org/abs/2511.22570), establishes self-verification and proof improvement as prior art, without establishing their token efficiency for our models and population. [FACT:arXiv:2511.22570] [INFER]

“SKO” appears in the target description, but its expansion and implementation were not established by the supplied records or searches. Its identity remains unresolved; it should not silently be equated with OPC’s ranking methods. [OBS:knowledge/claims.jsonl]

**Common mathematical model**

Let \(Y_{ij}\in\{0,1\}\) indicate offline-adjudicated validity of candidate \(j\) for problem \(i\). Let \(T_i^\pi\) denote all tokens incurred by policy \(\pi\), in thousands, including generation, judgment, revision, retries, and repeated input processing. Define

\[
a_\pi=\mathbb E[Y_{i,\pi}],\qquad
U_\pi=100a_\pi-0.5\,\mathbb E[T_i^\pi].
\]

Every comparison must report both the accuracy–tokens point and utility; utility improvement alone does not establish maintained accuracy. [OBS:PROMPT.md] [INFER]

For a fixed candidate pair, define

\[
d=P(Y_{i1}\ne Y_{i2}),\qquad
r=P(\text{select valid candidate}\mid Y_{i1}\ne Y_{i2}),
\]

with randomized tie handling. Against uniform selection from that same purchased pair, the exact accuracy improvement is

\[
\Delta a=d(r-\tfrac12).
\]

If judgment adds \(c_J\) thousand tokens per problem, then

\[
\Delta U=100d(r-\tfrac12)-0.5c_J.
\]

Thus judgment must satisfy \(r>\tfrac12+c_J/(200d)\) to repay its cost when \(d>0\). This is a diagnostic comparison, not a substitute for comparison against one attempt or the strongest measured baseline. [INFER]

The hypotheses below describe distinct mechanisms that can coexist. Their predictions distinguish specified working models; a single matching statistic would not uniquely establish a causal explanation. [INFER]

**H1 — Judgments contain useful within-problem correctness information**

**Mechanism.** The model recognizes mathematical defects that distinguish valid and invalid attempts to the same problem. Residual judgment errors mainly reflect independent sampling noise, so repeated judgments provide additional information. [SPEC]

**Model and unique prediction.** For a fixed scoring baseline, let the valid-minus-invalid score difference on a discordant pair be

\[
X_{i\ell}=\beta+\epsilon_{i\ell},
\qquad \beta>0,\quad
\epsilon_{i\ell}\overset{\mathrm{iid}}{\sim}N(0,\sigma^2),
\]

within a prespecified homogeneous stratum. Averaging \(m\) judgments gives

\[
\operatorname{Var}(\bar X_i)=\sigma^2/m,
\qquad
r_m=\Phi(\beta\sqrt m/\sigma).
\]

The distinctive prediction is a positive correctness contrast **within problems**, accompanied by the predicted reduction in judgment noise, surviving label audit and candidate-order randomization. The utility prediction follows by substituting \(r_m\) and the fully charged \(c_J(m)\) into the common equation. These are model predictions, not measured parameters. [INFER]

**Falsifier.** A sufficiently precise nonpositive within-problem contrast falsifies correctness alignment. A persistent variance floor falsifies the independent-noise component. Positive discrimination below the cost threshold falsifies economic usefulness at that budget, without falsifying discrimination itself. [INFER]

**Existing evidence.** GenSelect and the proof-verifier scaling paper support the plausibility of selection information; neither establishes our same-model, no-check, fully charged effect. [FACT:arXiv:2507.17797] [FACT:arXiv:2511.13027] [INFER]

**Prior: medium.** Published selection results make the mechanism plausible, but transfer and cost remain untested. [INFER]

**Solution space if true.** Allocation of inference compute to informative self-judgments becomes worth investigating. [INFER]

**H2 — Apparent judging ability comes from problem difficulty**

**Mechanism.** The judge recognizes easy and difficult problems but cannot reliably distinguish competing proofs of the same problem. Pooled grading performance then overstates selection capability. [SPEC]

**Model and unique prediction.** Suppose

\[
S_{ij}=\alpha_i+\epsilon_{ij},\qquad
P(Y_{ij}=1\mid i)=p_i,
\]

where \(\alpha_i\) correlates with \(p_i\), but judgment noise is independent of validity conditional on the problem. Pooled scores can predict validity, while within-problem ranking satisfies

\[
r=\tfrac12,\qquad
\Delta U=-0.5c_J.
\]

The distinctive signature is a positive pooled association that disappears after problem matching. Unlike H4 below, the failure persists even when a pair contains exactly one valid proof. [INFER]

**Falsifier.** A reproducible positive within-problem contrast after offline label audit falsifies the pure difficulty-only explanation. [INFER]

**Existing evidence.** OPC reports proof-judging capability, but aggregate judging performance alone cannot identify within-problem selection value. The supplied ledger contains no local matched comparison. [FACT:arXiv:2506.21621] [OBS:knowledge/claims.jsonl] [INFER]

**Prior: medium.** Difficulty is a plausible common cause of confidence and correctness, and the necessary conditional evidence is absent. [SPEC]

**Solution space if true.** Between-problem compute allocation remains plausible; candidate selection would require a different source of information. [INFER]

**H3 — Persistent judging errors make repeated self-judgments redundant**

**Mechanism.** Particular invalid arguments repeatedly look convincing to the judge. Additional calls reproduce the same preference instead of supplying independent evidence. [SPEC]

**Model and unique prediction.** Extend H1 with a persistent pair-specific bias:

\[
X_{i\ell}=\beta+B_i+\epsilon_{i\ell},
\qquad
B_i\sim N(0,\tau^2),\quad \tau^2>0.
\]

Then

\[
\operatorname{Var}(\bar X_i)=\tau^2+\sigma^2/m,
\qquad
r_m=\Phi\!\left(\frac{\beta}{\sqrt{\tau^2+\sigma^2/m}}\right).
\]

Repeated scoring has a variance floor, and selection accuracy approaches a ceiling below one. Increasing judgments from \(m\) to \(m'\) loses utility whenever

\[
100d(r_{m'}-r_m)
<
0.5\{c_J(m')-c_J(m)\}.
\]

The distinctive signature is persistent, confidently wrong preference on the same audited discordant pairs, coupled with less improvement than H1 predicts. [INFER]

**Falsifier.** Independent-noise predictions that accurately describe held-out repetition curves, with the variance-floor interval below a prespecified meaningful bound, reject a practically important persistent-error component. A wide interval is imprecision, not rejection. [INFER]

**Existing evidence.** The proof-verifier scaling paper reports discrepancies between proof-oriented and final-answer evaluation, supporting concern about what judgments reward; it does not establish repeated-call dependence in our setting. [FACT:arXiv:2511.13027] [INFER]

**Prior: medium.** Persistent model errors are plausible, but the supplied evidence cannot distinguish them from ordinary candidate difficulty. [SPEC]

**Solution space if true.** Stopping based on the marginal information in additional judgments becomes relevant. [INFER]

**H4 — Too few candidate banks contain a recoverable valid proof**

**Mechanism.** The generator supplies little selection opportunity at the available budget. Even an accurate judge cannot select a valid proof when every candidate is invalid. [SPEC]

**Model and unique prediction.** For \(K\) candidates, define the finite-budget availability

\[
q_K=P\!\left(\max_{j\le K}Y_{ij}=1\right).
\]

Every selector restricted to that bank satisfies \(a_\pi\le q_K\). Against baseline accuracy \(a_b\), with mean token difference \(\Delta T\),

\[
\Delta U\le100(q_K-a_b)-0.5\Delta T.
\]

For the pair diagnostic, even perfect judgment cannot improve utility if

\[
50d\le0.5c_J.
\]

The distinctive signature is good selection on discordant pairs but insufficient population-weighted discordance or oracle headroom to cover cost. This predicts a finite-budget bottleneck, not an unreachable population of problems. [INFER]

**Falsifier.** A sufficiently precise, cost-adjusted oracle ceiling comfortably above the target gain rejects candidate availability as the binding bottleneck for that bank. [INFER]

**Existing evidence.** OPC demonstrates that valid candidates and selection gains exist in some populations, which argues against assuming universal candidate scarcity. No corresponding availability measurement is supplied for our intended generator and hard-proof population. [FACT:arXiv:2506.21621] [OBS:knowledge/claims.jsonl] [INFER]

**Prior: medium.** The target emphasizes hard proofs, but its finite-budget candidate availability is unknown. [SPEC]

**Solution space if true.** Generation or revision capability becomes the relevant constraint, rather than additional judgment. [INFER]

**H5 — Evaluation artifacts create the apparent benefit**

**Mechanism.** The recorded endpoint credits incomplete proofs, mishandles selected candidate identities, or changes the evaluated population through implementation-dependent exclusions. The resulting contrast reflects measurement error rather than improved proof validity. [SPEC]

**Model and unique prediction.** Let \(\widetilde Y_\pi\) be the recorded binary endpoint and \(Y_\pi\) the independently adjudicated validity endpoint. Define signed error

\[
e_\pi=\mathbb E[\widetilde Y_\pi-Y_\pi].
\]

For a policy and baseline,

\[
\Delta\widetilde a=\Delta a+(e_\pi-e_b).
\]

The pure artifact explanation predicts \(\Delta a=0\), so the apparent advantage equals differential evaluation error. Its distinctive signature is that the advantage disappears after identity, population, specification, and label reconciliation **without changing the generated proofs or judgments**. [INFER]

**Falsifier.** A powered comparison that preserves the benefit after blinded adjudication and exact candidate/population reconciliation rejects the pure artifact explanation. Auditing only model–grader disagreements cannot establish the total error rate; an agreement control sample is also needed. [INFER]

**Existing evidence.** OPC version 2 documents a ranking bug and exclusions. ProofBench explicitly evaluates fine-grained proof scores, which must not be silently substituted for binary full-proof validity. These establish concrete risks, not evidence that our records contain the same defects. [FACT:arXiv:2506.21621] [FACT:arXiv:2510.13888] [INFER]

**Prior: medium.** Closely related evaluations have documented implementation and endpoint complications. [INFER]

**Solution space if true.** Correct evaluation becomes a prerequisite for choosing any method direction; the artifact itself supplies no method claim. [INFER]

**Discrimination table**

Here “no necessary prediction” means the mechanism alone does not determine that measurement. All cells are conditional model predictions. [INFER]

| Hypothesis | Pooled versus within-problem discrimination | Repeated judgments on fixed pairs | Cost-adjusted candidate oracle | Reconciled identities and human labels |
|---|---|---|---|---|
| H1: correctness information | Positive within-problem discrimination survives. | Noise contracts according to the independent-noise model. | Must leave room for an economically useful effect. | The correctness signal survives. |
| H2: difficulty confounding | Pooled association survives, but within-problem discrimination vanishes. | Repetition does not create correctness alignment. | Headroom may exist but remains unidentified. | The conditional null survives. |
| H3: persistent judging errors | Discrimination may be positive. | A variance floor and persistent wrong preferences remain. | Headroom can exceed realized selection accuracy. | The same confidently wrong pairs remain wrong. |
| H4: insufficient valid candidates | Discrimination may be strong on discordant pairs. | No necessary prediction. | Even perfect selection cannot meet the cost-adjusted target. | Low candidate availability remains. |
| H5: evaluation artifact | The recorded association changes after reconciliation. | Apparently stable judgments need not imply valid proofs. | Recorded and adjudicated ceilings differ. | The apparent benefit disappears or materially shrinks. |

**Single measurement with the highest expected discrimination per GPU-hour**

Choose a **problem-matched, human-labeled judgment repetition curve on a frozen candidate bank**, retaining the population frequency of concordant and discordant pairs. This jointly separates available opportunity, within-problem identification, repeated-call redundancy, and cost; a pooled grading-accuracy measurement cannot separate those mechanisms. [INFER]

The executor should:

1. Freeze eligible problems and candidate identities before inspecting judgment outcomes. Audit a sample of disagreements and agreements against the proof specification, using independent human adjudication where needed.
2. Use existing fully logged judgments if they supply the required comparisons and repetitions. If they do not, obtain fresh calls from a fixed existing baseline; do not reconstruct missing histories.
3. Measure \(d\), within-problem selection accuracy, repeated-call dependence, and paired accuracy/token/utility differences. Retain complete inputs, outputs, finish reasons, truncation, retries, execution lineage, and available logits; mark unavailable logits explicitly.
4. Keep non-discordant pairs in the population accounting. A sample enriched for one-valid/one-invalid pairs can estimate conditional selection performance but cannot establish population utility without valid sampling weights.

These are proposed measurements for Claude, not measurements performed in this response. Existing usable calls would require no additional inference GPU time; their availability is unverified, so no numerical efficiency claim is justified. [OBS:PROMPT.md] [INFER]

Absolute accuracy–tokens claims require complete generation and judging costs. If only shared generation costs cancel in a paired comparison, report that restricted contrast rather than inventing an absolute frontier point. Stopping replay additionally requires chronological calls and information available at each decision; inspecting future judgments would invalidate the policy evaluation. [INFER]

For admission to a proof of concept, let \(D_i\) be the problem-level paired utility difference and \(s_D\) its variability, estimated from independent pilot evidence with problem-clustered resampling. Before running, compute

\[
\mathrm{MDE}_U\approx2.80\,s_D/\sqrt n,
\]

where \(n\) counts distinct problem clusters, not judgments or continuation seeds. Compute corresponding accuracy precision, and compare the minimum detectable effect with the plausible effect and oracle bound. The packet supplies no applicable \(s_D\), \(n\), or cost estimate, so a powered-run gate cannot presently be certified. [OBS:PROMPT.md] [INFER]

A missing admissible trace panel makes the planned replay **infeasible**. A sufficiently precise contradiction makes a scoped hypothesis **falsified**. An interval spanning materially different predictions makes the result **imprecise**. [INFER]

Finally, selection ability does not establish revision capability. For initial validity probability \(p\), correction probability \(q=P(Y'=1\mid Y=0)\), and regression probability \(h=P(Y'=0\mid Y=1)\),

\[
\Delta a_{\mathrm{revision}}=(1-p)q-ph.
\]

Neither \(q\) nor \(h\) is identified by judging stored proofs. Revision-policy reinforcement learning therefore remains conditional on a separate capability screen; no architecture, policy modification, experiment execution, or claim promotion is proposed here. [INFER]