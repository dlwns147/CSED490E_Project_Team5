# 1. Convergent

Both candidates identify the next question as **observable identification of existing headroom**, using stored attempts before purchasing new generations. E-0035 establishes recorded-label, recorded-token oracle headroom; it does not establish achievable signal-based gains. C-0042 retains that scope. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl]

Both support a \(K=2\) diagnostic against ONE, reporting accuracy, tokens, utility, and trace-level failure information. Both require problem-level separation or clustering and distinguish results on the stored panel from independent replication. [OBS:candidates/A.md] [OBS:candidates/B.md]

The surviving mathematical core combines A’s matched-cost selection contrast with B’s rescue–harm–cost decomposition. Let \(g(X_1)\) decide whether to buy attempt two, \(J\) select the returned answer, and \(c_2=0.5T_2/1000\). Then

\[
W=100E[Y_J-Y_1],\qquad
G=E[g(X_1)\{100(Y_J-Y_1)-c_2\}].
\]

For acquisition fraction \(\pi\), rescue probability \(a\), harm probability \(b\), conditional selection rates \(r_{01},r_{10}\), and mean acquisition cost \(c_C\),

\[
G=\pi\{100[ar_{01}-b(1-r_{10})]-c_C\}.
\]

\(W\) compares answer selection at identical acquisition cost; \(G\) compares the acquired-and-selected policy with ONE. Positive \(G\) cannot represent cost savings relative to ONE. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

Both reviews reject using oracle-headroom variance as a conservative policy-variance estimate. The preregistration below fixes a policy and a disjoint calibration procedure; no numerical power gate is claimed to have passed. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Evaluation validity, complete cost accounting, and replay compatibility gate interpretation. No result here revives provenance-gated PHP under G-0007. [OBS:candidates/A.md] [OBS:knowledge/graveyard.jsonl]

# 2. Divergent

### A — retained

- Preserve matched-cost \(W\), fully priced \(G\), same-answer/different-answer reporting, and explicit distinctions between infeasible, imprecise, and scoped negative findings. [OBS:candidates/A.md] [OBS:reviews/R2.md]
- Preserve future-information protection: changing attempt-two features cannot change acquisition. An acquired but unused answer incurs its full cost. [OBS:candidates/A.md] [OBS:reviews/R1.md]
- Preserve nested cross-fitting of continuation targets **if the fitted probe is subsequently registered**. The current primary implementation uses R1’s fixed-policy simplification, so no fitting is required. [OBS:reviews/R1.md] [SPEC]
- Preserve separate E-0035-compatible and all-stage cost reports, without equating missing costs to zero. [OBS:candidates/A.md]

### B — retained

Under conditional i.i.d. attempts and \(X_j\perp Y_j\mid\text{problem}\), a trace-only gate and selector have zero expected correctness improvement over ONE:

\[
E[W]=0,\qquad E[G]=-E[g\,c_2]\le0.
\]

This is a conditional mathematical result, not an empirically established description of the stored traces. Zero gate asymmetry alone does not establish its premises. [OBS:candidates/B.md] [OBS:reviews/R2.md] [INFER]

The gated break-even prediction remains central. For a fixed gate, define

\[
r_{\mathrm{eff}}=\frac{ar_{01}+br_{10}}{a+b},\qquad
r_g^*=\frac{2/\pi+c_C+100b}{100(a+b)}.
\]

When \(\pi>0\) and \(a+b>0\),

\[
G\ge2\quad\Longleftrightarrow\quad r_{\mathrm{eff}}\ge r_g^*.
\]

For symmetric selection rates, \(r_{\mathrm{eff}}\) reduces to B’s \(r\). Separate \(r_{01}\) and \(r_{10}\) remain necessary. [OBS:candidates/B.md] [INFER]

