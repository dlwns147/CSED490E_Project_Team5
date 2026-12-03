**1. Convergent**

[OBS:candidates/A.md][OBS:candidates/B.md] Both candidates identify unresolved limits in computation-side selection and proof-side completion. Their agreement establishes priorities for checking, not evidence that a mechanism is real.

- **Evaluation validity precedes attribution.** [OBS:knowledge/claims.jsonl:C-0005][OBS:knowledge/claims.jsonl:C-0006] OR grading defects obstruct interpretation of method comparisons. [INFER] Retain A’s distinction between repairing scores on fixed outputs and changing the reader that controls hints, agreement and stopping. B’s selected-error evidence supports an evaluation prerequisite, not a population label ceiling.
- **Proof failures require more than an accuracy summary.** [OBS:knowledge/claims.jsonl:C-0022][OBS:candidates/B.md] Unsuccessful repair and truncated generation motivate separating invalid obligations, unresolved dependencies, execution failures and insufficient generation budgets. [INFER] Neither few remaining holes nor long emitted certificates establishes residual mathematical difficulty.
- **Information must improve decisions at its full cost.** [OBS:knowledge/claims.jsonl:C-0018][OBS:candidates/B.md] A’s provenance question and B’s singleton question both concern correctness information beyond agreement. [INFER] Better log loss or AUROC alone does not establish better answer selection or positive utility.

[INFER] These remain S2 problems and prerequisites. Neither candidate supplies an accepted, operational quantitative prediction sufficient to advance a new method experiment.

**2. Divergent**

**A — Evaluation-dependent policy effects.**  
[OBS:candidates/A.md][OBS:prev/synthesis.md] A preserves the recorded reconciliation attributing 23 of 56 repairs to grading artifacts and identifies E-0026 as the existing trajectory-changing comparison. These are reported records, not measurements repeated here.

[INFER] A’s fixed-output identity is retained:
\[
\Delta\widetilde U-\Delta U
=100\{\mathbb E[\widetilde Y_A-Y_A]-\mathbb E[\widetilde Y_B-Y_B]\}.
\]
Token costs cancel only for unchanged trajectories. This is an accounting constraint, not a falsifiable mechanism model.

