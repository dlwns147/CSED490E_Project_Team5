I reviewed both candidates, both blind reviews, and the retained experiment records. Both reviews prefer a bounded Euler diagnostic, with the MathConstruct comparison retained as a narrower fallback. No new empirical evidence changes the scientific claims; the main advance is separating label uncertainty, statistical precision, and an undefined conditional rescue rate. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 1. Convergent

- **The previous experiment did not test the scientific hypotheses.** E-0048 (the stopped Euler failure-partition diagnostic) stopped during synthetic calibration before real-data endpoint analysis. Its audited disposition remains infeasible as specified, not falsified. [OBS:experiment/audit_codex.md]

- **The immediate scope is Part A, inference-time answering without an external checker or self-built test.** Offline correctness validation does not become an answer-time feature. Part B, reinforcement-learning research, remains with thread T01. [OBS:candidates/A.md] [OBS:candidates/B.md]

- **The common population and payoff remain fixed.** Use 170 Project Euler problems, stored seeds 1–6, and cyclic pairs \(1\to2,\ldots,6\to1\), averaging within problems. Define
  \[
  U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens},
  \qquad
  D=100S(Y_2-Y_1)-0.5K_2,
  \]
  where \(Y_j\) is correctness, \(S=1\) when attempt 2 is strictly shorter, and \(K_2\) is its fully charged token cost in thousands. Ties retain attempt 1, but buying attempt 2 always incurs its cost. [OBS:candidates/A.md] [OBS:candidates/B.md]

- **The ceiling is retrospective opportunity, not achieved performance.** For first-attempt status \(Z\in\{F,N\}\), denoting process failure and normal submission,
  \[
  m_z=E[\mathbf1\{Z=z\}D],\quad
  A=\max(m_F,0)+\max(m_N,0),\quad
  H=E[\max(D,0)].
  \]
  These satisfy \(\max(0,E[D])\le A\le H\). The acquisition ceiling \(A\) permits the purchase decision to depend only on failure status; \(H\) additionally knows each realized payoff. Neither is a learned gate’s performance. [INFER]

- **Validation and matched accounting are necessary before interpretation.** Both retain bounded offline auditing, full token charging, trace inspection, and comparisons against ONE (keep the first attempt), ASC-2 (agreement-based continuation), and PHP (Progressive-Hint Prompting). Agreement between candidates does not establish evaluation validity. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent points surviving review

### B: Separate estimability, identification, and precision

An empty failure cell contributes zero to \(A\); the normal cell can still contribute positively. By contrast, the rescue difference
\[
R=P(Y_2=1\mid Y_1=0,F)-P(Y_2=1\mid Y_1=0,N)
\]
is undefined if either conditioning group is empty. Neither situation alone establishes population precision. [INFER]

Similarly, \(3/q>100\) rules out planting all three utility units in a failure cell of prevalence \(q\) under the payoff bound. It does not rule out a useful total ceiling. Failure counts alone do not determine power, which also depends on payoff variability, costs, wrong-first-attempt denominators, and within-problem dependence. [INFER]

B supplies conservative correctness-uncertainty bounds. For completely unresolved labels,
\[
-100S-0.5K_2\le D\le100S-0.5K_2.
\]
Known labels narrow the possibilities. Averaging lower and upper contributions within problems and then across problems gives
\[
\sum_z\max(\underline m_z,0)
\le A_{\mathrm{panel}}\le
\sum_z\max(\overline m_z,0).
\]
These are finite-panel identification bounds, not confidence intervals. Bounding recurring attempts separately is conservative. [INFER]

B also preserves concrete implementation repairs: production-function fixtures, a hard stop on failed baseline reproduction, complete correction ingestion, frozen dependencies, and reliable exit-status propagation. The retained audit documents these deficiencies. [OBS:experiment/audit_codex.md]

### A: Retain the MathConstruct nested-partition diagnostic

On 276 stored MathConstruct problems with seeds 1–12, use OWN-EF, the stored attempt protocol, with cyclic pairs \(1\to2,\ldots,12\to1\). Keep the same payoff \(D\) throughout. Compare:

- \(F_1\): first-attempt token tercile crossed with normal/failed finish.
- \(F_2\): \(F_1\) additionally crossed with whether attempt 2 is shorter.

