# Preregistration — Historical provenance evidence and paired logging

This diagnostic asks whether retained Euler output prefixes can be paired with authenticated evidence from before the 300-character storage cut. It first resolves availability and measurement validity, then reports finite-panel results where identification succeeds. It does not authorize a powered population test, code replay, model generation or claim promotion. [INFER]

- Type: diagnostic, pilot tier.
- Target claims: C-0050, the hypothesis that storage truncation hides printed-answer support.
- Question: On the frozen historical Euler panel, what missed printed-answer support can be identified specifically at the 300-character storage layer?
- Executor: Claude implements and measures; Codex reviews the design, implementation and retained evidence.
- Registration status: Proposed; no experiment identifier or lock is asserted.

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| No storage-layer missed support on the frozen eligible panel. | Every identified attempt has M = 0, where M = 1[S=1,P=0]. | At least one authenticated attempt has M = 1. |
| Storage loss is one-sided. | No unambiguous paired record has P=1,S=0 under the same matcher. | A confirmed P=1,S=0 case contradicts the one-sided measurement model. |
| Retention is nondifferential by correctness within a fixed pipeline stratum. | q1=q0 and Cov(P,Y)=q Cov(S,Y). | A valid adequately precise correctness-dependent comparison contradicts those equalities. |

The third row is a retained theoretical prediction, not a confirmatory endpoint in this pilot. Its power, label validation and any equivalence margin must be registered before testing. [INFER]

## Design

- Manipulated variable: Representation of the same response before versus after the 300-character storage cut.
- Controlled variables: Problem, attempt, inference seed, session lineage, execution identity, call ordering, final answer and matcher.
- Strongest simple baseline: The same attempt’s recorded-prefix provenance. This is a measurement comparison, not a new answering policy.
- Model / data: The Euler panel specified by E-0040, the stored-attempt trace-discrimination experiment: 170 problems, seeds 1–6, with source pattern `tirsub3_S0_{euler,eulert}_medium_s{seed}.jsonl`. Availability remains unverified. [OBS:candidates/A.md]
- Seeds: Historical inference seeds 1–6; no new seeds or independent replications are generated.
- Scope: Part A, standard no-check setting.

### Bounded preparation

Claude searches the project’s documented local `results/` and retained execution logs, followed by `/NAS/SJ/POSTECH/nlp/results/x44` if accessible. The project root is `~/SJ/POSTECH/nlp`. Archive discovery stops after 30 minutes of elapsed search time. This is a proposed stopping allocation, not a runtime estimate. [OBS:context/code_pointers.md] [SPEC]

Before endpoint inspection, freeze source paths and hashes, expected problem-seed slots, present rows, eligibility, duplicate conflicts, generating pipeline, call identities and missing fields. A parsable final answer is required for the support endpoint. Missing rows, unparseable answers and absent outputs are reported separately, never zero-filled. Conflicting duplicate records remain unresolved rather than being overwritten. [INFER]

Inspect the native `prov` field as an additional source lead. Do not merge native and submission rows or substitute a native flag for S until its source execution, matcher and logging layer are established. Agreement between matchers on short outputs is a control, not a blanket certificate of equivalence on unavailable long outputs. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

For historical response pairs, require an original record linking the same attempt and call, consistent source/version information, and exact agreement between the stored prefix and the corresponding beginning of the longer response. Text-prefix agreement alone is insufficient authentication. Missing call coverage leaves attempt-level support unknown unless an authenticated call already establishes S=1. [INFER]

### Measurement definitions

S is detection of the submitted answer in the authenticated tool response immediately before storage truncation; P is detection in the stored prefixes. Both use the frozen E-0040 Euler matching semantics. S does not mean complete raw stdout or mathematical justification of the answer. [OBS:candidates/A.md] [INFER]

If a cut can alter a numeric token into a different match, retain the ambiguity explicitly. Do not force such cases into P=S B, and do not silently change the matcher after inspecting outcomes. A matcher repair requires a separately versioned design. [INFER]

### Known-answer / sanity test

Before historical endpoint computation, test:

- The answer appears entirely before the cut.
- The answer appears only after the cut.
- The answer appears nowhere.
- A numeric token crosses the cut.
- Digit-grouping variants exercise both matcher implementations.
- Multiple calls contain support in only one response.
- A response says only `submitted`.
- An output naturally has exactly 300 characters.
- Two different responses share the same prefix but have different suffixes.
- An apparent pair has mismatched execution or call identities.

The fixtures must recover their stipulated detection states or flag the intended ambiguity. They validate the instrument, not real-data censoring prevalence. [INFER]

## Metrics

### Primary

For problem i, let A_i be its frozen eligible stored attempts and m_i=|A_i|. For each attempt define M_ij=1[S_ij=1,P_ij=0].

On fully identified problems:

D_i = (1/m_i) sum_j M_ij.

The finite-panel endpoint is the mean of D_i over problems with eligible stored attempts, giving each problem equal weight. Report the matched-subset result separately from the full eligible-panel bounds. [INFER]

