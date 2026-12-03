I merged both candidates, their cross-reviews, and the rejection feedback, and checked the relevant policy, generation, and scoring code. The recorded Euler improvement remains descriptive evidence; missing retry costs and the historical MathConstruct self-test setting prevent a stronger interpretation. The revised design specifies one fresh MathConstruct pilot with fixed seeds, deterministic population selection, the original two-attempt RESTART policy, and measured comparators; no experiment was executed or queued during this synthesis. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:check_feedback.md] [INFER]

## 1. Convergent

**C-0100—the question of whether RESTART improves the accuracy–tokens frontier—remains open.** Both candidates support auditing accounting and grading before attributing a gain, evaluating matched-cost baseline mixtures, and distinguishing submission timing from answer correctness. Agreement between the candidates does not supply experimental evidence. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

RESTART accepts the first attempt that finishes `submitted` within 38,000 generated tokens, starting a fresh second attempt if necessary and allowing at most two attempts. Its registered cap matches the existing runner ceiling; the policy does not impose an earlier cutoff. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py]

E-0100, the fresh Euler comparison, reports the following results on 170 problems using seeds 21–26. Its six cyclic rotations reuse attempts and are clustered by problem, rather than treated as independent replications. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

| Recorded policy | Definition | Accuracy | Mean generated tokens |
|---|---|---:|---:|
| ONE | Retain the first attempt’s parsed answer. | 50.7% | 10.53 thousand |
| RESTART | Accept the first eligible submission, using at most two attempts. | 53.3% | 14.28 thousand |
| ASC-2 | Compare two answers; on disagreement, purchase a third and apply the recorded fallback. | 54.1% | 27.09 thousand |
| ALWAYS-SHORTER | Purchase two attempts and retain the shorter, retaining the first on ties. | 51.9% | 21.06 thousand |

These are existing scoring results, without a new measurement or accounting audit. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

RESTART minus ONE is recorded as **+2.65 accuracy percentage points** and **+3.75 thousand tokens**. Candidate A’s derived utility difference is approximately **+0.78 units**, using \(U=100A-0.5K\), where \(A\) is fractional accuracy and \(K\) is thousands of generated tokens. This point estimate is below the project’s **2.0-unit useful-effect threshold** and lacks a fully charged utility interval. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

The existing ONE–ASC-2 mixture gives approximately **51.5% accuracy at RESTART’s 14.28-thousand-token cost**, leaving a descriptive gap of approximately **1.8 percentage points**. ALWAYS-SHORTER lies below that chord. This restricted comparison does not establish superiority over missing baselines. [OBS:reviews/review_of_B.md]

Both candidates preserve the following accounting model. For policy \(b\), let \(\epsilon_b\) denote recorded accuracy minus validated accuracy and \(m_b\) denote omitted cost in thousands of tokens. Then, against comparator \(b\),

\[
B_b=100(\epsilon_R-\epsilon_b)+0.5(m_R-m_b),
\qquad
\Delta U_{\mathrm{validated},b}
=\Delta U_{\mathrm{recorded},b}-B_b.
\]

C-0118, the hypothesis that evaluation artifacts explain the apparent utility gain, predicts \(B_b\geq\Delta U_{\mathrm{recorded},b}\). Unknown corrections leave that explanation unresolved. [OBS:candidates/B.md] [INFER]

For a frozen baseline panel \(\mathcal B\),

\[
F(k)=
\max_{\substack{w_b\geq0,\ \sum_b w_b=1\\
                 \sum_b w_bK_b\leq k}}
\sum_b w_bA_b,
\qquad
g=A_R-F(K_R).
\]

C-0117, the hypothesis that baseline mixtures explain the apparent frontier advantage, predicts \(g\leq0\). Mixture selection and uncertain costs must be included in uncertainty calculations; a mixture selected on evaluation data cannot subsequently be treated as fixed. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## 2. Divergent contributions retained

**A — Historical MathConstruct evidence has a setting mismatch.** P01, the stored-row restart pilot, loads MathConstruct files named `tirsubf_OWN_mcong_medium_s*.jsonl`. The associated OWN instruction requests a self-built test, and the format-feedback harness introduces an additional difference from the ordinary S0 runner. Consequently, P01’s MathConstruct result belongs to the self-test extension; a fresh S0 comparison can establish a no-check result but cannot isolate the causal effect of removing self-testing. [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py] [OBS:reviews/review_of_A.md]

