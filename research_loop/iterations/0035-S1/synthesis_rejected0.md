The candidates converge on a matched, fully logged Euler comparison of hinted and fresh second attempts, with evaluation validation attached. The reviews preserve that scientific question but disagree about the design’s readiness; neither establishes the endpoint-specific power or complete execution cost required to run it. This synthesis retains the proposed experiment and useful companion diagnostics without treating speculative planning figures as measurements or promoting any claim. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### Main question and experimental setting

Both candidates prioritize **C-0085 (why hinted and fresh second attempts differ on Euler)** and **C-0088 (execution confounding explains the historical contrast)**. Their common design uses the 170-problem Project Euler population and gpt-oss-120b, with a shared first attempt followed by a fresh attempt and an attempt conditioned on the first answer. This belongs to Part A, inference-time answering, in the standard no-check setting; correctness validation occurs offline. [OBS:candidates/A.md] [OBS:candidates/B.md]

The comparison must match the checkpoint, sampling parameters, generation and tool limits, reader, backend, and execution conditions. Fresh execution sessions and retained lineage are necessary to distinguish new attempts from continuations of historical sessions. [OBS:candidates/A.md] [OBS:candidates/B.md]

**E-0049 (the stored Euler acquisition diagnostic)** cannot supply valid failure-partition or fully charged endpoints: its executor withdrew those endpoints because necessary metadata and retry costs cannot be recovered. Its retained report is descriptive, and the audit still identifies contradictory machine-readable validity flags and incomplete execution guards. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

### Measurements and interpretation

Both candidates retain rescue and breakage measurements. Let \(Y_1\) be first-attempt correctness and \(Y_H,Y_F\) be raw hinted and fresh second-attempt correctness. Define

\[
p=P(Y_1=1),\quad
r_T=P(Y_T=1\mid Y_1=0),\quad
b_T=P(Y_T=0\mid Y_1=1).
\]

Then

\[
\Delta a=E[Y_H-Y_F]
=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

The two terms distinguish rescue of wrong first attempts from preservation of correct first attempts. This identity is an accounting decomposition, not evidence for a causal hint-adoption mechanism. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

| Restricted explanation | Quantitative prediction | Contradictory observation |
|---|---|---|
| Pure execution confounding | Validated matched \(\Delta a=0\). | An adequately precise matched contrast excludes zero. |
| Preservation alone | \(r_H-r_F=0\), hence \(\Delta a=p(b_F-b_H)\). | A resolved nonzero rescue contribution. |
| Rescue alone | \(b_F-b_H=0\), hence \(\Delta a=(1-p)(r_H-r_F)\). | A resolved nonzero preservation contribution. |
| Grading distortion explains apparent accuracy gain | Correctness validation removes the accuracy contrast. | Correction bounds preserve a positive accuracy contrast. |
| Accounting distortion explains apparent utility gain | Full charging removes the utility advantage. | Reconciled correction bounds preserve a positive utility contrast. |

These are diagnostic restrictions, not mutually exclusive explanations of every possible result. Token corrections affect utility, not accuracy. [OBS:candidates/A.md] [OBS:reviews/R2.md] [INFER]

Both candidates require accuracy–tokens comparisons, with utility reported as

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}.
\]

The intended measured baselines are ONE, retaining the first attempt; Progressive-Hint Prompting (PHP); ASC-2, agreement-based continuation that may purchase a third attempt; PROV2, the existing execution-provenance selector; and CONF-TAIL, the existing tail-confidence selector. Their implementations, ties, missing-signal behavior, stopping rules, and purchased trajectories must be frozen before execution. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

Both candidates require complete tool outputs, call-level costs including retries, available token log probabilities, finish reasons, truncation, failure kinds, and session provenance. Missing metadata remains unknown rather than being interpreted as successful execution. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Evaluation before attribution

**C-0048 (grading and accounting distortion inflates apparent headroom)** requires validation of both concordant and discordant outcomes, including the gold answer and problem specification. A disagreement-only audit cannot establish the population correction. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

For a fixed contrast, let \(e_T\) be recorded minus validated correctness and \(m_T\) be omitted thousands of tokens:

\[
\Delta U_{\rm recorded}-\Delta U_{\rm validated}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

The correction has an empirical sign; finding omissions does not establish that they favor the hinted arm. Hindsight choices must be recomputed after correction, and unresolved labels or costs require bounds. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [INFER]

## 2. Divergent

### A — Separate raw continuations from deployed baselines

A explicitly distinguishes the raw second-attempt comparison from complete PHP output. Both reviews report that the existing PHP implementation permits two additional hinted rounds, stops on consecutive agreement, and can fall back to an earlier answer. A single hinted round therefore cannot be reported as the full PHP baseline. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Missing second-attempt answers are incorrect for the primary raw-continuation endpoint. Baseline outputs separately follow their actual fallback and stopping rules, with every purchased stage charged. This distinction survives both reviews. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

A also supplies useful deterministic fixtures: identical outcomes produce zero contrast; rescue-only and preservation-only fixtures recover the corresponding decomposition; injected retry costs change utility without changing accuracy; empty conditional denominators return undefined; and failed prerequisites block downstream work even when stale passing artifacts exist. [OBS:candidates/A.md]

### B — Repeated attempts and calibration

B proposes four independently initialized shared-first-attempt groups per problem, compared with A’s single group. Repetition could improve precision, but the four contrasts within a problem cannot be counted as four independent problem replications. [OBS:candidates/B.md] [OBS:reviews/R1.md]

B’s planning assumptions give a standard deviation of 0.25–0.35 for the within-problem mean contrast and a minimum detectable effect (MDE) of approximately 5.4–7.5 accuracy percentage points across 170 problems with four groups each. These are speculative planning figures, not measured precision. The reviews require an explicit within-problem correlation model before accepting them. [OBS:candidates/B.md] [OBS:reviews/R1.md]

B’s proposed 40-problem calibration block would estimate throughput and paired variance. It remains a proposed measurement requiring its own bounded execution specification; a gate after this block does not establish prospective power for the entire discrimination experiment. [OBS:candidates/B.md] [OBS:reviews/R2.md]

### B — Companion diagnostics retained conditionally

**Grading audit.** B proposes 30 discordant and 30 concordant stored pairs from **E-0035 (the stored hindsight-headroom analysis)**, with zero generation GPU-hours and a few hours of labeling. The grading component survives conditionally, but sampling probabilities, nonzero coverage of all relevant pairs, population weights, and independent gold validation remain unspecified. Historical retry-cost recovery does not survive as a promised endpoint. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Difficulty stratification.** B retains **C-0086 (whether shorter-is-right depends on difficulty)** as a lower-priority stored-row diagnostic on Euler and MathConstruct. Both evaluated attempts must be excluded from their difficulty estimate; the proposed slope scale and practical threshold remain undefined. The zero-generation-GPU cost does not make this an executable or necessarily informative test. [OBS:candidates/B.md] [OBS:reviews/R2.md]

**Secondary trace questions.** B retains **C-0059 (failure-associated rescue)** and **C-0047 (useful information arrives after acquisition)** as prospective secondary measurements. A defers their decision endpoints. Their existing predictions remain, respectively, a rescue advantage of at least 10 percentage points and a restricted partition-value crossing \(A_{\rm early}<2<A_{\rm late}\) utility units. Neither endpoint is sufficiently specified or precision-checked here. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 3. Conflicts

The reviews themselves disagree: R1 prefers B’s repeated-attempt and calibration structure, whereas R2 prefers A’s narrower estimand and classifies several B conclusions as invalid. Agreement on the core experiment does not settle these disagreements. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

| Conflict | Cheapest resolving action | Cost |
|---|---|---|
| One versus four first-attempt groups per problem | Claude supplies endpoint-specific variance sensitivity including within-problem covariance, then compares precision against complete trajectory cost. | Zero generation GPU-hours for planning; empirical calibration cost remains unknown. |
| Whether the proposed panel has adequate power | Establish a plausible **raw hinted-minus-fresh** effect and compute its MDE using problem-clustered variability. Do not substitute the historical full-PHP-versus-ONE effect. | Zero generation GPU-hours if adequate existing evidence exists; otherwise a separately bounded calibration is needed. |
| B’s estimated 2–4 GPU-hours versus A’s unknown cost | Inventory full PHP and ASC-2 branches, serving GPU count, retries, logging overhead, and throughput evidence. | Zero generation GPU-hours for inspection; benchmark cost unknown. |
| A’s proposed 16-GPU-hour ceiling versus B’s 12-GPU-hour ceiling | Produce the complete cost projection before selecting a ceiling within the project cap. | Zero generation GPU-hours for planning. |
| Whether failure and information-timing endpoints belong in the minimal panel | Freeze failure precedence, unknown handling, nested information partitions, sparse-cell rules, and endpoint-specific precision. | Zero generation GPU-hours for specification; additional analysis cost unknown. |
| Whether stored grading correction can settle distortion | Specify probability sampling and conservative unresolved-label/cost bounds before labeling. | B estimates zero generation GPU-hours and a few labeling hours; sufficient precision is unknown. |

For the repeated design, the required planning identity is

\[
\operatorname{Var}\!\left(\frac1K\sum_{k=1}^K X_{ik}\right)
=\frac1{K^2}\left[
\sum_k\operatorname{Var}(X_{ik})
+2\sum_{k<\ell}\operatorname{Cov}(X_{ik},X_{i\ell})
\right],
\quad X_{ik}=Y_{H,ik}-Y_{F,ik}.
\]

This states the covariance correction requested in review; it supplies no new variance measurement. Accuracy MDE remains \(2.80\,s_D/\sqrt n\), with percentage-point units made explicit, and utility requires its own paired variance calculation. [OBS:reviews/R1.md] [INFER]

The proposed ±2-percentage-point equivalence margin remains provisional. A wide interval is imprecise, not evidence of equivalence; a valid endpoint with few failures is also imprecise unless its required quantities are undefined or unavailable. [OBS:knowledge/claims.jsonl] [OBS:reviews/R2.md]

## 4. Dropped

| Removed or restricted item | Review reason |
|---|---|
| Calling one hinted continuation “PHP” | Fatal comparator mismatch: it omits possible additional generation and fallback. |
| Using historical +7.6 accuracy points to justify the raw hinted-minus-fresh contrast | Wrong estimand: that descriptive number compares full PHP with ONE on one historical seed and 170 problems. |
| “The panel separates all explanations” | Unsupported identification claim: unrestricted entries and coexisting mechanisms prevent unique signatures. |
| Declaring distortion falsified whenever an audit fails to remove the margin | Invalid with missing costs, incomplete validation, or intervals crossing the threshold. |
| Treating four within-problem contrasts as independent replication | Unsupported variance reduction without covariance accounting. |
| Requiring near-total adoption of a gold hint as a harness sanity check | Model behavior is not a known instrument outcome; retain deterministic prompt-construction and grading fixtures instead. |
| Automatic claim promotion or refutation from pilot outcomes | Pilot observations do not change scientific status automatically. |
| Assigning preservation to C-0089 | Identifier collision: C-0089 already denotes the separate calls-and-confidence hypothesis. |
| Claiming fresh rows replace historical evidence | Fresh data support a prospective population; they cannot recover missing historical information. |
| Treating the speculative 2–4 GPU-hour figure as a complete budget | It omits full PHP continuation requirements and unresolved serving and retry costs. |

These restrictions come from the supplied reviews; neither review suspects fabricated citations. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**G-0006 (the retired adoption-only or closeness-based hint mixture)** remains unrevived. Neither candidate provides the required evidence that an adoption-plus-recomputation model predicts held-out perturbation outcomes within 8 percentage points. The random-hint extension remains deferred. [OBS:knowledge/graveyard.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 5. Ranked shortlist

1. **Matched hinted-versus-fresh Euler panel, with attached validation.** It directly varies hint conditioning while sharing the first attempt; its information-per-GPU-hour ranking remains conditional on power and full baseline cost. [INFER]
2. **Bounded grading audit.** It can test evaluation distortion without model generation, but cannot promise recovery of discarded historical costs or a decisive population correction. [INFER]
3. **Difficulty-stratified shorter-is-right diagnostic.** It retains a distinct question but requires leakage-free difficulty estimation and a defined effect scale before execution. [INFER]

The top proposal beats the alternatives because it directly manipulates the unresolved factor and can collect the metadata absent from the historical record. Its priority is scientific rather than a demonstrated numerical optimum in information per GPU-hour. [INFER]

### Registration disposition

**No run-ready preregistration is emitted.** The surviving designs still lack the endpoint-specific plausible effect, justified precision, complete branch budget, frozen implementation contract, and fully specified validation sampling required by the reviews. A preregistration block would conceal those unresolved prerequisites rather than faithfully merge the inputs. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

The next deliverable is Claude’s costed execution specification and quick pre-flight. The proposed 40-problem calibration remains visible but is not implicitly authorized as a workaround for an unresolved prospective gate. No experiment, labeling, extraction, or measurement was performed in this synthesis. [INFER]

The following diagram depicts the retained proposal, not a queued experiment:

```concept
flowchart LR
  P["Euler problem"] --> A["Shared first attempt"]
  P --> F["Fresh second attempt"]
  A --> H["Hint conditioning (changed)"]
  H --> T["Hinted second attempt"]
  A --> B["Full baseline branches"]
  F --> B
  T --> B
  F --> V["Offline validation and full costs"]
  T --> V
  B --> V
  V --> R["Raw contrast, rescue, breakage"]
  V --> U["Accuracy–tokens and utility"]
```

Other threads retain ownership of reinforcement-learning rewards, selector ceilings, confident-shortcut signals, and provenance censoring. Fresh full-output logging could inform the latter threads prospectively, without repairing their historical populations or duplicating their experiments. [OBS:PROMPT.md] [INFER]

## 6. Knowledge updates

No new scientific claim, status change, citation entry, or graveyard entry is warranted. The synthesis clarifies experimental requirements without producing new evidence. C-0095 remains unused; no preservation hypothesis is assigned to the occupied C-0089 identifier. [OBS:PROMPT.md] [OBS:knowledge/claims.jsonl] [INFER]

~~~brief
**What changed.** The Euler experiment now clearly separates a hinted second attempt from the complete hint-prompting baseline, but execution readiness remains unresolved.

**Question.** Does showing the first answer change the next attempt’s correctness, or does the historical difference come from execution conditions, grading, and cost accounting?

**Result.** Both models favor matched fresh and hinted attempts sharing the same first attempt. Report rescue of wrong answers separately from preservation of correct answers, and measure complete baseline stopping and fallback behavior.

**Why we think so.** This is design reasoning, not a new experimental result. E-0049 (the stored Euler acquisition diagnostic) cannot answer its registered failure and full-cost questions because required records were not retained.

**What would prove it wrong.** A sufficiently precise matched comparison could show negligible hint-conditioning benefit. Validation could also remove an apparent advantage.

**Disagreements.** The models differ on one versus four first attempts per problem and on including secondary failure and information-timing endpoints. The reviews disagree about readiness. The proposed power and generation costs remain assumptions.

**Next.** Claude should complete the trajectory budget, endpoint-specific precision calculation, validation sampling, and execution guards. This preparation requires zero generation GPU-hours. We do not know the complete generation cost yet; the cheapest check is the full branch inventory and existing throughput evidence. No experiment is queued and no claim status changes.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Matched Euler hint comparison, pending specification

status: not_run_ready
execution_authorized: false
experiment_queued: false
primary_claims: [C-0085, C-0088]
validation_claim: C-0048

## Retained proposal
Compare raw hinted and fresh second attempts sharing a first attempt on the 170-problem Project Euler population using gpt-oss-120b in the standard no-check setting. Validate correctness offline. Match checkpoint, sampling, generation and tool limits, reader, backend, and execution conditions; use fresh execution sessions and retain lineage.

## Intended endpoints
Primary accuracy contrast: Δa = E[Y_H − Y_F].
Report rescue r_T = P(Y_T = 1 | Y_1 = 0) and breakage b_T = P(Y_T = 0 | Y_1 = 1), with p = P(Y_1 = 1):
Δa = (1 − p)(r_H − r_F) + p(b_F − b_H).

Missing second-attempt answers count as incorrect for the raw endpoint. Empty conditional denominators are undefined. The decomposition does not identify a causal adoption mechanism.

Report accuracy, tokens, and U = 100 × accuracy − 0.5 × thousands of tokens. Complete baseline comparisons include ONE, full PHP, ASC-2, PROV2, and CONF-TAIL, subject to frozen implementations and complete charging. One hinted continuation is not full PHP.

## Unresolved prerequisites
- Establish a plausible effect and endpoint-specific precision for raw hinted-minus-fresh accuracy and paired utility.
- Resolve one versus four shared-first-attempt groups per problem using within-problem covariance and complete trajectory cost.
- Freeze baseline stopping, fallback, ties, missing-signal behavior, and purchased branches.
- Inventory serving GPUs, retries, logging overhead, and throughput before choosing an execution ceiling.
- Specify validation sampling probabilities, population weights, independent gold and problem-specification validation, and conservative bounds for unresolved labels or costs.
- Freeze execution guards and verify deterministic fixtures, including blocking downstream work after failed prerequisites despite stale passing artifacts.

The proposed ±2-percentage-point equivalence margin remains provisional. Wide intervals do not establish equivalence. Historical full-PHP-versus-ONE gains do not justify power for the raw contrast.

## Logging and validation requirements
Retain complete tool outputs, call-level costs including retries, available token log probabilities, finish reasons, truncation, failure kinds, and session provenance. Missing metadata remains unknown. Audit concordant and discordant outcomes. Recompute hindsight choices after correction; bound unresolved labels and costs.

## Deferred work
The proposed 40-problem calibration is not authorized and requires its own bounded specification. Stored grading and difficulty diagnostics remain conditional on adequate specification. C-0059 and C-0047 remain prospective secondary questions without executable decision endpoints. Random-hint extensions and G-0006 remain deferred.

## Disposition
No run-ready preregistration is established. The next deliverable is Claude’s costed execution specification and quick pre-flight. Planning requires zero generation GPU-hours; complete execution cost remains unknown. No experiment, labeling, extraction, or measurement was performed. No scientific claim or status changes; C-0095 remains unused. Fresh data cannot recover missing historical metadata or retry costs.
~~~