B’s reported static break-even rates—Euler **0.979**, OR **0.952**, MathConstruct **0.843**—survive as historical, assumption-dependent calculations checked by R1. They do not exclude every possible static selector. Likewise, confidence rates from different stored panels cannot establish performance on the primary population. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The weaker-comparator warning survives: B reports ONE–ASC-2 differences of \(+4.45,-0.12,+3.47\) U and corresponding \(O_3-\mathrm{ONE}\) gaps of \(9.85,4.01,8.84\) U for Euler, OR, and MathConstruct. These are descriptive comparisons, not authorization to select a baseline after viewing results. [OBS:candidates/B.md] [OBS:reviews/R1.md]

B’s targeted grading audit remains necessary before attributing gains. Its proposed defect fractions do not, by themselves, identify corrected headroom. [OBS:reviews/R2.md]

Preserve the provenance limitation: stored tool outputs are truncated to 300 characters per call, so absence of an answer from stored output is not proof that it was never computed. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

R1’s directional expectation is retained as speculation: positive provenance-gate asymmetry is more plausible on Euler than on the other families, based on E-0017; two-family conversion should not be presumed. [OBS:reviews/R1.md] [SPEC]

# 3. Conflicts

| Conflict | Positions preserved | Cheapest resolving action and cost |
|---|---|---|
| Primary implementation | A proposes nested logistic/linear probes; B proposes a gate/selector search. R1 suggests a fixed label-free rule; R2 favors completing A. | Execute the fixed PROV2-style diagnostic below, the simplification explicitly identified in R1 and the feedback. It answers a narrower question without declaring either fitted design superior. **0 GPU-h; numerical CPU cap below.** [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:check_feedback.md] |
| Interpretation of \(W<2,G\ge2\) | A calls this useful stopping without useful selection. Both reviews reject that interpretation; R1 treats it as fatal to A’s framing, while R2 retains the estimands. | Report acquired-set rescue, harm, selection, and cost contributions alongside \(W,G\). This is part of the primary diagnostic, with **no additional GPU cost**. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Other-seed null | R1 recommends relabeling a pass as “C-0038 consistent at \(K=2\).” R2 says ordered-pair symmetry forces cancellation even for nonexchangeable panels. | Claude constructs a deliberately nonexchangeable synthetic panel and applies the exact ordered-pair check. **0 GPU-h; included in the sanity-test CPU cap.** Until resolved, this check makes no C-0038 update. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Token convention | A raises full accounting including prefill; R1 interprets the project convention as generated tokens across every stage, with prefill separate. | Inspect producer code and accounting identities, report both conventions with identical policy/comparator charging, and identify omitted work. **0 GPU-h; included in preflight.** Neither convention may silently replace the other. [OBS:candidates/A.md] [OBS:reviews/R1.md] |
| Corrected headroom from audit fractions | B and R1 retain the defect-rate break-even framing; R2 requires token-weighted attempt-level correction and explicit sampling inference. | First audit fixed disagreements for validity. A population correction requires a separately frozen weighted estimator; do not infer it from \(\phi,\phi'\). **0 GPU-h; B estimates about eight hours of labeling.** [OBS:candidates/B.md] [OBS:reviews/R2.md] |
| Which candidate is preferable | R1 prefers B; R2 prefers A. | No vote resolves scientific validity. The fixed diagnostic tests their shared measurable core; broader designs remain deferred. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER] |

# 4. Dropped

“Deferred” below means retained for later registration, not rejected scientifically.

