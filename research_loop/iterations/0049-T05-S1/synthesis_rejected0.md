The candidates converge on auditing RESTART’s accounting before interpreting its apparent advantage. Source inspection confirms two limitations: failed executions can lose their token charges, and the historical MathConstruct pilot uses a self-test harness. Neither finding establishes that artifacts explain the gain; the fresh comparison retained below still lacks the numerical power calculation and executable pre-flight needed for queue admission. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py] [INFER]

## 1. Convergent

**The frontier question remains open.** C-0100 asks whether RESTART improves the accuracy–tokens frontier on Euler and MathConstruct with gpt-oss-120b in the standard no-check setting. Both candidates retain accounting, comparator mismatch, and submission dynamics as distinct explanations requiring discrimination. Agreement between candidates does not support any hypothesis empirically. [OBS:candidates/A.md] [OBS:candidates/B.md]

**The implemented policy must remain explicit.** E-0100, the fresh Euler RESTART comparison, uses a 38,000-generated-token ceiling and at most two attempts, accepting the first eligible `submitted` answer. The ceiling matches the runner’s existing ceiling; RESTART introduces no earlier cutoff. ONE retains one attempt’s parsed answer, including eligible free-text fallback answers; RESTART requires submission. ALWAYS-SHORTER generates two attempts and retains the shorter, breaking ties toward the first. ASC-2, the project’s agreement-stopping baseline, uses two attempts when their nonempty answers agree and otherwise obtains a third with its frozen fallback rule. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py]

The stored Euler results cover **170 problems and six seeds, 21–26**, combined into six overlapping rotations per problem:

| Arm | Recorded accuracy | Recorded generated tokens per rotation |
|---|---:|---:|
| ONE | 50.7% | 10.53 thousand |
| RESTART | 53.3% | 14.28 thousand |
| ASC-2 | 54.1% | 27.09 thousand |
| ALWAYS-SHORTER | 51.9% | 21.06 thousand |

These are existing scoring results, not newly measured or audited outcomes. The rotations must remain clustered by problem. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

RESTART minus ONE is **+2.65 accuracy percentage points** for **+3.75 thousand generated tokens**. Candidate A derives approximately **+0.78 utility units**, using \(U=100A-0.5K\), where \(A\) is fractional accuracy and \(K\) is thousands of generated tokens. That derived point estimate has neither a reported utility confidence interval nor complete retry accounting. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

**Audit before attribution.** C-0118 is the hypothesis that grading errors or omitted costs explain an apparent utility gain. Both candidates propose separating gross rescues, lost first-answer credit, failure kinds, and cost corrections. The generator retries exceptions internally; a successful retry can conceal an earlier failed execution, while repeated failure leaves a zero-token error record. Counting terminal errors alone cannot recover all missing work. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

**Compare mixtures, not isolated points.** C-0117 is the hypothesis that matched-cost baseline mixtures explain RESTART’s apparent frontier advantage. Both candidates retain a restricted-panel screen, while recognizing that missing baselines prevent a complete frontier claim. The prior synthesis reports approximately **51.5% accuracy** for the ONE–ASC-2 mixture at RESTART’s recorded cost, leaving a descriptive gap of approximately **1.8 percentage points** on the same Euler panel, without an uncertainty interval. [OBS:prev/synthesis.md] [OBS:reviews/review_of_B.md]

**Submission dynamics are not policy value.** C-0113 proposes declining submission hazard within problems; C-0114 proposes constant within-problem hazard with pooled decline caused by problem heterogeneity. Both candidates retain this discrimination, but the reviews require separating submission timing from correctness, startup costs, and finite-budget policy performance. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

All comparisons report accuracy and fully charged generated tokens together, utility secondarily, input/prefill tokens separately, and active-parameter–token cost with its accounting convention stated. No answer-time grader, self-test, or model judge belongs in the headline setting. [OBS:CHARTER.md] [OBS:process/directives.md]

## 2. Divergent contributions retained

