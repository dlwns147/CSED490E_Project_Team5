The surviving proposal is a fresh Qwen3-4B reward screen that separates completion effects from correctness information among comparable attempts. Neither fresh reward alignment nor successful training is established, and the screen cannot test transfer to unseen families without actual parameter updates. This synthesis supplies one bounded pilot registration, preserves the two follow-up diagnostics, and removes the interpretations rejected in review. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 1. Convergent

**Both candidates prioritize fresh capability and reward measurements before training.** C-0101 (label-free efficiency training on MathConstruct) asks whether reinforcement learning can reduce tokens while maintaining accuracy; C-0103 (harmful transfer of efficiency learning) predicts improved training-family accuracy but reduced unseen-family accuracy. Both ledger statements currently specify Qwen3-8B, whereas the recorded operating plan selects Qwen3-4B for training. The proposed pilot therefore produces separately scoped 4B evidence and cannot support or refute the literal 8B claims. [OBS:knowledge/claims.jsonl] [OBS:process/directives.md]

**The historical shortness association motivates a new measurement, not an assumed effect.** C-0054 (shorter-attempt correctness discrimination), recorded from E-0040 (stored-attempt comparison), reports a shorter-is-correct rate of 0.661 against chance 0.5, with interval [0.545, 0.770], on a 276-problem MathConstruct panel with stored seeds 1–12. Fresh tool-free Qwen3 generation changes both model and generation regime; it is not a replication of that result, and the historical rate supplies no upper bound on fresh alignment. [OBS:knowledge/INDEX.md] [OBS:prev/synthesis.md] [OBS:reviews/review_of_A.md]

**Both candidates retain the completion-versus-residual decomposition.** For problem \(x\), let \(Y\) denote offline specification-valid correctness, \(R\) a shortness reward, \(K\) fully charged thousands of tokens, and \(Z\) the termination, submission, and failure state. Then

\[
C=\mathbb E_x\operatorname{Cov}(Y,R\mid x)=W+B,
\]

\[
W=\mathbb E_x\sum_zP(z\mid x)\operatorname{Cov}(Y,R\mid x,z),
\]

where \(B\) is the within-problem covariance between state-conditional means. Positive \(W\) would distinguish residual association from an explanation operating entirely through state composition; it would not identify causal mediation. [INFER]

Under a fixed reward and idealized trajectory reweighting,

\[
\pi_\eta(\tau\mid x)\propto\pi_0(\tau\mid x)e^{\eta R(\tau)},
\]

\[
A'(0)=C,\qquad
K'(0)=\mathbb E_x\operatorname{Cov}(K,R\mid x),\qquad
U'(0)=100C-0.5K'(0).
\]

These identities describe reweighting, not low-rank adaptation (LoRA) or the behavior of an actual reinforcement-learning optimizer. Group-derived rewards require a frozen reference distribution; the pilot uses a frozen empirical panel and labels its reweighting results accordingly. [INFER]

**Both candidates require complete accounting and evaluation checks.** Report accuracy, input and output tokens, the accuracy–tokens point, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), charging failures and every generation stage. Report active parameters × tokens and measured GPU time as additional cost measures. Claude performs new labeling and execution; Codex reviews retained records. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:PROMPT.md]

**Both candidates retain a later actual-update comparison.** Along a fixed realized parameter direction \(u\),

\[
\theta_\eta=\theta_0+\eta u,\qquad
\Delta A_q=\eta G_q+O(\eta^2),\qquad
\Delta K_q=\eta H_q+O(\eta^2),
\]

where \(G_q=\nabla A_q^\top u\) and \(H_q=\nabla K_q^\top u\) for evaluation population \(q\). Harmful family transfer predicts \(G_{\rm train}>0>G_{\rm unseen}\), with both token derivatives negative. Failed training-family optimization leaves this transfer prediction untested. [OBS:knowledge/claims.jsonl] [INFER]

## 2. Divergent

