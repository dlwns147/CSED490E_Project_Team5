# Synthesis — iteration 3, S1

**Remain in S1 for design repair.** Preserve E-0027’s registration history; neither candidate supplies an execution-ready replacement. The synthesis below restores the comparator manifest and masked power gate, retains the reviewers’ unresolved disagreements, and explicitly blocks unspecified components from locking or execution. No measurements, labels, experiments, or file changes were made. [OBS:prev/decision.yaml] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:check_feedback.md]

## 1. Convergent

Agreement here records common proposals, not independent evidence.

- **Stored computation diagnostics rank first.** Both candidates target C-0025, C-0029 and C-0033–C-0035 using fixed populations, fixed \(K\), fully charged utility, and problem-separated fitting. Independent attempts and PHP continuations must remain separate. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Headroom and usable signal value are different quantities.** A hindsight correctness oracle bounds feasible decision utility; its headroom does not establish what available signals know. Both retain held-out policy value as decision-relevant, although they disagree about how much additional headroom measurement is informative. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Combined stopping and selection gains do not by themselves identify the source of information.** The existing C-0035 interpretation needs an additional identification argument. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Evaluation and power precede interpretation.** Audit graders, gold labels and specifications; charge every stage; repeat fitting and configuration selection within clustered resampling; prohibit decisions from underpowered cells. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **The proof diagnostic changes resources, not proof text.** Both propose unchanged-artifact G1 development replay, separate resource coordinates, and positive/negative controls. Generation-truncated attempts belong outside the complete-artifact execution stratum. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **An A/A reader rerun does not identify a reader intervention.** Both withdraw that assertion and retain a zero-GPU stored-trace examination before any prospective comparison. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **No graveyard method is revived.** The proposals remain diagnostics rather than new selection, hinting, proof-repair or runtime-extension methods. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:knowledge/graveyard.jsonl]

## 2. Divergent

### A — retained contributions

1. **Selection-aware strongest-comparator inference.** For supported comparators \(b\),
   \[
   H_b=E[O_i-u_i(b)],\qquad G_b=E[u_i(\hat\pi)-u_i(b)],
   \]
   \[
   H_*=\min_bH_b,\qquad G_*=\min_bG_b,\qquad G_*\le H_*.
   \]
   Simultaneous comparator intervals permit bounds \([\min_bL_b,\min_bU_b]\) for the minimum contrast. Both reviews retain this proposal; the simultaneous procedure and coverage scope still require specification. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

2. **Matched-cost static selection contrast.**
   \[
   W=E[u(\hat\pi_{\text{candidate signals}})
          -u(\hat\pi_{\text{agreement control}})].
   \]
   Identical bought attempts and generation costs isolate operational selection value for the specified probes. This does not identify a pure difficulty/attempt-information decomposition, and \(W=0\) with positive prefix gain does not exclude attempt-level information in the stopping gate. The control and detectable effect remain blockers. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

3. **Sensitivity to unresolved grading errors.** A defect rate below the existing threshold cannot certify a 2-U effect; unresolved labels require sensitivity bounds. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

4. **A third proof outcome:** valid artifacts may require resources beyond the entire ladder. Non-recovery alone therefore does not establish invalidity or a missing lemma. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

5. **Reader-action divergence rather than string divergence.** Different extracted strings may induce identical hints, stopping and answer choices. Retain A’s deterministic toy control containing both action-changing and action-preserving reader disagreements. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B — retained contributions

1. **Prioritize decision conversion over treating oracle headroom as signal evidence.** Retain this interpretation and the motivation from existing selection measurements. Do not retain B’s numerical headroom conclusions as established findings; the reviews identify unmatched populations and unsupported uncertainty calculations. R2’s alternative estimates remain planning arguments, not measured replacement results. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

2. **Synthetic calibration with explicit tolerances.** Retain B’s proposed procedure-level targets: bias at most 0.3 U, 95% coverage within \([0.90,0.985]\), and false-positive frequency at most 7% in a valid prior-only world. Its proposed study uses 200 datasets, 200 bootstrap replicates per dataset, and fresh-problem evaluation of fitted procedures. These are design proposals, not achieved results; the prior-only generator needs repair before registration. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [SPEC]