**A — MathConstruct setting correction.** P01, the stored-row restart pilot, loads MathConstruct files named `tirsubf_OWN_mcong_medium_s*.jsonl`. Their runner appends an instruction to construct and run a self-test, and supplies answer-format feedback. OWN-EF denotes this self-test, environment, and format-feedback harness. P01’s MathConstruct result therefore cannot establish standard no-check performance. This is a code-supported provenance concern; the remote execution lineage has not been audited here. [OBS:~/SJ/POSTECH/nlp/poc/pilot_restart_screen.py] [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py]

A’s fresh S0 proposal survives as a measurement of standard-setting performance. S0 is the solver without the OWN instruction. Comparing fresh S0 with historical OWN-EF cannot identify the causal effect of self-testing because the harness and execution conditions also differ. The setting concern also matters to T06, the reinforcement-learning thread, wherever historical MathConstruct shortness signals motivate no-check training. [OBS:reviews/review_of_A.md] [INFER]

**B — Explicit accounting identity.** For arm \(a\), define accuracy overstatement \(\epsilon_a=A_a^{recorded}-A_a^{validated}\) and omitted generated-token cost \(m_a=K_a^{full}-K_a^{recorded}\). Against comparator \(b\),

\[
B_{a,b}=100(\epsilon_a-\epsilon_b)+0.5(m_a-m_b),
\qquad
\Delta U^{validated}_{a,b}
=\Delta U^{recorded}_{a,b}-B_{a,b}.
\]

Artifact-only explanation predicts \(B_{a,b}\geq\Delta U^{recorded}_{a,b}\). Corrections must be comparator-specific; a positive comparison against ONE and a comparison against ASC-2 are different endpoints. [OBS:candidates/B.md] [INFER]

B also retains audit coverage beyond recorded correctness disagreements. Different answers recorded as wrong can become discordant after correction. Audit both directions of arm disagreement and either inspect the remaining population or use a declared probability sample with bounds for uninspected cases. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

**B — Selection-aware frontier uncertainty.** For a frozen baseline set \(\mathcal B\),

\[
F(k)=
\max_{\substack{w_b\geq0,\;\sum_b w_b=1\\
\sum_b w_bK_b\leq k}}
\sum_b w_bA_b,
\qquad
g=A_R-F(K_R).
\]

A mixture is randomized independently of correctness. Simultaneous uncertainty must cover arm accuracies and costs; optimize the gap over that confidence region rather than selecting a mixture on evaluation rows and subsequently treating its weights as fixed. [OBS:candidates/B.md] [INFER]

**A and B — Alternative hazard specifications remain alternatives.**

- A proposes a Weibull model with problem heterogeneity, a landmark at 8,000 tokens, and sensitivity landmarks at 4,000 and 16,000 tokens. Its time-origin and censoring interpretation require repair. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]
- B proposes a two-piece submission intensity, \(a_i\) before 19,000 tokens and \(a_i e^\beta\) afterward. Declining hazard predicts \(\beta<0\); the constant-hazard restriction predicts \(\beta=0\). Six attempts per problem may inadequately identify the problem-specific rates and late effect. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]

Use each fresh attempt once for hazard analysis. Treat crashes, context exhaustion, and terminal non-submission as competing events; administrative token-cap censoring is a different observation process. Neither model by itself identifies a latent runaway state. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]

## 3. Conflicts and cheapest resolving actions

