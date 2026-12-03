# Preregistration — E-0027 revision draft: Fixed-class headroom and operational signal value

> DRAFT — NOT LOCKABLE OR EXECUTABLE until the explicit blockers above are resolved.
> Preserve the existing registration and hash. Decide auditable amendment versus
> superseding registration after reviewing execution provenance and inspected outcomes.
> This text does not modify any file or authorize a run. [OBS:prev/decision.yaml]
> [OBS:reviews/R1.md] [OBS:reviews/R2.md]

- Type: diagnostic
- Target claims: C-0025, C-0029, C-0033, C-0034, C-0035
- Question: On each correctly evaluated, fully costed, frozen computation population
  and action class, how much hindsight headroom remains over supported comparators,
  and how much does the frozen diagnostic probe convert into held-out utility?
  [OBS:candidates/A.md] [OBS:candidates/B.md]

## Hypotheses under test & predictions

Let u_i(a)=100*y_i(a)-0.5*t_i(a), with t in ktokens, and
O_i=max_{a in A_i^c}u_i(a).
For each supported comparator b:
H_b=E[O_i-u_i(b)], G_b=E[u_i(pi_hat)-u_i(b)].
H_star=min_b H_b, G_star=min_b G_b, so G_star<=H_star.
[OBS:candidates/A.md] [INFER]

| Hypothesis | Predicted outcome if true | Contradicting outcome |
|---|---|---|
| C-0033: headroom below 2 U | H_star < 2 | H_star > 2 |
| C-0034: useful headroom not converted by frozen probes | H_star > 2 and G_star < 2 | Registered positive conversion criterion |
| C-0035 operational component | Positive held-out G_star with estimate >=2 U on at least two families | Covered-family exclusion bounds below 2 U restrict this probe route |
| Additional static selection value | W>0 for matched bought pools | An adequately powered exclusion bound below its prespecified useful effect |