P01 reports **+1.78 accuracy points** over ONE on its historical MathConstruct panel, with **+1.12 thousand tokens**, using cross-fitted caps and up to three attempts. That result supplies a labeled planning reference, not a forecast for a fresh two-attempt no-check policy. The loader specifies seeds 1–12. [OBS:~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md] [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py]

This setting correction also matters to T06, the fresh-rollout reinforcement-learning thread, wherever historical MathConstruct shortness signals motivate training. It does not change that thread’s claims here. [OBS:knowledge/INDEX.md] [INFER]

**A — Separate rescue, lost credit, and failure kinds.** The analysis should distinguish correct second-attempt submissions from correct first answers rejected by RESTART’s submission requirement, and stratify these quantities by infrastructure error, token limit, context exhaustion, ordinary stop, and tool-call limit. This decomposition originated with A. [OBS:candidates/A.md]

ONE accepts parsed answers regardless of submission status; RESTART requires an eligible submission. That eligibility asymmetry disadvantages RESTART on this axis, so correcting the comparison must not describe every rejected first answer as evidence against ONE. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:reviews/review_of_B.md]

**B — Failed internal retries can disappear from otherwise successful records.** The generator retries exceptions internally, retains the successful retry’s accounting, and can emit a zero-token record after repeated failure. Counting terminal-error records therefore cannot recover all missing cost. Actual expenditure and hypothetical online-cap expenditure must remain separate. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

The review of B makes a comparator-specific argument worth preserving: omitted work that increases with attempts works against RESTART’s approximately **+0.78 U** over ONE, whereas charging the additional work in ASC-2 would widen RESTART’s approximately **+5.6 U** lead over ASC-2. The latter “can only widen” conclusion depends on ASC-2 actually having at least as much omitted work; attempt counts alone do not establish the differential charge. [OBS:reviews/review_of_B.md] [INFER]

**B — Audit agreements as well as recorded correctness disagreements.** Two answers recorded as wrong can become discordant after correcting a parser, gold answer, or specification. A probability sample of agreement cases, with recorded inclusion probabilities and bounds for uninspected cases, must supplement the disagreement audit. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

**B — Submission analysis must respect its observation process.** Each fresh attempt contributes once, without multiplying observations through cyclic policy rotations. The fixed token cap is administrative censoring; crashes, context exhaustion, and other terminal exits are competing events. More logging points improve accounting and event classification but do not create additional independent submission events. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

Both proposed hazard models remain candidate diagnostics:

- A proposes a Weibull model with problem heterogeneity and a landmark at 8,000 tokens, with 4,000- and 16,000-token sensitivity analyses. [OBS:candidates/A.md]
- B proposes problem-specific rates with a common late multiplier after 19,000 tokens: \(\lambda_i(t)=a_i\) before the split and \(a_i e^\beta\) afterward. [OBS:candidates/B.md]

Neither model identifies a latent runaway state merely by finding a within-problem decline; attempt-level heterogeneity remains an alternative. [OBS:reviews/review_of_B.md] [INFER]

## 3. Conflicts and cheapest resolving actions

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Historical audit or fresh generation first? | Both candidates prioritize accounting; A also proposes fresh MathConstruct data, whereas B proposes only stored-row diagnostics. The supplied project record requests one fresh pilot. | Include a bounded historical screen in the fresh pilot’s preparation, without making log recovery a dependency. Historical screen: 0 GPU-hours, at most 0.5 CPU-hours; fresh acquisition: A estimates approximately 5 GPU-hours, subject to the dry run. |
| Is capped replay exact? | A asserts endpoint-level exactness; B requires evidence about interruption, retries, and actual expenditure. B’s reviewer considers ordinary generated-prefix charging less problematic than retry and input costs. | Test cap-boundary and request-accounting behavior on fixtures and the ten-row dry run. Do not include lower-cap or parallel-cancellation frontier points in this pilot. |
| Can missing cost only strengthen RESTART against ASC-2? | B’s reviewer argues that ASC-2 purchases more attempts; the accounting identity requires the actual differential omitted cost. | Claude first counts zero-token and error rows in the twelve Euler seed files, then inspects already-retained usage records. The count diagnoses visible repeated failures; successful-retry losses remain unbounded without request records. Cost: 0 GPU-hours within the bounded screen. |
| Which hazard model separates the mechanisms? | A favors a landmark Weibull model; B favors a two-piece intensity model. Both face limited repeated attempts and model dependence. | Compare calibration in simulations reproducing six-attempt panels, competing events, and attempt-level heterogeneity. Cost: 0 GPU-hours; cap at 0.5 CPU-hours initially. No mechanism conclusion follows from selecting a model by fit alone. |
| Does a fresh MathConstruct gain establish generic recovery rather than self-testing? | A proposes that interpretation; its review identifies instruction, harness, cap, and attempt-count confounding. | The fresh S0 pilot measures the standard-setting trade-off only. Causal attribution would require a separate matched intervention, whose GPU cost is unknown until throughput is measured. |
| Does insufficient power prevent the pilot? | The candidates invoke the general detectable-effect gate; feedback identifies a conflict with the pilot-tier process. | Compute sensitivity first and retain the fixed exploratory pilot. If sensitivity is worse than the stated planning target, prohibit confirmatory interpretation and redesign any later confirmation. This is not permission to run an underpowered confirm-tier PoC. |

