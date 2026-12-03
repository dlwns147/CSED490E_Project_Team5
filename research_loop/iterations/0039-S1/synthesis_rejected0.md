I merged the two proposals and their blind reviews for the Euler hinted-versus-fresh diagnostic. Both candidates retain matched generation and consistent scoring, but the reviews disagree about whether either proposed experiment is ready to run. The synthesis preserves the useful designs and mathematical identities without treating disputed power assumptions as established or changing scientific claim statuses. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

The shared targets are **C-0085 (unresolved hinted-versus-fresh Euler behavior)**, **C-0088 (execution differences explain the historical hinted contrast)**, and **C-0048 (grading or accounting defects inflate apparent headroom)**. Both candidates place the work in Part A, inference-time answering, with no answer-time verification; correctness audits occur offline. [OBS:candidates/A.md] [OBS:candidates/B.md]

Both identify inconsistent submission requirements: ordinary attempts can receive credit from retained final text without explicit submission, while subsequent Progressive-Hint Prompting (**PHP**) rounds require submission. The discrepancy’s frequency and contribution remain unmeasured in this iteration. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Both retain a fresh comparison with matched checkpoint, sampling, tool limits, scoring, and serving conditions. Branch execution order is randomized, sessions reset, and repeated attempts remain clustered by problem rather than counted as independent population replications. [OBS:candidates/A.md] [OBS:candidates/B.md]

The resulting evidence must include accuracy, charged tokens, and secondary utility
\[
U=100a-0.5K,
\]
where \(a\) is accuracy as a proportion and \(K\) is thousands of charged tokens. Approximate equality of expected branch costs does not establish a complete-policy ranking. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md]

Both retain complete outputs, submission and finish records, truncation, tool traces, log probabilities where available, execution lineage, and failed-request accounting. **E-0049 (the stored Euler acquisition diagnostic)** cannot retrospectively supply missing retry costs or uncensored historical outputs; its withdrawn endpoints remain unavailable for scientific identification. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

## 2. Divergent

### A — Exact reader contribution and its limits

For a retained attempt, let \(L\) denote correctness under a frozen final-text reader, \(Z\) explicit submission, and \(S=ZL\) correctness when submission is required. Candidate A derives
\[
B_{\mathrm{reader}}=E[L-S]=E[(1-Z)L]\geq0.
\]
For a raw comparison scoring hinted attempts strictly and fresh attempts loosely,
\[
\Delta_{\mathrm{common}}-\Delta_{\mathrm{mixed}}
=B_{\mathrm{reader},F}\geq0.
\]
Thus this asymmetry can only disadvantage the hinted branch in that particular raw contrast. It cannot by itself explain a positive hinted advantage. Both reviews preserve this identity. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

At identical trajectory cost, \(U_L-U_S=100(L-S)\). This is a readout-only utility difference, not recovered full-cost utility. Changing a reader can also change subsequent hints, stopping, or fallback, so rescoring retained trajectories does not replay a different complete PHP policy. [OBS:candidates/A.md] [INFER]

The retained implementation safeguards are exact input and dependency freezing, separate reporting of stored-versus-reconstructed grades, explicit unresolved records, and two fixtures: one isolates a correct unsubmitted answer; another demonstrates reader-dependent stopping. A proposes zero generation GPU-hours and a one-CPU-hour execution cap, excluding labeling. Input availability and an executable analysis entry point remain prerequisites. [OBS:candidates/A.md] [OBS:reviews/R1.md]

### A — Rescue and preservation can cancel

Let \(Y_1,Y_H,Y_F\) denote correctness of the first, hinted, and fresh attempts. Define \(p=P(Y_1=1)\), rescue \(r_T=P(Y_T=1\mid Y_1=0)\), and breakage \(b_T=P(Y_T=0\mid Y_1=1)\). Then
\[
E[Y_H-Y_F]=(1-p)(r_H-r_F)+p(b_F-b_H).
\]
A zero mean can conceal opposing rescue and preservation differences. The decomposition survives both reviews; it does not identify an adoption mechanism. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

