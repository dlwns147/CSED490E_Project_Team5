[INFER] Prioritize a computation headroom audit, then a proof execution diagnostic. Keep any new proof generation conditional on a computed power gate. These are S1 diagnostic proposals, not methods or authorized runs; I performed no measurements, labeling, or extraction.

[OBS:knowledge/claims.jsonl] C-0025–C-0029 are open questions, not established mechanisms. [OBS:E-0026] The corrected OR comparison reports positive accuracy change but an inconclusive utility contrast. [OBS:E-0024] Frequent truncation coexists with zero accepted closures; that does not establish that longer generation would help.

### Shared evaluation and power requirements

- [INFER] Claude conducts all extraction, labeling, replay, and experiments. Freeze problem identities, grading rules, provenance, and comparison populations before analysis. Audit sampled disagreements against statements and gold labels before interpreting gains.
- [INFER] Report accuracy and \(U=100\,acc-0.5\,ktok\), charging every generation stage, failed attempt, retry, and diagnostic information acquisition used by an evaluated decision. Report CPU costs separately.
- [INFER] For each paired endpoint, use problem-clustered uncertainty and preregister
  \[
  \mathrm{MDE}\approx 2.80\,s_D/\sqrt n,\qquad
  n_{\rm required}\approx(2.80s_D/\delta)^2.
  \]
  Here \(\delta\) is a justified plausible effect, not a threshold chosen after seeing results. Obtain \(s_D\) from separate stored calibration data where available. Neither quantity has been established for the proposals below, so no prospective GPU run presently passes this gate.
- [INFER] Preserve tokens, available logits, finish reasons, truncation, execution provenance, and failure categories. Missing logits are missing evidence; they do not justify retrospective reconstruction claims.
- [INFER] Distinguish **infeasible**, **falsified**, and **imprecise**. Continuations remain part of their originating problem cluster, and selected failures support only selected-population conclusions.

### 1. Corrected, restricted decision headroom on stored computation trajectories

**Targets.** [INFER] C-0025 first; C-0029 only if headroom survives. Audit the remaining identification issue in C-0024 without assuming that corrected final scores reproduce corrected feedback trajectories.

**Motivation.** [OBS:knowledge/claims.jsonl] C-0018 records incremental predictive information from provenance, whereas C-0031 does not establish corrected PHP utility superiority. [INFER] Better correctness prediction need not change answer selection or pay for obtaining that information.

**Measurement and model.** [INFER] Freeze two distinct action classes:

1. Static selection from an already generated candidate pool, charging the entire pool.
2. Stopping at a stored prefix and selecting an answer already available there, charging all work through that prefix.

[INFER] For problem \(i\), let \(\mathcal A_i\) contain only these supported actions, and define
\[
u_i(a)=100y_i(a)-0.5k_i(a),\qquad
B_i=\max_{a\in\mathcal A_i}u_i(a)-u_i(b_i).
\]
The comparator \(b_i\) must belong to the same feasible class. For any selector \(\pi\) restricted to that class,
\[
\mathbb E[u_i(\pi)-u_i(b_i)]\leq\mathbb E[B_i].
\]
This is a hindsight upper bound, not an implementable policy or a proposed solution.

[INFER] Measure this bound, paired uncertainty, candidate correctness disagreements, and whether provenance distinguishes candidates on the cases contributing headroom. Use problem-separated evaluation for any incremental predictive analysis. Do not count information obtained after a stopping decision as available beforehand.

| Competing explanation | Quantitative prediction |
|---|---|
| [SPEC] The candidate/action class has no practically useful headroom. | [INFER] The upper confidence limit for mean \(B_i\) lies below the preregistered useful gain \(\delta_U\). |
| [SPEC] Headroom exists, but provenance is redundant with agreement. | [INFER] Mean \(B_i\) can exceed \(\delta_U\), while \(P(Y\mid M,Z)=P(Y\mid M)\); the population incremental proper-score gain from provenance \(Z\) is zero. |
| [SPEC] Provenance supplies decision-relevant information. | [INFER] Conditional correctness differs with \(Z\) among competing candidates. This is necessary evidence for C-0029, but still insufficient to establish a net utility gain. |

**Smallest setup.** [INFER] Start with corrected E-0026 OR trajectories and stored Euler rows underlying E-0018. Extend the same audit to the other computation families wherever compatible candidate pools, costs, and validated evaluation exist. Mark absent coverage explicitly. A changed hint, prompt, or stopping rule requiring an unobserved response is outside the replay support.

**Known-answer check.** [INFER] Use synthetic stored pools with identical answers, a unique correct candidate, and a known prefix cost. Verify the oracle bound and confirm that future provenance cannot enter a prefix decision.

**Cost.** [INFER] Estimated GPU use: **0 GPU-h**; CPU analysis only. Claude must estimate CPU time from the available row inventory.

**Ledger and next stage.** [INFER] An upper bound below \(\delta_U\) closes C-0025 only for the frozen action class and population. Positive headroom keeps C-0025 open and permits C-0029 investigation; it does not support a solution claim. Wide intervals mean imprecision. Proceed to S2 only for a surviving, sufficiently detectable gap. G-0007 remains binding: this audit does not revive P-PHP.

### 2. Separate proof execution limits from missing structural reasoning

**Targets.** [INFER] C-0026, with a dependency-validity screen informing the feasibility of C-0027.

**Motivation.** [OBS:E-0002] Stored development results report size-dependent G1 failures alongside recursion-depth and tactic failures. [OBS:E-0023] Revised annotations distinguish standalone falsity from contextual entailment. [INFER] Neither record alone identifies an execution bottleneck or demonstrates that residual obligations are easier.