The C-0035 mechanism interpretation is not identified by G alone.
W is blocked until its exact control and detectable effect are specified.
The disputed donor decomposition is not registered here.
[OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## Design

- Manipulated variable: decision rule replayed on stored trajectories.
- Controlled variables: problem population, model/settings, grader and reader
  versions, attempt provenance, fixed K, costs, feature availability and folds.
- Classes: separate S_2, S_3, P^IND_2, P^IND_3 and eligible OR P^PHP_K cells.
  Never tune K within a cell. [OBS:candidates/A.md]
- S_K buys every K attempt and selects a bought answer. Charge every generation
  and selector stage. The oracle maximizes correctness at the bought-pool cost.
- P_K can stop at a prefix and select only bought answers. The oracle maximizes
  over feasible (prefix, selected answer) pairs. Real decisions use prefix-only
  information. PHP chains remain separate from independent attempts.
  [OBS:experiment/prereg.md]

### Strongest simple baseline: restored candidate manifest

These are candidates for support validation, not an assertion that all are runnable.
Each rejection requires a named, per-cell reason. [OBS:check_feedback.md]

| Family | Static comparators | Prefix comparators |
|---|---|---|
| OR | PL-K: PL-2 in S_2 and PL-3 in S_3 | P^IND: ONE, ASC-2; P^PHP: ONE round 1, PHP |
| Euler | PL-2, CONF-TAIL, CONF-MEAN, JUDGE for matching S_2 rows; MAJ3 in S_3 | ONE, PROV2, RAND2 |
| MathConstruct | PL-2, JUDGE-MC2; B's JUDGE-EF separately if its exact recipe and matching rows are verified | ONE, OWN-EF-GJ |
| MathConstraint | PL-2 where supported | ONE, GJ-7536 |
| Corrected OEIS | PL-K on independent post-REF attempts | ONE tool attempt |
| AIME | No coverage unless inventory establishes a supported pool and comparator | Same |

JUDGE-MC2 and JUDGE-EF are not silently treated as aliases. Freeze their identities
and populations before comparison. Do not combine older MathConstruct pools with
OWN-EF comparator results. Do not substitute CONF-MEAN values for CONF-TAIL.
[OBS:reviews/R1.md] [OBS:reviews/R2.md]

For each comparator verify stored actions, applicable class, all required outputs,
prefix legality, and every cost, including judges, retries and discarded attempts.
Unsupported comparators receive explicit reasons. "Strongest" means strongest
within the named supported set only. A cell with no supported comparator is infeasible.
OR independent and PHP cells remain accuracy-only wherever costs are incomplete;
they produce no utility decision. [OBS:experiment/prereg.md] [OBS:check_feedback.md]

### Model / data and seeds

Use stored gpt-oss computation pools only. Inventory OR, Euler, MathConstruct,
MathConstraint, corrected OEIS and AIME. Freeze exact row IDs and settings before
unmasking. Do not pool confidence-enabled subsets with broader populations.
[OBS:candidates/A.md] [OBS:candidates/B.md]

Use all eligible ordered K-tuples and average within problem. Continuation seeds
are not independent replications. Cells need at least K independent attempts;
do not invent a third seed to satisfy a template. Report actual independent-seed
coverage, with three or more where available. [OBS:experiment/prereg.md]

### Frozen diagnostic probe retained from the registration

- Features available after an attempt: provenance, log tokens, finish reason,
  and agreement among bought attempts. Tail confidence is a separately identified
  feature variant only where stored.
- Correctness model: standardized features, logistic regression with L2 C=1.0,
  fitted on training problems.
- Selectors: noisy-OR answer score or plurality with predicted correctness tie-break.
- Prefix gate: buy another attempt when the current maximum answer score is below
  tau in {0.0,0.1,...,1.0}.
- Five problem folds from sha256(problem_id || "E-0027") mod 5.
- Fit and choose configuration using training folds only; evaluate held-out folds.
- K stays fixed. Exact residual ties and feature-missingness handling must be frozen
  in the execution manifest.
- Repeat fitting and configuration choice within clustered resampling; duplicate
  sampled problems remain together in their original folds.
[OBS:experiment/prereg.md] [OBS:candidates/A.md]

Static W and the donor extension are excluded pending their explicit blockers.

### Evaluation first

Claude performs labels and measurements; Codex reviews stored evidence read-only.
Retain the registered MathConstruct and OR disagreement audits and B's proposed
Euler/MathConstraint one-right-pair checks as audit inputs. Freeze sampling details
before execution. Do not interpret disagreement-only samples as population defect
rates. The existing >25% defect screen remains a stop screen, not certification
below that threshold. Unresolved labels require sensitivity bounds that preserve
the conclusion before any gain is interpreted.
[OBS:experiment/prereg.md] [OBS:candidates/A.md] [OBS:candidates/B.md]
[OBS:reviews/R1.md]

### Known-answer / sanity test

- No correct candidate: selection cannot improve accuracy.
- Unique correct candidate and perfect revealing feature: an explicit oracle
  achieves the analytically specified headroom.
- Candidate-common feature in a symmetric construction: no candidate identification.
- Known prefix costs: exact accounting.
- Future-only perturbation: no earlier prefix decision changes.
- Replay stored utilities on identical rows and recipes, including the registered
  accounting controls; this is accounting validation only.
[OBS:candidates/A.md] [OBS:candidates/B.md]

The original planted-signal significance check is removed because it can reject
a correct pipeline without guaranteed headroom or power.
B's finite-sample calibration study remains blocked until its joint DGP and targets
are fully specified; its proposed tolerances are retained outside this lockable core.
[OBS:check_feedback.md] [OBS:reviews/R1.md]

## Metrics

- Primary: H_b and G_b for every supported comparator, then H_star and G_star.
- W: retained proposal, not executable until control and detectable-effect blockers close.
- Secondary: accuracy, fully charged U, token totals, available log probabilities,
  finish reasons, truncation, execution provenance, tool calls and failure kinds.
- Descriptive only: within-pair signal rates, incremental held-out log-loss and
  trace slices. These do not substitute for utility or identify mechanisms.
[OBS:candidates/A.md] [OBS:candidates/B.md]

Contrast O is removed: it is redundant with the fully costed headroom calculation,
and its previous formula mixed an oracle gain with absolute comparator utility.
[OBS:candidates/B.md] [OBS:prev/decision.yaml]

### Uncertainty and masked power gate

Before unmasking any means, Claude writes power.json with, for every
(family, population, class, feature variant, contrast):

- n and cluster definition;
- s_D, the SD of problem-level paired differences;
- SE from the paired cluster bootstrap with refitting/reselection where applicable;
- deff=(SE*sqrt(n)/s_D)^2, with degenerate cases explicitly handled;
- MDE_basic≈2.80*s_D/sqrt(n);
- MDE_cluster≈2.80*SE;
- the additional power assessment required by the frozen simultaneous procedure.

Codex reviews power.json before any means are unmasked.
Use the existing 10,000-resample headroom and 2,000-resample refitted-policy plans
as proposed computational budgets; the simultaneous procedure and its coverage
scope must be completed before locking. They are not replaced by unadjusted
pointwise intervals. [OBS:experiment/prereg.md] [OBS:candidates/A.md]
[OBS:candidates/B.md] [OBS:check_feedback.md]

The useful-effect target for H/G remains 2.0 U, a design target rather than an
estimated effect. Cells exceeding the relevant power target are diagnostic-only:
no claim decision, no absence-of-benefit inference, and no prospective PoC launch.
Report required sample size with clustering accounted for and return to redesign.
Variance from another contrast cannot substitute. W needs its own target.
[OBS:candidates/A.md] [OBS:candidates/B.md]

## Decision rule (outcome → next action)

All inferential rows require completed registration, valid evaluation, complete
costs, passed sanity checks and passed contrast-specific power.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| UCL(H_star)<2 | Useful headroom excluded for this class/population | Audited scoped update to C-0033; no global closure | S2 |
| LCL(H_star)>2 and UCL(G_star)<2 | Frozen probes do not convert useful headroom | Audited restricted C-0034 update | S2 |
| LCL(G_star)>0 and estimate>=2 on at least two families | Operational candidate route; not identified mechanism | No automatic supported status for C-0035 | Gap/novelty review; transition conflict remains |
| Other adequately powered interval configuration | Imprecise | None | S1 redesign or scoped S2 assessment |
| Underpowered cell | Diagnostic-only | None | S1 redesign |
| Missing rows, unsupported comparison or failed sanity check | Infeasible as designed | None | Repair and re-register |
| Incomplete costs | Accuracy-only; utility undecidable | None on utility | Recover costs |
| Label sensitivity changes conclusion | Evaluation unresolved | None | Evaluation repair |

Do not collapse infeasible, falsified and imprecise outcomes.
[OBS:candidates/A.md] [OBS:candidates/B.md]

## Budget

- Max GPU-hours: 0.
- CPU: retain the existing 8-CPU-hour ceiling for planning; inventory must establish
  feasibility. B's proposed 10-CPU-hour study is an alternative estimate, not an
  adopted budget increase.
- Max wall-clock: retain the existing 24-hour experiment planning envelope.
- If these are insufficient, stop and re-estimate rather than silently expanding.
[OBS:experiment/prereg.md] [OBS:candidates/A.md] [OBS:candidates/B.md] [SPEC]

## Pseudocode

```text
if any registration blocker remains:
    return S1_design_repair_without_execution

Claude:
    preserve_registration_history_and_record_prior_outcome_access()
    freeze_populations_classes_comparators_costs_features_and_inference()
    audit_evaluation_and_bound_unresolved_labels()
    run_exact_known_answer_and_accounting_checks()

    for each fixed eligible cell:
        validate_every_manifest_comparator_or_record_removal_reason()
        compute_paired_H_for_each_supported_comparator()
        crossfit_policy_at_fixed_K()
        bootstrap_with_refitting_and_configuration_selection()
        write_masked_s_D_SE_deff_MDE_and_simultaneous_power()

Codex:
    review_power_json_read_only_before_means_are_unmasked()

Claude:
    mark_underpowered_cells_diagnostic_only()
    unmask_only_under_the_reviewed_protocol()
    report_simultaneous_comparator_intervals_and_minimum_bounds()
    report_accuracy_utility_costs_traces_and_label_sensitivity()
    apply_only_eligible_scoped_decision_rules()
```