The corresponding ceilings obey
\[
\max(0,E[D])\le A_{F_1}\le A_{F_2}\le H.
\]
The diagnostic contrast is \(\Delta=A_{F_2}-A_{F_1}\). A’s cross-fitted \(F_1\) cell-sign rule remains a proposed achievable lower bound, not an upper bound on all first-attempt information. [OBS:candidates/A.md] [INFER]

The surviving interpretation is narrow: \(\Delta>2.0\) utility units would establish useful retrospective value of this particular additional feature under this payoff. It would not establish that pre-purchase information generally fails, because knowing \(S=0\) already reveals the mechanically nonpositive payoff \(-0.5K_2\). A small estimate would likewise not establish equivalence or sufficiency of \(F_1\). [OBS:reviews/R1.md] [INFER]

A proposes planted \(\Delta=3.0\) and zero-effect sanity panels and approximately one CPU-hour of analysis. Those are proposed checks and a cost estimate, not executed results. Actual uncertainty for the nonlinear contrast must be calibrated before a scientific test. [OBS:candidates/A.md] [OBS:reviews/R1.md]

### A: Preserve a bounded-effort exit proposal

A proposes retiring repeated Euler redesign if the bounded attempt remains uninformative; B instead permits targeted validation or precision redesign. The concern about repeated preparation survives review, but automatic retirement is not a shared decision. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Positions retained | Cheapest resolving action and proposed cost |
|---|---|---|
| Can failure prevalence stop the entire ceiling endpoint? | A says yes under its planting gate; B says that gate confuses a planting constraint with total-ceiling estimability. Both reviews identify the defect, although they disagree on severity. | Claude runs a production-function fixture with no failures and a positive normal-cell contribution. This is included in the four-CPU-hour preparation cap. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Which labels count as validated? | B and review R1 keep unaudited labels uncertain unless independent validation is documented. Review R2 suggests trusting stored labels by default to avoid vacuous bounds. | Inspect existing validation provenance and report recorded-label estimates separately from conservative bounds. The bounded audit costs at most four person-hours; its inability to validate remaining labels must remain visible. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Retire or redesign after an uninformative preparation? | A favors retirement and the MathConstruct fallback; B allows targeted Euler redesign. | Complete the capped preparation, then compare the identified blocker and additional required cost with the fallback’s precision requirements. No automatic retirement or open-ended redesign is authorized here. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| How broadly does the MathConstruct contrast bear on information timing? | A proposes broad conclusions; review R1 restricts them to the specified partitions and payoff. Review R2 retains the comparison’s scientific value. | The deferred one-CPU-hour diagnostic reports the shortness branches and finish strata separately, subject to endpoint-specific power preparation. It cannot decide the unrestricted hypothesis. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

## 4. Dropped

- **A’s stop of both endpoints when \(3/\hat q>100\), and its empty-failure ceiling failure.** Review R1 calls this fatal; review R2 calls it fixable. Both identify that the normal-cell contribution remains defined. The total-ceiling stopping rule is removed. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

- **A’s claim that the stored synthetic detection rate makes its revised Euler stop likely.** C-0079 (weak ceiling detection in one rare-failure calibration) records 6.8% detection versus 96.6% in the balanced configuration, each across 500 synthetic panels. Those configurations do not estimate Euler power or the proposed revised simulation’s power. [OBS:knowledge/claims.jsonl] [OBS:experiment/results/ka.json]

- **The previous clipped rescue-effect planting.** Adding \(r\) to heterogeneous probabilities and clipping at one generally produces average increment \(E[\min(r,1-p)]\), not \(r\). This is a criticism of the proposed replacement, not a newly observed defect in E-0048’s executed calibration. [OBS:prev/synthesis.md] [INFER]

- **Broad support or refutation of C-0047 from the MathConstruct partition contrast.** C-0047 is the hypothesis that decision-relevant information arrives after acquisition. The proposed contrast concerns two particular partitions and cannot establish the value of all available early information. [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md]

- **A’s MathConstruct minimum-detectable-effect calculation as an executable gate.** A bootstrap standard error must not be divided by \(\sqrt n\) again, and cell-level uncertainty does not bound uncertainty in a difference of nonlinear ceilings. [OBS:reviews/R1.md]