| Item | Disposition and review reason |
|---|---|
| A’s “useful stopping without useful selection” interpretation and rule blocking interpretation whenever \(W<2\) | **Dropped:** misinterprets the ONE contrast. Retain \(W,G\) and describe useful gated conversion despite subthreshold static selection. R1 and R2. |
| A’s singleton-score Bayes-optimality assertion | **Dropped:** requires conditioning on both traces or an additional sufficiency assumption. R2. |
| A’s claim that current `STATE.yaml` says S3 | **Dropped:** top-level stage is S1; S3 occurs in history. R2. |
| A’s fitted implementation as the present primary | **Deferred:** unspecified choices and nested-bootstrap workload prevented executable registration. Preserve its cross-fitting safeguards for later use. R1, R2, feedback. |
| B’s oracle-variance MDE and numerical MDE guesses | **Dropped:** oracle variance does not bound policy-contrast variance. Both reviews. |
| B’s other-seed null as an empirical exchangeability test | **Withheld pending the resolving fixture:** R1 recommends “C-0038 consistent”; R2 disputes even that interpretation. Retain as an implementation check only. |
| B’s unqualified prefix identity | **Corrected:** \(H_2=E[(1-Y_1)Y_2(100-c_2)_+]\); omitting the positive part requires a verified cost ceiling. R2. |
| Automatic C-0029/C-0034/C-0035 promotions | **Dropped:** gate asymmetry does not establish value beyond agreement; in-sample and output-only gains do not establish the original held-out, full-cost claims. R2. |
| B’s defect-fraction correction of \(H_2,H_3\), including numerical \(\phi^*\) as decision thresholds | **Dropped as an estimator:** unweighted defect fractions omit heterogeneous contribution weights and hidden rescues. Retain audit motivation. R2. |
| Exempting Euler from grading audit | **Dropped:** unsupported. R2. |
| B’s five-signal, nine-quantile gate search and max/min gate statistics | **Deferred:** selection objective, tie handling, and multiplicity were incomplete. Tool-call and tool-timeout signals remain descriptive if stored; neither enters the fixed primary rule. R1 and R2. |
| Alternative selectors: fewer tokens and submitted-over-not-submitted | **Deferred:** avoid expanding the primary comparison family before the fixed diagnostic. R1’s minimality recommendation. |
| Tail-confidence secondary panels | **Deferred:** Euler seeds 14–17 and MathConstruct confidence/judge seeds 5–8 are different populations; their rates cannot justify primary-panel power or usefulness. R1. |
| B’s ten-item planted audit test | **Replaced:** use thirty planted items as R1 recommends; historical E-0006 items remain consistency checks only. |
| B’s P3 in-trace confidence experiment | **Deferred:** new instrumentation and GPU work, ad hoc quantitative predictions, undefined abort rule, and incomplete abort-cost formula. R1 and R2. |
| B’s negative novelty assertion about prior confidence work | **Dropped:** checked abstracts did not establish it. R2. No literature claim or reference block is needed for the present diagnostic. |
| A second proof-ladder registration | **Not proposed:** E-0036 already has a frozen registration; preserve it rather than duplicate it. A and the registration ledger. |
| Provenance-gated PHP revival | **Excluded:** G-0007’s revival condition has not been established. A. |

[OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:check_feedback.md] [OBS:knowledge/prereg_locks.jsonl] [OBS:knowledge/graveyard.jsonl]

# 5. Ranked shortlist

1. **Fixed \(K=2\) provenance diagnostic, with calibration and validity gates.** It measures the shared rescue–harm–cost question without fitting or threshold search, using existing rows and zero new generation. This is R1’s simplification of the candidates’ proposals. [OBS:reviews/R1.md] [SPEC]
2. **Targeted evaluation-validity audit.** It gates interpretation of the first diagnostic; a broader corrected-headroom estimate remains deferred until its weighted estimator is registered. [OBS:candidates/B.md] [OBS:reviews/R2.md]
3. **In-trace confidence timing, deferred.** It becomes relevant only if stored-row results establish an unresolved information-timing question and a complete, powered design is supplied. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The top proposal beats the others on immediate executability and generation cost. This ranking makes no claim that its expected effect is large or that its statistical power already passes. The proof track retains E-0036 separately. [INFER] [OBS:knowledge/prereg_locks.jsonl]

~~~prereg
# Preregistration — Fixed K=2 provenance rescue diagnostic

- Type: diagnostic
- Target claims: C-0043; narrower information relevant to C-0029, C-0034, C-0035; preserve C-0042.
- Question: Does the fixed provenance rule identify enough recorded rescue value to exceed ONE by 2.0 U on the frozen stored panels?
- Executor: Claude implements, extracts, labels, and runs; Codex reviews only.
- Registration identifier: assigned by the existing registration system; no E-id is invented here.
- Basis: R1's fixed label-free PROV2-style simplification, A's W/G and safeguards, and B's rescue–harm model. All numerical choices below are prospective design constants, not measured results. [OBS:reviews/R1.md] [OBS:candidates/A.md] [OBS:candidates/B.md] [SPEC]