### B — Matched fresh, first-answer-hinted, and arbitrary-number-hinted arms

Candidate B’s **MATCH-3** design uses 170 Euler problems and stored first attempts from seeds \(\{5,1,2,3\}\), with three newly generated continuations per first attempt:

| Arm | Retained intervention |
|---|---|
| Fresh \(F\) | The original problem prompt. |
| Hinted \(H\) | The existing hint template containing the first answer. |
| Arbitrary-number \(P\) | The same template containing a sampled number. |

The design retains first-attempt strata: submitted-correct, submitted-wrong, and no parsable submitted answer. Reusing stored first attempts saves generation, but conditions conclusions on that stored panel; it does not create fresh first-attempt replications. [OBS:candidates/B.md] [OBS:reviews/R2.md]

The arbitrary-number arm is informative as a comparison with the first answer’s content. It is not a content-free control: \(P-F\) combines the suffix and arbitrary-number content. Review R2 proposes an additional content-free control, but its exact prompt, cost, and precision remain unspecified; that extension is retained as a design option, not silently added to an executable experiment. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

For submission rate \(\sigma_T\) and submitted-answer accuracy \(\kappa_T\),
\[
a_T-a_F=(\sigma_T-\sigma_F)\kappa_F+
\sigma_T(\kappa_T-\kappa_F).
\]
This identity survives review as an accounting decomposition. Conditional accuracy can change because submission changes the selected population, so the terms are not automatically causal mechanisms. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

B also retains the historical accounting identity
\[
H_{\rm hist}-F_{\rm stored}
=(H_{\rm hist}-H_{\rm fresh})
+(H_{\rm fresh}-F_{\rm fresh})
+(F_{\rm fresh}-F_{\rm stored}).
\]
Its scientific interpretation requires identical round-level endpoints, readers, and weights. A complete historical PHP outcome cannot substitute for its first hinted round. Matching the historical hint requires its original first-answer reader; matching prompt inputs still does not make the new execution an exact rerun. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

### B — Targeted label screening

Candidate B’s **GOLD-MODAL** proposal screens problems where at least three stored attempts submit the same normalized non-gold answer, then checks gold answers, statement fidelity, and grading conventions. The retained value is targeted defect discovery, supplemented by reader disagreements and blinded planted defects. Its proposed cap is zero GPU-hours and eight CPU-hours, plus labeling effort. [OBS:candidates/B.md]

A selected modal-wrong set cannot establish an Euler-wide defect bound or a discordant-versus-concordant comparison without an appropriate sampling design. **C-0094 (evaluation errors distort Euler within-pair trace signals)** remains owned by paused thread T03; this synthesis does not independently decide it. [OBS:reviews/R1.md] [OBS:knowledge/claims.jsonl]

The literature supports the retained ideas only at their stated scope:

- [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797), uses previous answers as hints; it does not establish the mechanism of this Euler contrast. [FACT:2304.09797]
- [*Fantastic Bugs and Where to Find Them in AI Benchmarks*, arXiv:2511.16842](https://arxiv.org/abs/2511.16842), supports response-pattern screening followed by expert review, not this proposal’s specific threshold or population bound. [FACT:2511.16842]
- [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260), motivates retaining model-internal confidence traces; its existence does not establish a local baseline win. [FACT:2508.15260]

## 3. Conflicts

These disagreements remain explicit; the synthesis does not settle them by choosing a preferred reviewer.

| Conflict | Cheapest resolving action and cost |
|---|---|
| A ranks the reader replay first. R1 accepts its narrow descriptive value; R2 rejects it as a standalone discriminator of the main hypotheses. | Execute the bounded fixed-panel replay only with its narrow reader endpoint, then assess whether its contribution changes any comparison. A’s proposed cost is zero GPU-hours and at most one CPU-hour; it cannot resolve execution confounding regardless of outcome. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B and R2 regard stored fresh-seed discordance as sufficient for a prospective power calculation. A and R1 require stronger justification. | Have Claude retain an assumption-explicit operating-characteristic calculation covering conditional independence, heterogeneous problem effects, repetition dependence, and historical-to-current variance transport. This requires zero generation GPU-hours; CPU effort is not estimated in the candidates. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] |
| A proposes 40 randomly selected problems with two newly generated first-attempt blocks; B proposes all 170 problems with four stored first attempts. | Compare endpoint-specific precision and actual serving-cost evidence for both designs before choosing. Source and planning review costs zero generation GPU-hours; neither supplied design has demonstrated completion cost. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| B treats the random-number arm as separating hint presence from content; R2 requires a content-free control. | Freeze the exact estimand and prompt comparison first. A fourth arm requires renewed cost and multiplicity calculations; its incremental GPU cost is unknown. [OBS:reviews/R2.md] |
| A retains complete baseline trajectories; B purchases single continuation arms. | Freeze whether the experiment is a branch diagnostic or a policy comparison. Complete PHP, adaptive self-consistency, provenance selection, and tail-confidence selection require explicit stopping, selection, and purchase rules before any superiority claim. Source review costs zero GPU-hours; additional generation cost remains unknown. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