| Source | Surviving contribution |
|---|---|
| A | Measure fresh accuracy, the fraction of problems with both correct and incorrect attempts, and finished-pair shorter-is-correct accuracy. Low accuracy and scarce mixed outcomes require different interpretations: scarce mixtures can reflect either a capability floor or a ceiling. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] |
| A | Retain the prefix probe as a **forced-finalization intervention**. Compare shortened and full prefixes under identical finalization and decoding, separately measuring the difference from natural completion and answer-budget truncation. It does not isolate removable reasoning. [OBS:reviews/review_of_A.md] |
| A | Retain OR or Euler as possible additional unseen-transfer populations if MathConstruct cannot provide the required precision under an affordable allocation. This remains an S2 population-design question. [OBS:candidates/A.md] |
| B | Distinguish positive residual alignment, negative residual alignment, and equivalence near zero; a confidence interval containing zero establishes none of these by itself. [OBS:candidates/B.md] |
| B | Preserve untouched confirmation families separately from training and diagnostic families. This requirement originated in B, rather than both candidates. [OBS:candidates/B.md] |
| B | For actual updates, retain the unchanged checkpoint, finish-only, shuffled-reward, and gold-correctness controls; evaluate half and full interpolation along each realized update direction and match or report Kullback–Leibler divergence from the initial policy. [OBS:candidates/B.md] |
| Review addition | Calculate majority-reward correctness alignment from the same fresh panel, alongside shortness–modal-membership association. This requires no additional generation and addresses C-0072 (wrong-mode reinforcement), but remains descriptive when repeated answer classes are sparse. [OBS:reviews/review_of_B.md] |

For later training, neither a single shuffled run nor shortening under shuffled rewards uniquely identifies optimizer bias. Finite permutation noise, stochastic updates, and regularization remain competing explanations. [OBS:reviews/review_of_A.md]

## 3. Conflicts

| Unresolved difference | Cheapest resolving action and cost |
|---|---|
| A proposes 276 problems on both 4B and 8B; B proposes an initial 64-problem, 4B screen. Their relative information per GPU-hour is unmeasured. | Measure the intended workload in the bounded dry run, then apply the registered precision and runtime gate. The selected pilot has a hard 4 GPU-hour ceiling; expansion is not authorized by this registration. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| A favors restating the existing model scope; B favors keeping 4B evidence separate from the 8B claims. | Reconcile the claim wording against the recorded model decision during S2, costing 0 GPU-hours. Until then, preserve the existing statements and label all pilot results Qwen3-4B. [OBS:knowledge/claims.jsonl] [OBS:process/directives.md] |
| A’s update diagnostic uses two reward arms and successive training checkpoints; B adds controls and interpolation checkpoints. Neither total-cost estimate is validated. | Retain measured generation throughput and obtain training throughput before registering updates. Documentary comparison costs 0 GPU-hours; training calibration requires a separate bounded registration. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] |
| The proposed screen may distinguish large residual effects but miss historically reported smaller effects. | Compute fresh problem-clustered variance during calibration and stop before the remaining panel if the registered effect is below the computed minimum detectable effect. Calibration is included in the 4 GPU-hour ceiling. [OBS:check_feedback.md] [INFER] |