- **A’s standalone distortion-enrichment audit as presently specified.** Its claimed detectable defect-rate difference lacks a complete test and dependence specification. Defect enrichment alone cannot determine corrected utility headroom; correction magnitudes, weights, and recomputed oracle choices are needed. The bounded validity audit remains inside the top diagnostic. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

- **Early-truncation method suggestions.** They are outside this diagnosis-stage synthesis and are not advanced as solutions. No graveyard entry is revived. [OBS:candidates/A.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Euler identification and precision preparation — 0 GPU-hours.** This directly addresses the documented execution and interpretation failures while producing finite-panel bounds and planning quantities, without another rescue-interval selection exercise. [OBS:candidates/B.md] [INFER]
2. **MathConstruct nested-partition comparison — 0 GPU-hours, approximately one CPU-hour before validation overhead.** Preserve the same-payoff comparison and cross-fitted lower bound, but defer execution until its actual nonlinear decision has a precision specification. [OBS:candidates/A.md] [INFER]

The top proposal wins on immediate information per cost because its output identifies whether the obstacle is missing records, correctness uncertainty, or sampling variability. Both proposals use zero GPU time, so their ranking rests on CPU and validation effort rather than a numerical information-per-GPU-hour ratio. [INFER]

## 6. Knowledge updates

No new measurement supports a new empirical claim. Keep scientific statuses unchanged and clarify the restricted scope of the proposed preparation. [INFER]

```claims-jsonl
{"op":"update","id":"C-0059","status":"hypothesized","notes":"Iteration 17 retains the Euler failure-associated rescue hypothesis without new empirical evidence. The proposed replacement performs finite-panel identification and precision preparation only. An empty failure cell leaves the total ceiling defined but can make the conditional rescue contrast undefined; failure prevalence alone does not establish power or scientific falsification."}
{"op":"update","id":"C-0057","status":"open","notes":"Iteration 17 prioritizes a bounded Euler diagnostic that separates recorded-label estimates, partially corrected estimates, conservative finite-panel correctness bounds, and linear-component precision planning. The preparation does not establish population ceiling bounds or achieved gate performance."}
{"op":"update","id":"C-0047","status":"hypothesized","notes":"Iteration 17 retains the MathConstruct nested-partition comparison as a deferred diagnostic under one shorter-attempt payoff. Additional retrospective value from second-attempt shortness concerns only the specified partitions and does not establish that all pre-acquisition information is insufficient."}
{"op":"update","id":"C-0048","status":"hypothesized","notes":"Iteration 17 retains bounded offline validation with correction propagation across recurring attempts. Recorded labels remain descriptive unless independently validated; an unweighted defect-rate contrast or a partially corrected sample cannot establish the corrected population headroom."}
```

No references, literature-matrix entries, or graveyard additions are proposed.

~~~prereg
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
~~~

~~~brief
**What changed.** We separated whether Euler’s opportunity can be identified from whether it can be estimated precisely; no new experiment result changed a scientific claim.

**Question.** Can stored attempts on 170 Project Euler problems, with six seeds each, reveal useful second attempts when answering with no external checker or self-built test?

**Result.** The proposed diagnostic bounds the acquisition ceiling: the best average utility gain from buying a second attempt when purchasing depends only on whether the first attempt failed, then keeping the shorter answer. The failure group contains first attempts with timeout, truncation, code error, or no parsable final answer. Utility is U = 100*accuracy − 0.5*thousands of tokens. The 2-unit threshold is measured against keeping the first attempt, historically 51.5% accuracy at 10.50 thousand tokens.

**Why we think so.** An audited experiment established that the previous diagnostic stopped during calibration. The replacement’s justification is reasoning only; we do not know Euler’s ceiling or precision yet.

**What would prove it wrong.** Validated finite-panel bounds below 2 units would exclude useful opportunity on these stored attempts; population conclusions require a powered test.

**Disagreements.** Whether to trust unaudited grades and whether to retire Euler after inconclusive preparation remain disputed.

**Next.** Cap preparation at zero GPU-hours, four CPU-hours, and four validation hours. The fallback, on 276 stored MathConstruct problems, measures retrospective value added by knowing whether attempt two is shorter, beyond first-attempt length and finish status, under the same payoff.
~~~