[FACT:arXiv:2502.03461][FACT:arXiv:2511.16842] Benchmark contamination and systematic defect detection are already addressed in [*Do Large Language Model Benchmarks Test Reliability?*](https://arxiv.org/abs/2502.03461) and [*Fantastic Bugs and Where to Find Them in AI Benchmarks*](https://arxiv.org/abs/2511.16842). [INFER] Their abstracts do not establish novelty of the narrower evaluator-as-feedback question.

[SPEC] Cheapest action: use the existing gold-independent reconciliation and E-0026 rather than duplicate them—0 additional GPU-h for stored-output review; A reports a 4 GPU-h registered cap for E-0026. CPU/adjudication cost is unknown. Stable corrected contrasts and unchanged feedback trajectories would weaken this problem.

**A — Validity, dependency closure and residual proof burden.**  
[OBS:candidates/A.md][OBS:reviews/R1.md][OBS:reviews/R2.md] The reported relabel distinguishes 29/40 standalone-false obligations from eight not entailed in context, one unknown, and 21 carrying an earlier false claim. These remain selected stored annotations; some numerical evidence is not a certified counterexample.

[INFER] Preserve A’s fixed-decomposition constraints:
\[
\Pr(S_D)\leq\Pr(V_D),\qquad
\Pr(S_D\mid V_D)\leq\min_j\Pr(\text{hole }j\text{ closes}\mid V_D).
\]
They distinguish validity from difficulty but predict no effect magnitude. Global proof revision changes the evaluated decomposition.

[FACT:arXiv:2505.05758][FACT:arXiv:2610.25920][FACT:arXiv:2607.28110] Relevant work includes [*APOLLO: Automated LLM and Lean Collaboration for Advanced Formal Reasoning*](https://arxiv.org/abs/2505.05758), [*Maestro: Agentic Formal Proof Development by Coordination*](https://arxiv.org/abs/2610.25920), and [*BlueprintRepair: Typed Local Edits for Failed Lean Proof Blueprints*](https://arxiv.org/abs/2607.28110). Maestro explicitly addresses false lemmas and flawed decompositions; that broad observation is not novel.

[SPEC] Cheapest action: Claude checks existing dev-only contexts and dependency annotations, at 0 additional GPU-h and unknown CPU cost. This tests obstruction, not comparative difficulty. A later matched-cost comparison needs its own prediction and power calculation. Valid holes being substantially easier than their parent theorems would weaken the residual-burden concern. [OBS:knowledge/graveyard.jsonl:G-0010] Single-hole repair remains closed.

**A — Calibration consistency and provenance decision value.**  
[OBS:STATE.yaml][OBS:prev/decision.yaml] Current and previous records disagree about calibration readiness. [INFER] Reconcile the underlying audit before relying on the flag.

[INFER] Preserve A’s ideal information-value criterion:
\[
V_Z=\mathbb E[\max_a\Pr(Y_a=1\mid X,Z)]
-\mathbb E[\max_a\Pr(Y_a=1\mid X)],
\qquad 100V_Z>0.5\Delta k.
\]
A predictive improvement can leave the selected answer unchanged. [OBS:reviews/R2.md] A fitted rule can additionally lose through estimation error.

[FACT:arXiv:2603.02203] [*Tool Verification for Test-Time Reinforcement Learning*](https://arxiv.org/abs/2603.02203) already uses tool evidence in weighted voting. [INFER] Execution-weighted selection is not itself a novelty claim. A’s proposed frozen, problem-separated replay costs 0 additional GPU-h, but its incremental value over prior P-PHP experiments remains disputed below.

**B — Restricted priced-frontier feasibility.**  
[OBS:reviews/R1.md][OBS:reviews/R2.md] Both reviews retain B-P1 only as a question about explicitly specified policy classes.

[INFER] Preserve the distinction between static sampling and sequential oracle stopping. With constant attempt cost \(t\) in kilotokens and \(p_j=\mathrm{pass@}j\) as a fraction:
\[
U_{\rm static}(k)=100p_k-0.5kt,
\qquad
U_{\rm sequential}(k)=100p_k-0.5t\sum_{j=0}^{k-1}(1-p_j).
\]
These expressions are diagnostic assumptions, not measured frontiers. Actual costs, stopping signals and matched baseline populations must replace borrowed averages.

[FACT:arXiv:2408.00724][FACT:arXiv:2606.28661][FACT:arXiv:2611.06372] Closest work includes [*Inference Scaling Laws: An Empirical Analysis of Compute-Optimal Inference for Problem-Solving with Language Models*](https://arxiv.org/abs/2408.00724), [*When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling*](https://arxiv.org/abs/2606.28661), and [*Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation*](https://arxiv.org/abs/2611.06372). [INFER] Novelty of allocation principles is not established; the retained value is a project-specific feasibility check.

[SPEC] Cheapest action: Claude compares static, oracle-stopped and existing real-signal frontiers on corrected stored rows, with uncertainty covering selection of \(k\). B estimates 0 GPU-h and approximately 1 CPU-h; the expanded review scope may cost more. Detectable positive headroom would weaken the ceiling concern.

**B — G1 size boundary.**  
[OBS:candidates/B.md][OBS:reviews/R1.md] Retain the distinction between tactic execution limits and failure to construct a general lemma. The reported recursion-depth failures and T2 tactic probes motivate it, but comparisons across different statement populations do not identify its cause.

[FACT:arXiv:2603.12744][FACT:arXiv:2505.18492] Relevant work includes [*TaoBench: Do Automated Theorem Prover LLMs Generalize Beyond MathLib?*](https://arxiv.org/abs/2603.12744) and [*Formally Solving Answer-Construction Problems in Lean*](https://arxiv.org/abs/2505.18492). [INFER] These establish related settings, not absence of prior instance-size studies.

[SPEC] Cheapest action: Claude classifies stored **dev-only**, matched-family traces, at 0 GPU-h and unknown CPU cost. B’s subsequent size sweep is estimated at 1.5 GPU-h, conditional on a derived prediction and power calculation. Structural attempts failing mathematically would weaken the tactic-limit explanation. The proposed step-function/equal-across-kinds prediction remains unsubstantiated.

**B — Truncation, representation length and proof utility.**  
[OBS:candidates/B.md][OBS:reviews/R1.md][OBS:reviews/R2.md] Preserve truncation as an unresolved censoring question and generator-proof tokenization as a representation diagnostic. The reported 10.1k tokens are total output, not measured thinking length.

[FACT:arXiv:2509.12603] [*EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving*](https://arxiv.org/abs/2509.12603) studies token economy and dynamic CoT switching. [INFER] B’s success-hazard framing remains a model direction without a derived quantitative prediction.

[SPEC] Cheapest action: inspect dev-only token distributions, finish reasons and available thinking/body boundaries at 0 GPU-h. B estimates approximately 1 GPU-h for 40 selected truncated pairs rerun at 32k; that estimate does not establish power. Such reruns address cap sensitivity on the selected population, not minimum proof length.

[OBS:reviews/R1.md][OBS:reviews/R2.md] R1 highlights possible negative utility relative to zero-token abstention; R2 identifies mixed denominators in B’s calculation. [INFER] Retain the utility-baseline question pending consistent accounting, without changing the metric or asserting universal proof-side degeneracy.

**B — Singleton trace information, conditional on frontier headroom.**  
[OBS:candidates/B.md] B reports that answer-token logprobs have not been used in the reviewed experiments and proposes testing singleton discrimination. This is a reported coverage gap, not independently verified telemetry availability.

[SPEC] B estimates 2–4 GPU-h for regeneration. [INFER] Defer that expense until corrected frontiers show useful headroom, a decision-value endpoint replaces AUROC alone, and a detectable effect is computed. No useful selection changes or insufficient net utility would make this a non-problem.

**3. Conflicts**

| Conflict | Positions retained without adjudication | Cheapest resolving action and cost |
|---|---|---|
| Selection headroom | [OBS:candidates/B.md] B claims negligible headroom; [OBS:candidates/A.md] A leaves decision value open. Both reviews reject B’s universal bound. | [SPEC] Corrected paired static/sequential frontier analysis by Claude: 0 GPU-h; approximately 1 CPU-h initially estimated. No universal conclusion from a restricted frontier. |
| Provenance replay versus graveyard duplication | [OBS:reviews/R1.md] R1 treats A’s replay as already answered by P-PHP; [OBS:reviews/R2.md] R2 retains it with frozen rules and separated fitting/evaluation. | [SPEC] Compare populations, candidate pools, estimands and policies against E-0015/E-0016 and G-0007 before any replay: 0 GPU-h, review time unknown. If equivalent, retain only the criterion. |
| Proof obstruction | [OBS:candidates/A.md] A separates validity and residual burden; [OBS:candidates/B.md] B emphasizes generation length. Neither explanation is established. | [SPEC] Claude reviews dev contexts, dependencies and truncation jointly: 0 GPU-h, CPU cost unknown. A powered cap comparison is separately required. |
| Proof-side utility baseline | [OBS:reviews/R1.md] R1 raises abstention dominance; [OBS:reviews/R2.md] R2 disputes the mixed-population calculation. | [SPEC] Reconcile success denominators and all-stage tokens on one dev population: 0 GPU-h, CPU cost unknown. Any resulting proposal to change gates or pricing goes to the PI. |
| Calibration readiness | [OBS:STATE.yaml] Passed flag versus [OBS:prev/decision.yaml] pending E-0026 re-audit. | [SPEC] Inspect the latest audit and reconcile metadata: 0 GPU-h; review time unknown. |
| Overall priority | [OBS:reviews/R1.md] R1 prefers B’s feasibility questions; [OBS:reviews/R2.md] R2 prefers A’s evidential restraint. | [INFER] No preference vote resolves this. The shared low-cost checks above determine subsequent priority. |

**4. Dropped**

- **B-P1 universal impossibility and its static-frontier falsifier:** [OBS:reviews/R1.md][OBS:reviews/R2.md] Fatal scope error: fixed-\(k\) fits do not bound adaptive stopping or allocation. Historical MDEs are contrast-specific, not universal impossibility thresholds.
- **B-P1 explanation of all previous failures and OR population ceiling:** [OBS:reviews/R1.md][OBS:reviews/R2.md] Unsupported extrapolation across method classes and selected error samples. The corrected bootstrap also leaves the zero-mass interpretation unresolved.
- **B-P2 minimum-proof-length lower bound, “every known proof” generalization, inferred thinking budget, and degree-specific NUMHINT prediction:** [OBS:reviews/R1.md][OBS:reviews/R2.md] Fatal reversed bound and unsupported measurement scope. Existing certificate lengths bound minimum length from above.
- **B-P2 model/program division:** [OBS:reviews/R2.md] Solution prescription during S2, with teammate-boundary implications. No such division is advanced.
- **B-P3/P4 test-set mining:** [OBS:reviews/R1.md] Removed from proposed discovery checks; restricting who sees test rows does not preserve their held-out status.
- **Unsupported advancement claims:** [OBS:reviews/R1.md][OBS:reviews/R2.md] A’s identities, B’s G1 step function, singleton AUROC and a zero-closure rerun cannot substitute for operational predictions, utility contrasts or uncertainty bounds.
- **Graveyard revival:** [OBS:knowledge/graveyard.jsonl] No supplied evidence establishes a revival condition for P-PHP, single-hole repair, recombination, generic refutation, or the closed computation methods. The disputed provenance replay remains conditional.
- **Uncalibrated ranking probabilities and citation overstatements:** [OBS:reviews/R2.md][OBS:reviews/R1.md] B’s numerical probabilities lack justification; the reviewed Budan–Fourier attribution does not establish a root-isolation library, and the inference-scaling abstract does not support the specific “FLOPs” description. Neither review alleges fabrication.

**5. Ranked shortlist**

1. **Evaluation and calibration prerequisite — A, with B’s OR concern.** [INFER] Existing defects obstruct every downstream comparison; use the existing correction work rather than commission a duplicate.
2. **Restricted priced-frontier question — B.** [INFER] A cheap stored-row check can identify whether specified selection policies have useful headroom without excluding entire research classes.
3. **G1 tactic limits versus general-lemma failure — B.** [INFER] Dev-only matched-family review offers a relatively cheap distinction between execution limitations and mathematical generalization.
4. **Proof validity and residual burden — A.** [INFER] Scientifically substantial, but the cheap context check establishes only validity; comparative difficulty remains a separate cost.
5. **Proof truncation and utility accounting — B.** [INFER] Potentially consequential, but denominator repair, continuation provenance and power precede a cap experiment.
6. **Trace information with decision value — A/B.** [INFER] Retain provenance and singleton questions together, conditional on frontier headroom, nonduplication and graveyard compliance.

[INFER] This ordering is qualitative: defensible probabilities and complete CPU costs are unavailable. Evaluation comes first because it conditions interpretation; the frontier follows because it can cheaply rule out specific unpromising comparisons. Proof questions retain significance without treating engineering diagnostics as mathematical explanations. Trace regeneration ranks last because its value depends on earlier checks.

[INFER] Before any new inference run, Claude must specify a falsifiable quantitative prediction and a plausible effect, then compute contrast-specific
\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n
\]
using paired problem-level differences and problem-clustered bootstrap uncertainty. An underpowered design must be redesigned.

[INFER] Report accuracy and \(U=100\,acc-0.5\,ktok\), charging every stage. Review tokens, available logits, finish reasons, truncation, execution provenance and failure kinds. Same-seed reruns require prefix/provenance checks; selected continuations are not population replications. Keep **infeasible**, **falsified** and **imprecise** distinct. These checks support a methods project, not an analysis-only endpoint.

**6. Knowledge updates**

[INFER] Add only open problems; no new method is supported or refuted. External experimental results quoted by the candidates remain attributed to those supplied records. The references below were fetched in this session; abstract verification does not settle novelty.

```claims-jsonl
{"op":"add","id":"C-0024","kind":"problem","statement":"Correcting final scores does not identify the utility of a policy whose reader also changes hints, agreement or stopping; the OR comparison requires the existing corrected-policy evaluation.","status":"open","evidence":[{"type":"file","ref":"candidates/A.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0001","C-0005","C-0006"],"predictions":[],"falsified_by":"Corrected paired comparisons show stable rankings and unchanged feedback trajectories.","source":"A"}
{"op":"add","id":"C-0025","kind":"question","statement":"Do explicitly restricted static and sequential selection policies have detectable positive utility headroom over matched baselines on correctly evaluated populations?","status":"open","evidence":[{"type":"file","ref":"candidates/B.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0012","C-0015","C-0016"],"predictions":[],"falsified_by":"A specified policy class has no useful headroom under corrected costs and uncertainty; this does not exclude other classes.","source":"B"}
{"op":"add","id":"C-0026","kind":"question","statement":"On matched G1 development families, does the size-dependent failure boundary reflect tactic execution limits or failure to construct general structural lemmas?","status":"open","evidence":[{"type":"file","ref":"candidates/B.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0002"],"predictions":[],"falsified_by":"Matched development traces fail to support the proposed tactic boundary; the step-function prediction requires a separate derivation.","source":"B"}
{"op":"add","id":"C-0027","kind":"question","statement":"After validating contexts and discharging dependencies, are residual proof obligations easier than their parent theorems at matched total cost?","status":"open","evidence":[{"type":"file","ref":"candidates/A.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0021","C-0022","C-0023"],"predictions":[],"falsified_by":"A powered matched-cost comparison shows valid residual obligations substantially easier; context validation alone cannot decide this.","source":"A"}
{"op":"add","id":"C-0028","kind":"question","statement":"Does the proof generation cap censor useful completions on a specified development population, and what is their fully charged utility under consistent success denominators?","status":"open","evidence":[{"type":"file","ref":"candidates/B.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0002","C-0022"],"predictions":[],"falsified_by":"A powered provenance-checked comparison excludes the prespecified useful completion gain; zero observed closures alone is insufficient.","source":"B"}
{"op":"add","id":"C-0029","kind":"question","statement":"Can provenance or singleton trace information improve held-out answer decisions enough to pay its full cost beyond agreement, conditional on frontier headroom and a nonduplicative estimand?","status":"open","evidence":[{"type":"file","ref":"candidates/A.md"},{"type":"file","ref":"candidates/B.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0017","C-0018","C-0015","C-0016"],"predictions":[],"falsified_by":"Frozen problem-separated evaluation finds no useful decision changes or excludes the prespecified net utility gain; G-0007 remains binding.","source":"both"}
```

```refs-jsonl
{"id":"arXiv:2502.03461","title":"Do Large Language Model Benchmarks Test Reliability?"}
{"id":"arXiv:2511.16842","title":"Fantastic Bugs and Where to Find Them in AI Benchmarks"}
{"id":"arXiv:2505.05758","title":"APOLLO: Automated LLM and Lean Collaboration for Advanced Formal Reasoning"}
{"id":"arXiv:2610.25920","title":"Maestro: Agentic Formal Proof Development by Coordination"}
{"id":"arXiv:2607.28110","title":"BlueprintRepair: Typed Local Edits for Failed Lean Proof Blueprints"}
{"id":"arXiv:2603.02203","title":"Tool Verification for Test-Time Reinforcement Learning"}
{"id":"arXiv:2408.00724","title":"Inference Scaling Laws: An Empirical Analysis of Compute-Optimal Inference for Problem-Solving with Language Models"}
{"id":"arXiv:2606.28661","title":"When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling"}
{"id":"arXiv:2611.06372","title":"Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation"}
{"id":"arXiv:2603.12744","title":"TaoBench: Do Automated Theorem Prover LLMs Generalize Beyond MathLib?"}
{"id":"arXiv:2505.18492","title":"Formally Solving Answer-Construction Problems in Lean"}
{"id":"arXiv:2509.12603","title":"EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"}
```