Selecting the smaller pilot limits exposure while resolving feasibility; it does not establish that the smaller design is scientifically superior. [INFER]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| “MathConstruct cannot confirm a 1-percentage-point noninferiority margin.” | **Fatal overstatement:** the calculation assumes a particular rollout allocation, variance, and family split. More independent rollouts reduce sampling noise; unknown treatment-effect heterogeneity remains. No population-wide impossibility follows. [OBS:reviews/review_of_A.md] |
| Correctness-discordant pairs within one normalized modal answer class. | **Fatal undefined statistic:** deterministic correctness is constant within a correctly normalized answer class. Discordance indicates a normalization or grading problem. [OBS:reviews/review_of_A.md] |
| Prefix-probe gains as proof of redundant reasoning or trainable shortness. | **Fatal attribution flaw:** context length, finalization instructions, decoding, and answer budget change together. Retain the narrower intervention diagnostic. [OBS:reviews/review_of_A.md] |
| Treating 10% accuracy or 15% mixed problems as an established model-kill rule. | Those are proposed screen thresholds. The documented near-zero-validity kill rule concerns proofs, and low mixed frequency can also indicate a ceiling. [OBS:reviews/review_of_A.md] |
| Calling all historical MathConstruct instances statement-and-checker validated. | The inspected historical registration does not supply that certification. Require a manifest and grading checks for the fresh panel. [OBS:reviews/review_of_A.md] |
| Treating historical throughput as measured throughput for the proposed setup. | The historical checkpoint, adapter, sequence limit, and logging configuration differ. [OBS:reviews/review_of_A.md] |
| Three times as many training steps implies three times the token change. | Successive updates change direction and distribution. The local prediction applies along a fixed parameter direction. [OBS:reviews/review_of_A.md] |
| Pilot observations automatically promote hypotheses. | The recorded pilot process prohibits promotion. No supported/refuted status changes follow from this registration. [OBS:process/directives.md] |
| The earlier preregistration’s unset effect, precision, sample, and runtime fields. | The faithfulness checker rejected a non-runnable registration. The replacement below specifies an execution procedure, fixed design constants, and mandatory stop rules. [OBS:check_feedback.md] |

No research hypothesis is killed, and no graveyard proposal is revived. These removals concern invalid interpretations or incomplete designs. [OBS:knowledge/graveyard.jsonl] [INFER]

## 5. Ranked shortlist

1. **Fresh capability and reward screen — register now.** It reuses one panel to establish instrumentation, capability, completion effects, shortness alignment, and majority-reward alignment before training; estimated cost 2–4 GPU-hours, hard ceiling 4 GPU-hours. [OBS:candidates/B.md] [SPEC]
2. **Controlled forced-finalization probe — retain, do not register yet.** A estimates approximately 1 GPU-hour, but prefix-prefill cost, answer serialization, and the matched full-prefix control need calibration from fresh traces. Its apparent information-per-cost advantage depends on the first experiment producing usable traces. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]
3. **Matched actual-update transfer diagnostic — retain, do not register yet.** This directly addresses transfer but requires endpoint-specific power, update specifications, and measured total cost. The candidates’ estimates of roughly 8–16 GPU-hours are unverified and do not authorize a run. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]

**Parking lot:** Retain OR or Euler as an additional transfer population if the affordable MathConstruct allocation cannot resolve the registered accuracy margin. Changing populations also changes the inference target and requires a fresh design. [OBS:candidates/A.md] [INFER]

### Why the top proposal beats the others

The rollout screen supplies the capability, accounting, and variance information required to interpret either follow-up. It can distinguish large completion-adjusted associations without paying for training. Prefix interventions cannot establish training transfer, while an expensive update experiment would be uninterpretable if correctness, capability, or cost accounting were defective. [INFER]

## 6. Knowledge updates

Preserve the existing claim statements and statuses. Add only scope notes; no new empirical claim, citation, or graveyard entry is warranted. [OBS:knowledge/claims.jsonl]

```claims-jsonl
{"op":"update","id":"C-0101","status":"open","notes":"Iteration 47 registers a bounded fresh Qwen3-4B capability and reward-screen pilot following the recorded model-selection decision. The existing Qwen3-8B problem statement remains unchanged; Qwen3-4B observations must be recorded with their separate model and tool-free generation scope. No fresh training benefit is established."}
{"op":"update","id":"C-0103","status":"hypothesized","notes":"Iteration 47 retains the Qwen3-8B negative-transfer hypothesis without a status change. The Qwen3-4B rollout screen does not test actual parameter updates or unseen-family transfer. A later separately scoped update experiment must establish training-family improvement, measure unseen-family accuracy and tokens, and distinguish imprecision from failed optimization."}
```

```concept
flowchart LR
  P["Frozen development problems"] --> Q["Qwen3-4B, no tools"]
  Q --> T["Fresh traces (changed)"]
  T --> G["Offline correctness audit"]
  T --> R["Shortness, finish, majority scores"]
  G --> W["Within-state vs between-state alignment"]
  R --> W
  T --> C["Tokens and execution costs"]
  W --> D["Capability and precision decision"]
  C --> D
```

