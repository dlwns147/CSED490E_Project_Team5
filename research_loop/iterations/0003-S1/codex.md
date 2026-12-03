**Keep E-0027 in S1 for design repair.** Its locked preregistration still contains the defects listed in the previous decision; the review did not pass. No measurements, labels, experiments, or file changes were made in this session. [OBS:experiment/prereg.md] [OBS:prev/decision.yaml]

The following are diagnostic proposals for Claude to execute, ranked by expected information gain relative to total work. All require **0 GPU-hours**, so GPU-hour ratios alone cannot distinguish them. Cost estimates below are planning allowances, not measurements. [SPEC]

1. **Repair E-0027: distinguish absent headroom, unsuccessful signal use, and useful candidate-level information**

   **Targets.** C-0025, C-0029, C-0033–C-0035. The existing combined stopping-and-selection endpoint cannot identify whether a gain comes from deciding *when to stop* or *which answer to retain*. [OBS:experiment/prereg.md] [INFER]

   **Model and measurements.** Freeze each family, population, and class separately: \(S_2,S_3,P_2,P_3\). Fix \(K\) inside each cell; remove it from that cell’s configuration search. Independent attempts and PHP continuations remain separate populations. [SPEC]

   Let
   \[
   u_i(a)=100y_i(a)-0.5t_i(a),\qquad
   O_i^c=\max_{a\in\mathcal A_i^c}u_i(a),
   \]
   where \(t\) includes every charged stage in ktokens. For every supported, prespecified comparator \(b\), measure
   \[
   H_b=E[O_i^c-u_i(b)],\qquad
   G_b=E[u_i(\hat\pi^c)-u_i(b)].
   \]
   Against the strongest comparator in expectation,
   \[
   H_*=\min_b H_b,\qquad G_*=\min_b G_b,\qquad G_*\le H_*.
   \]
   The final inequality follows because the hindsight oracle dominates each feasible realized decision, including its costs. [INFER]

   Do **not** choose the comparator with the largest evaluation mean and then treat it as fixed. Instead, construct simultaneous intervals for all prespecified comparator contrasts using paired cluster resampling. If their simultaneous bounds are \([L_b,U_b]\), then \([\min_bL_b,\min_bU_b]\) bounds the minimum contrast. This handles comparator selection without claiming that a training-selected comparator is the population’s strongest one. [SPEC] [INFER]

   Keep the registered predictor family as an **existing diagnostic probe**, with fitting and configuration selection confined to training problems. Repeat the entire fitting and selection procedure inside resampling. [SPEC]

   To isolate answer-selection information, add a static-pool contrast:
   \[
   W=E[u(\hat\pi_{\text{candidate signals}})
        -u(\hat\pi_{\text{agreement control}})].
   \]
   Both probes receive identical bought attempts and pay identical generation costs. Freeze their feature difference before evaluation. A positive \(W\) then measures operational selection value for this probe family, rather than savings from stopping. It does not prove a unique causal mechanism or absence of unmeasured difficulty effects. [SPEC] [INFER]

   | Competing explanation | Quantitative prediction |
   |---|---|
   | C-0033: insufficient headroom | \(H_*<2\) U. Hence no feasible probe can have \(G_*\ge2\) U. |
   | C-0034: headroom not converted by the frozen probe family | \(H_*>2\) U but \(G_*<2\) U. |
   | C-0035’s candidate-information interpretation | Useful \(G_*\), accompanied by \(W>0\) in static pools; the ledger’s cross-family condition remains necessary. |
   | Gain arises through stopping alone | Prefix \(G_*>0\) can coexist with static \(W=0\). |

   These are predictions about estimands, not guarantees that a finite-sample CI will separate them. [INFER]

   **Smallest setup.** Stored, fully costed pools only. Inventory OR, Euler, MathConstruct, MathConstraint, corrected OEIS, and AIME; unavailable populations receive “no coverage.” Audit gold labels, specifications, and grader disagreements before interpreting gains. A defect rate below the preregistration’s threshold does not establish that remaining errors are harmless relative to a 2-U effect; unresolved labels require sensitivity bounds. [SPEC] [INFER]

   Report accuracy and \(U\), alongside tokens, available log probabilities, finish reasons, truncation, execution provenance, and failure kinds. Missing discarded-attempt costs block utility conclusions. Unsupported comparators limit any “strongest comparator” claim to the explicitly supported set. [SPEC]

   **Known-answer checks.** Use synthetic pools with exactly specified correctness, costs, and comparator actions. Include:

   - No correct candidate: selection cannot improve accuracy.
   - One correct candidate with a perfectly revealing feature: an explicit oracle selector attains the analytically known headroom.
   - A feature common to all candidates: it cannot identify the correct candidate in a symmetric construction.
   - Future-only information: altering it cannot change an earlier prefix decision.

   Test the learned pipeline separately against a specified synthetic data-generating distribution and a preregistered finite-sample tolerance. Remove the current requirement that a noisy planted signal must beat the empirical no-signal estimate by a significant margin; attainable headroom and power are not guaranteed by that construction. [SPEC] [INFER]

   **Power and cost.** Retain 2 U as the existing useful-effect target, not as an estimated effect. Claude must supply contrast-specific
   \[
   \mathrm{MDE}\approx2.80\,s_D/\sqrt n,
   \]
   together with the paired problem-cluster bootstrap SE; use \(2.80\,SE_{\rm boot}\) when clustering or refitting changes the effective uncertainty. Simultaneous inference requires its own power assessment. Existing P-PHP or GJ-versus-ONE variances cannot substitute. Underpowered cells remain diagnostic-only pending redesign. **Estimate: 0 GPU-h; up to the existing 8 CPU-h allowance, subject to inventory.** [OBS:experiment/prereg.md] [SPEC]

   **Ledger and next stage.** Small-headroom exclusion narrows C-0033 to the tested cell. Large headroom with an exclusion bound on probe gain supports only the restricted C-0034 interpretation. Useful gain without static selection evidence does not establish C-0035’s within-problem explanation. Informative results proceed to **S2 gap analysis**, not directly to a method claim. [SPEC]

   The current C-0034/C-0035 rules overlap: a positive estimate above 2 U can have a CI whose upper bound supports neither exclusion nor a useful-effect lower bound. Report the complete intervals and avoid treating those claim labels as mutually exclusive outcomes. [OBS:knowledge/claims.jsonl] [INFER]

