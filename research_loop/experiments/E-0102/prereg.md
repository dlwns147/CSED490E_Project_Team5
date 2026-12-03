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
