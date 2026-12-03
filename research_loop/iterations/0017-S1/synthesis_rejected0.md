# Synthesis — Iteration 17, S1 diagnose, main thread

Both candidates recommend examining stored Project Euler attempts before proposing another answering method. The merged proposal is a bounded identification-and-precision diagnostic: determine what the existing panel can establish under complete token accounting and explicit correctness uncertainty. E-0048, the preceding failure-partition diagnostic, stopped during synthetic calibration and supplies no scientific evidence about Euler; confidence is higher in the design corrections than in any proposed mechanism. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment/audit_codex.md] [INFER]

## 1. Convergent

### Scope and scientific question

The work belongs to **Part A, inference-time answering, in the standard no-check setting**. Correctness validation is offline evaluation, never an answer-time input. Part B, reinforcement-learning training, remains with thread T01. [OBS:candidates/A.md] [OBS:candidates/B.md]

The relevant claims are:

- **C-0057, restricted acquisition ceilings:** how much value a fixed first-attempt partition can identify before purchasing another attempt.
- **C-0059, failure-associated rescue:** whether observable process failures identify unusually valuable fresh second attempts.
- **C-0047, late-arriving information:** whether useful information becomes available mainly after acquisition; this experiment addresses only a particular failure partition.
- **C-0048, evaluation and accounting distortion:** whether incorrect grades or omitted costs inflate apparent opportunity. [OBS:knowledge/claims.jsonl]

Neither candidate supplies new Euler measurements or grounds for promoting or rejecting these claims. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Shared mathematical object

For an ordered pair, let \(Y_j\) denote correctness, \(T_j\) generated-token length, \(K_2\) the fully charged second-attempt cost in thousands of tokens, and \(S=\mathbf1\{T_2<T_1\}\). Ties retain attempt 1. Relative to ONE, which retains the first attempt,

\[
D=100S(Y_2-Y_1)-0.5K_2
\]

is the utility change from purchasing attempt 2 and retaining the shorter answer. Utility is \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\), including every incurred stage. [INFER]

With first-attempt status \(Z\in\{\text{failure},\text{normal}\}\), define

\[
m_z=E[\mathbf1\{Z=z\}D],\qquad
A=\sum_z\max(m_z,0),\qquad
H=E[\max(D,0)].
\]

Here \(A\) is the best oracle acquisition value within the fixed partition; \(H\) additionally permits hindsight about individual pair payoffs. Consequently,

\[
\max(0,E[D])\le A\le H.
\]

Neither ceiling is achieved performance of a learned gate. [INFER]

### Shared experimental foundation

Both candidates use the stored panel of 170 Euler problems and seeds 1–6, paired cyclically as \(1\to2,2\to3,3\to4,4\to5,5\to6,6\to1\). Contributions are averaged within each problem; rotations are not independent replications. Both prioritize a zero-GPU inventory, bounded validation, and reporting of finish reasons, truncation, tokens, execution provenance and stored confidence availability. [OBS:candidates/A.md] [OBS:candidates/B.md]

The historical calibration warning remains narrowly scoped: among 500 synthetic panels per configuration, the stopped experiment detected a planted 3.0-unit ceiling above a 2.0-unit threshold in 6.8% of rare-failure panels, versus 96.6% in the balanced configuration. These are synthetic instrument results, not estimates of Euler power. [OBS:experiment/results/ka.json]

## 2. Divergent — contributions retained after review

### B: Separate identification, estimability and precision

Four corrections survive both reviews:

1. An empty failure cell contributes zero to the empirical ceiling; the normal cell can still contribute positively. Only the conditional rescue comparison necessarily becomes undefined when its required denominator vanishes. [INFER]
2. \(3/q>100\) rules out a particular planting that concentrates three utility units entirely in failures. It does not make the total ceiling undefined or uninformative. [INFER]
3. Replacing a heterogeneous success probability \(p\) with \(\min(p+r,1)\) plants an average increment \(E[\min(r,1-p)]\), generally below \(r\). Moreover, detecting a lower limit above zero does not calibrate a decision requiring that limit to reach 0.10. These are corrections to the proposed replacement, not findings about E-0048’s executed calibration. [INFER]
4. Failure frequency alone cannot establish power; payoff variance, correctness discordance, costs and within-problem dependence also matter. [INFER]

### B: Deterministic bounds for uncertain labels

For entirely unresolved correctness,

\[
-100S-0.5K_2\le D\le100S-0.5K_2.
\]