For partial identification, assign each attempt an interval [l_ij,u_ij]: an identified M has equal endpoints; unresolved M has [0,1], narrowed only by established logical information. Then report:

L = (1/n) sum_i [(1/m_i) sum_j l_ij],
U = (1/n) sum_i [(1/m_i) sum_j u_ij].

These are identification bounds, not confidence intervals. Problems with no eligible stored attempts remain outside this estimand and are explicitly reported as uncovered. [INFER]

### Secondary

Report source coverage, both directions of paired disagreement, response lengths, answer offsets when available, finish reasons, truncation indicators, execution lineage and missing fields. Native-field discrepancies remain a separate instrument result unless matcher comparability is established. [INFER]

Retain q1−q0, support–correctness covariance and correctness-discordant-pair discrimination as deferred endpoints. Correctness-dependent interpretation requires an audit of the problem specification, gold answer and grader disagreements; unresolved labels remain unknown. If a correctness class contains no identified supported attempts, its retention estimate is undefined, not zero. [OBS:candidates/A.md] [OBS:reviews/R2.md] [INFER]

### Accuracy, tokens and utility

Report the analyzed panel’s existing answer accuracy and token accounting alongside its logging measurements. Use validated correctness where available; label recorded grades explicitly otherwise. Keep generated, tool-input and prefill token fields separate until their overlap and billing semantics are reconciled. Sum every incurred stage once, including discarded failed work; do not silently equate `out_tokens` with total cost. If full accounting is unavailable, report the missing components and mark fully charged utility unavailable. [OBS:reviews/R2.md] [INFER]

Where accounting is complete, report accuracy, mean charged tokens and U=100·accuracy−0.5·ktok, with ktok measured in thousands of charged tokens. The pre-cut and prefix representations have identical answers and incurred tokens, so their accuracy–tokens points and utility are identical. No method gain is inferred. Logits absent from the stored records remain unavailable. [INFER]

### Precision gate

This registration permits finite-panel identification and feasibility preparation only. It supplies no numerical population minimum detectable effect because neither the problem-level variance nor an independently justified plausible prevalence effect is available. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Before any confirmatory extension, register the independent calibration source, plausible effect, eligible population, strata, interval procedure and multiplicity handling, then compute:

MDE ≈ 2.80 s_D / sqrt(n),

with problem clusters retained intact in paired bootstrap resampling. If MDE exceeds the plausible effect, redesign rather than run the confirmatory test. A zero-event bootstrap is not evidence of zero population uncertainty, and an interval containing zero for q1−q0 does not establish independence. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| An authenticated missed-support case passes all controls. | Storage-layer censoring occurred in that execution; prevalence and predictive impact remain unresolved. | None in the pilot. | S2 observation and gap analysis. |
| The complete eligible frozen panel has M=0 throughout. | No missed support was found at this storage layer on that finite panel; broader execution-output loss remains separate. | None in the pilot. | S2 with the scoped negative observation. |
| Only a selected subset is authenticated. | Report its result and equal-problem-weighted identification bounds; no population extrapolation. | None. | S2 if informative; otherwise S1 for the prospective fallback. |
| Original records are unavailable within the bounded search, or authentication fails. | Historical comparison is infeasible within the inspected sources. | None; C-0050 remains hypothesized. | S1 to register the prospective fallback. |
| Boundary controls or matcher comparability fail. | The affected measurement is infeasible under the registered instrument. | None. | S1 instrument repair. |
| A later registered inferential interval cannot distinguish the competing predictions. | The endpoint is imprecise, not evidence of equality or absence. | None from imprecision. | Redesign or stop that contrast. |

## Budget

- Max GPU-hours: 0.
- Max CPU allocation: 1 CPU-hour.
- Max wall-clock: 2 hours, including a 30-minute archive-discovery limit.
- These are proposed caps, not measured costs. Reaching a cap produces a partial or infeasible report; it does not authorize replay or fresh generation. [SPEC]
- Execute through `python -m rloop job` or the established wrapper retaining command, timestamps, return code, duration and logs. Preserve manifests, controls and evidence under the assigned experiment’s results directory. [OBS:process/directives.md]

## Pseudocode

```text
Claude freezes the source manifest and eligibility rules.
Claude runs synthetic matcher, boundary and identity controls.
If controls fail:
    report instrument infeasibility and stop.

Claude performs the bounded historical-evidence search.
Claude records native provenance as a separate source lead.
Claude authenticates candidate response pairs by execution and call.

For each frozen eligible attempt:
    determine P;
    determine S only where original evidence identifies it;
    otherwise retain S as unknown;
    retain boundary ambiguity and missing-call coverage.

Claude reports finite-panel paired outcomes, coverage and bounds.
Claude reports existing accuracy, trace fields and reconciled costs.
Claude does not replay code, generate attempts or promote claims.
Codex reviews the implementation and retained audit evidence.
```