## Hypotheses under test & predictions

| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Difficulty-only model relevant to C-0043/C-0029: conditional i.i.d. attempts and trace–correctness independence within problem | E[W]=0 and E[G]=-E[g c2] <= 0 | A powered positive W or G can contradict the conjunction, but does not uniquely identify a causal provenance mechanism |
| Scoped useful conversion, relevant to C-0035 but not equivalent to it | G >= 2 and, when defined, r_eff >= r*_g | G < 2 and r_eff < r*_g |
| Scoped insufficient conversion, relevant to C-0034 but not equivalent to it | G < 2 | G >= 2 |

The exact prediction is:
G = pi*[100*(a*r01 - b*(1-r10)) - c_C].
Define r_eff=(a*r01+b*r10)/(a+b) and
r*_g=(2/pi+c_C+100*b)/(100*(a+b)).
The threshold equivalence holds only when pi>0 and a+b>0.
If either denominator is zero, report the component masses directly and mark the ratio undefined.
A_g=a-b is descriptive; A_g=0 does not establish absence of selection information. [INFER]

## Design

- Manipulated variable: offline replay of the single frozen acquisition/selection rule versus ONE; no generation intervention.
- Controlled variables: input panel, reader, stored labels, attempt ordering average, token convention, and cluster weights.
- Strongest simple baseline: ONE is the fixed primary comparator, not a claim that it is the strongest measured method. Report existing PHP and ASC-2 values descriptively; do not choose a comparator from evaluation outcomes.
- Model/data: E-0035's stored computation panels, loaded with the definitions in poc/headroom.py. Implementation destination: poc/signal_diagnostic.py. Existing analysis scripts must not be imported if import executes their analyses.
- Seeds:
  - Euler: 1–6, 170 problems.
  - OR: 1, 2, 5, 2,596 problems.
  - MathConstruct OWN-EF: 1–12, 276 instances.
  These are registered input expectations from E-0035, not counts newly measured here. [OBS:~/SJ/POSTECH/nlp/poc/headroom.py]

### Frozen input manifest

Resolve the results root using the same tir_native.R configuration as headroom.load(); record its resolved value.

Files:
- Euler: tirsub3_S0_{set}_medium_s{seed}.jsonl, set in {euler,eulert}, seed 1–6.
- OR: tirsub3_S0_{set}_medium_s{seed}.jsonl, set in the frozen vsimpl_or.SETS, seed in {1,2,5}.
- MathConstruct: tirsubf_OWN_mcong_medium_s{seed}.jsonl, seed 1–12.

Freeze SHA-256 hashes of these inputs, task-population files, and reader/extractor dependencies before analysis. Freeze the expanded row identity manifest as (family,set,id,seed). Require exactly one row for every expected identity. Missing/duplicate identities, missing required provenance fields, or mismatched populations make that family infeasible; do not silently shrink it.

Reuse E-0035's correctness and answer readers:
- Euler: ma_effort.ans followed by run_compute.norm.
- OR: or_reader and the agreement function used in headroom.py.
- MathConstruct: stored correctness and normalized boxed text.
Retain rather than drop graded-right rows with empty boxed answers.

Clusters:
- Euler: the existing headroom.py problem cluster.
- OR: (set,id).
- MathConstruct: id.split("__")[0].
Average uniformly over ordered distinct seed pairs within an instance, then uniformly over instances. Bootstrap clusters while retaining every instance belonging to a selected cluster.

### Frozen provenance rule

Use the extraction conventions in host/collab/data/provx.py with these explicit population mappings:

- Euler: support=true only when finish=="submitted", the Euler normalized answer is nonempty, and it exactly matches a hint_probe.WNUM token in the joined stored outs.
- OR: use the gold-independent or_reader answer, not provx.py's historical grader-derived prediction. Support=true when the finite numeric answer matches a numeric token in joined outs within 1e-6*max(1,abs(answer)).
- MathConstruct: use provx.py's last-boxed-object convention: remove whitespace, retain its first 60 characters, and require length >=3 and substring presence in whitespace-stripped joined outs.
- Missing/empty final answers give support=false. A present empty outs list means no recorded support; an absent outs field is missing data and fails feasibility.