~~~prereg
# Preregistration — Fresh Qwen3-4B capability and reward screen

- Type: discriminative
- Tier: pilot
- Part and setting: Part B; standard no-check generation, with correctness evaluated offline.
- Target claims: C-0101 (label-free efficiency training), with separately scoped Qwen3-4B observations; C-0103 (unseen-family accuracy loss after efficiency training) is a downstream question and is not tested here.
- Related shared hypotheses: C-0073 (termination explains shortness), C-0077 (difficulty limits correctness signal), and C-0072 (wrong-mode reinforcement).
- Question: Does shortness retain a large correctness association within comparable completion states on fresh tool-free Qwen3-4B MathConstruct attempts?
- Execution ownership: Claude implements and measures; Codex reviews the dry-run artifacts and audits the retained report.
- Queue intent: One pilot ticket after synthesis approval; no training or prefix intervention is included.

## Hypotheses under test & predictions

The constants below are prospective pilot design choices, not measurements. The meaningful residual magnitude and equivalence half-width are both 0.010 on the specified bounded rank-reward covariance scale. The pilot is intended to screen large effects, not resolve every historically reported smaller association. [SPEC]

| Hypothesis | Predicted outcome if true | Outcome against that prediction |
|---|---|---|
| Completion composition explains shortness. | Within-state covariance W is zero while between-state covariance B may be positive. | A resolved nonzero W contradicts the pure completion explanation on this panel. |
| Shortness carries residual correctness information. | W is positive; the large-effect alternative is W at least 0.010. | A sufficiently precise interval excluding that magnitude rejects the registered large-effect alternative, not every positive association. |
| Accuracy-neutral within-state reweighting is plausible. | W lies within [-0.010, 0.010], and the within-state token derivative is negative. | A resolved W outside that band contradicts neutrality at the registered resolution. |
| Shortness rewards harmful abbreviation. | W is negative; the large-effect alternative is W at most -0.010. | A sufficiently precise interval excluding that magnitude rejects the registered large-harm alternative. |

```predictions
setting: no_check
model_scope: Qwen3-4B
primary_metric: within_state_correctness_shortness_covariance
meaningful_effect_W: 0.010
equivalence_margin_W: 0.010
planning_MDE_W: 0.010
planned_problem_count: 64
rollouts_per_problem: 8
completion_only:
  W: 0
large_positive_alignment:
  W_gte: 0.010
large_harmful_alignment:
  W_lte: -0.010
within_state_neutrality:
  W_interval_inside: [-0.010, 0.010]
  token_derivative_upper_bound_lt: 0
power_stop: "Stop before the remaining panel when the dry-run-recomputed problem-clustered MDE exceeds 0.010 or cannot be estimated."
claim_promotion: false
```

## Design

### Population and reproducibility

Use the MathConstruct problem identifiers underlying the historical 276-instance panel from E-0040 (stored-attempt discrimination), without selecting on historical or fresh correctness. Historical membership alone is not a validation certificate. Retain the problem statements, source-problem identifiers, family identifiers, parser, checker, and their revisions. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

Before generation, Claude creates a deterministic manifest:

1. Sort family identifiers by SHA-256 of the string `T06-47|` followed by the family identifier.
2. Assign families cyclically to five buckets. Bucket 0 is untouched confirmation, bucket 1 is diagnostic unseen-family evaluation, and buckets 2–4 are training/development.
3. Select the first 64 development instances in SHA-256 order of `T06-47|` followed by the instance identifier.
4. Record family and independent source-problem counts. If fewer than 64 eligible development instances exist, stop as infeasible under this registration; do not borrow confirmation families.
5. Use only these development instances in this screen. Preserve the other two partitions for future separately registered work.

The split is an execution convention that implements B’s separation of development and confirmation evidence; it is not evidence about family transfer. [SPEC]

### Generation

