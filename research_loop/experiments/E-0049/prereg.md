# Preregistration — E-0049: Euler identification and precision preparation

- Type: diagnostic.
- Part and setting: Part A, inference-time answering without an external checker or self-built test. Correctness validation is offline only.
- Target claims: C-0057 (restricted acquisition ceilings), C-0059 (failure-associated rescue opportunity), C-0047 (late information, restricted to the binary partition), and C-0048 (grading or accounting distortion).
- Question: What can the frozen Euler panel identify about a failure-partition acquisition ceiling relative to 2.0 utility units above retaining the first attempt?
- Status: Proposed replacement registration; the existing E-0048 lock does not authorize this design.
- Execution owner: Claude implements, extracts, validates, and measures. Codex reviews code and retained artifacts.
- Boundary: No model generation, learned answering method, population hypothesis test, or automatic scientific claim promotion.

## Hypotheses under test & predictions

These are targets for subsequent powered discrimination, not claims this preparation can automatically decide. [INFER]

| Hypothesis | Predicted outcome | Contradictory outcome |
|---|---|---|
| C-0059, failure-associated opportunity | Population ceiling A exceeds 2.0 utility units and rescue-rate advantage R is at least 0.10. | A valid powered ceiling upper bound below 2.0, or a rescue interval inside [-0.05, 0.05], meets the existing scoped falsifier. |
| C-0047, restricted late-information explanation | A is below 2.0 while same-payoff hindsight ceiling H exceeds 2.0. | A validated useful early-partition opportunity contradicts this restricted prediction only. |
| C-0048, evaluation/accounting distortion | Recorded A exceeds 2.0 but corrected A is at most 2.0 after recomputing cell choices. | A valid bound on all relevant corrections preserves the useful margin; a clean small sample alone is insufficient. |

## Design

- Manipulated variable: None; retrospective accounting.
- Controlled variables: Population, cyclic pairing, selector, binary failure semantics, full-cost convention, sampling seed, audit cap, and artifact versions.
- Model/data: Stored gpt-oss computation attempts on 170 Project Euler problems.
- Seeds: 1–6; pairs 1→2, 2→3, 3→4, 4→5, 5→6, 6→1. Average rotations within each problem. Rotations are not independent replications.
- Baseline: ONE, retaining attempt 1, defines the payoff comparator. Report matched ASC-2, agreement-based continuation, and PHP, Progressive-Hint Prompting, separately.
- Historical reproduction: ONE must reproduce 51.5% accuracy and 10.50 thousand tokens under the original six-seed aggregation and recorded accounting. This checks implementation consistency, not label validity. [OBS:experiment/prereg.md] [OBS:experiment/results/euler_failure_diagnostic.py]

### Inputs and execution contract

Use the exact population and raw-file hashes in the retained `experiment/results/manifest.json`. Resolve the Euler and eulert files named `tirsub3_S0_{set}_medium_s{seed}.jsonl` for seeds 1–6 through the existing loader. Preserve set-qualified problem identifiers. Missing or duplicate required rows stop the original-panel endpoint; no seed substitution is permitted. [OBS:experiment/results/manifest.json]

The proposed replacement implementation is `poc/euler_identification_diagnostic.py`, with modes `freeze`, `sanity`, `inventory`, `auditsample`, and `report`. This is an implementation contract, not an assertion that the replacement exists. Each mode accepts explicit `--manifest` and `--out` paths; `report` also accepts `--corrections`. [INFER]

Claude executes each mode through a job wrapper that records timestamp, exact command, actual return code, elapsed seconds, and unfiltered log. The wrapper must propagate process failures. Freeze resolved input paths, population, parser and dependency hashes, script hash, and execution-lineage evidence; subsequent modes enforce them. Preserve a scoped change inventory. [OBS:experiment/audit_codex.md] [INFER]

Required output artifacts:

- `manifest.json`: frozen inputs, dependencies, population, script, and lineage evidence.
- `sanity.json`: each production-fixture result and baseline-reproduction result.
- `inventory.json`: failure counts, problems containing failures, per-problem failure membership, unknown metadata, finish reasons, truncation, generated lengths, full costs, provenance and logprob availability.
- `audit_sample.jsonl`: pair identifiers, stratum sizes, and inclusion probabilities, retained separately from the blinded audit view.
- `corrections.jsonl`: attempt identifier; recorded label; validated label or null; validation status; evidence reference; recorded and validated cost or null; unresolved reason.
- `report.json` and `report.md`: recorded, partially corrected, and bounded results; precision summaries; matched baselines; endpoint disposition.
- `jobs.jsonl`, complete logs, and change inventory.

These filenames and modes complete the executable contract requested in review; they add no scientific endpoint. [OBS:reviews/R1.md] [INFER]

### Failure semantics and costs

A process failure is a documented timeout, generation truncation, code error, or absent parsable final answer. Failure takes precedence over an accompanying submission. Missing flags establish normal completion only when the logging schema warrants that interpretation. Unknown required metadata remains unknown and makes the affected original-panel endpoint infeasible. [OBS:experiment/prereg.md]

Generated length determines which attempt is shorter. Fully charged cost includes every incurred stage and failed work; generated length must not silently substitute for total cost. Retain execution provenance, finish reasons, failure kinds, truncation, and stored logprob availability without reconstructing absent confidence signals. [OBS:experiment/audit_codex.md]

### Payoff and identification bounds

Let S = 1 when attempt 2 has fewer generated tokens than attempt 1, Yj denote specification-valid correctness, and K2 denote fully charged second-attempt tokens in thousands.

D = 100*S*(Y2-Y1) - 0.5*K2.
m_z = mean over problems of the within-problem mean of 1{Z=z}*D.
A = max(m_failure,0) + max(m_normal,0).
H = mean(max(D,0)) with the same problem weighting.

For each uncertain label, enumerate its possible binary values. Independently validated labels are fixed; all other labels remain free in conservative bounds. Recorded grades support descriptive estimates, not automatic validation. Compute pairwise lower and upper payoffs, aggregate them with the same weights, and propagate the positive-part function to bound A. Shared-attempt constraints may make these pairwise bounds loose, but not falsely narrow. [INFER]

An empty failure cell contributes zero to A. Report R descriptively only when both wrong-first-attempt denominators are nonzero; otherwise record it as undefined. No rescue confidence interval is fitted in this preparation. [INFER]

### Bounded evaluation audit

After the sanity and provenance guards pass, sample at most 40 ordered pairs: up to 10 from each failure-status × recorded-correctness-discordance stratum. Sort strata and pair keys lexicographically, then sample uniformly without replacement using PCG64 seed 20261213. Audit all pairs in smaller strata and do not redistribute unused places. Retain inclusion probabilities. [OBS:experiment/prereg.md]

Claude validates both answers, the gold answer, and specification, blinded to selector decisions and estimated payoff. Apply a verified correction everywhere an attempt recurs. Conflicting or incomplete judgments remain unresolved. Report recorded-label estimates, partially corrected estimates, and conservative bounds separately. [INFER]

If initial conservative bounds already put the finite-panel ceiling below 2.0, further labeling is unnecessary for that narrow conclusion. Otherwise retain the fixed audit cap; no discretionary “optimistic resolution” stopping calculation or audit expansion is introduced. [OBS:candidates/B.md] [OBS:reviews/R1.md]

### Known-answer / sanity tests

Exercise production pairing, payoff, aggregation, and bounds functions:

1. Enumerate binary correctness combinations with attempt 2 shorter, tied, and longer; use explicit zero and positive acquisition costs. Verify retention and full charging against independent expected values.
2. Use an empty-failure fixture with positive normal-cell contribution; A remains defined while the relevant conditional rescue comparison is undefined.
3. Supply known labels, hide them, and restore them. Bounds must contain the known ceiling and collapse when all labels are restored.
4. Include a synthetic known-answer fixture with A = 3.0 utility units and a zero-ceiling fixture. These test exact accounting and bounds, not statistical power.
5. Verify max(0, mean(D)) ≤ A ≤ H within 10^-9.
6. Enforce historical ONE reproduction before real-data endpoint computation.
7. Inject a deliberate input/check failure and verify that the process exits unsuccessfully and dependent modes cannot continue.

