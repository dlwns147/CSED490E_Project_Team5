The candidates agree that stored-record feasibility must be checked before interpreting the shorter-attempt signal as a reinforcement-learning reward. They disagree about whether the matched correctness test is sufficiently specified to run immediately after that check; the reviews also disagree about the severity of its remaining defects. This synthesis registers their shared metadata diagnostic, preserves the conditional matched test and other follow-ups as deferred designs, and makes no new empirical or training-benefit claim. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

**Scope and immediate question.** Both candidates address Part B, reinforcement learning in the standard no-check setting: the model receives no external correctness check at answer time. Their shared immediate target is **C-0080 (availability of stored metadata needed for termination matching)**, a prerequisite for testing **C-0073 (termination explains the shorter-attempt signal)**, **C-0075 (reward evaluation and accounting artifacts)** and the information premise of **C-0071 (correctness-aligned reward transfer)**. [OBS:candidates/A.md] [OBS:candidates/B.md]

**A new reader is necessary.** Both candidates and reviews report that the existing `poc/discord.py` reader overwrites repeated instance–seed keys, converts missing output-token counts to zero and collapses finish strings to a submitted-status Boolean. These reported code behaviors do not establish the frequency of affected records; the proposed census must determine that separately. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**The panel is specified, but its availability is unresolved.** The target is the stored MathConstruct OWN-EF inference recipe, expected to cover 276 instances and 12 inference seeds. These are manifest expectations, not counts verified in this synthesis. The supplied context identifies the full mirror on gpu-server and describes the local copy as partial. [OBS:candidates/B.md] [OBS:context/code_pointers.md]

**Offline signal is not training benefit.** A valid shorter-attempt comparison could establish residual ranking information on a specified stored population. It would not establish that optimizing a shortness reward improves computation, that the result transfers between model sizes, or that a training comparison has adequate precision. **C-0078 (training-comparison underpower)** therefore remains unresolved. [OBS:knowledge/claims.jsonl] [INFER]

**Outcomes must remain distinct.** Missing required metadata makes the proposed matched endpoint infeasible on affected records. An interval containing chance is imprecise, rather than evidence that termination explains the signal. A selected eligible subset cannot establish a full-panel or population conclusion. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## 2. Divergent

### A — Retained follow-up components

**Conditional matched correctness test.** A proposes running the matched shorter-attempt endpoint immediately after a successful census. Preserve its same-instance comparison of matched and unmatched rates, source-problem clustering, and trace readout of generated length, termination and tool calls. Also preserve its synthetic termination-only plant, which is intended to show an unmatched association disappearing after matching. The statistical phase remains deferred because its label bounds and prospective power gate are disputed. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The trace readout could inform **C-0053 (confident shortcut mode, owned by thread T03)** if short attempts also have fewer tool calls. It must not become a duplicate investigation of that thread’s mechanism. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl]

**Frozen modal-target reward screen.** A retains a zero-GPU Euler follow-up for **C-0072 (wrong-mode reinforcement)** and **C-0081 (replicator covariance reward screening)**. Seeds 1–3 construct a frozen modal answer; seeds 4–6 evaluate the reward. This separation avoids evaluating the target on the samples that selected it. [OBS:candidates/A.md] [INFER]

For correctness \(Y\), frozen reward \(R\), correct-answer probability \(p\), modal-answer probability \(q_m\), and modal correctness \(y_m\),

\[
\frac{d\,\mathbb E[Y]}{dt}=\operatorname{Cov}(R,Y),
\qquad
\operatorname{Cov}(\mathbf 1[A=m],Y)=q_m(y_m-p)
\]

under the stated replicator dynamics. A wrong modal target consequently gives covariance \(-pq_m\); the useful empirical question is its magnitude and prevalence, rather than verification of the identity. [OBS:knowledge/claims.jsonl] [INFER]

