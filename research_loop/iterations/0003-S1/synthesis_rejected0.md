# Phase C synthesis — iteration 3, S1

**Remain in S1.** Both reviews reject B’s original derangement control; neither candidate supplies a complete, executable power and inference specification. Preserve the accepted design components and the unresolved alternatives below. No measurements, labels, experiments, or file changes were made in this synthesis. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

- **Computation diagnostics rank first:** use stored trajectories to distinguish available hindsight headroom from utility obtainable by the existing free-signal probe. Freeze each family, population, and action class separately; do not tune \(K\) across \(S_2,S_3,P_2,P_3\). Independent attempts and PHP continuations remain separate populations. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Headroom and signal value answer different questions.** A correctness oracle measures the value of unavailable correctness information. Its headroom alone does not establish that recorded signals can exploit it. Combined stopping-and-selection utility does not identify the source of information. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]
- **Evaluation and accounting precede interpretation.** Audit specifications, gold labels, and grading; charge every generated stage, judge, retry, and discarded attempt. Report accuracy and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\). Missing costs prevent utility conclusions. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Uncertainty must follow the complete procedure.** Cluster by problem, retain dependent attempts together, and repeat fitting and configuration selection within bootstrap resampling. The existing useful-effect target is \(2.0\) U; underpowered cells cannot decide claims. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Proof diagnostics rank second:** replay unchanged, complete G1 development artifacts under increased execution limits. Exclude generation-truncated artifacts and retain positive and negative controls. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **OR reader diagnostics rank third:** inspect stored decision paths first. An A/A rerun measures repeat variability, not the old-reader/new-reader intervention. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **No graveyard revival or method claim.** These are diagnostics. Continuation seeds and selected subsets do not justify population replication claims. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:knowledge/graveyard.jsonl]

Agreement establishes the contents of this merge, not scientific support. [INFER]

## 2. Divergent

### A — retained with review qualifications

**Selection-aware comparator inference.** For every supported, prespecified comparator \(b\), retain

\[
H_b=E[O_i^c-u_i(b)],\qquad
G_b=E[u_i(\hat\pi^c)-u_i(b)],
\]
\[
H_*=\min_bH_b,\qquad G_*=\min_bG_b,\qquad G_*\le H_*.
\]

Simultaneous intervals \([L_b,U_b]\) imply a minimum-contrast interval \([\min_bL_b,\min_bU_b]\). This avoids treating the evaluation-selected comparator as fixed. The simultaneous construction and multiplicity scope still require specification. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

**Matched-cost static selection contrast.**

\[
W=E[u(\hat\pi_{\text{candidate signals}})
      -u(\hat\pi_{\text{agreement control}})].
\]

Retain \(W\) as an operational ablation on identical bought attempts. Freeze control features, model capacity, tuning, selector, and tie-breaking before execution. It does not identify a unique causal mechanism; \(W=0\) with positive prefix gain does not prove difficulty-only information. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Evaluation sensitivity.** A defect rate below the old threshold does not protect a \(2\)-U conclusion. Unresolved grading errors require sensitivity bounds, including errors outside the audited disagreement sample. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Proof non-recovery has three interpretations:** invalid artifact, valid artifact beyond the ladder, or otherwise unresolved execution. Retain memory as a separate resource coordinate. Non-recovery alone does not establish a missing structural lemma. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**OR divergence means action divergence.** Reader strings can differ without changing hints, stopping, or answer selection. Partial-identification bounds require verified cost limits and a coupling argument covering the complete protocol. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B — retained with review qualifications

**Prioritize the unresolved prefix-information question.** B and R2 argue that existing selection results reduce the novelty of another static-selection measurement and that Euler prefix headroom is likely substantial. Retain this prioritization argument, but not the claim that C-0033 is already falsified. R2’s corrected headroom approximations remain planning inferences, not audited contrasts. [OBS:candidates/B.md] [OBS:reviews/R2.md]