- Checkpoint: Qwen/Qwen3-4B, thinking enabled, without an adapter. Resolve and record the immutable model and tokenizer revisions before any generation.
- Input: the benchmark statement and its existing answer-format specification, rendered through the checkpoint’s chat template. Retain exact rendered prompts.
- Sampling: temperature 0.6, top-p 0.95, top-k 20, and no additional repetition penalty.
- Output cap: 16,384 generated tokens, including thinking and final output.
- Tools, candidate judging, answer-time checking, and correctness feedback: none.
- Seeds: eight fresh independent generation seeds, 1–8, for every problem. These are generation samples, not independent training replications.
- No continuation sessions, forced finalization, or automatic retry. Infrastructure failures retain their costs and stop the run if complete accounting is unavailable.
- Log full token identifiers and text, chosen-token log probabilities, top-five alternatives where supported, prompt/output token counts, finish reasons, truncation, parser status, failure kind, checkpoint revisions, and execution provenance.
- If the registered logging or context length cannot be supported, stop as infeasible rather than silently changing the setup.

These sampling values operationalize the proposed fixed tool-free pilot; they are prospective settings, not empirically selected improvements. [SPEC]

### Scores and controls

For each problem’s eight attempts:

- Let L be generated-token length.
- Let S = (8 − midrank(L))/7, with shortest lengths receiving the highest score and ties receiving their average rank.
- Let F equal one only for normal termination before the cap with a parsable submitted answer.
- Define termination-controlled shortness reward R = F × S. Unfinished, capped, failed, or unparsed attempts receive R = 0.
- Define Z from the joint recorded finish reason, submission status, and failure kind. Never define Z using correctness.
- Use the frozen parser’s canonical answer representation for modal membership. Exclude unparsed answers from answer classes; resolve tied modal classes by lexicographic order of canonical representation. Record class sizes and singleton prevalence.
- Define majority reward as membership in that selected modal class. This is a diagnostic score, not candidate selection or an actual training run.

Compare shortness with finish-only reward F, majority reward, and shortness scores permuted within each problem and Z stratum. Average shuffled-control summaries over fixed permutation seeds; zero within-state alignment is predicted in expectation, not for every realized permutation. [INFER]

Compute C, W, and B using empirical moments with denominator equal to stratum size, so C = W + B holds exactly for each frozen panel. Empty states have zero weight; singleton states have zero empirical covariance and are reported as information limitations. Report both the all-problem mean and the contributing mixed-problem count. The estimand is the expected eight-rollout-panel statistic, not an unbiased estimate of unlimited-sampling population covariance. [INFER]

### Baseline

The measured generation baseline is the unchanged Qwen3-4B checkpoint under the specified cap. All reward scores use its same attempts.

Reweighted accuracy–tokens points are hypothetical empirical distributions, not measured deployed policies. This diagnostic does not establish superiority over gold-reward training, length-reward training, majority-reward training, or stronger frozen models.

### Known-answer and evaluation checks

Before substantive generation:

- On synthetic trajectories where correctness varies only by termination state, recover W = 0 and the analytically specified B.
- On a synthetic panel with planted positive within-state association, recover its exact empirical covariance; exhaustive within-state permutation must remove that association in expectation.
- Check tie handling, invalid-output reward zeroing, and the identity C = W + B.
- Check reference constructions and known-invalid mutations using the frozen specification and checker; unresolved contradictions stop interpretation.
- Reconcile server token counts with retained token identifiers on the initial ten generated rows.

Claude audits up to 40 fresh outputs selected deterministically within accepted, rejected, and unparsed strata: targets are 15 accepted, 15 rejected, and 10 unparsed. If a stratum contains fewer outputs, audit all available outputs and report the shortfall. Cover disagreement cases where the reward scores favor different attempts. Any unresolved specification or grading discrepancy blocks mechanism attribution; correcting the instrument requires a documented revised registration, not silent outcome-dependent exclusions. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

## Metrics