Preserve the proposed comparison with gold-reward covariance and shorter-attempt reward covariance, together with reward–token covariance. Before registration, specify modal ties, malformed answers, reward scaling, covariance estimation and nonoverlapping decision thresholds. A weak frozen-target screen cannot remove the required measured majority-reward training baseline or establish that adaptive training fails. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

**Gradient decomposition.** Preserve A’s distinction between local correctness–reward gradient alignment and cross-problem contributions. For a specified update with learning rate \(\eta\), optimizer operator \(P\), correctness gradient \(g_Y\), and reward gradient \(g_R\),

\[
\Delta \mathrm{accuracy}
=\eta g_Y^\top P g_R+O(\eta^2).
\]

The decomposition is relevant to **C-0074 (shared-parameter reward interference)**, which remains parked. The proposed curvature discriminator is not retained as an executable test. A’s approximately 6 GPU-hour estimate remains unverified; its proposed five-problem timing check would establish throughput only, not training-run variance. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md] [INFER]

### B — Retained instrument safeguards

**Outcome-independent pair construction.** Candidate pairs must be determined without correctness, answer agreement or shorter-versus-longer direction. This separates metadata feasibility from the later correctness-discordant endpoint. [OBS:candidates/B.md] [INFER]

**Row-level provenance.** Run metadata may supply fields only through an explicit mapping to individual rows. Distinct seed filenames alone do not establish separate session starts, and a normal finish string does not establish absence of truncation. Continuations and unknown lineage remain separately identified. [OBS:candidates/B.md] [INFER]

**Bounded scope and interpretable failure.** Separate metadata required for matching from availability-only fields such as logits, evaluation artifacts and complete accounting. Missing optional fields must not expand the census into an unbounded provenance investigation. A resource-cap interruption is incomplete inspection, not evidence that metadata were never retained. [OBS:candidates/B.md] [OBS:reviews/R1.md]

**Identifier correction.** **E-0049 (the main thread’s active locked experiment)** cannot identify this thread’s proposed diagnostic. A fresh identifier and its own registration lock are required. [OBS:STATE.yaml] [OBS:knowledge/prereg_locks.jsonl]

## 3. Conflicts

The following disagreements remain unresolved; choosing the shared census for immediate registration does not establish that either disputed scientific design is valid. [INFER]

| Conflict | Positions | Cheapest resolving action and cost |
|---|---|---|
| Census alone or conditional scientific endpoint | A and review R2 favor a single gated job to avoid another design-only iteration. B and review R1 favor the census because the endpoint remains underspecified. | Complete the common census, then review an exact endpoint specification against its retained manifest. Census cap: 0 GPU-hours and two hours of execution; endpoint-review time is not yet measured. |
| Unresolved-label bounds | A describes favorable and unfavorable assignments as extrema. R1 calls this fatal; R2 calls it serious but repairable. | Specify one consistent label per shared attempt and prove the extrema while recomputing discordance eligibility, or replace the bounding procedure with a justified validation estimator. Start with a finite counterexample or proof review; 0 GPU-hours, duration unknown. |
| Prospective power | A uses the matched endpoint’s own bootstrap and the unmatched effect as its planning alternative. Both reviews object; R2 suggests a smaller planted alternative. | Freeze the estimator and residual planning effect, then calibrate source-problem-clustered inference before the scientific comparison. A numerical minimum detectable effect is presently unavailable; 0 GPU-hours, CPU cost unknown. |
| Strict versus relaxed lineage requirements | B requires documented separate sessions. R2 requests a relaxed metadata inventory to show what strict matching excludes. | Report strict candidate pairs and a separately marked lineage-relaxed inventory without correctness analysis. Include this within the census cap; relaxed rows do not become independent replications. |
| Gradient curvature discriminator | A proposes slopes near one versus two; R1 rejects the bridge between dynamics and parameter gradients, while R2 identifies unstated calibration and measurement-error assumptions. | Specify the optimizer, parameterization, reward calibration and gradient estimators, then derive predictions for that same update. This is a zero-GPU derivation review; further timing or alignment measurements need separate registration. |