3. **Exact accounting replay.** Reproduce stored utilities on identical rows, recipes and populations, including the relevant ONE, PROV2, confidence, oracle, GATE-JP and MCST records. This checks accounting, not mechanism or novelty. [OBS:candidates/B.md] [OBS:reviews/R1.md]

4. **Proof error unmasking.** Record the next error after lifting a resource limit. Retain the proposed depth-limited `rfl` positive control, wrong-count \(c+1\) negative control, and replay of previously accepted development proofs, subject to artifact verification. Calibrate \(h_q(N)=a_qN^{p_q}\) separately by route, or restrict predictions to matching routes. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

5. **A prospective reader comparison, conditionally retained.** B proposes paired continuations from the first divergent prefix under both readers, matched request seeds, a determinism probe, and complete failed-attempt accounting. This could address the selected divergence population after protocol and clustered-power checks. Its proposed 0.35-U trigger, 0.5-U population target, two continuations and at-most-2-GPU-hour allowance remain planning choices, not a runnable authorization. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [SPEC]

B’s out-of-tuple donor proposal survives **only as the disputed repair described below**, not as an identified decomposition.

## 3. Conflicts

Costs below are proposed allowances, not measurements. [SPEC]

| Conflict | Positions retained | Cheapest resolving action | Cost |
|---|---|---|---|
| Is prefix headroom largely settled? | A retains formal per-cell \(H_*\); B and R2 argue existing records make some prefix headroom predictable. R1 rejects the claimed falsification from mixed summaries. | Claude reconciles identical row populations and computes fully costed paired \(H_b\), including conditional recovery costs and uncertainty. | 0 GPU-h; part of computation preflight. |
| Can B’s donor control identify within-/between-problem value? | R1 rejects the specified derangement identification. R2 proposes donors outside the evaluated tuple, requiring \(m\ge K+1\), while noting residual agreement information. | First specify the repaired joint distribution and information available at each prefix; then Claude tests exact synthetic worlds, including agreement and donor-cost handling. No mechanism claim until reviewed. | 0 GPU-h; CPU cost to be estimated after specification. |
| Does static \(W\) address prefix information? | A offers operational static selection value; R2 notes an attempt-specific signal can improve stopping even when static \(W=0\). | Evaluate matched static and prefix contrasts only after freezing controls; separately test the proposed identification model in known synthetic worlds. | 0 GPU-h; within computation diagnostic if feasible. |
| Amend E-0027 or supersede it? | A proposes repair; B says E-0028 is mandatory. Both reviews reject the claim that the existing lock alone mandates a new ID. | Read execution provenance and registration history; preserve the old hash and record inspected outcomes before choosing an auditable amendment or superseding registration. | 0 GPU-h; read-only administrative check. |
| Proof replay scope and cost | A proposes an initial 8-CPU-hour ceiling; B proposes up to 150 Slurm CPU-hours. | Claude inventories eligible complete artifacts, freezes ladder endpoints and scheduling limits, and estimates cost before checks. | 0 GPU-h; inventory first. Neither allowance is evidence of sufficiency. |
| Stop at reader bounds or generate continuations? | A retains partial identification; B proposes a conditional intervention. | Verify reader-only protocol differences, action divergence and finite cost caps; assess whether bounds answer the scoped question. If not, prepare a separately powered continuation registration. | Stored stage about 1 CPU-hour, 0 GPU-h; B’s prospective estimate ≤2 GPU-h. |
| Next stage after informative computation results | A routes to S2; B proposes S3 or S5 for some outcomes. | Reconcile the proposed transition with the recorded observation/gap and novelty requirements before advancing. | 0 GPU-h; process review. |

The reviewers also differ on preferred candidate: R1 prefers A, R2 prefers B. That preference does not resolve these scientific disagreements. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