- Primary: W, the problem-weighted within-state correctness–shortness covariance.
- Secondary: total covariance C, between-state covariance B, corresponding token derivatives, and majority-reward correctness alignment.
- Capability: accuracy, fraction of problems with 1–7 correct attempts, finished/submitted fraction, and accuracy by failure state.
- Pair diagnostic: shorter-is-correct rate among correctness-discordant pairs whose two attempts finished; ties score one-half and eligible problems receive equal weight.
- Descriptive mode diagnostics: shortness–modal-membership covariance and answer-class occupancy. Do not calculate correctness-discordant pairs within a deterministic answer class.
- Accounting: baseline accuracy, input/output tokens, U, active-parameter tokens, GPU time, and failed-attempt costs. Include the accuracy–tokens plot.
- Report family summaries descriptively; do not infer unseen-family transfer.

## Power, dry run, and admission

The previous synthesis reports a historical planning MDE of approximately 0.008 against a residual covariance of 0.0054, and a fresh-design extrapolation near 0.010. Those values are attributed historical calculations on a different setup; they do not certify fresh power. [OBS:prev/synthesis.md]

The run follows a fixed two-step calibration:

1. Generate ten single-rollout rows, one for each of the first ten selected problems. Check instrumentation and throughput.
2. If instrumentation passes, complete those same ten problems to eight rollouts each. These calibration attempts are included in the 64 × 8 maximum, not additional samples.

Ten single attempts cannot estimate within-problem covariance, which is why the second calibration step is required. From the completed calibration groups, Claude records s_D for problem-level W contributions and projects

MDE = 2.80 × s_D / sqrt(n),

where n is the number of independent source-problem clusters in the planned panel. Shared source problems remain clustered. Report a paired problem-clustered bootstrap and the required cluster count (2.80 × s_D / 0.010)^2. Do not substitute rollout count for independent problem count. [INFER]

The variance estimate from this small calibration is uncertain. Degenerate variance, insufficient mixed groups, or an unestimable bootstrap does not count as passing power. Only mixed-outcome problems can supply nonzero empirical correctness covariance; truncated attempts are expected to contribute little because their correctness usually has no variation. Whether that expectation holds on fresh Qwen3 is measured, not assumed. Effective information can therefore be substantially below the nominal 64 problems. [OBS:reviews/review_of_B.md] [INFER]

Proceed to the remaining problems only when all conditions hold:

- Token accounting, grading fixtures, and logging checks pass.
- Projected total execution fits within 4 GPU-hours and 4 execution wall-clock hours.
- Calibration accuracy is at least 10%, and at least 15% of calibration problems have mixed correctness outcomes.
- Fresh projected MDE is at most 0.010 and is estimable.
- A quick Codex pre-flight finds no unresolved execution defect.

The capability thresholds are pilot triage rules adopted from A, not established model-kill criteria. Low mixed frequency at high accuracy triggers a ceiling/information diagnosis, not a capability-floor conclusion. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

If any gate fails, stop before the remaining panel, retain the calibration report, and return to S2. Do not enlarge the sample, loosen the effect threshold, or reinterpret a different endpoint as the primary success criterion.

At completion, report 95% problem-clustered bootstrap intervals with 20,000 resamples. Preserve source clustering. Because continuation depends on calibration and the pilot can reuse those groups, intervals are exploratory rather than confirmatory.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Low fresh accuracy, or too few mixed problems at low accuracy. | The current model/setup has insufficient observed correctness variation for the planned reward diagnostic. | None; record scoped capability observations. | S2 model/setup decision. |
| Few mixed problems despite high accuracy. | The panel may be near a capability ceiling and supplies little alignment information. | None. | S2 population-design decision. |
| MDE exceeds 0.010, strata are uninformative, or intervals remain broad. | The relevant contrast is underpowered or imprecise; no mechanism is falsified. | None. | S2 precision redesign. |
| W resolves positive, with the registered large-effect magnitude retained. | Residual alignment survives completion control on this panel; trainability remains unknown. | None. | S2 interpretation, then design actual updates. |
| W lies entirely within [-0.010, 0.010] and the within-state token derivative resolves negative. | Accuracy-neutral within-state empirical reweighting remains plausible at the registered resolution. | None. | S2, retaining the controlled prefix probe. |
| W resolves negative, with the registered large-harm magnitude retained. | Shortness favors incorrect attempts within comparable states on this panel. | None. | S2 reward-feasibility revision. |
| Raw alignment resolves positive while W meets equivalence. | Completion composition remains an adequate association-level explanation. | None; inform the T01 reward-mechanism thread through the shared report. | S2. |
| Instrumentation, grading, provenance, or runtime checks fail. | The experiment is infeasible as designed or as run, not a falsified scientific hypothesis. | None. | S2 instrument repair. |