2. **G1 unchanged-artifact replay: execution limits versus structural invalidity**

   **Targets.** C-0026, C-0036, and the invalid-artifact component of C-0037. C-0037 bundles invalidity with a specific missing-lemma explanation; zero resource recoveries cannot establish both. [OBS:knowledge/claims.jsonl] [INFER]

   **Model and measurements.** For a complete, unchanged artifact, use
   \[
   Y_i(\mathbf H)=V_i\,
   \mathbf1\{h_{iq}\le H_q\ \text{for every resource coordinate }q\}.
   \]
   Here \(V_i\) is validity under the frozen environment, while coordinates include recursion depth, heartbeats, memory, and wall time. Fit any proposed scaling law \(h_q(N)=a_qN^{p_q}\) on separate calibration instances. It predicts
   \[
   N_{\max}(rH_q)=r^{1/p_q}N_{\max}(H_q)
   \]
   only when that coordinate binds and the others do not. [SPEC] [INFER]

   | Competing explanation | Quantitative prediction |
   |---|---|
   | Resource-limited valid artifact | Acceptance changes from 0 to 1 when all required limits are crossed; the calibrated boundary follows the equation above. |
   | Structurally invalid artifact | Acceptance remains 0 regardless of the tested resource increases. |
   | Valid but beyond the entire ladder | Acceptance also remains 0; the finite ladder cannot distinguish this from invalidity. |

   The third row is essential: non-recovery is not proof of invalidity. [INFER]

   **Smallest setup.** Replay complete G1 **development** artifacts near the recorded boundary, keeping proof text, imports, Lean/Mathlib versions, and checker configuration fixed. Raise resource coordinates separately, then combine increases if multiple limits bind. Exclude generation-truncated artifacts from this execution test. Do not introduce tactic substitutions or supplied lemmas in this diagnostic. [SPEC]

   Record acceptance, exact failure kind, resource consumption, artifact identity, original generation tokens, finish reason, and available logits/provenance. Generation token costs remain unchanged, so a replay recovery has \(\Delta U=100\Delta\mathrm{acc}\) under the charter’s token utility; CPU cost must also be reported separately. [INFER]

   **Known-answer checks.** A kernel-valid proof deliberately blocked by a resource cap must recover when that cap is lifted. A known invalid proof must remain rejected. [SPEC]

   **Power and cost.** For the frozen artifact set, exact recovery/non-recovery is a finite-set diagnostic. Population recovery rates require template-clustered uncertainty and a prespecified detectable effect from independent calibration; those quantities are not supplied here. No population test is ready without them. **Estimate: 0 GPU-h; an initial 8 CPU-h planning ceiling.** [SPEC]

   **Ledger and next stage.** An unchanged-artifact recovery falsifies universal invalidity for that artifact and supports a resource explanation locally. A measured boundary inconsistent with calibrated scaling challenges the scaling component of C-0036. No recovery leaves validity unresolved unless independently established; it does not identify a missing period lemma. Informative results lead to **S2**; inadequate resource coverage returns to **S1**. This does not revive any graveyard proof-repair method. [SPEC]

