I reviewed the ledger, graveyard, literature matrix, and E-0049 (the stored Euler second-attempt diagnostic). Its registered endpoints remain **infeasible**, so it establishes neither an acquisition ceiling nor failure of the underlying hypotheses. [OBS:experiment/exec_stdout.md] Four boundary questions merit consideration, with information timing the strongest scientific candidate and complete cost accounting a prerequisite for interpreting any result. [INFER]

This is problem discovery: no new method, measurement, label, or claim promotion is supplied.

**Evidence boundary.** The executor withdrew E-0049’s fully charged and failure-partition endpoints, while its machine-readable report still contains `pass=true`; the audit records that contradiction and unresolved execution guards. Its numerical summaries cannot support the candidates below as validated results. [OBS:experiment/exec_stdout.md] [OBS:experiment/results/report.json] [OBS:experiment/audit_codex.md]

**Shared setting and notation.** All candidates concern Part A, frozen-model inference in the standard no-check setting. Correctness labels are available only for offline evaluation. Let \(Y\in\{0,1\}\) denote specification-valid correctness and \(K\) denote thousands of tokens, charging every incurred stage; utility is \(U=100E[Y]-0.5E[K]\). Diagnostics must report accuracy and tokens alongside utility, with matched baseline comparisons.

### 1. Does useful information arrive only after most acquisition cost is sunk?

**Kind: question.** On mathematical computation problems, information that identifies a useful second attempt may become available too late to make purchasing that attempt worthwhile. [SPEC]

**Evidence.** C-0047 (late-arriving acquisition information) remains hypothesized, and C-0057 (restricted acquisition ceilings under shorter-attempt selection) remains open; E-0049 did not resolve either. [OBS:knowledge/claims.jsonl] The boundary of interest is information availability over the generation horizon, rather than another comparison of terminal selectors. [INFER]

**Mathematical diagnostic.** Fix an existing terminal selector and define its second-attempt payoff relative to keeping the first answer as
\[
D=100(Y_{\mathrm{selected}}-Y_1)-0.5K_2.
\]
For nested, prespecified trace partitions \(\mathcal F_s\subseteq\mathcal F_t\),
\[
A_t=E[(E[D\mid\mathcal F_t])_+],\qquad
A_s\le A_t\le E[D_+].
\]
The inequalities follow from conditional Jensen; they are accounting checks, not evidence for the proposed mechanism. [INFER] The discriminating question is whether early partition value stays below the project’s 2.0-utility-unit threshold while later partition value exceeds it. Information obtained after generating part of attempt 2 must include that acquisition cost; retrospective partition value is not achieved policy utility. [INFER]

**Scientific importance and character.** This is a fundamental sequential-information problem: terminal predictability need not imply useful advance information. A positive result would identify an information constraint on compute allocation, rather than merely an ineffective gate. [INFER]

**Closest work.** [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260), uses confidence during or after generation to filter traces. [FACT:arXiv:2508.15260] [*Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling*, arXiv:2506.15707](https://arxiv.org/abs/2506.15707), studies allocation across reasoning directions. [FACT:arXiv:2506.15707] Their verified abstracts do not establish the fully charged information-timing boundary on these project populations; novelty beyond that narrow distinction remains unverified. [INFER]

**What would make it a non-problem?** A validated early-information decision achieves useful fully charged gains, or sufficiently precise evidence excludes useful terminal information for the frozen selector. Failure of one fitted gate cannot establish an early-information ceiling. [INFER]

**Cheapest establishing experiment.** Have Claude generate fresh, independent attempt pairs with complete token-level logs and fixed checkpoints, initially on MathConstruct; compare nested partitions using the same frozen selector and evaluate any fitted decision on held-out problems. This avoids duplicating T02 (Euler terminal-selector comparison). A tentative collection budget is **4–8 GPU-hours**, conditional on throughput and power feasibility; it is a planning estimate, not a measured runtime. [SPEC]

### 2. Are visible process failures more recoverable than completed wrong answers?

**Kind: question.** At the boundary between interrupted execution and completed reasoning, does observable failure identify recoverable errors rather than simply harder problems? [SPEC]

**Evidence.** C-0059 (failure-associated rescue) predicts greater rescue after process failure, but its intended stored-data test could not recover reliable failure semantics or full retry costs. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md] Thus the existence and direction of the effect remain unknown. [INFER]