Stored outputs are truncated to 300 characters per call. Interpret support as evidence in the stored output, not verified execution or proof of absence of computation. [OBS:~/SJ/POSTECH/nlp/host/collab/data/provx.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

Let P_j be this support flag.
- Acquire attempt two iff g=1-P_1.
- Return attempt two iff g=1 and P_2=1; otherwise return attempt one.
- No thresholds, fitted coefficients, or alternative selectors are selected.
- The static W comparison always buys both attempts and uses the same support preference, breaking support ties toward attempt one.
- Both static arms pay for both attempts.

For ordered stored pairs, a replay is a finite-panel diagnostic. It is not an independent-seed or prospective-policy claim. If purchasing attempt two would require a different recipe or session history, mark prospective replay interpretation infeasible.

### Split and calibration

Canonical cluster serialization: compact JSON array [family, cluster_id], converting tuple cluster ids to JSON arrays, UTF-8, ensure_ascii=false.
Compute unsigned CRC32 of this byte string.
- Calibration: hash modulo 5 equals 0.
- Evaluation: all other clusters.
No fitted models are used; consequently no training folds or nested refits are needed. A future fitted extension must register its own nested cross-fitting.

Calibration evaluates the exact fixed-policy G and static W contrasts; it does not use oracle headroom variance. Do not open evaluation labels until calibration decisions are recorded.

For each endpoint/family:
1. Obtain its calibration cluster-bootstrap standard error using 20,000 resamples.
2. Let s_D = SE_cal*sqrt(n_cal_clusters).
3. Report MDE_nominal = 2.80*s_D/sqrt(n_eval_clusters).
4. Also report MDE_sim = [z_(1-0.05/12)+z_0.80]*s_D/sqrt(n_eval_clusters), for the six-endpoint family.
5. Require at least two calibration and two evaluation clusters and MDE_sim <=2.0 before confirmatory evaluation of that endpoint.
6. If the gate fails, do not run that endpoint as a confirmatory test; report "underpowered at the registered effect; redesign required." Do not substitute a different split, signal, variance source, or threshold.

The effect threshold is fixed at 2.0. The numeric MDE is presently unknown and must be computed by Claude in this registered calibration stage. This is not a claim that power has passed. [SPEC]

### Cost accounting

For every purchased attempt:
- E-0035-compatible T_out = recorded out_tokens.
- Primary all-stage generated-token T_gen = out_tokens_total when present and reconciled with out_tokens+spec_tokens; otherwise use that sum.
- Missing stage counts may be set to zero only when producer provenance proves that the stage did not occur.
- Include separately recorded generated tokens for retries, judges, and auxiliary model stages exactly once.
- Report tool_tokens and prefill_tokens separately. Also report a consistently repriced sensitivity including these recorded quantities; do not treat it as the established historical U convention.
- Charge spec generation per purchased attempt using its recorded per-attempt allocation, matching the producer's out_tokens_total convention.
- Missing failed/retried work or unresolved double counting makes full-cost G unidentified. Preserve output-only results as explicitly limited descriptive results.
- Every purchased second attempt is charged, even when its answer is discarded.
- Report the E-0035 maximum-recorded-cost sensitivity for zero-token/error rows separately; it does not establish complete accounting.

### Evaluation-validity gate

Before attributing any gain, Claude audits evaluation disagreements with stored grades, gold, provenance flags, and policy direction concealed.

Within each family, define the pair universe by the registered ordered pairs. Draw without replacement, using SHA-256 ordering of canonical pair identity prefixed "audit-20261202":
- 20 pairs with different selected answers and recorded discordant correctness;
- 10 pairs with different selected answers and recorded concordant-wrong correctness;
- 10 pairs with different selected answers and recorded concordant-right correctness.
Take a census when a stratum has fewer pairs; an empty stratum is reported, not replaced.

Additionally audit every MathConstruct evaluation row recorded correct with empty boxed text. Randomize displayed attempt order using the same identity hash. Do not exempt Euler.

Judge statement validity and answers without the stored gold; record correct, incorrect, or unresolved with a rationale. Any detected defect or unresolved item prevents promotion beyond recorded-label findings in that family pending a separately registered correction.

This audit is a validity screen. It does not estimate corrected H2/H3 or extrapolate corrected gain from unweighted defect fractions.

Audit controls:
- 30 independently answerable planted items; require at least 27 correct and no unresolved planted item.
- 10 previously labeled E-0006 items; require at least 9 consistent labels, reported as consistency only.
Failure prevents interpretation beyond the recorded-label diagnostic.

### Known-answer / sanity tests

Run before real-data calibration.

1. Planted-effect recovery, replacing B's underspecified Thurstone generator with an equivalent fully specified utility fixture:
   - Three synthetic families, each with 10,000 independent clusters.
   - Two identical instances per cluster, retaining cluster dependence.
   - For each cluster, draw B~Bernoulli(0.05).
   - Set Y1=0, P1=0, Y2=B, P2=B; T2=4,000 fully accounted generated tokens.
   - Independently derived truths: W=100*0.05; G=100*0.05-0.5*4.
   - In 200 repetitions, run the registered six-endpoint bootstrap.
   - Pass only if all six intervals jointly cover their truths in at least 184 repetitions and all three G intervals exclude zero in at least 184 repetitions.
   - Use NumPy PCG64 seeds 20261202+r for repetition r=0,...,199. Bootstrap streams use seed 20262202+r.

2. Perfect support: with P_j=Y_j, static selected correctness equals two-attempt oracle correctness.

3. No-rescue cost: with both answers incorrect and P1=0, G equals minus the entire acquisition cost, even if the second answer is discarded.

4. Future-information protection: changing P2, Y2, T2, or answer two leaves g unchanged.

5. Accounting: add a known auxiliary-stage charge to attempt two; G falls by exactly its registered token price on acquired pairs.

6. Identity: direct utility and rescue–harm–cost decomposition agree within 1e-9; independently check the positive-part H2 identity on fixtures.

7. Ordered-pair null: include a deliberately nonexchangeable seed panel and an other-seed gate. Record whether swapping pairs algebraically cancels asymmetry. This is an implementation check, not a C-0038 status decision.

8. Cluster isolation: no cluster occurs in calibration and evaluation; bootstrap duplicates retain all instances and their original partition.

Any failed control stops the real-data pipeline. [SPEC]

## Metrics

- Primary: six endpoints, three families × {W,G}; G uses fully accounted generated tokens.
- Mandatory model diagnostics: pi, a, b, r01, r10, c_C, r_eff, r*_g, and the exact decomposition residual.
- Secondary: accuracy, purchased ktokens, U for policy and ONE; output-only G; tool/prefill sensitivity; A_g; fixed-gate oracle ceiling pi*(100*a-c_C).
- Descriptive slices: finish reason, length truncation, execution support, failure kind, zero-token/error rows, same-answer/different-answer pairs.
- Tool-call counts and tool-timeout indicators are descriptive where explicitly stored; unavailable fields remain unavailable.
- Logits/logprobs are unavailable unless actually stored; do not impute or borrow confidence from a different panel.

Inference:
- 20,000 paired bootstrap resamples of whole evaluation clusters.
- Ratio-of-sums aggregation preserves the uniform-instance estimand when source clusters differ in size.
- NumPy PCG64 seed 20261202; process families in Euler, OR, MathConstruct order.
- Two-sided percentile limits at 0.05/12 and 1-0.05/12 across the six primary endpoints.
- Keep this multiplicity denominator when a cell is infeasible or underpowered.
- No fitted models, searches, or selected gates are refitted.
- Secondary metrics do not supply additional confirmatory discoveries.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Missing manifest/provenance/cost support, failed control, incompatible replay, or runtime cap | Infeasible for the affected estimand | No support/refutation | Repair execution specification |
| Calibration MDE_sim >2 | Underpowered for the useful-effect question | None | Redesign before confirmatory evaluation |
| Powered G LCL>0 and point>=2, with required audit and accounting passed | Scoped conversion against ONE; report r_eff versus r*_g and rescue–harm contributions | Add audited scoped result under C-0043; do not automatically promote C-0035 | S2 gap review, then S3 if warranted |
| Powered G UCL<2 | Useful gain excluded for this fixed rule and panel | Scoped result under C-0043 only; not general C-0034 support | S2 |
| G point>=2 but W<2 | Gated conversion despite subthreshold static selection, not pure stopping savings | Same scoped handling as G evidence warrants | S2 |
| Neither positive rule nor exclusion rule met | Imprecise | None | Report interval; no mechanism claim |
| Difficulty-only model predictions contradicted by powered intervals | Reject that conjunction for the scoped observable setting, subject to validity and replay assumptions | No general causal-provenance promotion | S2 |
| Audit detects defects or unresolved judgments | Recorded-label result only | Preserve C-0042 and broad claims | Register correction before attribution |

Apply the positive rule before the exclusion rule where their numerical criteria overlap; report the full interval and distinguish demonstrated positivity from uncertainty about the 2.0-U magnitude.

C-0029's beyond-agreement question remains open because this experiment has no agreement-only comparator. C-0034/C-0035's broader policy-family and strongest-baseline predictions remain untested. C-0042 is unchanged.

## Budget

- Max GPU-hours: 0.
- Max numerical CPU use: 1 CPU-hour total for fixtures, calibration, and evaluation.
- Max numerical wall-clock: 1 hour.
- Max audit/preflight wall-clock: 8 hours.
- Max total active wall-clock: 9 hours.
- These are hard caps, not runtime measurements. Reaching a cap yields an incomplete/infeasible result; do not reduce bootstrap replicates, controls, or audit samples to obtain a verdict.

## Pseudocode

```
Claude implements the frozen script
freeze code/input hashes and expanded identity manifest
validate schemas, recipes, cluster mapping, and accounting
run synthetic controls; stop on failure or CPU cap
assign hash-based calibration/evaluation partitions

for each family:
    compute fixed-rule calibration W and G
    compute endpoint-specific clustered variance and MDE
    freeze pass/fail gates before opening evaluation labels

for each powered, feasible endpoint:
    average fixed-rule contrasts over ordered pairs per instance
    compute registered paired cluster-bootstrap intervals
    report accuracy, tokens, utility, decomposition, and trace slices

Claude runs blinded, frozen validity audit within its cap
apply scoped decision rules
retain recorded-label/cost limitations and unresolved outcomes
leave C-0029/C-0034/C-0035/C-0042 unchanged absent separate evidence
```
~~~

# 6. Knowledge updates

Add only the scoped open question. Existing notes on C-0029—including C-0032/E-0027—and C-0035—including the derangement-control and donor-repair history—remain unchanged. Their interpretive disputes are recorded above rather than silently overwriting ledger history. No experiment was run, no labels were produced, and no claim is promoted to supported or refuted in this synthesis. [OBS:knowledge/claims.jsonl]

```claims-jsonl
{"op":"add","id":"C-0043","kind":"question","statement":"On the frozen E-0035 stored panels, does a fixed K=2 provenance acquisition-and-selection rule achieve at least 2.0 U over ONE, and how do its rescue, harm, selection and acquisition-cost components explain that result?","status":"open","evidence":[],"parents":["C-0029","C-0034","C-0035","C-0042"],"predictions":["Under conditional i.i.d. attempts and trace-correctness independence within problem, E[W]=0 and E[G]=-E[g*c2]<=0.","For a nonempty acquisition set with positive discordance mass, G>=2.0 iff r_eff>=(2.0/pi+c_C+100*b)/(100*(a+b)).","Useful conversion by the fixed rule requires the registered powered evaluation, full-cost accounting and validity gates; its result does not establish superiority over the strongest measured baseline or value beyond agreement."],"falsified_by":"This is an open scoped question: powered intervals may establish positive conversion, exclude 2.0 U for the fixed rule, or remain imprecise; failed feasibility gates do not falsify conversion.","source":"both"}
```