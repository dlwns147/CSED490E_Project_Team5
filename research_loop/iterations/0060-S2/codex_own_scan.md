I reviewed the existing claims, failed diagnostic, current training screen, and relevant literature for boundary problems. One narrowly scoped question remains worth screening: whether writing a larger valid construction reverses the usefulness of shortness signals, even among normally completed attempts. This is an untested possibility, and published work already covers the broader observation that large constructions are harder. [OBS:knowledge/claims.jsonl] [FACT:arXiv:2502.10197] [SPEC]

## Existing focus: no new conclusions

- **C-0048 (grading and cost-accounting distortion):** E-0049, the stored Euler acquisition diagnostic, cannot establish the signed distortion because retry costs and reliable failure metadata are unavailable; its audit remains failed. Missing accounting does not establish that corrections would erase an advantage. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]
- **C-0085 (hinted versus fresh Euler attempts):** No new matched experiment in the supplied evidence resolves the question. The previous synthesis’s historical comparisons remain descriptive. [OBS:prev/synthesis.md]
- **C-0088 (execution confounding of the hint comparison):** The execution-only explanation remains untested by an adequately precise matched contrast. Repeating the historical comparison would not identify the mechanism. [OBS:knowledge/claims.jsonl] [INFER]

These remain existing work, not newly discovered problems. The inference-time frontier thread, T05, already owns the overlapping restart and hint-submission questions. [OBS:knowledge/INDEX.md]

## Ranked candidate 1: construction size versus the usefulness of shortness

**Provisional identifier: C-0122. Kind: question. Parts A and B; standard no-check setting.**

**Problem statement.** Within a fixed MathConstruct family, does increasing the required construction size make shorter, normally completed attempts less likely to be correct because incomplete or invalid objects are cheaper to write than valid ones? [SPEC]

### Evidence and closest work

**Local evidence.** C-0054, the audited stored MathConstruct shortness result, reports a shorter-is-correct rate of 0.661 against chance 0.5, with simultaneous interval 0.545–0.770, on correctness-discordant comparisons from 276 problems and stored seeds 1–12. That result does not establish how the signal changes with required construction size. [OBS:knowledge/claims.jsonl]

E-0102, the fresh Qwen3-4B capability and reward screen, already tests whether shortness retains correctness information after controlling for completion state. Its registration does not experimentally separate construction size from reasoning difficulty, and the supplied record contains no usable execution result. Thus, simply asking whether shortness rewards harmful abbreviation would duplicate existing work. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md] [OBS:knowledge/claims.jsonl]