The cost estimates above are planning limits or candidate estimates, not measured runtimes. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:check_feedback.md]

## 4. Dropped or deferred

| Item | Disposition and review reason |
|---|---|
| Zero-token terminal errors fully explain missing work. | Dropped: successful internal retries can also omit costs. |
| Every infrastructure rescue is an artifact. | Dropped: recovery can be a real policy benefit; missing charges, retry-policy differences, and grading errors are separate issues. |
| A new ONE-retry-infrastructure arm immediately repairs fairness. | Deferred: the existing generator already retries internally. Its semantics must first be accounted for. |
| Endpoint rows exactly identify all lower-cap and parallel short-m@k policies. | Dropped: interruption boundaries, concurrent timing, cancellation costs, and retry work are not all identified. |
| Constant post-landmark hazard rules out beneficial earlier restarts. | Dropped as mathematically invalid. Even without competing events, \(\rho'(t)=S(t)[h(t)-\rho(t)]/\int_0^tS(u)\,du\); constant late hazard does not fix the sign. |
| Residual Weibull time is equivalent to left-truncated elapsed Weibull time. | Dropped: their survival functions differ, so the time origin must be explicit. |
| An interval covering constant hazard supports C-0114 or closes lower-cap policies. | Dropped: failure to reject is not equivalence, and submission behavior does not determine correctness or policy value. |
| Per-call timelines automatically repair hazard power. | Dropped: they do not increase independent event counts. |
| Fresh S0 versus historical OWN identifies a self-testing effect. | Dropped: harness and execution differences confound the contrast. |
| The hypothetical PHP frontier MDE is a measured power result. | Dropped: A assumed comparator variance and covariance. Its 1.9–2.4-point Euler calculation remains a sensitivity illustration only. |
| Pooling Euler and MathConstruct automatically increases independent sample size. | Dropped: MathConstruct variants share source problems, and pooling changes the estimand. |
| Pilot outcomes immediately support or refute ledger claims. | Dropped: this iteration changes notes only. |
| Three-attempt RESTART silently replaces the original policy. | Dropped: the preregistration retains two attempts. P01’s three-attempt result remains historical context. |
| Full cap-grid optimization, hinted restarts, and complete baseline acquisition. | Deferred to keep one executable comparison. Any later cap grid must report every registered cell. |

These dispositions follow the cross-reviews rather than introducing a new mechanism judgment. No graveyard entry is revived. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/graveyard.jsonl]