These are proposed fixtures, not new measured results. [INFER]

## Metrics

- Primary: Finite-panel A bounds relative to 2.0 utility units above ONE, with recorded and partially corrected estimates separately labeled.
- Secondary: Cell contributions, descriptive H and R, audit corrections, unresolved labels, and trace inventories.
- Baselines: Accuracy, fully charged mean tokens, U, and matched paired accuracy/token/utility differences. Keep PHP’s seed-5 base and `php_eul_s73` records separate from six-rotation comparisons; explicitly mark unavailable matched records.
- Trade-off: Provide a descriptive accuracy–tokens comparison. Do not plot oracle ceiling A as achieved method performance.

### Precision preparation

No numerical Euler minimum detectable effect is available from the supplied stopped run. This registration obtains planning quantities and performs no confirmatory population test. [OBS:experiment/exec_stdout.md]

For each linear cell contribution, retain problem-level standard deviation s_z and bootstrap standard error SE_z from 2,000 whole-problem resamples using PCG64 seed 20261213:

MDE_z ≈ 2.80*s_z/sqrt(170) ≈ 2.80*SE_z.

Report these as approximate linear-component minimum detectable effects, conditional on the stated label/accounting convention. Never divide SE_z by sqrt(170) again or call these the minimum detectable effect of nonlinear A. No bootstrap confidence interval for A or R is used for scientific decisions here. [INFER]

Any later confirmatory registration must calibrate its actual decision, including distance from the 2.0 threshold, against a coherent payoff model and measured variability. If its detectable effect exceeds the defensible plausible effect, do not run it. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Missing required inputs, lineage, semantics, costs, or failed production/reproduction guard | The affected diagnostic is infeasible as specified. | None. | S1 documents the exact blocker and bounded repair cost. |
| Conservative finite-panel bounds cross 2.0 after the capped audit | Identification remains validation-limited. | None. | S1 records the unresolved cost and compares targeted validation with the MathConstruct fallback. |
| Conservative bounds lie wholly below or above 2.0 | A scoped finite-panel conclusion is available, without population inference. | No automatic promotion or refutation. | S2 observation/gap review. |
| Precision preparation cannot justify a plausible later population decision | The proposed scientific comparison is underpowered; the hypotheses are not falsified. | None. | Compare a costed redesign with the fallback; no automatic repeat. |
| Opportunity and plausible precision survive preparation | A later powered discrimination may be worthwhile. | None. | S2 review, then a separate confirmatory registration if justified. |

Neither automatic retirement nor unlimited redesign is established by the synthesis. The capped artifacts provide the evidence needed for that unresolved choice. [INFER]

## Budget

- Max GPU-hours: 0.
- Max analysis CPU time: 4 CPU-hours.
- Max audit effort: 4 person-hours.
- Max elapsed wall-clock: 8 hours.
- These are caps, not measured runtime estimates.
- At a cap, preserve partial artifacts and report incompleteness. Do not generate attempts, expand the audit, overwrite E-0048, or edit another session’s files.

## Pseudocode

```text
freeze exact input paths, hashes, population, dependencies and lineage
run production fixtures and enforce historical baseline reproduction
halt dependent work on any required guard failure
inventory traces without correctness-based selection
compute initial conservative finite-panel bounds
if bounds do not already exclude useful finite-panel opportunity:
    select the frozen capped audit sample
    Claude validates answers, gold, specification and costs
    ingest corrections consistently across recurring attempts
report recorded estimates, partial corrections and conservative bounds
estimate linear-component precision using whole-problem resampling
report matched accuracy, tokens and utility baselines
retain complete logs, correction evidence, limitations and disposition
```