| Conflict | Positions preserved | Cheapest resolving action and cost |
|---|---|---|
| Is capped replay exact? | A asserts endpoint-based exactness; B distinguishes counterfactual cap cost from incurred execution cost. The reviews disagree about how restrictive prefix invariance must be. | Claude validates boundary behavior, retry accounting, and tool-turn interruption on deterministic fixtures first: 0 GPU-hours. Any live validation needs the proposed dry run; cost is unknown beforehand. |
| Does constant tail hazard rule out useful earlier restarts? | A derives that policy conclusion; B restricts interpretation to submission dynamics. | Retain the review’s mathematical correction below: 0 GPU-hours. Policy value still requires measured correctness and cost. |
| Which hazard model should be used? | A uses Weibull/frailty restrictions; B uses a fixed early/late split. | Compare calibration under simulated observation processes, including competing events and attempt-level heterogeneity: A estimates under 0.5 CPU-hours, 0 GPU-hours. Neither model is selected by this synthesis. |
| Do stored records justify another diagnostic? | Both candidates rank the audit first; the review of B identifies missing generation-job evidence and the project record’s preference for fresh logging. | One bounded manifest/log inspection, followed by an explicit sufficiency decision. A estimates under 0.1 CPU-hours plus about two hours of offline audit; no open-ended recovery. |
| Is the complete frontier test underpowered? | A concludes yes from assumed Progressive-Hint Prompting variance and covariance; B says the required endpoint variance is unavailable. | Claude computes the actual paired, problem-clustered variance. A’s 1.9–2.4-point Euler estimate is sensitivity analysis, not an empirical admission gate. Existing-row calculation costs 0 GPU-hours if the required matched rows exist. |
| What should follow the audit? | A ranks hazard analysis ahead of fresh MathConstruct acquisition; B ranks the frontier screen ahead of hazard analysis and omits fresh acquisition. | Use the bounded audit to determine identifiable endpoints, then repair the fresh matched comparison. The proposed approximately 5 GPU-hour MathConstruct estimate remains unverified until a dry run. |

These disagreements are retained rather than resolved by candidate preference. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

The hazard review supplies a specific correction. Without competing events, let \(S(t)\) be survival, \(F(t)=1-S(t)\), \(H(t)=\int_0^t S(u)\,du\), and \(\rho(t)=F(t)/H(t)\). Then

\[
\rho'(t)=\frac{S(t)}{H(t)}\bigl(h(t)-\rho(t)\bigr).
\]

A constant hazard after a landmark does not determine the sign of this derivative. Also, conditioning an elapsed-time Weibull distribution on survival to \(t_0\) gives residual survival
\(\exp\{-\lambda_i[(t_0+r)^k-t_0^k]\}\), not generally a new Weibull distribution in residual time \(r\). [OBS:reviews/review_of_A.md] [INFER]

## 4. Dropped or deferred

| Item | Disposition and review reason |
|---|---|
| Terminal-error rescues establish an accounting artifact. | Dropped. Retry recovery can be a real policy benefit, while missing charges can occur in successful rows. Separate policy differences, label errors, and omitted expenditure. |
| ONE-retry-infra is automatically the fair baseline. | Deferred. The existing runner already retries internally; a new comparator needs an explicit, matched retry budget. |
| Correctness-disagreement-only auditing falsifies C-0118. | Dropped. It leaves possible differential errors outside that stratum unbounded. |
| Endpoint totals establish exact parallel short-m@k cost. | Dropped. Concurrent completion order and cancellation expenditure are not identified by terminal token totals in this tool-using runner. |
| A confidence interval covering constant hazard confirms C-0114 or closes lower-cap restarts. | Dropped. Non-rejection is not equivalence, and submission hazard does not determine policy accuracy. |
| More timeline points automatically repair hazard power. | Dropped. They improve execution accounting and covariate observation, not the number of independent submission events. |
| Fresh S0 attributes the historical MathConstruct gain to OWN. | Dropped. Historical comparison confounds instruction, harness, and execution. |
| Pool Euler and MathConstruct as 446 independent problems. | Dropped. MathConstruct variants require source-problem clustering, and pooling requires declared population weights. |
| Automatically promote claims after pilot outcomes. | Dropped. Pilot findings leave hypothesis status unchanged. |
| Interpret all cap-grid cells as exact or select the best as confirmation. | Dropped. A’s grid—12, 16, 20, 24, 28, 32, and 38 thousand tokens with two or three attempts—survives only as a conditional descriptive screen after replay validation. Report every cell. |
| Implement the hinted-restart successor now. | Deferred. C-0116, hint-driven restart submission, overlaps C-0085, the main thread’s hinted-versus-fresh Euler question. No duplicate experiment is added. |