| Removed item | Review reason and retained replacement |
|---|---|
| B’s original derangement as an exact information decomposition, including its universal random-selection sanity check | **Fatal identification flaw:** swapped signals retain joint candidate information; prefix use can reveal unpurchased future information. Retain only the disputed out-of-tuple repair for preflight. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B’s claim that C-0033 is already effectively falsified | **Unsupported estimand and uncertainty:** mixed sample populations, unconditional costs substituted for conditional costs, and an invalid variance bound. Retain matched-row \(H_*\). [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B’s \(3/m\) upper bound on valid artifacts and inference from non-recovery to invalidity | **Fatal inferential flaw:** finite resource coverage and clustered attempts do not justify this conclusion. Retain finite-set recovery and error-unmasking outcomes. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A’s description of C-0034/C-0035 decision rules as “overlapping” | Both reviews reject that diagnosis. Retain complete intervals and distinguish evidence of a positive effect from evidence that the true effect exceeds 2 U. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Mandatory closure of E-0027 solely because it has a lock | Unsupported procedural requirement; preserve history and resolve amendment versus supersession from provenance. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| PL-3 as an OR \(S_2\) comparator | Class mismatch; use PL-2 in \(S_2\), PL-3 in \(S_3\). [OBS:reviews/R1.md] |
| Contrast O | B calls it redundant; the previous decision also identifies its mixed absolute-utility/gain scale. Fully costed same-class \(H_b\) replaces it. [OBS:candidates/B.md] [OBS:prev/decision.yaml] [OBS:check_feedback.md] |
| Original planted-signal requirement that its lower bound exceed the empirical no-signal estimate | It can reject a correct implementation without guaranteed attainable headroom or power. Replace with exact toy checks and a separately specified procedure-calibration study. [OBS:candidates/A.md] [OBS:check_feedback.md] |
| B’s prior-only synthetic world as written | Correctness-dependent token length is itself an informative included feature. Repair conditional independence before use. [OBS:reviews/R1.md] |
| Reader CI covering zero as evidence of score-only correction; \(|D|r\) as independent sample size | Non-significance does not establish equivalence; continuations share problems and prefixes. [OBS:reviews/R1.md] |
| Defect threshold or matched seed marginals as sufficient validation | Neither establishes label adequacy for a small effect or conditional independence of attempts. [OBS:reviews/R1.md] |
| Literature attribution of B’s conditional-independence null | The reviews say that null differs from the cited allocation thesis. No paper is cited as evidence here, and no unverified reference is added. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

No fabrication finding or graveyard revival is asserted. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 5. Ranked shortlist

### 1. Fixed-class computation headroom and operational signal-value diagnostic

Targets C-0025, C-0029 and C-0033–C-0035. Retain \(H_*,G_*\), matched static \(W\), all supported registered comparators, evaluation sensitivity and masked power review. The donor mechanism experiment remains blocked pending conflict resolution. Estimated GPU cost is zero; A’s 8-CPU-hour and B’s 10-CPU-hour allowances require inventory-based reconciliation. [OBS:candidates/A.md] [OBS:candidates/B.md] [SPEC]

**Why first:** both candidates rank it first because it informs the broad computation track before new generation. Its priority does not establish that headroom or static selection is scientifically novel. [OBS:candidates/A.md] [OBS:candidates/B.md]

### 2. G1 development unchanged-artifact ladder with error unmasking

Targets C-0026, C-0036 and the invalid-artifact component of C-0037. [OBS:candidates/A.md] [OBS:candidates/B.md]

\[
Y_i(\mathbf H)=V_i\mathbf1\{h_{iq}\le H_q\ \forall q\},\qquad
N_{\max}(rH_q)=r^{1/p_q}N_{\max}(H_q).
\]

The boundary prediction applies only to a calibrated matching route with coordinate \(q\) binding. Resource-limited valid artifacts can recover; structurally invalid artifacts cannot; valid artifacts beyond the ladder can also fail throughout. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

Freeze complete dev-artifact eligibility, Lean/Mathlib environment, recursion/heartbeat/memory/wall limits, and error classification. Use B’s positive, negative and accepted-proof replay controls. Report acceptance, accuracy, token utility, CPU consumption, truncation and error transitions. With unchanged generation costs, recovery changes token utility by \(100\Delta\mathrm{acc}\); CPU expenditure remains separately reported. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

A recovery supplies local resource evidence; non-recovery leaves validity unresolved unless independently diagnosed. No missing-lemma inference or population recovery bound follows automatically. Informative observations return to S2; insufficient resource coverage returns to S1. Zero GPU-hours; CPU scope remains unresolved. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### 3. OR reader-action divergence and partial identification

Targets C-0024, with selected-cost information relevant to C-0031. Use
\[
s_{r+1}=F(s_r,\operatorname{reader}(z_r),\xi_r).
\]
Under verified identical protocols and coupled randomness, trajectories coincide until the first reader-induced action divergence. [OBS:candidates/A.md] [INFER]

Claude checks both readers through stored policy decisions, including stopping, retries and fallbacks. Score-only correction predicts identical actions; behavioral intervention predicts action divergence; other protocol changes invalidate reader-only attribution. Given a verified total cap \(T_{\max}\), an unknown continuation has conservative utility bounds \([-0.5T_{\max},100]\), sharpened only by verified prefix costs. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

Use A’s deterministic reader/action toy check. Retain B’s paired continuation proposal only if bounds are insufficient and a separate problem-clustered power gate passes. Missing traces or finite cost caps mean infeasible identification, not zero effect. Stored stage: zero GPU-hours and approximately one CPU-hour. [OBS:candidates/A.md] [OBS:candidates/B.md] [SPEC]

## 6. Knowledge updates

These are scope and interpretation corrections, not new empirical findings. No hypothesis is promoted to supported or refuted, and no new claim ID is consumed. [INFER]

```claims-jsonl
{"op":"update","id":"C-0024","status":"open","source":"both","notes":"Withdraw the assertion that an A/A same-reader rerun identifies the reader intervention. Define divergence by policy actions, including hints, stopping, retries and fallback choices. Off-divergence coupling requires reader-only protocol differences and matched execution assumptions. Divergent continuations remain unidentified from stored paths; report bounds only with verified costs. A paired old/new-reader continuation experiment requires separate registration and problem-clustered power."}
{"op":"update","id":"C-0033","status":"hypothesized","source":"both","notes":"No falsification follows from aggregate pass-rate calculations mixing populations or unconditional recovery costs. Retain fixed-family, fixed-K, fixed-population headroom against the complete supported same-class comparator set, with simultaneous selection-aware uncertainty and masked contrast-specific power review."}
{"op":"update","id":"C-0034","status":"hypothesized","source":"both","notes":"Interpret only as conversion by the frozen diagnostic probe family. Keep fitting and configuration selection within training problems and repeat them within clustered resampling. Underpowered cells are diagnostic-only and cannot drive claim decisions. Report full intervals without describing the C-0034/C-0035 rules as overlapping."}
{"op":"update","id":"C-0035","status":"hypothesized","source":"both","notes":"Positive combined stopping-and-selection utility does not identify within-problem information. Matched static W measures operational selection value only. The original derangement control is invalid; an out-of-tuple donor repair remains disputed and requires joint-information, prefix-availability, agreement and cost checks. No mechanism promotion follows from G alone."}
{"op":"update","id":"C-0036","status":"hypothesized","source":"both","notes":"Unchanged-artifact recovery supports a local resource explanation. Restrict scaling predictions to separately calibrated matching routes and binding resource coordinates. Zero recoveries can reject a prespecified finite-ladder recovery prediction but do not refute resource limitation beyond the tested ladder; no 3/m bound on valid artifacts is licensed."}
{"op":"update","id":"C-0037","status":"hypothesized","source":"both","notes":"Separate structural invalidity from the missing-general-lemma explanation. Finite-ladder non-recovery does not establish either. Retain error-unmasking observations and the valid-but-beyond-ladder outcome. Supplied-lemma and tier-specific population claims remain outside this unchanged-artifact diagnostic."}
```

### Explicit blockers before locking the replacement

These components remain outside the lockable design until resolved; their omission is not permission to improvise during execution. [OBS:check_feedback.md]

1. **Static \(W\):** freeze control features, correctness model, selector, tuning grid, optimization budget, tie-breaking and a numerical detectable-effect target. Match flexibility and fitting procedures across probes. [OBS:reviews/R1.md]
2. **Simultaneous inference:** specify interval construction and multiplicity coverage across comparators, endpoints, signal variants, classes and families, including the cross-family decision. Assess its power penalty. [OBS:reviews/R1.md]
3. **Synthetic calibration:** complete a prior-only joint generator with token length and all tested signals independent of own correctness conditional on difficulty; specify the alternative world and procedure targets. Retain B’s proposed tolerances for review, not as a completed validation. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
4. **Execution manifest:** resolve row identities, comparator support and recipe identities, seed provenance, cost completeness, grading sensitivity and registration history. [OBS:reviews/R1.md] [OBS:check_feedback.md]
5. **Mechanism extension:** resolve the out-of-tuple donor conflict before adding it to the preregistration. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

~~~prereg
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
~~~