The disputed power formulas are retained with their assumptions. For problem-level paired means \(D_i\),
\[
\mathrm{MDE}_a\approx2.80\,s_D/\sqrt n.
\]
Under B’s stronger model of independent, identically distributed arm outcomes conditional on the problem,
\[
q=2E[p_i(1-p_i)],\qquad
\mathrm{MDE}_a\approx2.80\sqrt{q/(mn)}.
\]
B proposes estimating fresh-pair discordance from six stored seeds using \(2k_i(6-k_i)/30\). This remains a conditional planning calculation, not an agreed launch gate for C-0088’s zero-population-mean hypothesis. Multiplicity and stratum precision require separate treatment. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

| Removed assertion or rule | Review reason |
|---|---|
| Zero mean or exchangeability establishes independent repetitions and transportable historical variance. | R1 identifies a fatal power assumption; R2 also requests weak-null inflation and stratum-specific precision. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Termination alone implies marginal-submitter accuracy \(\kappa_m\leq\kappa_F\). | The bound is unsupported. R1 retains only \(0\leq\kappa_m\leq1\), with \(\Delta a=\kappa_m\Delta\sigma\) requiring a monotone, submission-only model. [OBS:reviews/R1.md] |
| An estimate within ±MDE establishes equivalence, or exceeding MDE is a hypothesis test. | Detectability is not equivalence. Exclusion requires an appropriate interval within a prespecified margin. [OBS:reviews/R1.md] |
| Dropping seeds preserves admission automatically. | Any reduced design must pass precision and budget admission again. [OBS:reviews/R1.md] |
| The historical complete-PHP improvement supplies the plausible raw continuation effect or establishes baseline reordering. | These are different estimands; complete baseline costs and behavior are missing. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Excluding gold-matching placebo numbers preserves a gold-independent control. | The proposed rejection sampling uses gold information. A no-check control must be generated independently of gold, or explicitly labeled a gold-informed diagnostic exception. [OBS:reviews/R1.md] |
| Gold-hint accuracy below 0.85 proves broken instrumentation. | Behavioral responsiveness is not a deterministic instrument check. Prompt delivery and scoring need fixtures; gold-hint behavior is separate and excluded from headline no-check results. [OBS:reviews/R1.md] |
| Zero defects in the selected modal-wrong set gives an Euler-wide \(3/|M|\) defect bound. | Selection and uncertain detection invalidate that population interpretation. [OBS:reviews/R1.md] |
| Pilot patterns automatically refute or promote claims. | Both reviews require descriptive pilot outcomes and later confirmation before status changes. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Zero recorded GPU-hours proves throughput has never been measured elsewhere. | The inspected bundle lacks usable throughput evidence; that is the supported scope. [OBS:reviews/R1.md] |
| A measured adoption share revives the retired adoption mechanism. | **G-0006 (retired adoption-only/closeness explanation)** requires held-out calibration of an adoption-plus-recomputation model; neither candidate supplies it. [OBS:knowledge/graveyard.jsonl] |