**Measurement and model.** [INFER] Replay unchanged, complete G1 development proof artifacts under a frozen ladder of Lean execution budgets. Do not regenerate proofs, change tactics, or introduce lemmas. Separately record recursion-depth limits, heartbeat exhaustion, wall-time limits, elaboration errors, and logical failures.

[INFER] Let \(V_i\) indicate that artifact \(i\) is valid under the fixed checker semantics and let \(h_i\) be its required execution resource:
\[
Y_i(H)=V_i\,\mathbf1\{h_i\leq H\}.
\]
For a matched enumerative artifact family, the testable resource model
\[
h(N)=aN^p
\]
predicts a success boundary \(N^*(H)=(H/a)^{1/p}\). Thus changing the budget by factor \(r\) moves that boundary by \(r^{1/p}\). Fit and test this model on separate development instances; do not assume every tactic obeys it.

| Competing explanation | Quantitative prediction |
|---|---|
| [SPEC] Complete proofs are blocked by execution resources. | [INFER] Some unchanged artifacts switch from rejection to acceptance as the relevant resource limit increases; matched boundary movement follows the registered resource model. |
| [SPEC] The model fails to construct needed structural reasoning. | [INFER] Invalid artifacts have \(V_i=0\), so increasing execution resources produces zero recoveries for those artifacts. |
| [SPEC] Both mechanisms occur. | [INFER] Recoveries are restricted to resource-failure strata; the single-mechanism boundary model fails held-out calibration. |

**Smallest setup.** [INFER] Use stored, complete G1 **development** proofs across matched size tiers. Exclude truncated/no-body outputs from the primary execution estimand and report them separately. For C-0027, Claude checks existing obligation contexts and dependency discharge; unresolved cases remain unknown. No hole-filling run is included.

**Known-answer check.** [INFER] Include a kernel-valid proof deliberately constrained by a resource limit and a type-invalid artifact. Increasing the relevant limit should recover the former and never validate the latter. Keep checker acceptance rules fixed.

**Cost.** [INFER] Estimated GPU use: **0 GPU-h**; bounded Slurm CPU replay. Freeze CPU and memory ceilings before execution.

**Ledger and next stage.** [INFER] Recovered unchanged proofs support an execution component of C-0026. No recovery with sufficiently tight bounds rejects that component only within the tested artifact class and resource range; it does not prove structural reasoning is the cause. Missing complete artifacts make this diagnostic infeasible. C-0027 remains open unless a separate powered difficulty comparison becomes eligible. G-0010 is not revived by truth screening alone. A supported execution boundary advances to S2.

### 3. Conditional cap-censoring diagnostic for whole-proof generation

**Target.** [INFER] C-0028.

**Motivation.** [OBS:E-0024] The recorded whole-proof arm contains many capped attempts and no accepted closures on the selected panel. [INFER] This supports inspecting censoring, not treating truncation as evidence of recoverable proofs.

**Measurement and model.** [INFER] First use stored traces to establish exact continuation support, cost completeness, and population eligibility. Only after the power gate passes, compare the original whole-proof budget with a larger cap on the same development problems, maintaining all other settings.

[INFER] Let \(T_i\) be the token position of the first checker-accepted completion under the frozen sampling protocol; \(T_i=\infty\) if none occurs. For caps \(L<L'\),
\[
\Delta acc=P(L<T_i\leq L'),\qquad
\Delta U=100P(L<T_i\leq L')-0.5\,\mathbb E[\Delta ktok].
\]
Positive utility therefore requires
\[
P(L<T_i\leq L')>0.005\,\mathbb E[\Delta ktok].
\]

| Competing explanation | Quantitative prediction |
|---|---|
| [SPEC] The cap censors economically useful completions. | [INFER] Post-cap acceptance probability exceeds the derived break-even threshold, yielding \(\Delta U>0\). |
| [SPEC] The cap censors valid but expensive completions. | [INFER] \(\Delta acc>0\), but \(\Delta U\leq0\). |
| [SPEC] Continuation mainly extends unsuccessful reasoning. | [INFER] Post-cap acceptance is below the useful-effect threshold; positive added token cost makes utility nonpositive. |

**Smallest setup.** [INFER] Begin with stored whole-proof development traces. Use exact continuation only if tokenization, model configuration, and session provenance support it; otherwise require a fresh paired design. Report utility over the complete predefined population, with capped-attempt results as a secondary conditional endpoint. Do not pool G1 and G2 to conceal different effects.

**Known-answer check.** [INFER] Truncate a stored accepted proof before its completion, then restore its exact recorded suffix and verify acceptance. This checks continuation plumbing and accounting, not the model’s ability to generate the suffix.

**Cost.** [INFER] Stored-trace preflight: **0 GPU-h**. Prospective GPU cost is **unknown** until throughput, \(s_D\), and plausible effect are available. Require a documented estimate within the **16 GPU-h** cap and a passing MDE gate; otherwise redesign without launching.

**Ledger and next stage.** [INFER] Positive accuracy without positive utility supports censoring but not useful headroom. A sufficiently precise exclusion of the useful effect narrows C-0028; a wide interval leaves it imprecise. Unsupported continuation provenance makes the continuation design infeasible. Only a supported, useful effect advances to S2. This whole-proof diagnostic does not revive NUMHINT or satisfy G-0011 automatically.

### Why the top proposal beats the others

[INFER] Proposal 1 can eliminate an entire restricted class of computation decisions before additional generation and directly tests whether the recorded provenance signal has any decision value. Proposal 2 is also GPU-free but identifies mechanisms only within existing complete proof artifacts. Proposal 3 offers a direct censoring test, but its power and generation cost remain unknown.

[INFER] Because the first two proposals use zero GPU-hours, their ranking is a qualitative comparison of expected information and total effort, not a numerical information-per-GPU-hour ratio. No claim status should change until Claude produces the registered evidence and it is audited.