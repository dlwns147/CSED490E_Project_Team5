# Preregistration — Stored MathConstruct matching prerequisites

- Type: diagnostic.
- Experiment identifier: a fresh identifier must be allocated before locking; E-0049 is occupied by the main thread.
- Target claim: C-0080, availability of stored metadata needed for termination matching.
- Question: Do the frozen MathConstruct OWN-EF records retain enough row-linked metadata to construct outcome-independent, termination-matched candidate pairs?
- Setting: Part B, standard no-check; stored-record inspection only.
- Executor: Claude implements and executes; Codex reviews retained artifacts.

## Hypotheses under test & predictions

This diagnostic distinguishes record-feasibility explanations, not correctness or training hypotheses.

| Explanation | Predicted inventory |
|---|---|
| Required information survives in raw records or linked metadata. | Strict candidate pairs can be constructed with documented field sources. |
| Required information is absent or cannot be mapped reliably. | A completed inventory identifies missing requirements and no strict candidate pairs on the affected scope. |
| Information survives only on a subset. | Strict pairs exist only on an explicitly identified subset. |

For row j on instance i, let A_ij indicate unambiguous identity, valid generated length, documented exact finish, explicit truncation, execution configuration and session-start provenance.

Let K_ij contain instance identity, exact finish, truncation, recorded failure category and execution configuration.

The strict pair indicator is:
M_ijk = A_ij A_ik 1[K_ij = K_ik] 1[documented separate starts].

A nonempty strict manifest means sum M_ijk > 0. It does not imply unequal lengths, correctness discordance or adequate power. [INFER]

## Design

- Manipulated variable: none; enumerate a fixed stored inventory.
- Controlled variables: instance, exact finish, truncation, recorded failure category and execution configuration.
- Strongest simple baseline: the existing reader's documented schema behavior; no answer-quality baseline is evaluated.
- Model / data: files matching tirsubf_OWN_mcong_medium_s{1..12}.jsonl under the full gpu-server mirror /NAS/SJ/POSTECH/nlp/results/x44, together with their task manifest and directly linked generation/session metadata.
- Expected scope: 276 instances and 12 inference seeds, subject to manifest verification; these are not newly observed counts. [OBS:candidates/B.md]
- Seeds: inspect all twelve named inference-seed files; do not interpret filenames as independent runs.
- Proposed implementation path: poc/t01_fields.py, using a new strict reader.

Freeze file paths, hashes and the expected key manifest before constructing pairs. Preserve file offsets and row identifiers. Report missing keys and byte-identical versus conflicting duplicates separately. Deduplicate identical records without counting them as additional attempts; exclude conflicting keys from strict eligibility while retaining every conflicting record.

Required fields:
1. Unambiguous instance–seed identity.
2. Nonnegative integer generated-output token count, with missing distinct from genuine zero.
3. Exact finish value and explicit truncation status.
4. Row-linked checkpoint/model identity, recipe, reasoning effort and tool budget.
5. Row-linked evidence of separate session initialization.

Separate session initialization requires an explicit start record or generation metadata showing distinct initialized sessions without inherited continuation state. Seed numbers alone do not satisfy this condition.

Retain the literal failure-category field and its source. If absent, record unknown; do not infer a new failure label from trace content. Unknown categories limit the controls claimed.

Run-level metadata may fill a required field only with an explicit mapping to the affected rows. Conflicting mappings remain unresolved.

Construct strict candidate pairs from matching metadata only. Do not consult correctness, answer agreement or length ordering.

Also report a lineage-relaxed inventory using the same non-lineage requirements. Tag pairs with unknown or continued lineage separately. This inventory does not authorize a relaxed correctness test.

Availability-only fields:
- Exact statement, final answer, stored correctness and grader version.
- Tool-call counts, logits or token log probabilities.
- Execution logs and all charged token components, including retries and failed work.

Record availability without executing graders, relabeling attempts or reconstructing missing measurements. Missing optional fields do not block completion of the core inventory.

## Known-answer / sanity test

Before real-panel execution, use a hand-specified fixture containing:
- Identical and conflicting duplicate keys.
- Missing and genuine zero-token counts.
- Distinct finish strings collapsed by the old reader.
- Unknown and explicit truncation.
- Different seed IDs sharing one continued session.
- Run metadata covering only part of a file.
- Matching and nonmatching execution configurations.

Declare the expected census and candidate-pair lists directly in the fixture. Every result must match exactly. Changing correctness labels must leave both metadata pair lists unchanged. A fixture failure stops real-panel execution.

No synthetic correctness effect is required for this inventory. A later matched-effect registration must separately validate its inferential pipeline.

## Metrics

- Primary: required-field availability and strict candidate-pair manifest.
- Secondary: exclusions, identity conflicts, metadata mappings, lineage-relaxed inventory and availability of evaluation, trace and accounting evidence.
- Report explicit denominators for every coverage fraction.
- Accuracy: not evaluated.
- Utility U = 100·accuracy − 0.5·thousands of charged tokens: not evaluated.
- Report whether complete accuracy and accounting inputs exist; missing costs never become zero.
- Minimum detectable effect: not applicable to fixed-inventory enumeration. No correctness-effect test is authorized.

A later statistical registration must declare a plausible residual effect and compute MDE ≈ 2.80·s_D/√n using an appropriate source-problem-clustered procedure before the comparison. It must validate whichever inference procedure it retains, rather than repair an abandoned permutation test. Training power additionally requires independent-training variability.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Strict pairs exist. | Metadata prerequisites are available on the reported manifest; endpoint existence and power remain unknown. | No automatic promotion; retain the scoped inventory for audit. | S1: complete the matched-endpoint specification. |
| Strict pairs exist only on a subset. | Only the retained subset has demonstrated prerequisites. | No population or training claim. | S1: assess the restricted endpoint and precision. |
| Completed inspection establishes absent or unresolvable required metadata. | The strict matched endpoint is infeasible on the affected records. | Do not refute termination or reward-transfer hypotheses. | S1: consider the separately specified Euler screen or a recoverable panel. |
| Fixture failure, inaccessible inputs or resource-cap interruption. | Instrument failure or incomplete inspection; absence is not established. | No scientific status change. | S1: repair the specific blocker. |

## Budget

- Max GPU-hours: 0.
- Max execution wall-clock: two hours, excluding queue time, with at most one CPU worker.
- The cap is a planning limit, not measured throughput. [SPEC]
- No generation, training, checker execution or labeling.
- Optional-field discovery stops at the same cap and cannot delay reporting core feasibility.

Run through python -m rloop job or an equivalent approved wrapper retaining jobs.jsonl fields t, cmd, rc, secs and a log. Store the manifest, schema mappings, fixture results, exclusions, pair lists, report, code hash and execution provenance under results/ for the newly allocated experiment.

## Pseudocode

```text
allocate fresh experiment identifier and lock reviewed registration
start recorded job with execution cap
run hand-specified fixture
stop if any fixture output differs from expectation
freeze input paths, hashes and expected key manifest
read records without legacy coercion or silent overwriting
resolve only explicit row-to-metadata mappings
retain duplicate conflicts and unknown fields
construct strict and lineage-relaxed metadata pair manifests
report required-field coverage and optional-field availability
report completed inventory or incomplete-as-run outcome
retain artifacts and stop without computing correctness endpoints
```