The earlier **E-0053 (unaccepted 40-problem calibration proposal)** is not treated as an executable fallback. Its rejection and missing prospective precision contract remain recorded. Neither reviewer reports fabricated citations. [OBS:prev/decision.yaml] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 5. Ranked shortlist

1. **Matched fresh continuation comparison, with admission unresolved.** It has the highest prospective scientific value because it directly compares generation conditions and separates aggregate from first-answer-stratum behavior. B’s 6–12 GPU-hour estimate is speculative; the retained hard ceiling is 16 aggregate GPU-hours. [OBS:candidates/B.md] [SPEC]
2. **Reader replay as a bounded prerequisite.** It preserves A’s exact signed identity and fixtures at zero generation cost, without presenting a reader census as a solution to the broader mechanism question. Its standalone priority remains disputed. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]
3. **Targeted label screening as an offline companion.** It may find concrete defects, but broader distortion claims require representative or appropriately weighted validation and reconciled costs. [OBS:candidates/B.md] [OBS:reviews/R1.md]

### Why the top proposal beats the others

Only matched generation can directly test whether hinted and fresh attempts differ under common execution conditions. Reader replay and selected label screening can expose evaluation problems, but cannot independently separate execution confounding from behavioral differences. This ranking concerns prospective information value, not measured information per GPU-hour or established launch readiness. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

```concept
flowchart LR
  Q[Euler problem] --> F[Fresh reset attempt]
  Q --> H["First-answer hint (changed)"]
  A[Stored first attempt] --> H
  Q --> P["Arbitrary-number hint (changed)"]
  F --> L[Complete traces and costs]
  H --> L
  P --> L
  L --> R[Common readers]
  R --> V[Offline label audit]
  V --> D[Paired and stratified contrasts]
```

## 6. Knowledge updates

No scientific claims are added, promoted, refuted, parked, or killed. No graveyard condition is newly met. The candidate outcome tables become descriptive possibilities: valid nonzero contrasts motivate confirmation; wide intervals mean imprecise; failed input, logging, accounting, or budget requirements mean infeasible. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

No runnable `prereg` block is emitted. The fresh design retains unresolved admission defects, the standalone reader experiment has conflicting reviews about stage relevance, and the label audit lacks the sampling contract needed for its proposed population conclusions. Presenting any of these as an accepted executable registration would conceal the unresolved review findings. No experiment was run or queued. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

The fresh traces could inform the existing shortcut-mode and provenance-censoring threads, but this synthesis does not duplicate their analyses or decide their claims. [OBS:candidates/B.md]

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2511.16842","title":"Fantastic Bugs and Where to Find Them in AI Benchmarks"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

~~~brief
**What changed.** The proposed Euler experiment now separates scoring discrepancies from behavioral contrasts, but its launch readiness remains disputed.

**Question.** Does giving a model its first answer change a second attempt’s accuracy through submission, preservation, or rescue, or does the historical difference reflect execution and evaluation conditions?

**Result.** Retain a matched comparison of fresh, first-answer-hinted, and arbitrary-number-hinted attempts. Include a bounded scoring replay and offline label validation. No experiment or scientific claim update is approved by this synthesis.

**Why we think so.** Both models identify inconsistent submission requirements. Mathematical reasoning shows that this discrepancy disadvantages hinted attempts in the raw comparison, but does not determine the complete policy’s performance. These are source-review findings and reasoning, not a new audited experiment.

**What would prove it wrong.** A validated matched comparison could contradict execution-only explanations; reader reconstruction could show that the scoring discrepancy contributes nothing on the retained panel.

**Disagreements.** The reviews disagree about the reader replay’s priority and whether stored attempts justify the fresh experiment’s statistical power.