A sufficiently narrow interval can reject a registered large-effect prediction without rejecting a smaller effect. An interval crossing zero is not evidence of equivalence. No outcome promotes C-0101 or C-0103.

## Budget

- Estimated GPU-hours: 2–4, unmeasured planning estimate.
- Max GPU-hours: 4 total, including model loading, dry run, calibration, failed work, and remaining generation.
- Max execution wall-clock: 4 hours after resource allocation; queue waiting is excluded and logged separately.
- Max generated panel: 64 problems × 8 attempts.
- No training, 8B reference run, prefix probe, or automatic expansion.
- Use the project job wrapper and retain command, timestamps, return code, elapsed time, allocated GPUs, and logs.
- Stop and release resources when either ceiling is reached. Save partial artifacts and perform cleanup.

## Pseudocode

```text
freeze model, tokenizer, parser, checker, prompts, source IDs, and family split
construct the deterministic 64-problem development manifest
run synthetic covariance, permutation, grading, and accounting fixtures
generate ten single-rollout dry-run rows
if instrumentation or projected runtime fails: stop and report infeasible
complete the first ten problem groups to eight fresh attempts each
Claude computes capability, mixed fraction, clustered variance, and projected MDE
Codex reviews the retained dry-run report and execution configuration
if capability, information, precision, or budget gate fails:
    stop; retain scoped calibration observations; return to S2
generate the remaining frozen groups within both hard ceilings
Claude audits grading strata and computes all registered summaries
report baseline accuracy–tokens, utility, costs, traces, and exploratory intervals
retain claim statuses; release resources and record cleanup
```
~~~

~~~brief
**What changed.** We replaced an incomplete reward-screen registration with one bounded Qwen3-4B pilot and narrowed what the later diagnostics can establish.

**Question.** Can shorter MathConstruct attempts carry correctness information beyond simply finishing, before we spend compute on reinforcement learning?

**Result.** Generate eight fresh attempts on each of 64 development problems, with offline grading and complete token accounting. Compare termination-controlled shortness, finish-only, majority, and shuffled scores. Stop after calibration if capability, precision, instrumentation, or runtime is inadequate.

**Why we think so.** Historical shorter-attempt discrimination is recorded from an audited experiment on another model. The fresh-model mechanisms and power estimates remain reasoning and planning assumptions. Part B still has no fresh measurement of its own in this bundle.

**What would prove it wrong.** Precise negative residual alignment would undermine shortness as a correctness-aligned reward; poor precision would leave the question unresolved.

**Disagreements.** The models differ on panel size, model-scope bookkeeping, and later training controls. The existing Qwen3-8B claims cannot be decided by Qwen3-4B measurements.

**Next.** Submit this single pilot for approval and queue admission, with a hard ceiling of 4 GPU-hours. No experiment has been queued by this response; the previously blocked registration is replaced here. We do not know yet whether fresh alignment is detectable—the bounded calibration is the cheapest check. Continue S2 population and model-scope work while the experiment proceeds.
~~~

The fresh screen addresses the cheapest shared uncertainty before training, while the other diagnostics depend on its artifacts. [INFER]  
Calibration is recorded as passed, but this thread has neither pending experiments nor results in the supplied Run info, so an immediate S8 vote is inappropriate. [OBS:STATE.yaml] [OBS:PROMPT.md]  
S2 can reconcile 4B versus 8B scope and the transfer population without waiting for the proposed pilot. [INFER]

```vote
next: S2
focus: [C-0101, C-0103]
reason: "Clarify the Qwen3-4B scope of C-0101 (label-free efficiency training) and the evaluation population for C-0103 (accuracy loss on unseen families), while the bounded fresh reward-screen pilot proceeds through approval and execution."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```