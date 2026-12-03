I reviewed the claims, graveyard, previous synthesis, computation record, and GATE-NC implementation without running measurements. The strongest Euler problem is the gap between information that selects an answer after generation and information that justifies buying another attempt beforehand; the existing results establish failure of one restricted gate, not impossibility of useful no-check selection. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py] [INFER] Two additional boundaries deserve investigation: whether hindsight gains survive evaluation and accounting corrections, and whether hinted continuations change the candidate distribution enough to invalidate independent-sampling ceilings. [INFER]

All candidates concern the standard **no-check setting**: correctness labels are available for offline evaluation, never for answer-time decisions. These are problem-discovery diagnostics, not proposed methods.

### Evidence anchor: what Euler actually shows

E-0047 (the stored-row token gate that buys another attempt and retains the shorter answer) reports the following on 170 Euler problems using rotations of stored seeds 1–6. Tokens are the recorded accounting units; full-cost reconciliation remains necessary. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/prereg.md]

| Arm | Accuracy | Mean tokens | Recorded utility |
|---|---:|---:|---:|
| ONE: retain the first attempt | 51.5% | 10.50k | 46.22 |
| Always buy, retain shorter | 52.0% | 21.00k | 41.46 |
| GATE-NC: learned token threshold | 51.5% | 10.50k | 46.22 |
| ASC-2: agreement-based continuation baseline | 54.8% | 27.20k | 41.21 |
| Hindsight acquisition, shorter selector | 55.5% | 10.92k | 50.03 |

These are stored results, not new calculations. Utility is \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktokens}\). The hindsight arm uses future outcomes to decide whether to purchase the second attempt and therefore is not an achievable policy. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/run.log] [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py]

The separate matched PHP comparison uses base seed 5 and one stored PHP run: GATE-NC achieves 51.8% at 9.99k tokens versus PHP’s 59.4% at 23.54k. The reported paired accuracy difference is −7.65 percentage points, with a 95% interval of [−12.35, −3.53]; this is an accuracy–cost trade-off, not Pareto dominance by PHP. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/run.log]

### 1. When does useful selection information become available?

**Kind: question.** On Euler, is valuable trace information available before acquiring another attempt, or only after paying for both candidates?

**Evidence.** E-0047 selects “never buy” in every Euler fold, but its acquisition rule uses only first-attempt length and its selector uses only relative length. That result cannot exclude other information sets. [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py]

The earlier confidence record supplies an important counterweight: CONF-TAIL, which selects using terminal confidence, chose the correct member in 0.79 and 0.70 of correctness-discordant Euler pairs across two seed-pair runs. In the second run, seeds 16/17 on 170 problems, CONF-TAIL achieved 50.6% at 18.61k tokens, \(U=41.29\), versus the provenance-based PROV2 baseline’s 49.1% at 13.93k, \(U=42.15\). Its utility difference was −0.87 [−3.34, +1.53], so useful terminal discrimination did not establish superior utility. These are pre-loop recorded results, not a newly audited comparison. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]

**Scientific significance and mathematical boundary.** This separates *recognizing a better answer* from *predicting the value of obtaining it*. For a fixed selector \(S\), binary correctness \(Y_j\), and fully charged second-attempt cost \(K_2\) in thousands of tokens, define

\[
D=100S(Y_2-Y_1)-0.5K_2.
\]

For first-attempt information \(F_1\), the maximum acquisition value permitted by that information is

\[
A_{F_1}=\mathbb E[(\mathbb E[D\mid F_1])_+]
\leq H=\mathbb E[D_+].
\]

A large \(H\) does not imply a large \(A_{F_1}\); a failed fitted gate does not upper-bound \(A_{F_1}\). This is a fundamental information boundary, although incomplete logging can obscure it. [INFER]

This sharpens C-0047 (information arriving after acquisition) and C-0057 (acquisition value with a fixed shorter-attempt selector), rather than creating a duplicate claim. [OBS:knowledge/claims.jsonl]

