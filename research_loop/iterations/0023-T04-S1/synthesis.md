The candidates agree that storing only a tool response’s first 300 characters can hide printed-answer support, but neither establishes how often that happened in the historical attempts. [OBS:candidates/A.md] [OBS:candidates/B.md] The merged priority is a bounded, zero-GPU check for usable paired historical evidence, followed by a finite-panel logging comparison where authentication succeeds. [INFER] Replay validity, native-field comparability and population precision remain unresolved; this iteration supplies no measurements or claim promotions. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

**Scope and question.** Both candidates address C-0050, the hypothesis that recorded absence of printed-answer support mixes genuinely absent support with support lost during logging. This belongs to Part A, inference-time research, in the standard no-check setting: offline examination of existing execution traces introduces no answer-time checker or new selection method. [OBS:candidates/A.md] [OBS:candidates/B.md]

**The storage mechanism exists; its prevalence is unknown.** Both candidates report that `poc/tir_submit.py` retains response prefixes of 300 characters and code prefixes of 3,000 characters. Both reviews corroborate those implementation statements and report that E-0040, the stored-attempt trace-discrimination experiment, recomputes Euler provenance from retained responses. These are supplied code-review findings, not measurements made during this synthesis. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Separate censoring from its statistical consequences.** Let \(S\) indicate that a fixed matcher detects the submitted answer in the original tool response before the storage cut, \(P\) indicate detection in the stored prefix, and \(Y\) indicate validated correctness. Under one-sided loss, \(P=SB\), where \(B\) indicates retention of detectable support. Writing

\[
s_y=\Pr(S=1\mid Y=y),\qquad
q_y=\Pr(P=1\mid S=1,Y=y),
\]

gives \(\Pr(P=1\mid Y=y)=q_y s_y\). If \(q_0=q_1=q\), then

\[
\operatorname{Cov}(P,Y)=q\,\operatorname{Cov}(S,Y).
\]

Both candidates retain correctness-dependent retention as a competing explanation; finding missed support alone does not distinguish these models. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Begin with historical Euler records.** Both candidates prioritize the Euler panel specified for E-0040: 170 problems with inference seeds 1–6. These are inherited panel specifications, not newly verified availability counts, and inference seeds are not independent problem replications. [OBS:candidates/A.md] [OBS:candidates/B.md]

**Use known-answer controls and preserve uncertainty.** Both candidates propose synthetic outputs with the answer before versus after the cut. Failed reconstruction or unavailable records must remain distinct from evidence that no censoring occurred. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent

### A — Preserve the logging layers

A distinguishes raw execution output, the response returned by the tool, and the stored response prefix. The execution driver and tool can already shorten output before the final storage cut, so a complete pre-storage response is not necessarily complete stdout. The merged diagnostic targets the **300-character storage transformation**, not every possible loss of execution output. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

A also retains a numeric-boundary control: cutting a longer numeral can create a spurious match to a shorter answer. Such cases challenge the one-sided model \(P=SB\) and must be flagged rather than silently counted as retained support. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### A — Authenticate originals and preserve problem weighting

A proposes comparing stored prefixes with original longer responses from the same execution and call. Missing originals remain unknown; selected archive recoverability cannot justify a population claim. The primary endpoint gives each problem equal weight after averaging its eligible attempts, so missing-data bounds must preserve that weighting. [OBS:candidates/A.md] [OBS:reviews/R2.md]

A’s archive-dependent design survives review as logically valid but not yet demonstrated feasible. The synthesis therefore retains it behind a bounded availability check. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B — Retain a prospective fallback

B proposes generating fresh Euler attempts while recording both the pre-storage response and its 300-character prefix. Both quantities would then concern the same new execution, but the resulting frequency would describe the new panel and would not correct historical results automatically. The proposed roughly 60 problems × two inference seeds and 3–5 GPU-hours remain an unpowered sketch with an unverified throughput estimate, not an executable registration. [OBS:candidates/B.md] [OBS:reviews/R2.md]

### B — Retain replay controls as instrument checks

B contributes recorded-positive controls and explicit replay-failure categories, including timeout, missing imports and nondeterminism. These are useful if replay is investigated later, but passing them is not accepted here as authentication of an unseen historical suffix. [OBS:candidates/B.md] [OBS:reviews/R2.md]

### Review-origin addition — Inspect native pre-cut provenance

Review R1 proposes first inspecting rows from `poc/tir_native.py`, whose native `prov` field is reportedly computed before response storage truncation. A had identified that field but warned that it was not interchangeable with E-0040’s recomputed provenance. The native field is retained as a **candidate evidence source**, conditional on establishing its exact matcher, logging layer and row lineage; its availability on the target Euler panel has not been established. [OBS:candidates/A.md] [OBS:reviews/R1.md]

## 3. Conflicts

