The natural-attempt screen is a useful simplification, but I do not pass the proposal as written. Its per-problem restart identities are valid under stated independence assumptions; several conclusions about mechanism, forcing, population efficiency and falsification do not follow from them. These are mathematical and registration defects, not experimental findings, and they can be repaired without reinstating the full fork experiment. [INFER]

1. **Blocking: the proposed restart claim overwrites another thread’s ID.**

   C-0132 already identifies “Late restart beats continuing on Euler” in the shared claim index, whereas the draft adds C-0132 as a proof-generation solution. The run information explicitly starts new claims at C-0133. [OBS:knowledge/INDEX.md] [OBS:PROMPT.md]

   **Counter-proposal:** allocate the five proposed claims consecutively from C-0133 through C-0137, updating every parent, focus, summary and thread reference consistently. Preserve the existing Euler claim unchanged.

2. **Blocking: restart yield does not identify reasoning progress or settle the utility comparison.**

   C-0107 (long thinking wastes tokens) and proposed C-0136 (long thinking carries progress) are presented as competing mechanisms decided by the shape of \(G_i(b)/M_i(b)\), where \(G_i\) is valid-completion probability and \(M_i\) is expected generated tokens. That shape describes the distribution of completion outcomes; it does not identify whether a particular prefix contains useful progress. Route mixtures can produce the same observed distribution. Natural completions also contain no forced-proof outcomes, so they cannot establish the proposed inequality involving forced-proof validity. [INFER]

   The identity
   \[
   \frac{A_i(b,K)}{C_i(b,K)}=\frac{G_i(b)}{M_i(b)}
   \]
   holds within a problem. Population efficiency is instead
   \[
   \frac{\mathbb E_i[N_i(b,K)G_i(b)]}
        {\mathbb E_i[N_i(b,K)M_i(b)]},
   \]
   which generally depends on \(K\). Moreover, a lower valid-proof yield does not by itself imply lower utility: reducing both accuracy and cost can raise \(U\). An increasing yield curve therefore cannot serve as the proposed universal kill criterion for restart policies. [INFER]

   **Counter-proposal:** replace proposed C-0136 with a descriptive hypothesis about the finite-grid yield curve, removing “progress,” the forced-proof prediction, and the claim that it decides restart versus forcing. Keep C-0107’s mechanism interpretation unresolved. Select and compare policies using directly estimated population accuracy, charged tokens and utility; use yield only as a diagnostic.

   The verified paper [*It’s the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories*](https://arxiv.org/html/2609.03436), arXiv:2609.03436, reports matched-budget prefix-versus-restart comparisons. That supports testing such a contrast; it does not establish the draft’s hazard restriction on proof generation. [FACT:arXiv:2609.03436] [INFER]

3. **Blocking: the forcing inequality compares different eligibility states and cannot establish superiority over the long baseline.**

   C-0131 (forcing a proof at 16,000 tokens reduces validity relative to continuation) concerns attempts still **thinking** at the cutoff. RESTART stops every **unfinished** attempt, including attempts already writing their final proof. The draft’s forcing inequality omits that second group, mixes token units in section B, and claims superiority over both restart and a single long attempt from a condition that, at best, compares forcing with one fresh attempt. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

   **Counter-proposal:** retain the policy definition that leaves already-writing attempts unchanged, and compute whole-policy differences directly. For an auxiliary comparison that changes only still-thinking attempts, let \(a_i\) be their probability and \(u^F_i,u^R_i,u^C_i\) their conditional *future* utilities under forcing, restarting and continuing, all using thousands of charged tokens. Then
   \[
   \Delta U_{F-R}=\mathbb E_i[a_i(u^F_i-u^R_i)],
   \qquad
   \Delta U_{F-C}=\mathbb E_i[a_i(u^F_i-u^C_i)].
   \]
   These are separate comparisons. Comparing against ordinary RESTART additionally requires the already-writing contribution. [INFER]

   Keep C-0131 as a deferred policy-effect question. The natural screen can estimate its eligible population, but cannot answer it.

4. **Major: “exact replay” needs a precise policy clock and a valid estimator.**

   Fixed-cap cancellation and fresh restarts are replayable from corresponding natural trajectories if cancellation does not change earlier generation. Medium effort and the smaller model require their own generated arms, as the draft later acknowledges. Actual first-finished parallel execution additionally depends on scheduling, decoding speed and cancellation overhead; token-length replay alone defines a token-synchronous policy, not necessarily the deployed wall-clock policy. [INFER]

   The draft also predicts agreement between ordered-distinct-tuple replay and nonlinear plug-in formulas using empirical \(F_i,G_i,M_i\). Those estimators need not agree in a small sample: plug-ins reuse observations, while distinct tuples do not. Comparing them is not an independent test of the renewal model. [INFER]

   **Counter-proposal:** make ordered-distinct-tuple policy replay primary, with each tuple’s submitted proof and every incurred token accounted for explicitly. Keep the closed forms as population derivations. Define token-synchronous cancellation, ties, abnormal termination and unfinished-proof handling; reserve deployment equivalence for an instrument check.

   The relevant baseline also needs correction. [*Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*](https://arxiv.org/html/2505.17813), arXiv:2505.17813, selects by **thinking completion** and includes a sequential implementation. Whole-proof first completion is an adaptation, not an identical implementation. Measure the thinking-completion baseline with the selected proof’s write-up charged; label whole-proof first completion separately. [FACT:arXiv:2505.17813]

5. **Major: the cascade’s gain condition and cost objective are incomplete.**

   Proposed C-0135 (completion-gated small-to-large proof generation) should retain problem conditioning. Multiplying population-average completion and large-model success rates generally gives the wrong cascade accuracy because difficulty affects both. Its “active-parameter-weighted utility” also lacks a defined conversion coefficient and cannot silently replace the project’s token-based \(U\). [INFER]

   **Counter-proposal:** write the equations per problem. With \(s\) denoting the small model and \(\ell\) the large model, and conditionally independent fresh attempts,
   \[
   \Delta A=\mathbb E_i[G_{s,i}-F_{s,i}G_{\ell,i}],
   \]
   \[
   \Delta C_{\rm tok}
   =\mathbb E_i[M_{s,i}-F_{s,i}M_{\ell,i}],
   \]
   \[
   \Delta C_{\rm active}
   =\mathbb E_i[a_sM_{s,i}-a_\ell F_{s,i}M_{\ell,i}].
   \]
   Report all three and compute the existing \(U\) from token cost. Additional charged overhead belongs in the cost terms. Test accuracy maintenance and cost reduction separately; do not kill a utility hypothesis solely because the smaller model’s conditional accuracy is lower. [INFER]

   [*FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance*](https://arxiv.org/html/2305.05176), arXiv:2305.05176, explicitly uses a learned query-answer reliability scorer. Its acceptance mechanism is therefore verified, not an unresolved recollection; the completion-only gate is the precise distinction here. [FACT:arXiv:2305.05176]

6. **Major: several decision rules confuse absence of evidence with falsification.**

   Proposed C-0134 (medium effort dominates high-effort policies) predicts a confidence interval that “includes or exceeds zero.” Including zero does not establish dominance. Likewise, failure to exceed a matched-cost baseline does not falsify a positive-effect claim unless the interval excludes the prespecified useful effect. A minimum detectable effect below a threshold does not automatically make every inconclusive interval decisive. [OBS:draft.md] [INFER]

   **Counter-proposal:** define positive, excluded and imprecise regions for each actual contrast. For accuracy maintenance, require the whole interval above a prespecified noninferiority margin; for utility improvement, require its lower limit above zero. Treat all remaining intervals according to their bounds, not nominal power alone. Keep pilot outputs descriptive and claim statuses unchanged.

   C-0104 (completion censoring independent of validity) may receive a restricted within-problem association readout, not proof of independence. C-0109 (limited mixedness under unchanged two-attempt sampling) may receive recorded mixedness estimates, but its ceiling must not be extended to changed caps, changed models or larger attempt budgets. The ledger already states those limitations. [OBS:knowledge/claims.jsonl]

7. **Major: the shortlist should prioritize a policy comparison, not promise that one screen decides every mechanism.**

   The draft supplies no graded outcomes from the proposed generator and describes its GPU-hour figures as planning estimates. Consequently, its discrimination table’s repeated “decides” language is premature. [OBS:draft.md]

   **Counter-proposal:** carry forward one restart-versus-measured-baselines pilot, with medium effort included as the simple alternative. Preserve the cascade as a separate candidate and forcing as deferred. At design stage, require the actual implementation, bounded dry run, grader-audit plan, full cost envelope and contrast-specific precision calculation before admission; missing code is not an additional reason to reject this proposal stage.

   Also update the small-model baseline assessment: [*QED-Nano: Teaching a Tiny Model to Prove Hard Theorems*](https://arxiv.org/abs/2604.04898), arXiv:2604.04898, explicitly announces model and pipeline releases. Actual artifact accessibility and a compliant no-check inference configuration still require inspection, but “whether the paper releases weights” is already answered. Inspect those artifacts before finalizing the small-model comparison, without making that inspection a prerequisite for the minimal restart pilot. [FACT:arXiv:2604.04898]

No supported, refuted or killed status transition is justified by this proposal review. [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: The proposed proof-restart claim uses C-0132, which already identifies the Euler late-restart hypothesis in the shared ledger."
    counter_proposal: "Allocate the five new claims from C-0133 through C-0137 and update all references consistently without modifying the existing Euler claim."
  - issue: "Blocking: Completion-yield curves do not identify prefix progress, predict forced-proof validity, or determine population utility; the within-problem cancellation of the attempt-count factor does not extend generally to population yield."
    counter_proposal: "Replace the progress mechanism with a descriptive finite-grid yield hypothesis, leave causal interpretations unresolved, and evaluate restart policies directly on population accuracy, charged tokens and utility."
  - issue: "Blocking: The forcing inequality omits already-writing attempts, mixes cost units, and cannot establish superiority over both restarting and continuing."
    counter_proposal: "Define the thinking and writing eligibility states explicitly, use thousands of tokens throughout, and estimate separate whole-policy forcing-minus-restart and forcing-minus-continuation contrasts."
  - issue: "Major: Exact replay is asserted without a complete clock and failure contract, and nonlinear empirical plug-ins need not equal distinct-tuple replay estimates."
    counter_proposal: "Use ordered-distinct-tuple policy replay as the primary estimator, specify token-synchronous cancellation and failure handling, retain population formulas as derivations, and measure the thinking-completion short-1@k baseline separately from whole-proof first completion."
  - issue: "Major: The cascade equations omit explicit problem conditioning and introduce an undefined active-parameter-weighted utility."
    counter_proposal: "Compute cascade accuracy and costs conditionally on each problem before averaging, retain the existing token-based utility, and report active-parameter cost as a separate frontier coordinate."
  - issue: "Major: Confidence intervals containing zero and failure to beat a baseline are incorrectly used as dominance or falsification criteria."
    counter_proposal: "Define interval-based improvement, exclusion and imprecision regions for each contrast, preserve the restricted scope of censoring and mixedness readouts, and make no pilot claim-status transitions."
  - issue: "Major: The screen is presented as deciding mechanisms before its support and precision are known, while the small-model literature assessment leaves an already-announced release unresolved."
    counter_proposal: "Prioritize one restart policy pilot with measured medium-effort and short-1@k baselines; defer forcing, retain the cascade separately, verify QED-Nano artifacts for the later small-model comparison, and require implementation, dry-run, grading and precision evidence at the design gate."
endorse: []
```