**Published evidence and counterevidence.** *MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197, explicitly studies parameter variations and reports deterioration on extreme sizes, attributing it partly to long outputs and large-number operations. Its curation also reviews reference solutions exceeding 4,000 characters. Therefore, “large constructions are difficult” is established prior work, while the compact default population may make the proposed boundary practically irrelevant. [Paper, §§3.3 and 4.5](https://arxiv.org/html/2502.10197v3). [FACT:arXiv:2502.10197]

*Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813, establishes shorter-completion selection as prior work; the broad shortness idea is not novel. [Paper](https://arxiv.org/html/2505.17813v2). [FACT:arXiv:2505.17813]

*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*, arXiv:2504.21370, uses the shortest **correct** sampled response as its length target and reports collapse in ablations that instead target the shortest response. This already establishes a general danger of indiscriminate shortness rewards. The remaining question concerns a specific, size-dependent source of that danger under completion control. [Paper, §5.3](https://arxiv.org/html/2504.21370v4). [FACT:arXiv:2504.21370]

### Scientific importance and mathematical boundary

The scientific issue is whether a trace signal reflects avoidable reasoning effort or the unavoidable cost of expressing a valid answer. A size-dependent reversal would restrict where an inference-time selector or training reward can transfer, even within the same mathematical family. It would not establish a new method by itself. [INFER]

Let \(Y\) indicate offline-validated correctness, \(H\) denote thinking tokens, \(O\) denote final-output tokens, and \(L=H+O\). Within a fixed problem and a fixed observable completion stratum, define \(p=P(Y=1)\). Then

\[
\operatorname{Cov}(Y,-L)
=
-p(1-p)
\left[
E(H\mid Y=1)-E(H\mid Y=0)
+
E(O\mid Y=1)-E(O\mid Y=0)
\right].
\]

Consequently, negative-length reward has negative correctness covariance exactly when correct attempts are longer on average. A larger final-output gap can outweigh shorter thinking among correct attempts. This is an algebraic condition, not evidence that such a reversal occurs. [INFER]

Two restrictions prevent overinterpretation:

- A construction-length floor shared by all attempts is a constant and cannot, by itself, reverse within-problem covariance. Differential omission, invalid construction, or other outcome-dependent length differences are necessary. [INFER]
- A reference construction’s length is not a lower bound on all valid answers. Any claimed output floor must follow from the accepted answer language and task specification. [INFER]

This is a fundamental boundary **conditional on the required representation**, with an engineering component in serialization and parsing. It is not a representation-independent lower bound on mathematical reasoning. [INFER]

### What would make this a non-problem?

The candidate loses priority if valid constructions remain compact throughout the relevant parameter range, correctness–shortness alignment remains stable with adequate precision, or the apparent reversal disappears after fixing grading and completion differences. It also fails the novelty screen if the proposed experiment merely repeats E-0102’s harmful-abbreviation diagnostic without isolating a size-dependent effect. [INFER]

### Cheapest experiment that could establish relevance

**First, a zero-GPU specification review by Claude:** identify an existing MathConstruct family with a justified size-dependent output requirement and validated parameter variants. Use the existing answer contract; do not introduce a new compact representation or change the solver. If no such family exists within scope, stop this candidate. This is specification preparation, not another historical-row diagnostic. [SPEC]

**Then, fresh generation only:** use one unchanged checkpoint on frozen parameter variants, with repeated independent attempts and no answer-time feedback. Compare the correctness–length relationship across sizes, separating thinking and final-output tokens and retaining all attempts in the accuracy–cost report. Normally completed attempts form a secondary diagnostic stratum, not a replacement denominator. [SPEC]

The executor should:

- Audit specifications, gold/reference constructions, and sampled grading disagreements before attributing any effect.
- Retain token identifiers, log probabilities where available, finish reasons, truncation, failure kinds, and execution provenance.
- Report accuracy, input/output tokens, \(U=100\,acc-0.5\,ktok\), and active-parameter tokens for every size condition.
- Treat parameter variants sharing a source problem as clustered observations; seed repetitions are not new source problems. [INFER]

**GPU estimate:** provisional **2–4 GPU-hours**, borrowing only the planning envelope of E-0102’s single-model screen; throughput for this different population is unknown. A dry run must replace that estimate before substantive execution. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md] [SPEC]

No numerical detectable effect is currently justified. Before the substantive panel, Claude must freeze the practical size-interaction effect and compute

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt{n},
\]

using independent source-problem clusters for the paired contrast. If the detectable effect exceeds the plausible effect, redesign or stop; a single-family demonstration would remain family-specific. [INFER]

### Ownership and novelty limit

This candidate is narrower than **C-0086 (difficulty-dependent shorter-is-right)** because it concerns the required output object, and narrower than **C-0103 (unseen-family degradation after training)** because it concerns a frozen model within families. Nevertheless, it overlaps T06’s reward screen substantially. It should become a separate thread only if the specification review establishes a distinct size contrast; otherwise, retain it as a qualification to that existing screen. [OBS:knowledge/claims.jsonl] [INFER]

## Ranking rationale

1. This is the only candidate retained because it has a concrete mathematical boundary and a cheap specification-level rejection test. [INFER]
2. Its probability of practical relevance is uncertain: the benchmark deliberately avoids excessively large outputs. [FACT:arXiv:2502.10197]
3. Training amortization and small-to-large routing are already covered by the Part B plan, so neither deserves another discovery claim. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]
4. No existing claim is promoted, no graveyard item is revived, and no experiment is admitted by this scan. [INFER]

```claims-jsonl
{"id":"C-0122","kind":"question","statement":"Within fixed MathConstruct families under no-check generation, does increasing the required construction size reverse correctness–shortness alignment among normally completed attempts because valid final objects require more output than invalid or incomplete objects?","status":"open","evidence":[{"type":"citation","ref":"arXiv:2502.10197"},{"type":"citation","ref":"arXiv:2504.21370"},{"type":"experiment","ref":"E-0040"},{"type":"reasoning","ref":"Iteration 60 decomposition of correctness–length covariance into thinking-length and final-output-length components."}],"parents":["C-0054","C-0086","C-0101"],"predictions":[],"falsified_by":"The proposed boundary is practically absent on the registered population if an adequately precise fresh size comparison excludes the preregistered meaningful deterioration in correctness–shortness alignment after evaluation and completion controls. Failure to establish a distinct size contrast makes the candidate duplicative of the existing reward screen rather than scientifically falsified.","source":"codex","created_iter":60,"updated_iter":60,"notes":"Provisional boundary question, not an observed reversal or a proposed method. MathConstruct already studies extreme-size degradation, and ShorterBetter already documents failures of indiscriminate shortest-response targets. Separate-thread admission requires a specification-backed size contrast beyond E-0102's completion-controlled reward diagnostic. No new measurements were performed."}
```

~~~brief
The existing Euler hint questions remain unresolved because the historical diagnostic cannot recover complete costs or reliable failure metadata.

One provisional question survives this boundary scan: C-0122 (whether larger required constructions reverse the usefulness of shortness). Published papers already establish that large constructions can be difficult and that indiscriminate shortness rewards can fail. What we do not know is whether required answer size creates a distinct reversal among normally completed attempts in our setting.

The cheapest next step is a zero-GPU specification review. Fresh generation would follow only if that review identifies a distinct, testable contrast; the provisional generation estimate is 2–4 GPU-hours and still needs throughput and precision checks. No result or existing claim is promoted.
~~~