Validated labels narrow this range. Averaging lower and upper contributions gives

\[
\sum_z\max(\underline m_z,0)
\le A_{\mathrm{panel}}\le
\sum_z\max(\overline m_z,0).
\]

These are finite-panel identification bounds, not population confidence intervals. Bounding recurring pairs separately is conservative because shared attempts constrain their joint labels. [INFER]

Retain three outputs: the recorded-label estimate, a partially corrected recorded-label estimate, and conservative bounds. An audit correction applies everywhere the affected attempt recurs. [OBS:candidates/B.md] [OBS:reviews/R1.md]

### B: Execution safeguards

The replacement must test production functions, halt on failed historical reproduction, enforce input and dependency hashes, ingest corrections, and preserve actual process exit codes and unfiltered logs. These address documented shortcomings in the stopped experiment’s unexecuted analysis path and wrapper. [OBS:experiment/audit_codex.md]

### A: MathConstruct fallback using one fixed payoff

Retain a deferred comparison on the stored OWN-EF attempt collection—276 MathConstruct instances with seeds 1–12—using the same shorter-attempt payoff \(D\) throughout. The pre-purchase partition \(F_1\) crosses first-attempt token tercile with finish status; \(F_2\) adds whether attempt 2 is shorter. [OBS:candidates/A.md]

The ordering

\[
\max(0,E[D])\le A_{F_1}\le A_{F_2}\le H
\]

makes \(\Delta=A_{F_2}-A_{F_1}\) an interpretable **partition-specific retrospective information value**. A problem-cross-fitted cell-sign rule can additionally estimate achievable value for that fixed early partition. [INFER]

However, when attempt 2 is not shorter, \(D=-0.5K_2\) mechanically. A positive \(\Delta\) therefore need not represent additional correctness information, and a small \(\Delta\) cannot establish that all first-attempt information is sufficient. Broad support or refutation of C-0047 is excluded. [OBS:reviews/R1.md] [INFER]

Candidate A’s termination-control question overlaps **C-0073, length information after conditioning on termination**, owned by T01. Share relevant observations with that thread; do not independently duplicate its test. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl]

### A: Distortion audit and bounded stopping

Retain the idea of comparing defects in oracle-selected versus unselected pairs, but only as a deferred design. Its value depends on correction magnitudes, contribution weights and recomputed oracle choices, not defect enrichment alone. Its power has not been established. [OBS:candidates/A.md] [OBS:reviews/R1.md]