**Next.** We do not know yet whether the fresh panel is sufficiently precise within budget. The cheapest check is an assumption-explicit precision calculation and input review, requiring zero generation GPU-hours. The proposed fresh panel has an unverified estimate of 6–12 GPU-hours and a hard ceiling of 16 GPU-hours.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Euler hinted-versus-fresh diagnostic pending admission

Status: Not approved for execution. No experiment is run or queued by this registration.

Targets: C-0085, C-0088, and C-0048. No scientific claim statuses change.

Question: Under matched generation and scoring, do first-answer-hinted and fresh attempts differ in accuracy, and how do rescue, preservation, and submission contribute to the observed contrast?

Retained design: Compare fresh attempts, first-answer-hinted attempts, and arbitrary-number-hinted attempts under matched checkpoint, sampling, tool limits, scoring, and serving conditions. Randomize branch execution order and reset sessions. Generate arbitrary-number hints independently of gold answers. The arbitrary-number arm is not a content-free control.

Panel unresolved: Compare the precision and completion cost of 40 randomly selected problems with two newly generated first-attempt blocks against 170 problems with four stored first attempts from seeds {5,1,2,3}. Stored-first-attempt results are conditional on that panel. Neither design is admitted.

Endpoints: Report accuracy, charged tokens, and secondary utility U = 100a - 0.5K, where a is accuracy as a proportion and K is thousands of charged tokens. Cluster repeated observations by problem. Report submitted-correct, submitted-wrong, and no-parsable-submitted-answer strata, with rescue and breakage contrasts. Submission and conditional-accuracy decompositions are accounting identities, not automatically causal mechanisms.

Reader prerequisite: Freeze inputs, dependencies, and readers; distinguish stored from reconstructed grades and retain unresolved records. Include fixtures for a correct unsubmitted answer and reader-dependent stopping. For loose correctness L, explicit submission Z, and strict correctness S = ZL, retain B_reader = E[L-S] >= 0. This asymmetry disadvantages hinted attempts in a strict-hinted versus loose-fresh raw comparison; it cannot alone explain a positive hinted advantage. Fixed-trajectory rescoring does not reconstruct a complete alternative PHP policy or missing historical costs.

Offline label companion: Retain targeted screening of problems with at least three stored attempts submitting the same normalized non-gold answer, reader disagreements, and blinded planted defects. This selected audit cannot establish an Euler-wide defect bound without an appropriate sampling and detection contract.

Logging: Retain complete outputs, submission and finish records, truncation, tool traces, available log probabilities, execution lineage, and failed-request accounting. E-0049's withdrawn endpoints remain unavailable for scientific identification.

Admission requirements:
- Establish input availability and an executable analysis entry point.
- Freeze the panel, prompts, readers, endpoint weights, and whether the target is a branch diagnostic or a complete-policy comparison.
- Supply an assumption-explicit precision calculation addressing heterogeneous problem effects, repetition dependence, historical-to-current variance transport, multiplicity, and stratum precision.
- Supply credible serving-cost evidence and demonstrate completion within the budget ceiling.
- Reassess precision and budget admission after any design reduction.
- Specify any content-free fourth arm before recalculating cost and multiplicity.
- Reconcile the label audit's sampling contract and costs before making population claims.

Budget: Fresh generation has a hard ceiling of 16 aggregate GPU-hours; the 6–12 GPU-hour estimate is unverified. Proposed reader replay costs zero generation GPU-hours and at most one CPU-hour, excluding labeling. Proposed targeted screening costs zero GPU-hours and at most eight CPU-hours, plus labeling. Planning and input review require zero generation GPU-hours; their CPU cost is unspecified.

Interpretation: Valid nonzero contrasts motivate confirmation. Wide intervals indicate imprecision. MDE is neither a hypothesis-test threshold nor an equivalence margin. Failed input, logging, accounting, or budget requirements indicate infeasibility. Branch comparisons do not establish complete-policy superiority. No result automatically changes claim statuses or revives the retired adoption-only explanation.

Next action: Conduct the assumption-explicit precision calculation and input review. Launch readiness remains unresolved; the prior unaccepted E-0053 proposal is not an executable fallback.
~~~