The following disagreements remain explicit. The merged execution path avoids relying on a disputed inference before its resolving check. [INFER]

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Can replay identify historical support? | B treats prefix agreement as a faithfulness gate. A and R2 require stronger historical authentication. R1 favors replay with additional controls. | Claude checks whether complete code, execution state and original response records exist for the same attempts. A synthetic shared-prefix/different-suffix fixture tests the proposed gate’s limitation. Both fit within the zero-GPU preparation budget; no historical equivalence is presumed. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Can native `prov` supply \(S\)? | R1 proposes an exact paired comparison after matcher controls. A emphasizes that the native and E-0040 matchers differ. | Inspect both matcher implementations and the generating pipeline; test short uncut responses and boundary fixtures. If only empirical short-output agreement is available, report native-field disagreement without calling it an identified censoring rate. Zero GPU-hours; bounded within preparation. [OBS:reviews/R1.md] [OBS:candidates/A.md] [INFER] |
| Can response lengths immediately falsify censoring? | B and R1 favor a cheap length pre-filter. R2 disputes its conditional-probability interpretation and the assertion that exactly 300 characters proves truncation. | Test naturally exact-length outputs and numerals crossing the boundary, then register the bound’s denominator and logging layer. Keep lengths descriptive until those controls pass. Zero GPU-hours; bounded within preparation. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Can restored support rescale previous predictive gains? | B proposes attenuation-based corrections. A limits the identity to covariance; R2 rejects scaling log odds ratios or predictive log-loss gains by \(q\). | A finite probability-table sanity check of the registered expressions is the cheapest mathematical check; actual predictive corrections would additionally require a separately specified reanalysis. Zero GPU-hours; no correction is authorized now. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md] |
| Is the historical comparison available? | A leaves archive availability unknown. R1 considers absence likely from the submission pipeline. R2 requests a bounded search. | Search the documented local results and execution-log locations, plus the NAS mirror if accessible to Claude, and stop at the preregistered time limit. Absence after that search means infeasible within the searched sources, not proof that no archive exists anywhere. [OBS:context/code_pointers.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

The costs above are proposed allocations, not observed runtimes. [SPEC]

## 4. Dropped

“Dropped” here means excluded from this registration because of the stated review objection; it does not erase the competing positions recorded above. [INFER]

| Removed item | Review reason |
|---|---|
| Replay suffixes accepted as original execution evidence solely because prefixes match. | R2 identifies a fatal authentication flaw; truncated code, state and suffix divergence remain unresolved. R1’s preference for enhanced replay remains recorded as a conflict. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Multiplying historical log-loss gains or log odds ratios by a retention factor. | R2 identifies a fatal mismatch between the covariance model and the proposed predictive corrections. [OBS:reviews/R2.md] |
| Immediate rejection of C-0050 when fewer than 2% of recorded negatives have capped outputs. | R2 identifies an incorrect conditional-probability bound and unsupported falsification rule. The 2% and 5% thresholds also lack a derived scientific justification. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Treating an offset pile-up near character 300 as a necessary prediction. | R2 notes that missed support does not require observed positives to accumulate near the cut. Offsets may remain descriptive. [OBS:reviews/R2.md] |
| Treating approximately 400 attempts as a verified sample size or using an independent-binomial precision calculation. | The count was assumed, and repeated attempts share problem clusters. Neither review supplies the required computed clustered power gate. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Automatically including MathConstruct OWN-EF records. | R2 reports that the relevant E-0040 records lack stored tool outputs; an independent source is required before inclusion. [OBS:reviews/R2.md] |
| Promoting censoring, correctness-dependent retention, or selector value immediately after the proposed pilot. | No measurements have occurred, and the pilot process preserves claim statuses. Failure to distinguish \(q_1\) from \(q_0\) would not establish independence. [OBS:process/directives.md] [OBS:reviews/R2.md] |

No graveyard entry is revived. In particular, this logging diagnostic does not revive provenance-gated Progressive-Hint Prompting, the parked policy recorded in G-0007. [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Bounded historical evidence check and paired logging diagnostic — A, supplemented by R1’s native-field lead.** It offers direct attribution to the storage transformation at zero GPU cost where authenticated paired evidence exists, and yields a bounded feasibility result otherwise. [INFER]
2. **Prospective paired logging — B.** Retain as the fallback when historical evidence is unavailable; it requires a separate power calculation, complete logging-layer definition and measured resource estimate. [INFER]
3. **Replay and prefix-length checks — B, restricted by review.** Retain as instrument and coverage checks, not as substitutes for authenticated historical support or standalone falsifiers. [INFER]

**Why the top proposal beats the others.** Comparing two logging representations of the same original execution holds the attempted solution fixed. Replay may change execution, while new generation changes trajectories; the top proposal avoids those changes when the necessary records exist and stops cheaply when they do not. [INFER]

## 6. Knowledge updates

C-0050 remains **hypothesized**. C-0017, the recorded incremental prediction from output support, and C-0018, the recorded prediction beyond multiplicity and effort, retain their existing statuses and numerical results; no pipeline-wide bias correction follows from this synthesis. No new claim, citation or graveyard entry is warranted. [OBS:knowledge/claims.jsonl] [INFER]

A future authenticated correction should inform T03, the shortcut-mode thread, wherever its failure strata use provenance. T02, the selector-versus-acquisition thread, needs notification only where its actual inputs share the affected logging pipeline; a logging correction alone does not establish selector value. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

~~~prereg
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
~~~

~~~brief
**What changed.** We narrowed the provenance question from replaying stored code to checking whether original paired logging evidence can identify historical information loss.

**Question.** Does C-0050 (stored prefixes hiding printed-answer support) occur in the historical Euler attempts, and could that affect how we interpret provenance?

**Result.** First run a bounded check for original longer responses and usable pre-cut provenance fields. Compare them with stored prefixes only when execution identity and matching rules are established. Missing evidence remains unknown.

**Why we think so.** The candidates and reviews report code that stores only the first 300 response characters. That supports the mechanism’s possibility, not its measured frequency. The proposed comparison and its safeguards are reasoning only; no new experiment was run.

**What would prove it wrong.** Complete authenticated coverage with no missed support would reject the storage-loss explanation for that finite panel. A failed matcher or linkage control would invalidate the comparison itself.

**Disagreements.** The models and reviews differ over whether replay controls can authenticate unseen historical output and whether an existing pre-cut provenance flag is directly comparable.

**Next.** Claude performs the zero-GPU evidence check, capped at one CPU-hour and two elapsed hours. We do not know yet whether suitable historical records exist; the bounded search is the cheapest check. If they are unavailable, separately design fresh paired logging. No claims are promoted.
~~~