**Out-of-tuple donor repair remains a candidate diagnostic.** R2 proposes drawing donor signals only from attempts outside the evaluated tuple, requiring \(m\ge K+1\). Retain this proposal for validation, including its loss of coverage when only two attempts exist. Its interpretation remains unresolved: agreement, donor dependence, prefix availability, costs, and the full signal distribution must be specified. Do not call the remainder “pure difficulty value.” [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Synthetic calibration with numerical tolerances.** Retain B’s proposed targets: bias at most \(0.3\) U, coverage in \([0.90,0.985]\), and false-positive frequency at most \(7\%\), using the proposed 200 synthetic datasets and large fresh evaluation samples. These are design constants, not results. Repair the purported prior-only world, whose token feature currently depends on correctness. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [SPEC]

**Accounting replay and targeted grading audit.** Retain exact reproduction of utilities from matching rows and the audit emphasis on one-right pairs. These supplement, rather than replace, broader evaluation sensitivity. Do not mix CONF-MEAN and CONF-TAIL or different MathConstruct recipes. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Error unmasking in Lean.** After increasing a limit, record whether the next outcome is acceptance, another resource failure, or a non-resource error. Retain the proposed positive `rfl` control, incorrect-count \(c+1\) negative control, and replay of previously accepted development proofs. Calibrate resource scaling separately by proof route, or restrict the prediction to the calibrated route. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Conditional prospective reader comparison.** Retain B’s proposed old-reader/new-reader continuation from the first action divergence, after checking protocol equivalence and repeat variability. This could estimate an intervention effect on the selected divergent set; stored replay alone cannot. Its trigger and power calculation need repair before generation. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 3. Conflicts

The following disagreements remain unresolved. Costs are planning estimates, not measurements. [SPEC]

| Conflict | Positions retained | Cheapest resolving action | Cost |
|---|---|---|---|
| Is prefix headroom already sufficiently established? | A retains formal \(H\); B would demote it. R1 rejects the aggregate inference; R2 expects substantial Euler headroom but possible MathConstruct imprecision. | Claude reconstructs fully costed, paired \(H_b\) on matching populations, including \(E[t_2\mathbf1\{Y_1=0,Y_2=1\}]\), and comparator-aware uncertainty. | 0 GPU-h; within computation preflight allowance. |
| What identifies attempt-level information in \(P_2\)? | A retains a limited static ablation. B proposes donor replacement; R2 endorses an out-of-tuple repair, while R1’s dependence and availability objections require further validation. | Specify donor joint law, available information, agreement handling, and costs; test exact toy cases and synthetic populations before real-data interpretation. | 0 GPU-h; CPU cost must fit the synthetic-study inventory. |
| Named versus strongest comparator | B fixes named recipes; A targets the strongest supported comparator using simultaneous bounds. | Freeze both estimands explicitly and validate simultaneous coverage and power. A named-baseline result must remain named-baseline only. | 0 GPU-h; included in inference calibration. |
| What is already known about selection? | R2 regards much of static \(W\) as covered by earlier one-right-pair results; A retains an operational matched-control contrast. | Map earlier populations, costs, controls, and endpoints to the proposed \(W\); retain only the unresolved contrast. | Read-only reconciliation, followed by Claude replay if needed; 0 GPU-h. |
| Repair E-0027 or supersede it? | A requests repair; B requests E-0028 and claims replacement is mandatory. Both reviews reject that necessity claim. | Check execution provenance and preserve the old document and hash; record an amendment or explicit supersession before any new lock. | Read-only provenance check; 0 GPU-h. |
| Proof CPU budget | A proposes an initial 8 CPU-h ceiling; B proposes up to 150 Slurm CPU-h for the larger ladder. | Inventory eligible complete artifacts and exact ladder checks; distinguish a pilot from the full ladder and compute the capped schedule. | 0 GPU-h; scheduling estimate before replay. |
| OR bounds versus intervention | A stops at identification bounds; B proposes a subsequent paired continuation. | Establish action divergence and valid cost bounds first. If uncertainty remains consequential, compute problem-clustered intervention power and register the continuation. | Stage 0: approximately 1 CPU-h, 0 GPU-h. B’s later ceiling: 2 GPU-h, conditional on power. |
| Stage following informative diagnostics | A returns to S2; B sometimes advances directly to S3 or S5. | Check whether the required observation-and-gap cross-review is complete for the new estimand before advancing. | Read-only process check; 0 GPU-h. |

[OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

| Item | Review reason |
|---|---|
| B’s original in-tuple derangement, universal random-selection null, and associated real-data sanity test | **Fatal design flaw, both reviews:** swapped signals retain information about other candidates and can leak future information into prefix decisions. |
| B’s declaration that C-0033 is essentially falsified | **Unsupported inference:** mixed populations, unconditional cost approximation, and an invalid variance bound. |
| B’s \(3/m\) bound on valid artifacts | **Fatal inference in R1:** finite-ladder recovery is not validity; repeated attempts are not independent population units. |
| A’s characterization of C-0034/C-0035 rules as “overlapping” | **Incorrect description, both reviews:** the cited case is imprecise; report intervals without that claim. |
| OR PL-3 as an \(S_2\) comparator | **Class mismatch:** retain only supported same-\(K\) comparisons. |
| Treating the donor remainder as pure between-problem information | **Identification failure:** answer aggregation and joint dependence can retain selection information. |
| B’s correctness-dependent token construction as a prior-only null | **Invalid control:** token length is itself an input signal. |
| “CI covers zero” as evidence that reader correction is score-only | **Invalid inference:** a trajectory change can have zero or imprecisely estimated utility effect. |
| Treating \(|D|r\) continuations as independent problems | **Power error:** shared problems and prefixes require clustered uncertainty. |
| B’s mandatory-new-ID interpretation of the existing lock | **Unsupported process claim:** preserve history; the prior decision explicitly requests repair and re-locking. |
| Using a below-threshold grading-defect rate as sufficient validation | **Insufficient protection:** remaining label uncertainty can dominate the useful effect. |
| Treating literature about allocation priors as establishing B’s signal conditional-independence null | **Unsupported attribution.** No paper is newly cited or entered into references in this synthesis. |
| Direct promotion of diagnostic gains into a method claim | **Scope/process mismatch:** observation-and-gap review and a prospective, powered method comparison remain necessary. |

[OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:prev/decision.yaml]

Neither review suspects fabrication. No graveyard item is newly killed or revived. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Stored computation headroom and information-value diagnostic — repair before execution.** Retain \(H_*,G_*\), A’s qualified static \(W\), and B’s donor repair as a validation-dependent branch. This covers the largest set of focus claims; emphasize unresolved prefix information rather than claiming novelty for known static selection results. Estimated cost: 0 GPU-h; A proposes 8 CPU-h, B 10 CPU-h. The larger allowance is not adopted automatically. [OBS:candidates/A.md] [OBS:candidates/B.md] [SPEC]
2. **G1 unchanged-artifact resource ladder with error unmasking.** Targets C-0026/C-0036/C-0037. Under \(Y_i(\mathbf H)=V_i\mathbf1\{\mathbf h_i\le\mathbf H\}\), recovery identifies a local resource limitation; non-recovery leaves invalidity versus beyond-ladder validity unresolved. Route-matched \(h_q(N)=a_qN^{p_q}\) predicts a boundary multiplier \(r^{1/p_q}\) when only coordinate \(q\) binds. Positive and negative Lean controls are mandatory. Informative results return to gap analysis; population claims need clustered power. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md] [INFER]
3. **OR action-divergence audit, with a separately gated continuation comparison.** Targets C-0024 and incomplete costs in C-0031. Under \(s_{r+1}=F(s_r,\mathrm{reader}(z_r),\xi_r)\), common randomness and otherwise identical transitions imply identical paths until first action divergence. Test this with deterministic examples where reader disagreement does and does not change an action. Missing paths or cost caps mean infeasibility; a wide bound means unresolved identification. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Why the top proposal beats the others.** Both candidates rank it first because it addresses computation opportunity and usable information across families without new generation. Its priority remains conditional on resolving identification and power; agreement does not make the current draft executable. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Parking lot:** retain B’s C-0028 development-only cap-censoring preflight; it is not part of this iteration’s top experiment. [OBS:candidates/B.md]

## 6. Knowledge updates

These are design corrections and retained questions, not empirical support or refutation. B’s two proposed mechanism hypotheses are preserved as parked pending a valid diagnostic. [INFER]

```claims-jsonl
{"op":"update","id":"C-0024","status":"open","notes":"Define divergence by reader-induced actions, not extracted strings. Off-divergence trajectory equality requires the reader to be the sole protocol difference and a justified common-randomness coupling. On-divergence outcomes remain unidentified from stored paths; utility bounds require verified total and prefix costs. An A/A rerun estimates repeat variability and does not identify the reader intervention. Retain a separately registered, problem-clustered old/new-reader continuation comparison as a conditional follow-up.","source":"both"}
{"op":"update","id":"C-0025","status":"open","notes":"Retain fully costed headroom per frozen family, population and K. Mixed aggregate summaries do not resolve C-0033. Compare against prespecified supported same-class comparators with selection-aware simultaneous uncertainty; named-comparator contrasts remain distinct estimands.","source":"both"}
{"op":"update","id":"C-0029","status":"open","notes":"Retain A's matched-cost static signal-versus-agreement ablation as an operational contrast and B's out-of-tuple donor proposal as an unresolved diagnostic repair. Neither total prefix gain nor static W alone identifies difficulty versus attempt-level information. Existing selection results must be reconciled before claiming a new observation; G-0007 remains binding.","source":"both"}
{"op":"update","id":"C-0033","status":"hypothesized","notes":"No falsification from iteration-3 aggregate headroom estimates. Require same-population costs and comparator-aware confidence bounds for H_star. Underpowered cells cannot decide this claim.","source":"both"}
{"op":"update","id":"C-0034","status":"hypothesized","notes":"Restriction remains the frozen diagnostic probe family. Retain H_star and G_star with fitting and selection inside uncertainty. Complete simultaneous inference and contrast-specific power before execution; diagnostic-only cells supply no claim decision.","source":"both"}
{"op":"update","id":"C-0035","status":"hypothesized","notes":"The existing cross-family utility criterion is insufficient by itself to establish the within-problem mechanism. Static W is an operational selection ablation only. Original in-tuple derangement is invalid; the out-of-tuple repair requires validation of joint dependence, agreement, prefix availability and cost accounting before mechanism attribution.","source":"both"}
{"op":"update","id":"C-0036","status":"hypothesized","notes":"Separate local unchanged-artifact recovery from route-specific scaling. Calibrate resource coordinates on matching routes. Zero recovery can contradict a frozen within-ladder recovery prediction but cannot establish that no valid artifact exists beyond the ladder. Population recovery claims require appropriate clustered uncertainty.","source":"both"}
{"op":"update","id":"C-0037","status":"hypothesized","notes":"Keep invalidity and a missing general lemma as distinct unresolved components. An unchanged-artifact recovery contradicts invalidity locally; finite-ladder non-recovery establishes neither invalidity nor a particular missing lemma. Retain error unmasking and exclude generation-truncated artifacts from the execution test.","source":"both"}
{"op":"add","id":"C-0038","kind":"hypothesis","statement":"In a specified independent-attempt population, the audited attempt-signal vector is conditionally independent of attempt correctness given latent problem difficulty.","status":"parked","evidence":[],"parents":["C-0025","C-0029"],"predictions":["Under a fully specified conditional-iid model and a validated replacement construction preserving the relevant non-target joint law, the expected original-minus-replacement diagnostic contrast is zero."],"falsified_by":"A validated, powered diagnostic rejects its derived null; the original in-tuple derangement is not a valid test.","source":"B","notes":"Retains B's prior-only hypothesis without its unsupported literature attribution. Out-of-tuple donors are R2's proposed repair, not an established identification result. Agreement, token-cost dependence and prefix information must be resolved."}
{"op":"add","id":"C-0039","kind":"hypothesis","statement":"Attempt-specific trace information beyond problem difficulty converts into useful P2 utility in a specified population.","status":"parked","evidence":[],"parents":["C-0025","C-0029"],"predictions":["B's proposed useful-conversion criterion is a validated original-minus-control contrast with lower 95% limit above zero and point estimate at least 2.0 U."],"falsified_by":"After identification and power validation, an upper 95% limit below 2.0 U excludes useful conversion for the tested probe and population only.","source":"B","notes":"Preserved pending repair of the control; original derangement contrasts cannot test this hypothesis. Information existence and useful decision value remain separate."}
```

~~~prereg
# Preregistration — E-0027 revision draft: same-class headroom and operational signal value

- Type: diagnostic
- Target claims: C-0025, C-0029, C-0033, C-0034, C-0035; parked mechanism questions C-0038/C-0039.
- Question (one sentence): On correctly evaluated, fully costed stored populations, how much same-class utility headroom remains, and how much does the frozen probe convert into held-out utility?
- Registration state: NOT READY FOR EXECUTION. Preserve the existing preregistration and hash. Record execution provenance and an auditable amendment or supersession before locking this revision. [OBS:prev/decision.yaml] [OBS:reviews/R1.md]
- Ownership: Claude implements, labels and measures; Codex reviews existing artifacts and outputs read-only. [OBS:PROMPT.md]

## Hypotheses under test & predictions

| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Insufficient headroom, C-0033 | H_star < 2 U; operational exclusion requires UCL95(H_star) < 2 | LCL95(H_star) > 2 contradicts the small-headroom prediction |
| Frozen probe fails to convert useful headroom, C-0034 | LCL95(H_star) > 2 and UCL95(G_star) < 2 | Existing candidate-route criterion: LCL95(G_star) > 0 and point estimate >= 2 |
| Within-problem useful information, C-0035 | Cross-family operational utility criterion plus a validated information diagnostic | Utility exclusion is scoped to the tested probe; mechanism cannot be decided by G alone |
| Static candidate signals add selection value | W > 0 under the frozen matched-cost control | A sufficiently precise exclusion rejects the prespecified operational effect, not all possible signals |
| Prior-only / attempt-level mechanism, C-0038/C-0039 | Conditional predictions retained in the ledger | Not tested until the donor-control repair passes separate validation |

The C-0034 candidate-route criterion does not establish that the true gain exceeds 2 U. Other interval configurations remain imprecise. [OBS:reviews/R1.md]

## Design

- Manipulated variable: replayed decision rule on frozen stored trajectories.
- Controlled variables: problem population, model and generation settings, readers, graders, seed provenance, attempt orderings, feature availability, cost accounting and fixed K.
- Classes:
  - S_K, K fixed at 2 or 3: buy all K attempts, then select; charge all generation and selector costs.
  - P_K, K fixed at 2 or 3: stop or continue using bought-prefix information only; charge every purchased stage.
  - PHP chains remain a separate dependent population and do not enter independent-attempt donor tests.
- Hindsight model:
  u_i(a) = 100*y_i(a) - 0.5*t_i(a).
  O_i^c is the maximum utility over the frozen feasible answer/prefix actions, with unavoidable generation costs.
  A free hindsight oracle may upper-bound paid selectors but is not a deployable comparator.
- Strongest simple baseline:
  Freeze all supported same-class comparator recipes from the existing registration before evaluation. For Euler retain supported plurality, confidence and judge selectors in their matching static classes, and ONE/PROV2/RAND2 in eligible prefix classes. For MathConstruct retain supported static judges and OWN-EF-GJ prefix comparisons. For MathConstraint retain PL-2 and supported GJ-7536 prefix comparisons. OR uses PL-K only at matching K and separates independent policies from PHP.
  Exact support, recipe, seed and token manifests are required; no unsupported recipe substitution.
- Model / data:
  Stored computation rows for Euler, OR, MathConstruct, MathConstraint, corrected OEIS and AIME.
  Unknown or unavailable populations are reported as no coverage.
  Missing failed-attempt or judge costs block utility inference.
- Seeds:
  Inventory same-setting independent attempts and preserve problem clustering.
  Target at least three independent seeds where available; explicitly record existing two-seed coverage limitations.
  Average over prespecified eligible orderings without counting orderings as independent problems.
  Out-of-tuple donor tests require m >= K+1 and remain disabled pending validation.
- Frozen probe:
  Retain the existing logistic correctness model, standardization on training problems, L2 C=1, available provenance/log-token/finish/agreement features, and separately covered confidence features.
  Retain noisy-OR or plurality selectors and the registered prefix threshold grid.
  Fix K within each cell.
  Retain five problem-separated hash folds and training-only configuration choice.
  Repeat fitting and configuration selection inside every uncertainty replicate.
- Static W control:
  Identical bought attempts and generation costs.
  Before execution, freeze the agreement-control feature list, fitting procedure, selector, tuning budget and tie-breaking. This specification is currently incomplete.
- Evaluation first:
  Retain disagreement and one-right-pair audits, including B's proposed Euler/MathConstruct/MathConstraint emphasis and the existing OR audit.
  Claude performs labels; Codex reviews them.
  Propagate unresolved labels into sensitivity bounds. Passing the former 25% defect screen is not sufficient validation.
- Known-answer / sanity test:
  1. No correct candidate: selection cannot increase accuracy.
  2. Perfectly revealing feature: explicit oracle selection reaches analytically specified headroom.
  3. Candidate-common feature in a symmetric construction: no candidate-identifying advantage.
  4. Altering future-only information cannot change an earlier prefix decision.
  5. Accounting replay reproduces utilities from exactly matching stored rows and recipes.
  6. Retain B's synthetic-study tolerance targets: bias <= 0.3 U; coverage in [0.90, 0.985]; false-positive frequency <= 7%.
     Repair the prior-only data-generating model before use; correctness-dependent token features violate its stated null.
     Validate the learned procedure separately from the explicit oracle.
  7. Original in-tuple derangement and its real-data random-selection null are prohibited.

Design elements above merge the candidates and review corrections; unresolved specifications are blockers, not implementation discretion. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## Metrics

- Primary:
  H_b = E[O_i^c - u_i(b)] and H_star = min_b H_b.
  G_b = E[u_i(pi_hat) - u_i(b)] and G_star = min_b G_b.
- Secondary:
  Static W; accuracy; total and stagewise tokens; available logits/log probabilities; finish reasons; truncation; execution provenance; tool use; failure kinds.
  Report log-loss and within-pair summaries descriptively.
- Comparator inference:
  Use simultaneous comparator intervals and transform their minima.
  The exact simultaneous procedure and coverage scope across families, classes and endpoints must be specified and validated before execution.
  Retain 10,000 headroom resamples and 2,000 refitted probe resamples as the existing proposed counts; adequacy remains subject to calibration.
- Power:
  Claude supplies contrast-specific s_D, problem-cluster bootstrap SE and design effect before inferential execution.
  Report MDE ≈ 2.80*s_D/sqrt(n), together with 2.80*SE_boot where clustering/refitting changes uncertainty.
  Assess the simultaneous-inference power penalty explicitly.
  B's proposed Euler MDE ranges of 1–2 U and confidence-subset ranges of 2–4 U are speculative planning ranges, not passed gates.
  No computed contrast-specific MDE is supplied in this synthesis.
  If MDE exceeds the plausible prespecified effect, redesign; do not proceed with that inferential cell.
  Already inspected or calibration-only underpowered results cannot decide claims.
  A separate prespecified detectable effect is still required for W.

[OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Design, simulation, evaluation or power specification incomplete | Not executable | None | S1 |
| Powered UCL95(H_star) < 2 | Useful headroom excluded for this class and population | Scoped evidence for C-0033, subject to audit | S2 |
| Powered LCL95(H_star) > 2 and UCL95(G_star) < 2 | Frozen probe does not convert useful headroom | Scoped evidence for C-0034, subject to audit | S2 |
| Powered LCL95(G_star) > 0 and estimate >= 2 on at least two families | Operational candidate route | No method support and no automatic within-problem mechanism update | S2 gap review before later stages |
| Positive validated static W | Operational static-selection value | Record scoped observation after audit | S2 |
| Missing costs, unsupported comparators, failed known-answer checks | Infeasible as designed for the affected cell | None | S1 repair |
| CI too wide to classify | Imprecise | None | S1 redesign or S2 with uncertainty explicit |
| Donor repair not validated | Mechanism unidentified | C-0038/C-0039 remain parked | S1 |

No result in this diagnostic automatically receives supported/refuted status without the required evidence and audit. [OBS:PROMPT.md]

## Budget

- Max GPU-hours: 0.
- CPU ceiling for the current E-0027 scope: retain the existing 8 CPU-h pending inventory.
- B's expanded synthetic/donor design proposes 10 CPU-h; this is an unresolved estimate, not an adopted increase.
- Max wall-clock: retain the existing 24-hour planning ceiling after readiness; stop and re-estimate if the inventory cannot fit.
- Neither the Lean ladder nor prospective OR continuation is included.

[OBS:experiment/prereg.md] [OBS:candidates/B.md]

## Pseudocode

```
preserve_registration_history()
confirm_execution_provenance()

require_complete_population_comparator_and_cost_manifests()
require_static_control_and_simultaneous_inference_specifications()
require_repaired_synthetic_null_and_validation_protocol()
require_contrast_specific_power_plan()

Claude:
    perform_registered_evaluation_and_calibration_preflight()
Codex:
    review_stored_preflight_outputs_read_only()

if specifications_incomplete or validation_failed:
    remain_S1()
    stop()

for frozen_cell in eligible_cells:
    if costs_incomplete or grading_sensitivity_unresolved:
        report_infeasible_or_incomplete_cost()
        continue
    if power_gate_failed:
        redesign_without_inferential_execution()
        continue
    evaluate_fixed_K_headroom_and_cross_fitted_probe()
    repeat_fit_and_selection_in_cluster_resampling()
    construct_registered_simultaneous_intervals()
    evaluate_static_W_only_if_its_control_and_power_gate_pass()
    report_accuracy_utility_costs_and_traces()
    apply_scoped_decision_rules()

keep_donor_mechanism_branch_disabled_until_separately_validated()
submit_observations_for_audit_and_S2_gap_review()
```
~~~