Sequential length-based stopping is already described in *Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, **arXiv:2505.17813**. Under matching eligibility and tie semantics, stopping attempt two once it cannot be shorter preserves ALWAYS-SHORTER’s answer selection; it remains a prior-art baseline behavior. [Paper](https://arxiv.org/html/2505.17813v2#S5.SS3). [FACT:arXiv:2505.17813]

*Optimal speedup of Las Vegas algorithms*, **doi:10.1016/0020-0190(93)90029-9**, assumes correctness whenever an algorithm terminates. Submitted model answers lack that guarantee, so its restart results do not establish answer-accuracy improvement here. [Paper](https://www.sciencedirect.com/science/article/pii/0020019093900299). [FACT:doi:10.1016/0020-0190(93)90029-9]

## 5. Ranked shortlist

1. **Fresh, fully logged MathConstruct comparison with embedded accounting checks.** This combines A’s standard-setting acquisition with B’s accounting safeguards and directly measures RESTART against ONE, ASC-2, and ALWAYS-SHORTER. Estimated acquisition: approximately 5 GPU-hours; hard experiment cap: 16 GPU-hours. [OBS:candidates/A.md] [INFER]
2. **Restricted measured-baseline frontier calculation.** This costs no additional generation when attached to the fresh comparison and tests C-0117 for that panel, with simultaneous uncertainty over costs and accuracies. [OBS:candidates/B.md]
3. **Calibrated within-problem submission diagnostic.** Retain the competing models for C-0113, within-problem submission decline, and C-0114, difficulty mixing with constant within-problem hazard. Defer a separate experiment until the estimator’s observation model and sensitivity are specified. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

The first proposal wins because it supplies missing standard-setting evidence and usable accounting in one acquisition. The restricted frontier is an analysis of that acquisition; the hazard diagnostic cannot independently establish a better accuracy–tokens trade-off. [INFER]

## 6. Knowledge updates

No claim is promoted, refuted, killed, or parked. The C-0100 note below preserves its existing Euler figures and prior-art conclusion while adding the setting and accounting qualifications. [OBS:knowledge/claims.jsonl]

```claims-jsonl
{"op":"update","id":"C-0100","status":"open","notes":"The fresh Euler E-0100 scoring record reports RESTART improving accuracy over ONE by 2.65 percentage points for 3.75 thousand additional generated tokens on 170 problems and six cyclic seed rotations. Descriptive matched-cost comparisons are encouraging, but a fully charged, uncertainty-controlled comparison against the strongest measured baseline frontier remains unavailable. The sequential shorter-attempt successor reproduces ALWAYS-SHORTER selections under matching semantics and is prior-art baseline behavior. Iteration 49 preserves these findings: the approximately +0.78 utility-unit difference over ONE is a derived recorded-cost point estimate without a fully charged utility interval. Internal exception retries can omit work even in successful rows. P01's historical MathConstruct loader selects OWN self-test and format-feedback attempts, so its +1.78-point result does not establish standard no-check performance. The proposed fresh MathConstruct pilot retains the two-attempt, 38000-generated-token RESTART policy and compares it with ONE, ASC-2 and ALWAYS-SHORTER; pilot results cannot establish superiority over unmeasured baseline configurations or promote claims."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 49 retains comparator-specific accounting: validated utility difference equals recorded utility difference minus 100 times differential accuracy error minus 0.5 times differential omitted thousands of tokens. Counting zero-token and terminal-error rows diagnoses visible repeated failures but does not recover costs omitted by successful internal retries. Grading review must include recorded correctness disagreements and sampled agreement cases. Unbounded accounting corrections leave the artifact explanation unidentified; pilot results do not change claim status."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
```

```concept
flowchart LR
  P[MathConstruct problems] --> G["Fresh S0 attempts"]
  G --> L["Full request logging (changed)"]
  L --> O[ONE]
  L --> R["RESTART: at most two"]
  L --> A["ASC-2: at most three"]
  L --> S[ALWAYS-SHORTER]
  O --> E[Offline grading and accounting]
  R --> E
  A --> E
  S --> E
  E --> F[Accuracy and cost frontier]
```

~~~prereg
# Preregistration — Fresh MathConstruct RESTART comparison

- Type: discriminative
- Tier: pilot
- Part and setting: Part A; standard no-check generation, with correctness evaluated offline.
- Target claims: C-0100, the RESTART frontier question; C-0117, baseline-mixture explanation; C-0118, evaluation-artifact explanation.
- Question: Does the original two-attempt RESTART policy retain a favorable accuracy–tokens trade-off on fresh no-check MathConstruct attempts after complete request accounting and offline grading review?
- Execution ownership: Claude implements, generates, measures, and labels; Codex reviews the dry-run artifacts and audits the report.
- Queue intent: One executable pilot ticket after synthesis approval. No historical-log recovery or additional design iteration is a prerequisite.

## Hypotheses under test & predictions

The pilot distinguishes the restricted baseline-mixture and artifact explanations. It does not adjudicate the hazard mechanisms, isolate self-testing, or establish superiority over the complete baseline panel. [INFER]

| Hypothesis | Prediction if true | Observation against the prediction |
|---|---|---|
| C-0117: baseline mixtures explain the advantage. | The fully charged frontier gap g against ONE, ASC-2 and ALWAYS-SHORTER is at most zero. | A resolved positive gap contradicts the explanation for this restricted panel only. |
| C-0118: evaluation artifacts explain the utility advantage. | For each comparator b, correction B_b is at least the recorded positive utility gap. | An upper bound on B_b below the recorded gap, together with a positive corrected gap, contradicts the artifact-only explanation for that comparator. |
| Genuine recovery contributes after accounting. | Correct second-attempt submissions exceed lost first-answer credit sufficiently to leave positive corrected accuracy and utility differences. | Nonpositive corrected differences contradict a positive-gain interpretation of this configuration. |

For submission indicators S1 and S2, submitted-answer correctness Y1 and Y2, and correctness Y1_any of ONE's retained answer,

A_R = E[S1*Y1 + (1-S1)*S2*Y2],
A_ONE = E[Y1_any].

RESTART's net accuracy difference is therefore gross correct second submissions minus first-answer credit that its eligibility rule loses. With fully charged attempt costs K1 and K2,

K_R = E[K1 + (1-S1)*K2],
Delta_U = 100*(A_R-A_ONE) - 0.5*(K_R-K_ONE).

These identities do not require independent correctness across attempts. Their costs include internal failed executions and retries. [INFER]

```predictions
setting: no_check
tier: pilot
model_scope: gpt-oss-120b
primary_metric: restricted_frontier_accuracy_gap_pp
baseline_panel:
  - ONE
  - ASC-2
  - ALWAYS-SHORTER
restart:
  maximum_attempts: 2
  cap_generated_tokens_per_solver_execution: 38000
baseline_mixture_explanation:
  frontier_gap_pp_lte: 0
artifact_explanation:
  correction_B_gte_recorded_utility_gap: true
planning_reference:
  accuracy_gain_pp: 1.78
  origin: "Historical P01 MathConstruct self-test and format-feedback panel, with cross-fitted caps and up to three attempts."
  transferable_effect_established: false
planning_mde_accuracy_pp: 1.78
useful_effect_utility_units: 2.0
mde_formula: "2.80 * problem_clustered_bootstrap_SE; equivalently 2.80 * s_D / sqrt(n_clusters)"
underpowered_action: "Continue only the fixed exploratory pilot; prohibit confirmatory interpretation and redesign any later confirmation before it runs."
claim_promotion: false
```

The numeric planning values are declared thresholds, not newly measured effects. The +1.78-point historical reference is not a lower bound or a justified expectation for the registered policy. [OBS:~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md] [SPEC]

## Design

### Population and manifest

Use the complete MathConstruct `mcong` population returned by the existing `run_compute.py` loader. Its source is `$POC_DATA/construct/instances_g.jsonl`, containing the registered problem variations. The existing panel is described as 276 instances. Do not select instances by past correctness, fresh correctness, or submission status. [OBS:~/SJ/POSTECH/nlp/poc/run_compute.py] [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py]

Claude creates `results/manifest.json` under the assigned experiment directory before generation, using this deterministic rule:

1. Read `instances_g.jsonl`; instantiate every listed object through the existing loader.
2. Record each instance ID, source `name`, parameters, rendered statement, and the loader's source-problem key: the ID prefix before `__`.
3. Preserve an explicit mapping between that key and the source `name`; reject ambiguous mappings or silent constructor failures as an instrument failure.
4. Sort source-problem keys by SHA-256 of `T05-49|` followed by the key; sort instances within a source problem by ID.
5. Record hashes of the source data, prompts, model configuration, tokenizer, runner, parser, checker and scoring implementation.

The full target remains the registered population. Budget-limited partial execution is not silently redefined as a representative population. MathConstruct variants remain together in source-problem bootstrap clusters. [SPEC]

### Generation and seeds

- Model: the gpt-oss-120b checkpoint used for the existing S0 comparisons, with its immutable revision and serving configuration recorded.
- Runner basis: `poc/tir_submit.py` and `poc/tir_native.py`, instrumented by Claude in a dedicated pilot implementation.
- Prompt: existing S0 prompt and submission instruction, without OWN, BLIND, candidate judging, or answer-format rejection feedback.
- Sampling: medium reasoning effort, temperature 1.0, top-p 0.95; 38,000 generated-token ceiling, 64,000-token context limit, and the existing 200-tool-call guard.
- Production seed labels: 49001, 49002, 49003, 49004, 49005, 49006.
- Dry-run seed labels: 49091 and 49092.
- Each attempt begins with an independent conversation and tool session. Retain the existing deterministic mapping from seed label and instance ID to request seed, recording the resulting request seeds.
- Freeze the existing maximum of two internal solver executions after infrastructure exceptions, apply it to every policy's consumed attempt, and charge both executions. An internal retry is distinct from RESTART's second policy attempt.

These are fixed execution conventions for this pilot. The two-attempt RESTART policy is retained for continuity with E-0100; no three-attempt RESTART arm is substituted. [SPEC]

### Ten-row dry run and sensitivity calculation

Before production generation, Claude performs these executable first steps:

1. From E-0100's twelve Euler files—`tirsub3_S0_{euler,eulert}_medium_s{21,...,26}.jsonl`—compute per-problem RESTART-minus-ONE accuracy and recorded-cost utility contrasts, averaging the six rotations within each problem. Report s_D, the clustered bootstrap standard error, and MDE. This historical calculation is an accounting-limited planning diagnostic, not a corrected result.
2. Count zero-token and `error` rows in those files. Inspect only already-retained request/job records, with a combined historical-screen limit of 0.5 CPU-hours. Missing records are reported; fresh generation does not wait for reconstruction.
3. Select the first instance from each of the first five source-problem clusters in the deterministic manifest order. Generate two attempts per instance using dry-run labels 49091 and 49092: exactly ten fresh attempt rows.
4. Compute paired RESTART-minus-ONE accuracy and utility contrasts on those five source-problem clusters, including all retry charges. Report the dry-run MDE and projected production MDE with their severe small-sample limitation.
5. Compare accuracy MDE with 1.78 percentage points and utility MDE with 2.0 units. A zero empirical variance in this tiny dry run is not accepted as evidence of adequate power.
6. Measure actual throughput and logging overhead. Conduct one quick Codex pre-flight of the retained dry-run artifacts, policy semantics, known-answer tests, and budget accounting; then run the fixed pilot.

If MDE exceeds the planning threshold, or cannot be estimated reliably, label the pilot sensitivity inadequate for that effect. Continue the bounded exploratory acquisition under the pilot-tier process; do not present it as a powered confirmation. Any subsequent confirm-tier proposal must change its sample, estimand, or justified target effect before running. No sample expansion or threshold tuning is selected from pilot outcomes. [SPEC]

The dry-run rows are excluded from production estimates and retained in total experiment accounting. Their instrument findings can repair logging bugs before production; any repair that changes policy behavior is documented and rechecked. [SPEC]

### Measured policy panel

Generate six fresh attempts per instance and evaluate six cyclic starting positions, matching the established paired-panel convention. Average rotations within each instance and cluster uncertainty by source problem; rotations are not replications. [SPEC]

- ONE returns the first attempt's final answer, including a parseable non-submitted fallback.
- RESTART returns the first eligible `submitted` answer within the cap, using at most two attempts. No eligible submission means no answer and incorrect.
- ASC-2 compares the first two nonempty answer strings. On equality it returns the second; otherwise it consumes a third attempt and returns the latest nonempty answer in order third, second, first.
- ALWAYS-SHORTER consumes the first two attempts and returns the final answer from the attempt with fewer generated tokens in its retained solver execution; ties retain the first. Failed internal executions are still charged to cost.

For MathConstruct agreement, compare the exact extracted answer strings after removing an enclosing `boxed` wrapper and leading/trailing whitespace only. Do not use the correctness checker, semantic equivalence judging, or gold information to decide agreement. Freeze this equality function in the manifest. [SPEC]

The strongest comparator is determined by the complete measured panel and its mixtures, not assumed in advance. Progressive-Hint Prompting, parallel short-m@k, online DeepConf, provenance-based PROV2, GATE-SHORT, and early-stopping self-consistency remain outside this restricted pilot. No result is described as beating those unmeasured configurations. [INFER]

### Accounting and traces

Retain every request's input and output token usage, sampled-token log probabilities where exposed, raw finish and stop reasons, cumulative token position, full response, full tool code, tool output before archival truncation, session identity, retry lineage, timestamps, checkpoint/configuration identifiers, and execution errors. Distinguish the output shown to the model from the fuller output archived for audit. [SPEC]

Persist usage before entering a retry path. Unknown failed-request usage is never replaced with zero: use server records or declared request-cap bounds. If bounds cannot resolve the cost comparison, report the cost endpoint as unidentified. Missing logits are explicitly marked unavailable and preclude confidence-based analyses, not the registered length/submission comparison. [SPEC]

Charge every execution consumed by each policy, including failed retries. Also report the experiment's entire acquisition expenditure, including dry runs and generated attempts not consumed by a particular policy. Reuse of a shared attempt bank is disclosed; policy accounting is not described as separately measured deployment latency. No lower-cap replay or parallel-cancellation savings are claimed. [SPEC]

Report input/prefill and generated tokens separately, plus active-parameter × input-token and active-parameter × output-token proxies. Record the active-parameter value from model configuration; the proxy is not measured floating-point operations. [SPEC]

### Offline evaluation audit

Use the existing MathConstruct parser/checker only after generation. Before attributing gains, Claude reviews statement validity, gold construction validity where available, parsing, and checker behavior on:

- every instance/rotation where any two registered arms disagree in recorded correctness;
- a 10% independent probability sample of remaining instance/rotation cases, selected with audit seed 49049.

Deduplicate shared answers for inspection while preserving case inclusion probabilities. Review both favorable and unfavorable disagreements. Report weighted corrections and explicit worst-case bounds for uninspected cases; do not claim that sampled agreement inspection proves all remaining labels valid. Codex reviews the resulting records without generating new labels. [SPEC]

## Metrics

- Primary: each arm's accuracy–fully charged token point and RESTART's accuracy gap, in percentage points, against the strongest mixture of the frozen baseline panel at RESTART's expected cost.
- Secondary: paired accuracy and token differences; U = 100*accuracy − 0.5*thousand generated tokens; active-parameter-token proxies; comparator-specific accounting corrections.
- Diagnostic: gross correct second submissions, lost first-answer credit, submission rate, infrastructure failures, context exhaustion, token-cap exits, ordinary stops, tool-call-limit exits, retry charges, and missing logging fields.

Use 20,000 source-problem bootstrap resamples with seed 20261249, retaining all variants and seed rotations together within a cluster. Report the equal-instance population estimand and the observed source-problem count. For the MDE formula, use the clustered bootstrap standard error directly; report s_D = SE*sqrt(n_clusters) as the equivalent cluster-scale quantity. [SPEC]

For frontier uncertainty, construct simultaneous bounds over the four arms' accuracies and mean costs using a bootstrap maximum standardized-deviation statistic. Optimize the frontier gap over that joint region. Exact constant coordinates are fixed; numerical failure produces an unavailable frontier interval, not a fixed-weight substitute. Report ordinary paired contrasts separately. [SPEC]

## Known-answer / sanity tests

1. Reproduce E-0100's recorded scoring results when its unchanged scorer and inputs are available; this checks compatibility, not complete accounting.
2. Use deterministic fixtures containing a correct non-submitted fallback, a failed execution followed by a successful retry, two failed executions, and cap-boundary submissions. Recover the declared answer eligibility and all fixture costs.
3. Plant a candidate exactly on a baseline chord; recover frontier gap zero. Add a baseline above the chord and recover a negative gap.
4. For selected dry-run problem classes, verify known valid constructions and deliberately invalid mutations against the offline checker and statement.
5. Reconcile every cumulative usage total with its request records, including failed executions.
6. Confirm manually specified policy choices on the ten dry-run rows; no threshold or policy is tuned from their correctness.

Failure of an instrument sanity check is an execution defect to repair before production, not evidence against a scientific hypothesis. [SPEC]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Corrected frontier gap is positive and the policy has a favorable accuracy–cost trade-off with positive U against the relevant measured comparison. | Promising restricted-panel pilot; report whether the 2.0-U useful-effect threshold is reached. | None. | S3/S5 to specify a powered, complete-baseline confirmation. |
| Corrected gap is nonpositive, or the apparent utility gain disappears after bounded corrections. | The tested configuration fails the restricted pilot screen; identify whether comparator strength, grading, or cost explains the result. | None. | S2/S3. |
| Valid measurements have intervals too wide to separate the predictions. | Imprecise. | None. | S3; redesign confirmation rather than asserting a mechanism. |
| Required population, accounting, or execution cannot be obtained within the fixed limits. | Infeasible as designed; partial records remain descriptive. | None. | S2/S3. |

A failed quantitative prediction can be described as falsified for the tested pilot configuration when the interval resolves it, but the pilot never promotes or refutes a ledger claim. Infeasibility and imprecision remain separate outcomes. [SPEC]

## Budget

- Estimated generation: approximately 5 GPU-hours, inherited from candidate A's throughput extrapolation; unverified until the dry run.
- Hard maximum: 16 GPU-hours, including dry runs and instrumentation overhead.
- Maximum execution wall-clock: 24 hours after resources are allocated, as this experiment's stop condition.
- Historical screen: at most 0.5 CPU-hours.
- Execution uses `python -m rloop job` or the established wrapper retaining command, timestamps, return code, seconds, GPU allocation, and logs.
- Enforce remaining compute before launching batches. If the full panel cannot finish under the cap, stop and report incomplete acquisition without selecting a favorable completed subset.
- Retain artifacts and record cleanup of temporary processes, GPU allocations, and temporary storage.

## Pseudocode

```text
Claude materializes the deterministic population and configuration manifest.
Claude computes historical Euler RESTART-minus-ONE sensitivity where rows are available.
Claude performs the bounded zero-token/error screen without historical reconstruction.
Claude runs deterministic accounting, policy, grader, and frontier fixtures.
Claude generates the ten fresh dry-run attempt rows.
Claude reports dry-run sensitivity, throughput, provenance, and logging completeness.
Codex performs one quick pre-flight; Claude repairs instrument failures if present.
Claude generates the fixed six-seed production panel within the hard resource caps.
Claude computes the four frozen policies from the same fully logged attempt bank.
Claude performs offline grading review and bounds unresolved corrections.
Claude reports accuracy, tokens, utility, parameter-token cost, traces, and frontier uncertainty.
Claude classifies the result as promising, prediction failed, imprecise, or infeasible.
Codex audits the retained report; pilot execution changes no claim status.
```
~~~

~~~brief
**What changed.** Historical MathConstruct evidence comes from a self-test setting, so it does not yet establish ordinary no-check performance.

**Question.** Does RESTART—a fresh second attempt when the first fails to submit within 38,000 tokens—improve accuracy for its cost after grading and accounting corrections?

**Result.** E-0100, the fresh Euler comparison on 170 problems and six reused seed rotations, records +2.65 accuracy points over ONE for +3.75 thousand tokens. The derived gain is about +0.78 utility units, below the 2.0-unit useful-effect threshold; utility is U = 100·accuracy − 0.5·thousand generated tokens. We specify a fresh MathConstruct comparison of RESTART against ONE, the agreement-stopping baseline ASC-2, and ALWAYS-SHORTER. No experiment was queued this iteration; the single preregistration awaits synthesis approval.

**Why we think so.** Existing scoring records support the descriptive result. Code inspection identifies omitted retry costs and the historical self-test instruction. Neither establishes that artifacts explain the gain.

**What would prove it wrong.** Complete accounting or corrected grading could remove the advantage, or measured baseline mixtures could match it at the same cost.

**Disagreements.** The models differ on replay validity and whether submission-timing models are worth prioritizing. Neither timing model establishes answer quality.

**Next.** Claude computes sensitivity, runs a ten-attempt dry run, and executes the fixed exploratory pilot after pre-flight. Generation is estimated at roughly 5 GPU-hours, capped at 16. We do not know the no-check MathConstruct effect yet; this is the cheapest proposed direct measurement.
~~~

The next stage should sharpen the remaining hypotheses while the proposed pilot proceeds through approval and execution. C-0113, within-problem submission decline, and C-0114, difficulty mixing, still require an identifiable observation model; neither licenses a restart-policy conclusion. C-0117, baseline-mixture explanation, and C-0118, artifact explanation, supply the pilot’s direct contrasts. Calibration is recorded as passed, while the supplied queue has no pending result for this thread, so S8 is not currently justified. [OBS:STATE.yaml] [OBS:PROMPT.md] [INFER]

```vote
next: S3
focus: [C-0100, C-0113, C-0114, C-0117, C-0118]
reason: "Sharpen the submission, baseline-mixture, and accounting explanations for C-0100, the RESTART frontier question, while the proposed fresh MathConstruct pilot proceeds through approval and execution."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```