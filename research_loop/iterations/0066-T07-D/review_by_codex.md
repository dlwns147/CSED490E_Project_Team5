I reviewed the proposed proof-policy screen against the previous decision, claim ledger and experiment template. **The draft should not enter the execution queue as written:** it lacks implementation evidence, and several statistical rules could incorrectly reject a useful policy or declare an unsupported success. [OBS:draft.md] [INFER] The underlying comparison remains useful; the counter-proposals below preserve it without requiring a new research direction. [INFER]

**C-0138 — dev-selected restart cutoff for proof generation**

**1. Major: the execution prerequisite has been deferred, not satisfied.** The draft explicitly says that the entry-point script and dry-run artifacts do not exist. Adding a future `preflight` stage does not provide evidence for the present queue-admission review; the previous decision already identified this workflow blockage. [OBS:draft.md] [OBS:prev/decision.yaml]

**Counter-proposal:** retain the main experiment in design status while Claude implements the instrument and completes the separately bounded preparation run. Return for admission with code, a frozen manifest, synthetic-test outputs, actual generation and grading traces, and a measured aggregate GPU-hour projection. This review authorizes no claim change. [INFER]

The replay contract also needs an executable definition: use the same generation request configuration and externally cancel at the policy cutoff, or establish that changing the server cap cannot affect the prefix. Define each logical attempt’s retries and charges explicitly, including errors and cancellation. Recounting token IDs checks logging consistency; it does not establish equivalence between replay and execution. [INFER]

**2. Major: the proposed renewal-model falsifier is invalid.** Let \(F_i(b)\) be the probability of completing a proof by cutoff \(b\), \(G_i(b)\) the probability of completing a valid proof, and \(m_i(b)\) the expected charged cost in thousands of tokens. Under independent fresh attempts,

\[
u_i(b)=100G_i(b)-0.5m_i(b),\qquad
N_i=\sum_{j=0}^{K-1}(1-F_i(b))^j,
\]

\[
\Delta U_i(\mathrm{RESTART}(b,K)-\mathrm{ONE}@b)
=(N_i-1)u_i(b).
\]

The sum representation also handles problems with no completion probability. [INFER]

However, selecting problems with a negative estimate \(\hat u_i\) from three attempts does not establish that their true \(u_i\) is negative. Even under the stated independence model, the held-out gain in that selected group can be positive:

\[
E[(N_i-1)u_i\mid \hat u_i<0]\not\leq 0
\quad\text{in general}.
\]

Consequently, the proposed result would not demonstrate dependence or broken accounting. [INFER]

**Counter-proposal:** remove the sign-class falsification rule. Keep the renewal equations as mathematical justification and synthetic implementation checks; test the solution through held-out policy contrasts. If the three-attempt classifier is retained, describe its result as predictive performance under classification error. Also use consistent token units: the draft’s approximately 8% threshold requires a mean charged cost of 16,000 tokens, not merely a cutoff of 16,000 tokens. [INFER]

**3. Major: admission checks the wrong set of effects.** Admission projects the minimum detectable effect only for restart versus one 48,000-token attempt. Success also requires beating a tuned fixed cap and a matched-cost mixture, while maintaining accuracy. The speculative savings over the long attempt do not establish a plausible gain over those stronger comparators. A fixed variance floor prevents a zero-variance admission but does not supply evidence for those effects. [OBS:draft.md] [INFER]

**Counter-proposal:** use the preparation run to project uncertainty for every contrast required for the primary decision, repeating policy selection within the problem-clustered bootstrap. Report the minimum detectable effect, approximately \(2.80\,SE_{\mathrm{cluster}}\), separately for each utility contrast and the precision of the accuracy non-inferiority contrast. Include grading uncertainty where corrected grades determine the outcome. If the required comparisons cannot resolve plausible effects within budget, redesign the screen rather than admitting it on precision against the weakest comparator alone. [INFER]

**4. Major: the decision rules overlap and overstate what comparisons establish.** A confidence interval entirely above zero but below the useful-effect threshold satisfies both “positive” and “excluded.” Failure to demonstrate superiority over a cap does not establish that capping explains the gain. Likewise, medium effort being non-inferior within the chosen margin does not make budget policies “pointless.” [OBS:draft.md] [INFER]

The same problem affects the additional targets. C-0140 (medium reasoning effort matching high-effort policies) lacks an accuracy-maintenance requirement. C-0141 (the completion-gated small-to-large model cascade) can pass its accuracy-loss tolerance and token-saving criteria while losing utility. Restart’s positive decision also omits the measured short-chain and medium-effort competitors. [OBS:draft.md] [INFER]

**Counter-proposal:**

- Report evidence for \(\Delta U>0\) separately from whether a useful effect of at least 2 utility units remains plausible. A positive but small effect is neither a contradiction nor a refutation of all benefit.
- Treat failure to beat a baseline as unresolved unless an upper confidence bound excludes a prespecified meaningful advantage.
- Select the strongest measured baseline on development problems and compare it with restart on held-out problems. Include the fixed-cap grid, medium effort and short-chain baselines; use the full measured cap frontier for matched-cost comparisons, with explicit handling outside its cost range.
- Require utility improvement as well as the registered accuracy and cost criteria for a cascade success. Report medium-effort accuracy explicitly before interpreting its utility result as an adequate replacement.
- Keep every pilot claim status unchanged, including after an unfavorable result. [INFER]