**Mathematical diagnostic.** Let \(F\) denote a frozen observable failure category and \(N\) a submitted-answer category. The existing prediction is
\[
P(Y_2=1\mid Y_1=0,F)
-
P(Y_2=1\mid Y_1=0,N)\ge 0.10.
\]
The 10-percentage-point contrast is a registered hypothesis, not an observation. [OBS:knowledge/claims.jsonl] It does not imply positive utility: for a fixed selector \(S\) that chooses attempt 2 when \(S=1\), the relevant payoff also includes selection harm and acquisition cost,
\[
E[100S(Y_2-Y_1)-0.5K_2\mid F].
\]
[INFER]

**Scientific importance and character.** The scientific question is whether failure type distinguishes transient execution difficulty from persistent computational difficulty. Reliable logging is engineering; the conditional recoverability distinction is substantive and potentially generalizable. [INFER]

**Closest work.** [*Large Language Monkeys: Scaling Inference Compute with Repeated Sampling*, arXiv:2407.21787](https://arxiv.org/abs/2407.21787), reports increasing coverage with repeated sampling and limitations of selection without verifiers. [FACT:arXiv:2407.21787] That does not establish whether an observable first-attempt failure predicts useful, fully charged recovery on Euler. [INFER]

**What would make it a non-problem?** A sufficiently precise rescue contrast lies within the existing ±5-percentage-point equivalence band, or the frozen failure partition has no useful acquisition value. An empty failure cell leaves the conditional question unidentified. [OBS:knowledge/claims.jsonl] [INFER]

**Cheapest establishing experiment.** Fresh Euler first attempts followed by independent second attempts, retaining actual finish reasons, all tool outputs, retries, session identities, and costs. Audit disagreement labels before interpretation. Use the existing selector unchanged; do not replay old timed-out code or increase runtime, which would revive a graveyard direction without supporting evidence. A tentative budget is **4–8 GPU-hours**, subject to observed failure prevalence and a computed precision gate. [SPEC]

### 3. Does apparent opportunity survive complete accounting and specification-valid grading?

**Kind: problem.** The magnitude of useful no-check opportunity is unidentified when candidate selection preferentially retains undercharged or misgraded attempts. [INFER]

**Evidence.** C-0048 (grading and accounting distortion of apparent headroom) remains hypothesized. E-0049 establishes missing retry accounting and inadequate retained outputs, but does not establish that correcting them reverses a method ranking. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md]

**Mathematical diagnostic.** For a frozen policy \(\pi\) and baseline \(b\), let \(e\) be recorded minus validated correctness and \(m\) omitted thousands of tokens. Then
\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=
100E[e_\pi-e_b]+0.5E[m_\pi-m_b].
\]
This identity predicts the exact correction once its components are observed; it does not predict a positive correction without differential errors or omissions. [INFER] If an oracle choice changes after correction, its choice must also be recomputed. [INFER]

**Scientific importance and character.** Missing logs are an engineering defect. Preferential amplification of measurement error by selection is a statistical problem that could invalidate the apparent opportunity motivating a method; it should remain a validity component of a methods project, not become a standalone measurement-paper fallback. [INFER]

**Closest work.** [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797), uses previous answers to guide subsequent responses and reports accuracy and efficiency benefits. [FACT:arXiv:2304.09797] Its abstract does not resolve this project’s implementation-specific retry accounting or grading defects. That distinction supports an audit requirement, not a novelty claim against the paper. [INFER]

**What would make it a non-problem?** Contribution-weighted validation bounds the differential correction below the useful-effect margin and preserves the accuracy–tokens comparison. Merely finding few errors in an unweighted sample is insufficient. [INFER]

**Cheapest establishing experiment.** Attach complete accounting and blinded disagreement validation to the fresh collection proposed above, comparing frozen decisions with the same measured baselines before and after correction. **Incremental generation cost: approximately 0 GPU-hours** if it uses that shared collection; Claude’s validation effort remains an unestimated CPU/human cost. [SPEC]