3. **OR reader divergence: identify what stored trajectories can and cannot establish**

   **Target.** C-0024. Its current note incorrectly says an A/A same-reader rerun identifies the reader effect; such a rerun estimates repeat variability, not the intervention contrast. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] [INFER]

   **Model and measurements.** Represent the policy transition as
   \[
   s_{r+1}=F(s_r,\operatorname{reader}(z_r),\xi_r).
   \]
   Under common randomness, identical state transitions remain identical by induction until the first reader-induced **action** divergence. Different extracted strings need not imply different hints, stopping, or answer choices. Conversely, matching reader outputs is insufficient if other execution settings changed. [INFER]

   | Competing explanation | Predicted stored-trace result |
   |---|---|
   | Score-only correction | Actions and stopping remain identical; only final grading changes. |
   | Reader changes policy behavior | At least one replayed decision differs at the first divergence. |
   | Execution/provenance differences confound attribution | Reader substitution alone cannot reproduce the decision difference. |

   **Smallest setup.** Claude replays both reader functions through stored old-reader decision states without generating continuations. Freeze the policy implementation and inspect all reader-dependent branches, stopping conditions, and prefix costs. Apply corrected scoring separately from policy replay. [SPEC]

   On an action-divergent trajectory, the corrected-policy continuation remains unknown. Given a verified total token cap \(T_{\max}\), its utility lies conservatively in \([-0.5T_{\max},100]\); sharper bounds require verified unavoidable prefix costs. Aggregate these bounds with identified nondivergent paths. Without a finite cost bound, do not report a finite utility bound. [INFER]

   **Known-answer check.** Use a toy deterministic policy with one reader disagreement that changes the hint and another that leaves the action unchanged. The replay must distinguish them and recover a hand-specified continuation bound. [SPEC]

   **Power and cost.** This is an identification audit, not an effect-estimation run; no MDE can make absent counterfactual continuations observable. Any later prospective reader comparison needs its own paired accuracy/utility MDE and explicit intervention. **Estimate: 0 GPU-h; approximately 1 CPU-h if complete traces exist.** [SPEC]

   **Ledger and next stage.** Remove the A/A identification assertion. No action divergence narrows C-0024 on the frozen trajectories only. Divergence preserves the open causal question and yields partial-identification bounds. Missing traces or costs mean **infeasible**, not zero effect. Proceed to **S2** if the bounds answer the scoped question; otherwise remain in **S1**. [SPEC]

**Why the top proposal beats the others**

The first proposal directly tests whether a useful selection opportunity remains while repairing the active experiment’s known validity failures. It covers both headroom and usable information across the available computation families. The proof replay is narrower, and the OR audit may establish only identification limits. None proposes a new method, revives a graveyard item, or treats agreement between agents as evidence. [INFER]