These conflicts and proposed repairs come from the candidate and review documents; none has been settled by a new measurement here. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

| Removed from executable scope | Review reason |
|---|---|
| A’s claim that “all favoring shorter/longer” provides valid worst-case label bounds | Shared attempts and label-dependent eligibility make the extrema undefined as specified; R1 treats this as fatal, and R2 also requires repair. |
| A’s retrospective power gate | Computing precision after the endpoint and using the unmatched effect does not establish prospective power for the residual matched effect. |
| A’s slope-one-versus-slope-two model decision | Replicator dynamics and adapter-gradient geometry are different update models without a specified bridge; nonpositive alignments and boundary difficulty estimates also invalidate the proposed logarithms. |
| Reuse of “E-0049-min” | The identifier conflicts with the main thread’s existing experiment and lock. |
| Inferring training-baseline failure from near-zero frozen-target covariance | An offline frozen reward screen does not establish the behavior of adaptive majority-reward training. |
| Treating timing as resolving training-comparison power | Throughput does not estimate variability between independent training runs. |

These are design exclusions, not empirical refutations or graveyard entries. Neither review alleges fabricated citations, and no graveyard proposal is revived. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Stored MathConstruct metadata census — register now.** Both candidates support this zero-GPU prerequisite; it can yield an interpretable feasibility result without depending on the disputed correctness estimator. [INFER]
2. **Matched shortness test, with frozen-target Euler screen as a fallback — defer.** The former addresses the leading reward premise; the latter preserves A’s inexpensive alternative if MathConstruct matching fails, but each needs a separately completed statistical specification. [OBS:candidates/A.md] [INFER]
3. **Local and cross-problem gradient alignment — defer.** Preserve the scientific question, but derive predictions for the actual update and establish endpoint-specific precision before spending GPU time. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

The top proposal wins on immediate executability and cost, not because metadata availability is itself evidence of a useful reward. The competing preference for faster conditional execution remains recorded above. [INFER]

## 6. Knowledge updates

No empirical status changes, new claims, references or graveyard additions are warranted. The following note records the narrower proposed registration while leaving the metadata question open. [INFER]

```claims-jsonl
{"op":"update","id":"C-0080","status":"open","notes":"Iteration 19 proposes a bounded metadata-only census of the stored MathConstruct OWN-EF panel using a fresh experiment identifier. The census constructs outcome-independent candidate pairs with explicit row-level termination, execution-condition and session-lineage mappings. Nonempty candidate pairs establish metadata prerequisites only, not correctness discordance, statistical power or reinforcement-learning benefit. The conditional matched correctness test remains deferred because label-bound validity and prospective power are unresolved. No new measurement or empirical status change is reported."}
```

~~~prereg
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
~~~

~~~brief
**What changed.** Both models agree on a bounded metadata check, while the matched correctness test remains disputed and no new scientific result is established.

**Question.** Can stored MathConstruct attempts support a fair test of whether shorter answers remain more often correct after matching how attempts ended?

**Result.** The immediate registration addresses C-0080 (availability of matching metadata). It checks identity, generated length, termination, execution conditions and session lineage, then constructs candidate pairs without consulting correctness. A successful check establishes prerequisites only.

**Why we think so.** Both candidates and reviews identify information-losing behavior in the existing reader. This is code-review evidence, not evidence that the underlying records contain those defects. We do not know yet whether the necessary metadata survive; the cheapest check is the proposed inventory.

**What would prove it wrong.** A completed inventory showing that required metadata cannot be recovered would rule out the strict matched comparison on those records.

**Disagreements.** One model favors immediately continuing into the correctness test. The other favors stopping after metadata inspection. The reviews disagree about whether unresolved label bounds and gradient-model assumptions are fatal or repairable.

**Next.** Claude implements the census under a fresh experiment identifier after review: zero GPU-hours and at most two hours of execution. Preserve the matched test, Euler reward screen and gradient decomposition as follow-ups requiring their own completed specifications.
~~~