**Closest work.** [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260), uses internal confidence to filter traces during or after generation. [FACT:2508.15260] [*Strategic Scaling of Test-Time Compute: A Bandit Learning Approach*, arXiv:2506.12721](https://arxiv.org/abs/2506.12721), studies adaptive allocation using estimated query difficulty. [FACT:2506.12721] Their verified abstracts establish close prior art, but do not settle this project’s fully charged, low-attempt Euler acquisition boundary; a novelty claim requires examination of their full algorithms and assumptions. [INFER]

**What would make this a non-problem?** A validated first-attempt signal captures the useful headroom at acceptable cost, or corrected hindsight headroom is itself negligible. Either would remove the proposed timing bottleneck for the specified selector and population. [INFER]

**Cheapest establishing experiment.** Claude can use the existing Euler seed-16/17 confidence panel, freeze CONF-TAIL as the selector, and evaluate acquisition value within the already defined first-attempt submitted/not-submitted partition. Compare the partition ceiling with hindsight and always-buy value, retaining rescue, harm, and cost components. This requires **0 GPU-h** if the stored confidence and accounting fields are recoverable; missing fields make the diagnostic infeasible, not negative. [INFER] The partition result remains restricted to that partition.

### 2. Does hindsight optimization amplify evaluation and accounting defects?

**Kind: problem.** The apparent low-cost Euler opportunity may preferentially select attempts whose correctness or token costs are recorded incorrectly.

**Evidence.** C-0048 (evaluation defects inflating headroom) remains hypothesized, while the project has documented grader and specification failures on other families; those failures motivate an Euler audit but do not establish an Euler defect. [OBS:knowledge/claims.jsonl] The previous synthesis also identifies missing-cost handling and unresolved protocol eligibility as obstacles to interpreting stored-row results. [OBS:prev/synthesis.md]

The GATE-NC implementation resamples already computed cross-fitted outcomes in its bootstrap; it does not refit thresholds inside each bootstrap sample. Its intervals therefore do not directly account for variability of relearning the gate. This is a separate uncertainty issue, not proof that its point estimates are wrong. [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py] [INFER]

**Scientific significance and mathematical boundary.** For a fixed policy \(\pi\) and baseline \(b\), let \(e\) denote recorded minus validated correctness, and \(m\) omitted thousands of tokens. Then

\[
\Delta U_{\rm recorded}-\Delta U_{\rm validated}
=100\mathbb E[e_\pi-e_b]+0.5\mathbb E[m_\pi-m_b].
\]

For a hindsight optimum, choices must also be recomputed after correction. An overall defect percentage cannot determine the signed correction to headroom. This is a fundamental selection-bias issue with an engineering prerequisite: trustworthy labels and complete accounting. [INFER]

**Closest work.** [*Large Language Monkeys: Scaling Inference Compute with Repeated Sampling*, arXiv:2407.21787](https://arxiv.org/abs/2407.21787), distinguishes candidate coverage from performance achievable through selection without automatic verification. [FACT:2407.21787] It establishes why oracle availability and deployable performance differ, but the verified abstract does not address this project’s contribution-weighted grading and cost errors. [INFER]

**What would make this a non-problem?** A blinded, contribution-weighted audit bounds the signed correction below the useful-effect margin, and reconciled full costs leave the opportunity intact. Merely finding few defects would be insufficient. [INFER]

**Cheapest establishing experiment.** Claude audits stored Euler rescue, harm, and concordant-control pairs, preserving inclusion probabilities and checking specification, submitted answer, grader, and every charged stage. Recompute the same frozen selector’s headroom after systematic corrections. Estimated generation cost: **0 GPU-h**, with human review time additional. This is an evaluation prerequisite, not a proposed measurement-paper endpoint. [INFER]

### 3. Where do independent-attempt ceilings stop describing hinted reasoning?

**Kind: question.** Does conditioning a new attempt on earlier answers change the Euler candidate distribution, or mainly change which existing answer is submitted?

**Evidence.** The stored PHP result buys substantially higher Euler accuracy than the restricted token gate. However, C-0013 (the hint-adoption mixture) records failed calibration, and C-0014 (hint-closeness interventions) records contrasts that did not separate at the tested sample size. Consequently, “PHP works only by copying” is stronger than the audited ledger supports. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/run.log]

**Scientific significance and mathematical boundary.** With a fixed set of candidate answers \(A_1,\ldots,A_K\), any selector returning one of those answers satisfies

\[
P(\text{correct selected answer})
\leq P(\exists j:A_j\text{ is correct}).
\]

PHP produces a continuation conditioned on prior answers, so its candidate distribution need not equal the independent-attempt distribution. Independent-pool ceilings therefore do not bound PHP without an additional coupling argument. This is a fundamental boundary between selection and conditional generation. [INFER]

This also limits C-0046 (the independent-attempt difficulty model): its quantitative predictions require the stated independence, selector, and cost assumptions; they cannot automatically explain hinted continuations. [OBS:knowledge/claims.jsonl] [INFER]

**Closest work.** [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797), explicitly feeds previously generated answers into subsequent interactions. [FACT:2304.09797] The candidate gap is therefore not hint reuse itself. It is the unresolved contribution of conditional generation versus final-answer adoption on this Euler population under matched accounting. [INFER]

**What would make this a non-problem?** Validated traces show that the apparent gain is entirely explained by answer extraction or selection among already available answers, with no unresolved conditional-generation advantage. Conversely, genuinely new correct answers would rule out a pure selection explanation, without alone identifying the causal mechanism. [INFER]

**Cheapest establishing experiment.** Claude inspects the stored base-seed-5/PHP trajectories and existing adoption-study annotations, distinguishing submitted-answer changes from newly produced correct candidates and retaining costs and execution provenance. Estimated cost: **0 GPU-h** for this initial screen. If causal identification requires unobserved matched continuations, the stored-data screen must report that limitation rather than substitute independent seeds as counterfactuals. [INFER]

This does **not** revive G-0006 (the failed adoption-only mixture) or G-0007 (lossy hints and provenance-gated PHP); neither revival condition has been established. [OBS:knowledge/graveyard.jsonl]

### Ranking and execution boundary

1. **Information timing ranks first:** it most directly explains the mismatch between useful terminal signals and unsuccessful acquisition, using existing confidence traces at zero generation cost. [INFER]
2. **Evaluation amplification ranks second scientifically, but precedes attribution operationally:** it could invalidate the opportunity on which every subsequent method depends. [INFER]
3. **Conditional generation ranks third:** its significance is high, but stored trajectories may not identify the causal contrast, increasing verification cost. [INFER]

These are qualitative rankings by significance, plausibility, and verification cost; numerical probabilities would be invented.

Before any confirmatory run, Claude must compute endpoint-specific minimum detectable effects using paired problem-clustered uncertainty, with the linear planning approximation \(\mathrm{MDE}\approx2.80s_D/\sqrt n\). Nonlinear ceilings require power checks respecting binary correctness and nonnegative costs. Numerical power is currently unknown; no run is authorized by these symbolic formulas alone. [INFER]

Each diagnostic should retain tokens, confidence/logits where stored, finish reasons, truncation, execution lineage, and failure kinds. Missing evidence means **infeasible**; a powered failed prediction means **falsified**; an interval crossing the decision boundary means **imprecise**. No finding here establishes a new method or justifies a universal claim that Euler lacks useful no-check selectors. [INFER]