### 4. Does shared execution history make repeated agreement misleading?

**Kind: question.** At the boundary between independent attempts and attempts sharing prior reasoning, does common history increase repeated wrong answers without comparable correctness gains? [SPEC]

**Evidence.** C-0052 (latent execution-lineage dependence) is parked, with no qualifying matched comparison recorded. It is a possible boundary question, not an established explanation of existing results. [OBS:knowledge/claims.jsonl]

**Mathematical diagnostic.** Under a latent-state model, let \(w_{iZa}\) be the probability of wrong answer \(a\) for problem \(i\) and shared state \(Z\). If attempts are independent conditional on \(Z\), shared-state versus independent-state wrong-answer collision differs by
\[
\sum_{a\ \mathrm{wrong}}\operatorname{Var}_Z(w_{iZa})\ge0.
\]
This prediction requires matched state marginals and conditional independence; a raw agreement difference cannot identify the mechanism. [INFER]

**Scientific importance and character.** This is a fundamental dependence boundary for sampling and aggregation. It also bears on agreement-derived training rewards, but does not imply a ceiling on a changing trained model. [INFER]

**Closest work.** *Large Language Monkeys* establishes verifier-free selection limitations, while *Progressive-Hint Prompting* explicitly makes later responses depend on earlier answers. [FACT:arXiv:2407.21787] [FACT:arXiv:2304.09797] These findings motivate, but do not settle, a matched lineage comparison on the project’s models. [INFER]

**What would make it a non-problem?** A precise matched comparison excludes a practically relevant excess of wrong collisions, or observed agreement changes are explained by changed marginal answer quality. [INFER]

**Cheapest establishing experiment.** Claude would generate paired descendants from shared versus independently generated prefixes under a frozen branching protocol, charging prefix generation and keeping marginal protocols matched. This is an experimental manipulation of dependence, not a proposed deployment method. A provisional budget is **6–12 GPU-hours**; the smallest relevant collision effect and its power remain unspecified, so this candidate is not run-ready. [SPEC]

**Thread boundary.** Any implications for label-free reinforcement learning belong to T01 (the active training thread). [*TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084](https://arxiv.org/abs/2504.16084), reports learning from majority-derived rewards and improvement beyond initial majority performance; inference-time dependence alone therefore cannot justify a training ceiling. [FACT:arXiv:2504.16084] No duplicate Part B candidate is proposed here.

### Ranking and execution boundary

1. **Accounting and grading validity** ranks first by immediate information gain per incremental cost because it can share fresh generation and determines whether every downstream comparison is interpretable. [INFER]
2. **Information timing** ranks first scientifically: it isolates a sequential-information constraint and remains distinct from the active terminal-selector thread. [INFER]
3. **Failure recoverability** follows because it has a concrete existing quantitative prediction, but rare failures may make verification expensive or imprecise. [INFER]
4. **Execution-lineage dependence** is potentially significant but ranks last because matched branching and a justified effect target require additional preparation. [INFER]

No numerical probability-of-reality scores are warranted by the available evidence. None of these cost estimates authorizes a run: Claude must first compute endpoint-specific minimum detectable effects, approximately \(2.80s_D/\sqrt n\), with independent problem clusters and appropriate paired bootstrap uncertainty. Missing inputs mean **infeasible**; wide intervals mean **imprecise**; only an adequately tested failed prediction means **falsified**.

~~~brief
The stored Euler diagnostic could not answer its scientific question because execution details and retry costs were missing. Its contradictory machine-readable success flag remains an unresolved archival issue.

The strongest scientific question is whether useful information arrives only after most of a second attempt’s cost has been spent. A second question asks whether interrupted attempts are more recoverable than completed wrong answers. Both remain untested; complete cost accounting and validated grading are prerequisites.

The cheapest next step is one fresh, fully logged collection that can support several distinct diagnostics. We do not yet know whether it will have enough independent problems or failure cases for decisive results; the executor must compute that before committing to an establishing experiment. No methods, measurements, or claim changes were made in this review.
~~~