Also retain the proposed protection against repeated redesign as a planning option: after one bounded diagnostic, reconsider the Euler partition line instead of automatically launching another repair. Permanent retirement remains disputed below. [OBS:candidates/A.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Positions retained | Cheapest resolving action and proposed cost |
|---|---|---|
| Can a failure inventory justify stopping the whole experiment? | A proposes a prevalence-based planning gate. B rejects its implication for the total ceiling. | Run the retained production fixture with no failures and a positive normal-cell contribution, then inspect the real panel’s component variability. Included within the diagnostic’s 4 CPU-hour cap; no separate model generation. |
| How should unaudited labels enter bounds? | B and review R1 keep them uncertain unless independent validation is documented. Review R2 proposes treating recorded grades as labels by default, widening only identified disagreements. | Report the recorded-label estimate and conservative bounds separately, with validation provenance and the fixed audit. Their practical difference is measured within the 4-person-hour audit cap; the assumption disagreement remains visible. |
| Retire Euler after an inconclusive pass, or redesign? | A proposes retirement to prevent another loop. B permits targeted validation or precision redesign. | Complete the single capped diagnostic and compare its remaining validation and precision requirements with the deferred MathConstruct proposal. No follow-up experiment is automatically authorized; scientific claims remain unchanged. |
| How severe are A’s design defects? | Review R1 calls the prevalence gate and broad MathConstruct conclusions fatal. Review R2 calls the gate fixable and favors retaining the fallback. | The executable design omits the disputed gate and broad claim transitions. Production fixtures and a later endpoint-specific MathConstruct calibration address the concrete issues; severity labels remain unresolved. |

All costs above are proposed caps or work included within those caps, not measured runtimes. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

- **The rule that rare or absent failures invalidate the total ceiling.** Both reviews identify the logical error; review R1 classifies it as fatal. The normal-cell contribution remains defined. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **The assumed variance and intraclass correlation as evidence of Euler power.** The supplied values are unsupported planning assumptions, and the proposed planting need not respect the payoff model. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **The prediction that the real-data gate will probably fail because synthetic detection was 6.8%.** The synthetic dependence structure differs from the proposed observed-panel simulation. [OBS:reviews/R1.md]
- **Broad support/refutation of C-0047 from the MathConstruct partition contrast, and the claim that existing gates are near the overall information ceiling.** These exceed the tested information sets and payoff. [OBS:reviews/R1.md]
- **The asserted detectable defect enrichment of approximately 0.40.** The significance level, matching treatment and design effect were not sufficiently specified. No replacement power number is invented. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **The inference that a near-zero defect-rate contrast validates the original headroom.** Correction size and uncertainty must be propagated through recomputed choices. [OBS:reviews/R1.md]
- **Early truncation as an immediate answering method.** It is outside this diagnostic stage and requires its own gap review and mathematical prediction. [OBS:candidates/A.md]

No paper fabrication was identified by either review, and no graveyard proposal is revived. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Euler identification-and-precision preparation:** highest immediate value because it addresses documented instrument and validation obstacles using existing records; 0 GPU-hours, capped at 4 CPU-hours and 4 person-hours of validation. [INFER]
2. **MathConstruct nested-partition diagnostic:** a useful fallback for measuring the value of one additional terminal feature, conditional on an endpoint-specific precision calculation; proposed analysis cost approximately 1 CPU-hour, with implementation and validation requirements still unresolved. [OBS:candidates/A.md] [INFER]
3. **Distortion-enrichment audit:** potentially protects the interpretation of oracle headroom, but the standalone design needs a defensible sampling and power model; proposed validation effort approximately 4 person-hours. [OBS:candidates/A.md] [INFER]

**Why the top proposal beats the others.** It can produce a concrete inventory, validation bounds and planning variances without claiming a scientific result from an uncalibrated conditional comparison. The fallback remains valuable, but its nonlinear endpoint also needs precision assessment; moving families does not remove that requirement. [INFER]

## 6. Knowledge updates

No new empirical observation is added. The existing scientific statuses remain unchanged; the updates clarify what the proposed preparation can establish. [INFER]

```claims-jsonl
{"op":"update","id":"C-0059","status":"hypothesized","notes":"Iteration 17 retains the failure-associated rescue hypothesis without new scientific evidence. The proposed Euler preparation measures input validity, finite-panel identification bounds and linear-component precision; an empty failure cell leaves the empirical total ceiling defined but makes a required conditional rescue comparison undefined. Failure prevalence alone cannot support a scientific power decision, and the preparatory diagnostic does not test the full rescue mechanism."}
{"op":"update","id":"C-0057","status":"open","notes":"Iteration 17 proposes bounded preparation for the Euler binary failure-partition ceiling under the fixed shorter-attempt payoff. Recorded-label estimates, partially corrected estimates and conservative finite-panel label-uncertainty bounds must be reported separately. Linear-component minimum detectable effects are planning quantities, not the detectable effect of the nonlinear ceiling or evidence of achieved gate performance."}
{"op":"update","id":"C-0047","status":"hypothesized","notes":"Iteration 17 retains the MathConstruct nested-partition comparison as a deferred diagnostic under one fixed shorter-attempt payoff. The difference between first-attempt token-tercile-by-finish cells and their refinement by second-attempt shortness measures only the retrospective value of that refinement; it cannot establish general failure of pre-purchase gating or sufficiency of all first-attempt information."}
```

No references, literature-matrix entries or graveyard changes are proposed.

~~~prereg
# Preregistration — E-0049: Bounded Euler identification and precision preparation

This proposed replacement examines what stored Euler attempts can establish before another confirmatory comparison. It produces descriptive estimates, deterministic correctness-uncertainty bounds and planning variability; it does not test the full failure-rescue mechanism or establish a new answering method. The replacement remains proposed until checked and locked. [INFER]

- Type: diagnostic.
- Part and setting: Part A, inference-time answering; standard no-check setting.
- Target claims: C-0057 (restricted acquisition ceilings), C-0059 (failure-associated rescue), C-0047 (late-arriving information, restricted to the binary failure partition), and C-0048 (grading/accounting distortion).
- Question: What finite-panel acquisition value and planning precision can the frozen Euler records establish under validated trace semantics, complete costs and explicit label uncertainty?
- Execution owner: Claude implements, extracts, labels and measures. Codex reviews code and retained artifacts.
- Relation to predecessor: E-0048, the stopped failure-partition diagnostic, retains its existing disposition and artifacts. This proposal does not modify its lock.

## Hypotheses under test & predictions

These are competing scientific predictions for a later powered test; this preparation determines whether they can be investigated responsibly. [INFER]

| Hypothesis | Predicted outcome | Contradictory or limiting outcome |
|---|---|---|
| C-0059, failure-associated opportunity | Population partition ceiling A exceeds 2.0 utility units, and the conditional rescue advantage reaches 0.10. | The existing scoped falsifiers require a valid ceiling upper bound below 2.0 or a rescue interval contained within ±0.05. This preparation applies neither population falsifier. |
| C-0047, restricted late-information explanation | A is below 2.0 while same-payoff hindsight opportunity H exceeds 2.0. | Useful early-partition value contradicts this restricted prediction, but not every information-timing explanation. |
| C-0048, evaluation/accounting distortion | Corrections remove an apparent useful-opportunity margin. | A bounded audit with unresolved labels cannot refute population-wide distortion. |

## Design

- Manipulated variable: None; retrospective accounting only.
- Controlled variables: Input population, cyclic seed pairing, failure semantics, selector, token accounting, audit sampling and bootstrap stream.
- Model/data: Stored Euler computation attempts identified by the retained manifest. Record actual model and execution configuration from lineage rather than assuming uniformity.
- Population: The exact 170 set-qualified problems in `experiment/results/manifest.json`.
- Seeds: 1–6; ordered pairs are 1→2, 2→3, 3→4, 4→5, 5→6 and 6→1. Average the six contributions within each problem.
- Strongest simple baseline: ONE, retaining attempt 1, is the estimand comparator. Also report matched ASC-2, the stored agreement-based continuation baseline, and PHP, Progressive-Hint Prompting. Do not select the comparator after observing results.
- Known-answer checks: Production-function fixtures specified below.

### Fixed inputs and execution contract

Project root: `~/SJ/POSTECH/nlp`.

Use the files and content hashes in the retained manifest, corresponding to `tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl`. Resolve through the existing loader, then use the frozen resolved paths throughout. A relocation is allowed only with identical file content and a retained path mapping. Missing or duplicate required rows stop the original-panel endpoint.

Claude prepares a replacement implementation at `poc/euler_identification_diagnostic.py`; this path and interface are requirements, not claims that the implementation already exists.

Required sequential command modes, each taking `--manifest` and `--out`:

```text
python3 poc/euler_identification_diagnostic.py freeze --manifest <retained-manifest> --out <E-0049-results>
python3 poc/euler_identification_diagnostic.py sanity --manifest <retained-manifest> --out <E-0049-results>
python3 poc/euler_identification_diagnostic.py inventory --manifest <retained-manifest> --out <E-0049-results>
python3 poc/euler_identification_diagnostic.py prepare --manifest <retained-manifest> --out <E-0049-results>
python3 poc/euler_identification_diagnostic.py report --manifest <retained-manifest> --out <E-0049-results> --audit <audit-labels.jsonl>
```

Every mode runs through `python -m rloop job` or a repaired equivalent wrapper. Preserve the actual experimental return code, unfiltered logs and jobs.jsonl fields `t`, `cmd`, `rc`, `secs`, and `log`. A failed guard halts dependent modes. Do not reuse the old wrapper’s masked pipeline status.

Freeze source files, population, parser dependencies, replacement script, accounting convention and lineage evidence. Retain a change inventory. No scientific output is written into E-0048’s results.

### Traces, failure status and accounting

Failure means a documented timeout, generation truncation, code error or absent parsable final answer. Failure takes precedence when an answer was also submitted. Normal status requires logging-schema evidence; absent metadata is not normal completion.

The label-free inventory reads first-attempt traces without correctness labels or gold comparisons. Report failure membership, problems containing failures, per-problem failure counts, finish reasons, truncation, token lengths and unknown metadata.

Separately verify charged costs for every incurred stage, including failed work. Generated length controls selection; fully charged tokens control utility. Retain execution provenance and logprob/logit availability. Missing optional confidence is reported as unavailable; missing required partition semantics, lineage or complete costs makes the affected full-panel endpoint infeasible. Do not silently remove affected problems.

### Payoff and identification bounds

Let S=1 when attempt 2 is strictly shorter by generated tokens; otherwise S=0. Let Y1 and Y2 denote specification-valid correctness, and K2 fully charged second-attempt thousands of tokens.

D = 100 S (Y2 − Y1) − 0.5 K2.
m_z = E[1{Z=z}D].
A = max(m_failure,0) + max(m_normal,0).
H = E[max(D,0)].

Average rotations within each problem and then average problems equally.

Report:
1. Recorded-label estimates.
2. Partially corrected recorded-label estimates.
3. Conservative finite-panel bounds.

For the third output, each unaudited or unresolved label remains in {0,1}, unless independent validation evidence is retained. Compute each pair’s minimum and maximum D over its allowed labels, then average contributions and apply the positive-part function to obtain bounds on A. Apply the same allowed-label accounting to descriptive H.

These bounds may be wide. A wide bound is a validation limitation, not evidence that distortion occurred. Pairwise bounds need not exploit shared-attempt constraints, but discovered corrections must apply consistently across every occurrence.

An empty failure cell contributes zero; A remains defined. No failure-prevalence gate stops the total ceiling.

### Bounded offline evaluation audit

After sanity checks, input verification and historical reproduction pass, sample up to 40 ordered pairs: at most 10 from each failure-status × recorded-correctness-discordance stratum. Discordance means the two stored correctness labels differ.

Order strata by the Boolean tuple (failure, discordance). Within each stratum sort by (set, problem ID, seed1, seed2), then sample uniformly without replacement using one PCG64 stream with seed 20261213. Audit all pairs in a stratum smaller than 10; do not redistribute spare places. Retain stratum sizes and inclusion probabilities.

Claude examines both answers, the specification and gold answer, blinded to selector payoff and decisions. Audit records contain stable attempt identifiers, recorded labels, validated labels or null, validation status, evidence references and accounting corrections.

Use the fixed audit cap rather than an unspecified “optimistic resolution” stopping calculation. If the initial conservative upper bound already excludes a ceiling above 2.0 on the finite panel, the audit may be skipped and that reason recorded.

### Required artifacts

- `manifest.json`: frozen paths, hashes, population, dependencies, lineage and conventions.
- `sanity.json`: fixture outcomes and enforced reproduction result.
- `inventory.json`: label-free trace inventory and unknown fields.
- `audit_sample.json`: sampled pair identifiers, strata and inclusion probabilities.
- `audit_labels.jsonl`: attempt-level validation evidence and unresolved judgments.
- `contributions.jsonl`: problem-level recorded, partially corrected and bounded contributions.
- `report.json` and `report.md`: endpoints, planning quantities, baselines and limitations.
- `jobs.jsonl`, unfiltered job logs and a scoped change inventory.

The report must distinguish missing artifacts, unresolved judgments and deliberately skipped stages.

## Metrics

### Primary

Finite-panel identification bounds for A relative to 2.0 utility units over ONE, alongside recorded and partially corrected estimates. These are not confidence intervals or population decisions.

### Secondary

- Descriptive H and the two linear cell contributions.
- Trace inventory and accounting discrepancies.
- Baseline accuracy, mean fully charged tokens and U.
- Matched paired accuracy, token and utility differences.
- Descriptive Pareto comparisons within matched panels only.
- Problem-level variability and linear-component planning precision.

The conditional rescue-rate interval, learned gate, alternative selector and MathConstruct comparison are deferred.

### Precision preparation

Use 2,000 paired bootstrap resamples of whole problems, PCG64 seed 20261213, retaining all rotations. Report each linear contribution’s problem-level standard deviation s_z and bootstrap standard error SE_z.

MDE_z ≈ 2.80 s_z / sqrt(170), with 2.80 SE_z as the corresponding bootstrap approximation.

MDE means minimum detectable effect. These are recorded-label or partially corrected planning quantities, clearly labeled; neither is the MDE of nonlinear A. Do not divide the bootstrap standard error by sqrt(170) again.

No numerical Euler MDE is currently available. This registration authorizes preparation, not a confirmatory proof of concept. A later comparison must calibrate its actual decision against a defensible plausible effect and the distance from its threshold before running.

### Baseline matching

Reproduce ONE under the original recorded-label/generated-token convention across seeds 1–6: 51.5% accuracy and 10.50 thousand tokens at the published rounding precision. Halt endpoint computation if reproduction fails; do not tune the parser to force agreement. Report subsequent accounting and label corrections separately. [OBS:experiment/results/euler_failure_diagnostic.py]

Report rotation-averaged ONE and eligible ASC-2 together. Report PHP from `php_eul_s73` only against its matched seed-5 base. Preserve unavailable-baseline notices. Other requested stored recipes may be displayed only with verified matching and provenance; do not reconstruct unavailable arms or turn this ceiling diagnostic into a method comparison.

### Production known-answer checks

Before real-data endpoint computation:

1. Exercise production pairing and payoff functions over binary correctness combinations, token ties and shorter/longer attempt 2; test both zero and positive acquisition costs.
2. Verify cost is charged when attempt 1 is retained.
3. Verify max(0,E[D]) ≤ A ≤ H within 10^-9.
4. Use a coherent no-failure fixture with positive normal-cell payoff; A must remain defined.
5. Plant a finite-panel ceiling of 3.0 utility units using valid correctness, selection and cost inputs. Fully known labels must recover it; hiding labels must yield bounds containing it; restoring labels must collapse the bounds.
6. Deliberately corrupt a required input or fixture expectation. The process must exit unsuccessfully and dependent stages must not run.

These test arithmetic and identification, not population power.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Missing required records, lineage, costs or semantics; failed production/reproduction guard | The affected endpoint is infeasible as specified. Preserve completed inventory and logs. | None. | S1 review of feasibility and the fallback. |
| Bounds straddle 2.0 | The finite-panel ceiling is validation-limited. | None. | Review the unresolved validation cost once; no automatic audit expansion. |
| Conservative upper bound is below 2.0 | The specified finite-panel partition lacks the useful margin under allowed labels. | No population refutation. | S2 observation/gap review. |
| Conservative lower bound exceeds 2.0 | The finite panel retains useful oracle opportunity under allowed labels. | No mechanism support or method claim. | S2 review, followed by a separately powered registration if justified. |
| Bounds touch 2.0 | The threshold classification remains unresolved. | None. | Review with the deferred fallback. |
| Planning precision is inadequate for a defensible later effect | The later comparison is underpowered, not scientifically falsified. | None. | Consider the fallback; no automatic Euler redesign. |

Permanent retirement versus targeted follow-up remains an explicit decision after this bounded report.

## Budget

- Max GPU-hours: 0.
- Max analysis CPU time: 4 CPU-hours.
- Max validation effort: 4 person-hours.
- Max elapsed wall-clock: 8 hours.
- Preserve partial artifacts at any cap. Do not generate attempts, expand the audit or silently alter the population.

These are proposed caps, not observed runtimes.

## Pseudocode

```text
freeze and verify inputs, dependencies, population and execution evidence
run production fixtures; require failures to propagate
produce label-free inventory without a prevalence stopping gate
reproduce the historical ONE baseline; halt on mismatch
compute initial conservative finite-panel bounds
if initial upper bound excludes useful finite-panel opportunity:
    record the narrow conclusion and audit-skipping reason
else:
    select the fixed stratified sample
    Claude validates within the audit cap
apply verified corrections wherever attempts recur
report recorded, partially corrected and bounded contributions
bootstrap whole problems for linear planning precision
report matched accuracy, fully charged tokens, utility and limitations
retain logs and artifacts without automatic scientific claim promotion
```
~~~

~~~brief
**What changed.** We replaced an invalid failure-frequency stopping rule with a bounded check of what the stored Euler panel can actually establish.

**Question.** Can observable first-attempt failures identify worthwhile second attempts in the standard setting without an answer-time checker?

**Result.** The proposed diagnostic separates recorded-label estimates, estimates after limited corrections, and conservative bounds that leave unvalidated labels uncertain. An empty failure group does not invalidate the total acquisition ceiling. The MathConstruct information-timing comparison remains the fallback.

**Why we think so.** The corrections follow from mathematical reasoning and review of E-0048, the stopped Euler failure-partition diagnostic. Its audited stop concerns synthetic calibration, not Euler performance. We do not yet know the scientific effect or its detectable size; the cheapest next check uses existing records.

**What would prove it wrong.** Production fixtures could invalidate the implementation. A conservative finite-panel upper bound below 2 utility units would exclude useful opportunity for this particular partition on these records, without settling the broader population hypothesis.

**Disagreements.** The reviews differ on treating unaudited grades as trusted labels and on retiring Euler after an inconclusive pass. The report will expose both label conventions and leave follow-up decisions explicit.

**Next.** Claude implements and runs the proposed preparation after review and locking; Codex reviews artifacts. Cost is capped at 0 GPU-hours, 4 CPU-hours and 4 person-hours of validation, within 8 elapsed hours.
~~~