These are design removals, not experimental refutations. No graveyard direction is revived. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/graveyard.jsonl]

The sequential shorter-attempt cutoff remains prior-art baseline behavior. *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813, describes parallel short-m@k and a sequential variant. Its parallel procedure stops competing thinking processes after the first \(m\) finish; this does not supply missing cancellation measurements for our runner. [Paper](https://arxiv.org/html/2505.17813v2). [FACT:arXiv:2505.17813] [INFER]

*Optimal speedup of Las Vegas algorithms*, doi:10.1016/0020-0190(93)90029-9, assumes that termination returns a correct answer. Submitted model answers do not meet that assumption, so its restart results cannot establish our accuracy–tokens improvement. Both cited papers were located in this session; fabrication is not suspected. [Publisher record](https://www.sciencedirect.com/science/article/pii/0020019093900299). [FACT:doi:10.1016/0020-0190(93)90029-9] [INFER]

## 5. Ranked shortlist

1. **Bounded Euler accounting and grading audit.** It addresses C-0118 and can invalidate downstream interpretation at 0 GPU-hours; stop when retained evidence cannot bound the correction. [INFER]
2. **Restricted baseline-mixture screen.** It directly addresses C-0117 using existing measured arms, at 0 GPU-hours when corrected costs and labels suffice; a positive result remains restricted-panel evidence. [INFER]
3. **Fresh standard-setting MathConstruct comparison.** Combine A’s fresh S0 acquisition with B’s matched-frontier analysis, without causal attribution to historical OWN-EF. A estimates approximately 5 GPU-hours, but throughput and endpoint power remain unverified. [OBS:candidates/A.md] [INFER]

The hazard alternatives remain available for later diagnostic design. Their model-identification problems and indirect relationship to policy value place them below the direct frontier comparison in this shortlist; A’s different ranking is preserved in the conflict table. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Why the top proposal beats the others:** the recorded Euler utility increment against ONE is only approximately 0.78 units, and the inspected generator can omit retry expenditure. A bounded audit can determine whether that comparison is interpretable before either mechanism fitting or fresh confirmation. It must not turn into another historical-recovery project. [OBS:candidates/A.md] [OBS:reviews/review_of_B.md] [INFER]

## 6. Knowledge updates

Only scope and interpretation notes change. C-0100 remains open, and the competing hypotheses remain hypothesized. No new measurement, supported mechanism, or refutation is added. [INFER]

```claims-jsonl
{"op":"update","id":"C-0100","status":"open","notes":"Iteration 49 retains the recorded fresh Euler RESTART comparison but does not establish complete frontier superiority. Inspection of the P01 MathConstruct loader and OWN-EF runner identifies a self-test and format-feedback harness, so P01's MathConstruct result cannot establish standard no-check performance. Fresh S0 measurements must not be interpreted as a causal comparison with historical OWN-EF. The proposed fresh diagnostic still requires numerical endpoint power and executable pre-flight evidence."}
{"op":"update","id":"C-0113","status":"hypothesized","notes":"The proposed Weibull and piecewise hazard diagnostics remain alternative restricted models. Declining conditional submission hazard would not alone identify a latent runaway state or establish an accuracy-preserving restart policy; competing events, attempt-level heterogeneity, finite-sample calibration, and the time origin require explicit treatment."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"A hazard confidence interval containing zero does not establish practically constant within-problem hazard. Constant hazard after a landmark does not alone rule out useful earlier restarts because earlier submission dynamics, correctness, startup expenditure, and competing exits also determine policy value."}
{"op":"update","id":"C-0117","status":"hypothesized","notes":"The descriptive fresh Euler gap above the ONE–ASC-2 chord is approximately 1.8 accuracy percentage points without an uncertainty interval. A valid frontier test must propagate joint accuracy and cost uncertainty through baseline-mixture optimization. Positive evidence against a restricted baseline panel cannot establish superiority over missing matched baselines."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"The inspected generator can discard failed-execution costs before a successful retry, as well as leave zero-token terminal-error records. Artifact corrections must be comparator-specific and cover possible grading errors outside recorded correctness disagreements. Missing retry accounting leaves the fully charged contrast unidentified unless explicit bounds suffice; terminal-error counts alone do not establish the direction or magnitude of the correction."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
```

~~~brief
**What changed.** The restart comparison now has two concrete evidence limitations: missing retry charges and historical MathConstruct data generated with self-testing.

**Question.** Does RESTART improve mathematical accuracy per token without checking answers, and could accounting errors or stronger baseline mixtures explain the apparent gain?

**Result.** Both models prioritize a bounded audit. E-0100, the fresh Euler restart comparison, records a 2.65-percentage-point accuracy gain over one attempt for 3.75 thousand additional tokens across 170 problems and six overlapping seed rotations. The resulting approximately 0.78-unit utility increment is a derived estimate, not a fully audited result.

**Why we think so.** Source inspection confirms that failed executions can lose their token charges. It also confirms that P01, the historical MathConstruct restart pilot, uses a self-test harness. These findings establish limitations, not explanations of the measured gain.

**What would prove it wrong.** Complete accounting and validated labels could show that the advantage survives; a stronger matched baseline mixture could instead remove it.

**Disagreements.** The models differ on replay validity, hazard-model choice, and whether hazard analysis should precede fresh comparison.

**Next.** Perform one bounded audit, costing zero GPU-hours and roughly two hours of offline review. Prepare the fresh MathConstruct comparison, provisionally estimated at five GPU-hours. We do not know its detectable effect yet; the cheapest check is a paired variance calculation and a ten-row logging and throughput dry run.
~~~

```concept
flowchart LR
  P[MathConstruct problems] --> G[Fresh S0 attempts]
  G --> L["Full execution logging (changed)"]
  L --> O[ONE]
  L --> R[Fixed RESTART]
  L --> B[Agreement and shorter baselines]
  O --> Q[Offline grading audit]
  R --> Q
  B --> Q
  Q --> F[Accuracy and fully charged frontier]
```

~~~prereg
# Preregistration — Fresh MathConstruct restricted-frontier diagnostic

- Type: discriminative
- Tier: pilot
- Part and setting: Part A; standard no-check inference, with correctness evaluation offline.
- Target claims: C-0100 (RESTART's accuracy–tokens frontier), C-0117 (baseline mixtures explain apparent advantage), and C-0118 (grading or accounting artifacts explain apparent utility).
- Question: Does fixed RESTART retain a positive accuracy gap over a frozen restricted baseline frontier on fresh standard-setting MathConstruct attempts after grading and accounting corrections?
- Admission status: NOT READY FOR QUEUE ADMISSION. Numerical endpoint power, an executable logging implementation, and the ten-row dry-run record are missing. This block preserves the merged design without asserting that those gates have passed.
- Execution responsibility: Claude implements, measures, and labels; Codex reviews and audits.

## Hypotheses under test & predictions

Let A_a be validated accuracy and K_a fully charged generated tokens in thousands for arm a. For the frozen baseline set, define F(k) as the largest mixture accuracy with mean cost at most k, and g = A_RESTART − F(K_RESTART).

For each fixed comparator b, define the artifact correction B_b = 100(ε_RESTART − ε_b) + 0.5(m_RESTART − m_b). Then corrected ΔU_b equals recorded ΔU_b minus B_b. These are the retained frontier and accounting models. [INFER]

| Hypothesis | Predicted outcome if true | Contradicting outcome |
|---|---|---|
| C-0117, restricted to the frozen panel | The population frontier gap is at most zero. | A positive simultaneous lower bound for g contradicts the restricted comparator explanation. |
| C-0118, for a specified positive utility contrast | B_b is at least the recorded positive ΔU_b. | A positive corrected lower bound with correction bounds too small to erase the gain contradicts the scoped artifact-only explanation. |

A positive restricted-panel result cannot refute C-0117 for the complete required baseline set. A fresh S0 result cannot identify the causal effect of historical self-testing. [INFER]

```predictions
predictions:
  - claim: C-0117
    scope: "Fresh standard-setting MathConstruct and the frozen restricted baseline panel."
    metric: "Validated RESTART accuracy minus the strongest baseline-mixture accuracy at RESTART's fully charged mean generated-token cost."
    predicted_if_true: "The population gap is at most zero."
    falsifier: "The simultaneous lower confidence bound for the gap is greater than zero."
  - claim: C-0118
    scope: "Each prespecified RESTART-versus-baseline utility contrast with a positive recorded gap."
    metric: "Recorded utility gap minus the independently bounded differential grading and omitted-cost correction."
    predicted_if_true: "The corrected population utility gap is at most zero."
    falsifier: "The corrected lower confidence bound is greater than zero and the correction bounds cannot erase the recorded gain."
```

## Design

- Manipulated variable: the fixed answer-retention and stopping policy applied to fresh, independently initialized S0 attempts.
- Controlled variables: gpt-oss-120b checkpoint, prompt, tokenizer, sampling settings, tool environment, context limit, generated-token ceiling, submission semantics, and internal retry budget.
- Model/data: the proposed 276-instance MathConstruct panel. Freeze its exact instance manifest and source-problem cluster map before execution; do not treat variants as independent problems.
- Seeds: six fresh seed labels, frozen and checked for prior use before admission. Six rotations are paired summaries, not six population replications.
- Candidate: RESTART with a 38,000-generated-token ceiling per execution and at most three logical attempts, retaining the first eligible submission; no eligible submission receives zero correctness credit.
- Baselines: ONE, ASC-2, and ALWAYS-SHORTER, using the existing scorer's frozen answer-eligibility and tie rules adapted only to the offline MathConstruct grader.
- Strongest simple baseline: the strongest matched-cost mixture of these three measured baselines.
- Scope limit: this panel omits matched Progressive-Hint Prompting, online confidence stopping, provenance selection, token-gated shorter selection, and the complete published length/agreement-stopping configurations. Full-frontier superiority is not an admissible conclusion.

Generate six independent attempts per instance under the same fixed ceiling. Report the actual acquisition expenditure separately from each policy's incurred-path cost. Charge every internal retry and failed request belonging to a policy's used attempts; do not replace full execution expenditure with min(recorded tokens, cap). Policy composition is admissible only after validating that its fixed-ceiling attempt primitive and execution semantics match deployment. [INFER]

Retain full model outputs, token IDs and available token probabilities, request usage, timestamps, raw finish reasons, submission events, context exhaustion, tool outputs, execution/session identities, retry lineage, and model/configuration hashes. Missing usage must remain missing or bounded, never silently zero-filled.

Use the repaired offline statement checker. Audit specification, gold constructions, parsing, and both directions of arm disagreement before attributing a gain. Cover the remaining population through exhaustive inspection or a frozen probability-sampling design with explicit correction bounds.

## Known-answer / sanity test

1. Recover hand-specified costs for a failed execution followed by a successful retry and for repeated failure.
2. Preserve ONE's fallback-answer eligibility while enforcing RESTART's submission requirement.
3. Reconcile request-level token totals with each logical attempt's aggregate.
4. Recover zero frontier gap when a synthetic candidate lies on a baseline chord; identify a negative gap after adding a baseline above that chord.
5. Check known valid constructions and planted invalid mutations offline.
6. Run ten fresh rows through the full logging, grading, and accounting pipeline before the main acquisition. The dry run establishes execution feasibility and throughput, not population power.

## Metrics

- Primary: the restricted, validated frontier gap g.
- Co-primary reporting: each arm's accuracy and fully charged generated-token point, with paired accuracy and token differences.
- Secondary: U = 100A − 0.5K; comparator-specific artifact corrections; input/prefill tokens; active-parameter–token cost; tool and wall-clock expenditure; rescue and lost-answer-credit decomposition; submission and failure-kind distributions.
- Uncertainty: resample source-problem clusters while preserving all variants, seeds, and policy pairings. Propagate simultaneous accuracy and cost uncertainty through frontier optimization.

## Power and admission gate

Before the main run, Claude must publish the numerical minimum detectable effect, approximately 2.80·s_D/√n, for the actual paired problem-clustered contrasts, and calibrate uncertainty for the optimized frontier endpoint.

The supplied candidates do not provide the needed matched MathConstruct variance. Candidate A's hypothetical Euler Progressive-Hint Prompting calculation is not transferable, and the historical self-test gain is not a validated standard-setting effect forecast. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

Do not admit or launch the main experiment while the numerical gate is unknown. If the detectable effect exceeds the justified plausible effect, redesign the comparison. More cyclic rotations or pooling Euler with MathConstruct cannot substitute for an independent-cluster calculation.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Complete accounting and a positive simultaneous restricted-frontier lower bound | The pilot motivates a complete matched-baseline comparison. | None. | S2/S3 |
| Corrected frontier upper bound at most zero | The current fixed policy does not exceed the restricted frontier under the registered comparison. | None; retain scoped pilot result. | S2 |
| Bounded interval spans zero | The comparison is imprecise. | None. | S3 |
| Missing accounting, invalid grader, failed execution semantics, or failed admission gate | The proposed endpoint is infeasible as designed. | None. | S1 |

## Budget

- Estimated GPU-hours: approximately 5, inherited from Candidate A's unverified throughput extrapolation.
- Max GPU-hours: 16, including the dry run.
- Max wall-clock: freeze from the dry-run execution estimate before admission.
- Stop condition: stop on the compute cap, missing required accounting, or failed sanity checks. Retain partial artifacts without presenting a selected partial panel as the registered population.
- Provenance: execute through the project job wrapper and retain command, return code, elapsed time, compute use, and logs.

## Pseudocode

```text
Freeze population, clusters, seeds, policies, grader, retry policy, and code hashes.
Obtain the numerical endpoint-specific power calculation.
If power or implementation prerequisites fail, return NOT ADMITTED.
Run the ten-row dry run and verify logging, accounting, and known-answer fixtures.
If the dry run fails or projected cost exceeds budget, return INFEASIBLE.
Acquire the frozen fresh S0 panel with complete execution records.
Audit grading and reconcile all request and retry expenditure.
Evaluate the fixed candidate and baseline policies.
Compute paired trade-offs and the simultaneous restricted-frontier interval.
Report traces, limitations, and pilot outcomes without promoting claims.
```
~~~

## Independent next-stage vote

Calibration is recorded as passed, but this thread has no pending experiment or result inbox in Run info. [OBS:STATE.yaml] [OBS:PROMPT.md]  
The synthesis preserves useful diagnostics without resolving the fresh design’s missing power and execution prerequisites. [INFER]  
S1 remains necessary to produce a queue-admissible comparison; S8 is unavailable under the supplied thread queue state. [INFER]

```vote
next: S1
focus: [C-0100, C-0117, C-0118]
reason: "Repair the fresh standard-setting comparison for C-0100, the RESTART frontier question, by computing endpoint power and completing the logging dry run; C-0117 tests baseline mixtures and C-0118 tests grading and accounting explanations."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The fresh MathConstruct comparison lacks a numerical endpoint-specific detectable-effect calculation."
  - "The fresh comparison lacks an executable fully logged runner and a completed ten-row pre-flight."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The requested fresh pilot is not queue-ready: the candidates do not supply numerical power or executable pre-flight evidence. P01's historical MathConstruct result also uses a self-test harness and cannot establish standard no-check performance."
```