Retain the distinction between thinking completion and whole-proof completion. The verified paper *[Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning](https://arxiv.org/abs/2505.17813)* defines short-m@k through completion of thinking processes; whole-proof first-finished is a different adaptation. [FACT:arXiv:2505.17813]

**5. Major: the grading gate can pass an unusable grader, and the audit estimator is incomplete.** A grader that rejects every proof passes the planted-invalid-proof test. Claude’s blinded rereading provides useful model-based sensitivity evidence, but it does not establish independent truth. Furthermore, the draft does not specify how the stratified rereading sample produces corrected paired policy estimates and confidence intervals. [OBS:draft.md] [INFER]

**Counter-proposal:** include both valid controls and invalid counterparts with verified, consequential errors, and freeze acceptance criteria for both classes before testing. Use existing human-certified examples compatible with the strict rubric where available; otherwise retain the label “model-graded validity.” Freeze the development-selected policies, then correct their held-out accuracy contrasts using each audited proof’s policy-selection weight and inverse inclusion probability. Propagate audit-sampling uncertainty. An inconclusive audit should produce a grading-sensitive or imprecise result, not an automatic claim of robustness. [INFER]

**C-0107 — long thinking wastes tokens on proof attempts**

Keeping these readouts descriptive is appropriate: the natural screen cannot distinguish wasted reasoning from heterogeneous problem difficulty or solution routes. [OBS:knowledge/claims.jsonl] [INFER]

**Minor fix:** freeze the thinking-token bins, event definition, at-risk denominator and treatment of attempts still thinking at the generation cap. Report binned estimates with problem-clustered uncertainty rather than implying that six attempts identify a detailed hazard curve for each problem. For C-0142 (valid-proof yield peaking at the cap), an interval crossing zero means the location of the maximum remains unresolved. [INFER]

**C-0139 — forcing a proof at a thinking cap**

**6. Major: the proposed forcing ceiling is not an upper bound.** The draft sets the maximum forced-proof utility to \(100\hat G_i(48k)\), using unconditional natural valid-completion probability. Forced generation is a different intervention on attempts still thinking at the cutoff; its conditional success probability is not bounded by natural completion yield. The proposed ceiling can therefore screen out exactly the intervention that rescues naturally unsuccessful attempts. [OBS:draft.md] [INFER]

**Counter-proposal:** retain forcing as untested. With nonnegative future costs, the assumption-free bound is \(u_i^F\leq100\), giving

\[
\Delta U(\mathrm{FORCE}-\mathrm{CONTINUE})
\leq E_i[a_i(100-u_i^C)],
\]

where \(a_i\) is the probability of still thinking at the cutoff and \(u_i^C\) is conditional continuation utility after that cutoff. Use uncertainty in this bound if it informs screening. The draft’s eligibility threshold can prioritize work, but failing that threshold is not evidence against forcing. A useful tighter estimate requires a bounded prefix-fork experiment. [INFER]

```verdict
pass: false
issues:
  - issue: "The proof-policy screen has no implemented entry point or dry-run evidence, and the proposed future preflight does not satisfy present queue admission. [OBS:draft.md]"
    counter_proposal: "Keep the main experiment in design status while Claude completes bounded preparation. Return with code, a frozen manifest, synthetic tests, generation and grading traces, measured aggregate cost, and an executable cancellation and retry-accounting contract. [INFER]"
    severity: major
  - issue: "The renewal-model test incorrectly treats a negative utility estimate from three attempts as proof of negative true utility, so a positive held-out gain can falsely reject independence or accounting. [INFER]"
    counter_proposal: "Remove the sign-class falsifier, retain the renewal equations as theoretical and synthetic implementation checks, and evaluate the solution through held-out policy contrasts. Use consistent token units and distinguish mean charged cost from the cutoff. [INFER]"
    severity: major
  - issue: "The admission calculation covers restart versus one long attempt but does not establish adequate precision for the tuned-cap, matched-cost-mixture and accuracy comparisons required for success. [OBS:draft.md]"
    counter_proposal: "Project uncertainty for every required primary contrast using the complete selection procedure and problem-clustered bootstrap, including grading uncertainty where applicable. Redesign if plausible effects cannot be resolved within budget. [INFER]"
    severity: major
  - issue: "Decision regions overlap, failed superiority is interpreted as explanation or dominance, and the cascade can qualify despite losing utility. The restart success rule also omits stronger measured competitors. [OBS:draft.md] [INFER]"
    counter_proposal: "Separate positive-effect evidence from exclusion of a useful effect, preserve imprecise outcomes, compare against a development-selected strongest measured baseline and the measured cap frontier, require utility improvement for cascade success, and retain accuracy criteria and unchanged pilot claim statuses. [INFER]"
    severity: major
  - issue: "The grader sanity test admits an always-rejecting grader, while model rereading and unspecified audit weighting cannot establish robust paired policy accuracy. [OBS:draft.md] [INFER]"
    counter_proposal: "Test verified valid controls and consequential invalid counterparts under frozen criteria. Treat model rereading as sensitivity evidence, specify selection-weighted inverse-probability corrections for held-out policy contrasts, and propagate audit-sampling uncertainty. [INFER]"
    severity: major
  - issue: "The descriptive long-thinking readouts lack fixed hazard and censoring definitions, and an interval crossing zero does not establish that valid-proof yield peaks at the cap. [OBS:draft.md] [INFER]"
    counter_proposal: "Freeze thinking-token bins, events, at-risk denominators and censoring rules; report problem-clustered descriptive uncertainty and leave the yield maximum unresolved when its contrast is inconclusive. [INFER]"
    severity: minor
  - issue: "The forcing screen incorrectly bounds conditional forced-proof utility by unconditional natural valid-completion yield, which can wrongly eliminate a beneficial intervention. [INFER]"
    counter_proposal: "Keep forcing untested, replace the proposed ceiling with the assumption-free bound E_i[a_i(100-u_i^C)] and its uncertainty, and use a bounded prefix-fork experiment for tighter estimates. Treat eligibility thresholds as prioritization rather than evidence against forcing. [INFER]"
    severity: major
endorse: []
```