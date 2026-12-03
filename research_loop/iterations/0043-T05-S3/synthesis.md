The synthesis retains E-0100 (the fresh Euler RESTART comparison): recorded accuracy improves over one attempt, and descriptive matched-cost comparisons are encouraging, but superiority over the complete baseline frontier remains unestablished. The main distinction is between recovering non-submitted attempts and selecting better completed answers; these explain different policies. Unsupported numerical mechanism forecasts are removed, while the reviews’ disagreements remain explicit. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

## 1. Convergent

### Scope and recorded evidence

C-0100 asks whether RESTART or its successors improve the accuracy–tokens frontier on Euler and MathConstruct with gpt-oss-120b, without answer-time verification or model judging. Both candidates retain this question as unresolved; neither establishes superiority over all required measured baselines and their matched-cost mixtures. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

RESTART caps an attempt at 38,000 generated tokens, accepts the first answer whose finish status is `submitted`, and allows at most two attempts. It does **not** choose between completed answers by length. E-0100 evaluates fresh seeds 21–26 on 170 Euler problems, using six cyclic rotations of those same attempts per problem; the 1,020 rotations are not independent replications. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

| Recorded arm | Accuracy | Mean generated tokens per rotation |
|---|---:|---:|
| ONE: retain one attempt | 50.7% | 10.53 thousand |
| RESTART: stop at first eligible submission | 53.3% | 14.28 thousand |
| ASC-2: project agreement-stopping baseline | 54.1% | 27.09 thousand |
| ALWAYS-SHORTER: generate both, retain shorter | 51.9% | 21.06 thousand |

These are stored scoring results, not a new measurement or a new audit. ASC-2 compares the first two answers and, without agreement, uses a third attempt under the recorded fallback rule. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

RESTART minus ONE is +2.65 accuracy percentage points, with recorded 95% problem-clustered interval [+1.57, +3.82], for +3.75 thousand generated tokens [+2.97, +4.58]. Against ASC-2, its accuracy difference is −0.78 points [−2.16, +0.69], with −12.80 thousand tokens [−14.34, −11.30]; the recorded accuracy non-inferiority criterion was not met. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

The outcome decomposition is 778 rotations completing at attempt 1, 104 completing at attempt 2, and 138 never completing. Thus 242 first attempts were ineligible for submission-based acceptance. ONE nevertheless credits a parsed final answer regardless of finish status and without RESTART’s cap; net gain therefore does not identify gross correct restart submissions. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

The reporting target remains accuracy, fully charged tokens, and
\[
U=100A-0.5K,
\]
where \(A\) is accuracy as a fraction and \(K\) is thousands of tokens. The scoring log reports generated-token costs but no utility estimates or utility intervals; these must be supplied by the executor with full accounting before a utility-based claim. This synthesis does not create new measurements from rounded results. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [INFER]

### Descriptive frontier evidence survives

Candidate B’s descriptive comparisons must remain visible:

- Mixing ONE and ASC-2 at RESTART’s mean cost gives approximately **51.5% accuracy**, versus RESTART’s 53.3%: about **1.8 percentage points above that mixture**, without an interval. This concerns the same 170-problem, six-seed Euler panel. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]
- The historical ONE→Progressive-Hint Prompting (PHP) chord has a slope of **0.56 accuracy points per extra thousand tokens**, versus RESTART’s **0.71**. Candidate B’s incremental-cost interpolation predicts **+2.10 points** from the PHP chord, versus RESTART’s **+2.65**. The resulting **0.55-point descriptive gap** compares historical seed 5 with fresh seeds 21–26, so it is not a matched-population frontier estimate. [OBS:candidates/B.md]
- P01, the stored-row restart pilot, chose **38,000 tokens and two attempts on Euler**; on MathConstruct it chose **three attempts**, with caps ranging from **12,099 to 38,000 tokens** across folds. Its recorded MathConstruct RESTART point is **82.0% at 6.29 thousand tokens**, compared with ONE’s **80.2% at 5.17 thousand**, GATE-NC’s **82.1% at 7.05 thousand**, and ASC-2’s **82.2% at 14.71 thousand**. These are pilot-tier comparisons; the summary does not specify the underlying seed count. [OBS:~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md]

These observations justify further comparison, without establishing a positive uncertainty-controlled gap against the strongest baseline. [INFER]

### Common comparison model

For a policy that switches from attempt 1 to attempt 2, with switch indicator \(S\) and offline correctness \(Y_j\),
\[
\Delta A=
P(S=1,Y_1=0,Y_2=1)-P(S=1,Y_1=1,Y_2=0).
\]
This rescue-minus-harm identity needs no independence assumption. For actual RESTART versus ONE, rejected first-answer credit must also be represented; the switch-only identity cannot silently omit rejection of both candidates. [OBS:candidates/A.md] [OBS:reviews/review_of_B.md] [INFER]

Under conditionally independent, identically distributed attempts, define \(\rho_i\) as non-submission probability, \(q_i\) as correctness conditional on submission, and \(\tau_i\) as expected capped attempt cost. Candidate B’s model gives
\[
\text{gross rescue}=E[\rho_i(1-\rho_i)q_i],
\qquad
K_{\mathrm{RESTART}}=E[\tau_i(1+\rho_i)].
\]
Gross rescue must be reduced by lost first-answer credit to compare with implemented ONE; total restart cost must be compared with ONE’s uncapped cost to obtain incremental expenditure. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

The population frontier target is
\[
F(k)=\max_{\substack{w_b\ge0,\ \sum_b w_b=1\\
\sum_b w_bK_b\le k}}\sum_b w_bA_b,
\qquad
g=A_{\mathrm{candidate}}-F(K_{\mathrm{candidate}}).
\]
Mixtures select baseline arms independently of the answer. Estimating \(g\) requires uncertainty control for baseline selection and mixture weights, or weights frozen on separate development data. [OBS:candidates/A.md] [INFER]

### Prior art constrains the successor

Sequential short-1@2 means generating up to two attempts, retaining the shorter eligible answer, and stopping the second once it cannot beat the incumbent’s length. Section 5.3 of *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813, already describes sequential length-based stopping. Equivalence requires matching eligibility, length units, ties, and completion semantics. [Verified paper](https://arxiv.org/html/2505.17813v2#S5.SS3). [FACT:arXiv:2505.17813]

Under the stored ALWAYS-SHORTER semantics, including ties retaining attempt 1, the successor selects the same answers: **its recorded Euler accuracy is 51.9%, 1.4 points below RESTART and 1.2 points above ONE**. The review therefore says its accuracy-improvement opportunity can matter only on MathConstruct in these comparisons; Euler token savings remain a separate frontier question. [OBS:reviews/review_of_A.md] [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

Online DeepConf requires per-prompt warmup and adaptive stopping; a terminal-confidence selector alone is not that baseline. Warmup must be charged. This is documented in *Deep Think with Confidence*, arXiv:2508.15260. [Verified paper](https://arxiv.org/html/2508.15260v1#S3.SS3). [FACT:arXiv:2508.15260]

## 2. Divergent: retained contributions

### B — Attempt-level runaway versus problem difficulty

**Runaway mechanism.** A long-running attempt may enter a state with declining probability of submitting soon. Its distinctive prediction is a falling submission hazard **within problems**, not merely in pooled traces. A sufficiently precise flat or increasing within-problem hazard would reject that restricted explanation. A restart schedule is a possible future solution space, but no lower-cap accuracy guarantee follows yet. [OBS:candidates/B.md] [SPEC]

**Difficulty mechanism.** Some problems may have persistently high non-submission probability; mixing those problems with easier ones can create a declining pooled hazard even when each problem’s hazard is approximately constant. Its distinguishing restriction is that conditioning adequately on problem removes the decline. This motivates difficulty-conditioned allocation if supported. [OBS:candidates/B.md] [SPEC]

Candidate B reports an intra-class correlation of approximately **0.44** and a fitted **Beta(0.31, 0.98)** distribution for non-submission propensity. These are conditional model summaries: interpreting adjacent-pair failures as \(E[\rho_i^2]\) requires conditional independence and stable execution conditions. Because rotations overlap, uncertainty for these moments, the intra-class correlation, and the Beta fit must bootstrap over **170 problems**, not 1,020 rotations. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

The reported persistence is compatible with both problem heterogeneity and within-problem runaway. Candidate B’s low-to-medium runaway prior and medium-to-high difficulty prior are retained as its judgments, but the reviewers dispute their evidential basis; the synthesis does not adopt that ordering. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [INFER]

For a third independent attempt, the model’s gross incremental accuracy is
\[
E[\rho_i^2(1-\rho_i)q_i].
\]
This is a conditional prediction formula, not an identified numerical effect. The observed rescue correctness lower bound near 0.26 cannot establish \(q_i\) or justify the claimed third-attempt forecast. [OBS:reviews/review_of_B.md] [INFER]

### A, with review evidence — Correctness information beyond termination

For completed answers, Candidate A proposes
\[
\operatorname{logit}P(Y=1\mid i,L,T=\mathrm{normal})
=\alpha_i-\beta L.
\]
Under its conditional-independence assumptions, the probability that the shorter answer is correct in a discordant pair is
\[
\sigma\!\left(\beta(L_{\ell}-L_s)\right).
\]
A positive length-gap slope distinguishes this model from the termination-only alternative, which predicts selection accuracy \(1/2\) within matched completion categories. Precise nonpositive slope rejects the positive-length model; precise residual discrimination rejects the termination-only restriction. [OBS:candidates/A.md] [INFER]

C-0054 (stored shorter-attempt discrimination) reports **0.661** versus chance **0.5**, with simultaneous interval **[0.545, 0.770]**, on 276 MathConstruct problems with stored seeds 1–12 in E-0040 (trace-discrimination evaluation). That does not itself establish a completed-only effect. [OBS:RESEARCH.md]

P01 adds pilot evidence: within-problem covariance between correctness and shortness rank is **0.0103 [0.0047, 0.0162]** before termination adjustment and **0.0054 [0.0007, 0.0101]** afterward on MathConstruct; Euler’s residual is reported near zero. The summary does not supply the seed count or establish that this adjustment equals the proposed completed-only estimand. [OBS:~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md] [INFER]

Candidate A assigns medium plausibility on MathConstruct and lower plausibility on Euler. This explanation concerns shorter-selection successors, not RESTART’s current submission-only policy. [OBS:candidates/A.md] [INFER]

### B — Commitment failure

An unfinished trace may already contain a usable answer but fail to submit it. Candidate B models recoverability as \(\kappa a\), where \(\kappa\) is answer availability and \(a\) is recovery fidelity. The relevant diagnostic is full-trace answer availability followed, only in a later authorized design, by a generation-side commitment intervention. Incidental occurrence of a gold number would not establish usable solution availability. [OBS:candidates/B.md] [INFER]

The prior is low-to-medium. G-0002 (longer timeout replays) records **zero recoveries in 84 eligible replays**, which argues against a broad “nearly finished” explanation but tested a different intervention. No revival condition is established, and longer timeout replay is not re-proposed. C-0050 (censored execution provenance), owned by another thread, must inform any interpretation of missing printed answers. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/INDEX.md] [INFER]

### B — Hints may change submission rather than computation

PHP conditions subsequent attempts on prior answers, as described in *Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797. These attempts are not automatically exchangeable with fresh samples. [Verified paper](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

Candidate B proposes that hints increase submission probability, potentially overlapping RESTART’s recovered cases. The distinguishing measurement separates submission probability from correctness conditional on submission, on matched unfinished bases. Equal submission rates would undermine a termination-channel explanation; the submitted-answer quality channel remains separate. Its medium prior is a hypothesis judgment, not measured support. [OBS:candidates/B.md] [INFER]

C-0085 (hinted versus fresh Euler second attempts) already belongs to the main investigation; C-0088 (execution confounding of that contrast) is also relevant. This thread should use those results rather than duplicate their experiment. [OBS:knowledge/INDEX.md]

### A and B — Comparator and measurement explanations

Comparator mismatch predicts \(g\le0\) despite favorable comparisons against isolated baseline points. A positive uncertainty-controlled frontier gap would falsify that explanation for the frozen baseline set. Candidate A gives this high priority to exclude, without claiming it is true. [OBS:candidates/A.md] [INFER]

For recorded-versus-validated accuracy error \(\epsilon_b\) and missing cost \(m_b\),
\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100(\epsilon_c-\epsilon_b)+0.5(m_c-m_b).
\]
Independent bounds on these corrections can test whether artifacts explain an apparent gain. Review must cover both favorable and unfavorable disagreements, specification, gold answers, retries, truncation, raw finish reasons, logits where required, tool execution, and provenance. [OBS:candidates/A.md] [INFER]

Candidate B adds infrastructure failures and offline-versus-online cancellation differences. Its supporting comparison—P01’s Euler gain of +2.55 points versus E-0100’s +2.65—weakens a purely run-specific artifact story, but does not establish valid full cost accounting. Infrastructure failures remain in the primary population, with strata reported separately. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

If all 138 never-completed second attempts reached the cap, their second-attempt expenditure would contribute **up to approximately 5.1 thousand tokens per rotation**, exceeding the recorded net increment of 3.75 thousand. This is Candidate B’s conditional arithmetic, **not a measured cap-hit subtotal**; cap hits were not tabulated. [OBS:candidates/B.md]

## 3. Conflicts and cheapest resolving actions

| Conflict | Positions preserved | Cheapest resolving action and cost |
|---|---|---|
| Which candidate provides the stronger basis? | One review prefers B’s operational evidence; the other prefers A’s conditional mathematics. | Retain both contributions and inspect policy/result records. This synthesis performed read-only inspection; 0 GPU-hours. No preference is treated as evidence. |
| Is the third-attempt forecast a usable lower bound? | One review retains approximately +1 point as a lower bound; the other says rescue correctness does not identify the required third-attempt quantity. | Claude separates gross rescue, lost first-answer credit, and problem-conditioned third-attempt outcomes on sufficient records; 0 GPU-hours if available. Until then, retain the formula and dispute, not the forecast. |
| Does difficulty dominate runaway? | B ranks difficulty higher; both reviews reject using between-problem persistence against within-problem runaway. | Fit restricted problem-conditioned submission models and examine predictive adequacy; 0 GPU-hours on sufficient fresh records. Six attempts per problem limit flexible hazard estimation. |
| Do signs and identities satisfy the prediction requirement? | One review calls A’s predictions insufficiently quantitative; the other accepts their conditional restrictions. | S1 specifies numeric effect targets, variance calibration, and falsification thresholds before execution; design work costs 0 GPU-hours. |
| Must the next measurement generate fresh pairs? | A proposes fresh coupled pairs; B prefers existing fresh-row replay. | Inspect record sufficiency first, without historical reconstruction. Replay only supported estimands; generate missing evidence after a dry run. Inspection costs 0 GPU-hours; generation cost is presently unknown. |
| Does shorter selection imply the proposed family sign flip? | B predicts Euler disadvantage and MathConstruct advantage; the reviews reject its numerical cost and accuracy guarantees. | Freeze eligibility and tie semantics, replay matched selectors, then validate cancellation if needed. Replay costs 0 GPU-hours; B’s online estimate of 3–4 GPU-hours is provisional. |

These are unresolved empirical or design questions, not settled by reviewer agreement. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

## 4. Dropped or deferred

| Item | Disposition and review reason |
|---|---|
| “RESTART has no available definition or result.” | Dropped: the policy code and E-0100 scoring record exist and were inspected. |
| Shared-state reset as an explanation of E-0100 | Dropped from the target explanation: the evaluated pairing uses fresh seeds, with no randomized shared-state/reset contrast. Candidate A’s conditional diversity model remains background for the already parked lineage question, not a revived claim. |
| “Rescued answers are 2.5× less accurate.” | Dropped: a rescue-accuracy lower bound was treated as a point estimate, and the comparison mixes problem difficulties. |
| Third attempt gives +1 point for 3–5 thousand tokens and lies below the frontier | Dropped as an established prediction: required correctness and cost quantities are unidentified. The reviewers’ disagreement about retaining a lower bound is recorded above. |
| Falling hazard implies equal accuracy for at least 2,000 fewer tokens | Dropped: submission-time behavior does not identify finite-budget correctness. |
| Intra-class correlation disproves runaway; C-0012 establishes termination heterogeneity | Dropped: between-problem variation does not exclude within-problem runaway; C-0012 concerns an inconclusive correctness-model comparison. |
| Forced-commit thresholds of 15%, 5%, 27 recoveries, or fewer than 10 | Deferred as uncalibrated alternatives, not derived forecasts. The commitment hypothesis survives; intervention design is outside this S3 synthesis. |
| Hint thresholds of +0.15 or below 0.05 submission probability | Deferred: unsupported numerical targets requiring matched-data calibration. |
| Infrastructure thresholds of 25%, 20,000 tokens, ±1 accuracy point, or 10–15% cost differences | Deferred: proposed thresholds lack derivation. Failure-kind and cancellation diagnostics survive. |
| Exclude infrastructure failures from every arm | Dropped: post hoc exclusion changes the evaluation population. |
| Parallel cost always equals \(2E[\min(T_1,T_2)]\) | Dropped as an unconditional claim: tool time, scheduling, unequal token rates, and cancellation can break the identity. |
| Shorter-selector cutoff is novel | Dropped: sequential short-m@k is prior art. Exact cutoff identity survives as an implementation check. |
| Euler short-1@2 costs at least 16 thousand tokens; MathConstruct gains at least 0.5 points | Dropped: unsupported numerical forecasts. Family-specific selection evidence survives. |
| Fewer affected rotations guarantees better power | Dropped: paired problem-level variance must be computed for each contrast. |
| Compose PHP and RESTART now | Deferred: preserve the hint-termination hypothesis and coordinate with its owner; do not introduce an S3 method design. |

These removals concern unsupported interpretations or out-of-phase proposals, not experimental refutations of the surviving mechanisms. No graveyard entry is revived. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

The citation issue is repaired by a lookup in this session: *Optimal speedup of Las Vegas algorithms*, doi:10.1016/0020-0190(93)90029-9, concerns algorithms that return a correct answer whenever they terminate. That assumption does not hold for submitted LLM answers. [Verified publisher record](https://www.sciencedirect.com/science/article/pii/0020019093900299). [FACT:doi:10.1016/0020-0190(93)90029-9]

## 5. Ranked shortlist and discrimination

This ranks **next-step information value**, not posterior truth. [INFER]

1. **Comparator and accounting explanations:** establish whether the encouraging descriptive gap survives a matched, fully charged comparison. [INFER]
2. **Runaway versus problem heterogeneity:** separate within-problem submission dynamics from pooled difficulty using the existing fresh Euler evidence where sufficient. [INFER]
3. **Length information beyond termination on MathConstruct:** distinguish useful completed-answer information from termination-only effects, preserving P01 as pilot evidence. [INFER]
4. **Hint-driven submission:** use the main thread’s matched hinted-versus-fresh work to identify overlap with restart rescue. [INFER]
5. **Commitment failure:** retain as a lower-priority explanation, conditional on adequate full traces and without reviving longer timeout replay. [INFER]

| Explanation | Submission dynamics | Completed-answer length test | Matched-cost comparison | Trace/accounting audit |
|---|---|---|---|---|
| Attempt-level runaway | Within-problem hazard declines | No necessary prediction | Restart improvement possible, not guaranteed | Model-side runaway must be distinguished from infrastructure |
| Problem heterogeneity | Pooled decline disappears under adequate problem conditioning | No necessary prediction | Third-attempt value depends on problem-conditioned correctness and cost | Lineage dependence must not masquerade as heterogeneity |
| Residual length information | No necessary prediction | Positive length-gap slope | Shorter selection may help, especially on MathConstruct | Signal survives termination and grading controls |
| Termination-only length signal | Completion category explains discrimination | Rate equals \(1/2\) within matched categories | Gain comes from completion-category changes | Residual length effect disappears |
| Commitment failure | Submission can fail despite usable answer availability | No necessary prediction | Benefit requires cheap faithful recovery | Full traces contain recoverable answers |
| Hint termination channel | Hints increase matched submission probability | Correctness channel measured separately | PHP and restart may recover overlapping cases | Execution conditions must match |
| Comparator mismatch | No necessary prediction | No necessary prediction | \(g\le0\) | Original scores may be correct |
| Evaluation or execution artifact | Failure patterns may track execution conditions | Apparent signal may change after audit | Corrected gap shrinks | Label/cost corrections explain the gap |

These signatures distinguish restrictions, not mutually exclusive causes. [INFER]

**Highest-value next measurement:** Candidate B’s problem-conditioned submission analysis and bounded cap/attempt replay, preceded by the record-sufficiency check required by the other review. Its proposed replay grid is caps of 16, 20, 24, 28, 32, and 38 thousand tokens with two or three attempts on seeds 21–26. This costs **0 GPU-hours if the necessary records are sufficient**; it must not become an open-ended recovery project or a confirmation based on selecting the best evaluation cell. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

The existing contrast yields a **rough interval-derived minimum detectable effect of 1.6 accuracy points** for RESTART versus ONE, as reported by the candidates and review. It does not establish power for another contrast. Before any new run, Claude must compute
\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n
\]
for the intended problem-clustered paired contrast and redesign if it exceeds the plausible effect. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [INFER]

The eventual baseline comparison includes PHP, sequential short-m@k, online DeepConf, PROV2 (the project provenance selector), GATE-SHORT (token-gated shorter selection), the project ASC agreement baseline, and Early-stopping Self-Consistency (ESC). ESC is documented in *Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning*, arXiv:2401.10480. [Verified paper](https://arxiv.org/abs/2401.10480). [FACT:arXiv:2401.10480]

## 6. Knowledge updates

No mechanism is promoted to supported or refuted. The following entries preserve testable restrictions; numerical effect sizes and power remain S1 requirements. [INFER]

```claims-jsonl
{"op":"update","id":"C-0100","status":"open","notes":"The fresh Euler E-0100 scoring record reports RESTART improving accuracy over ONE by 2.65 percentage points for 3.75 thousand additional generated tokens on 170 problems and six cyclic seed rotations. Descriptive matched-cost comparisons are encouraging, but a fully charged, uncertainty-controlled comparison against the strongest measured baseline frontier remains unavailable. The sequential shorter-attempt successor reproduces ALWAYS-SHORTER selections under matching semantics and is prior-art baseline behavior."}
{"op":"add","id":"C-0113","kind":"hypothesis","title":"Within-problem submission hazard declines","statement":"On fresh Euler attempts with gpt-oss-120b, attempt-level runaway produces a declining submission hazard within problems after a preregistered elapsed-token region, beyond any decline induced by mixing problem difficulties.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["The preregistered within-problem late-minus-early submission-hazard contrast is below zero after accounting for censoring and execution conditions."],"falsified_by":"A sufficiently precise nonnegative late-minus-early submission-hazard contrast rejects the specified declining-hazard model; an interval spanning zero is imprecise.","source":"B"}
{"op":"add","id":"C-0114","kind":"hypothesis","title":"Problem heterogeneity explains pooled hazard","statement":"On fresh Euler attempts with gpt-oss-120b, variation in problem-specific non-submission propensity explains a declining pooled submission hazard while the specified within-problem hazard is constant.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["The specified within-problem elapsed-token hazard coefficient equals zero even when the pooled coefficient is negative."],"falsified_by":"A reproducible within-problem elapsed-token hazard coefficient differing from zero under the registered execution and censoring controls rejects the constant-hazard restriction.","source":"B"}
{"op":"add","id":"C-0115","kind":"hypothesis","title":"Completed-answer shortness carries correctness information","statement":"On MathConstruct attempts with gpt-oss-120b, shorter length predicts correctness within normally completed discordant pairs after controlling for problem identity, rather than only identifying non-submission failures.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["Under the conditional logistic model, shorter-is-correct probability equals sigmoid(beta times the positive length gap), with beta greater than zero, within normally completed discordant pairs."],"falsified_by":"A sufficiently precise nonpositive length-gap coefficient or failure of the frozen prospective probability prediction rejects the specified positive-length-information model.","source":"both"}
{"op":"add","id":"C-0116","kind":"hypothesis","title":"Hints improve restart submission probability","statement":"On Euler bases that do not submit within the fixed cap, PHP-style hints increase second-attempt submission probability relative to matched fresh attempts, providing a termination channel for overlap between PHP and RESTART gains.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["The hinted-minus-fresh submission-probability contrast is positive on matched unfinished bases, with correctness conditional on submission reported separately."],"falsified_by":"A sufficiently precise nonpositive hinted-minus-fresh submission contrast rejects the positive termination channel on the registered population.","source":"B"}
{"op":"add","id":"C-0117","kind":"hypothesis","title":"Baseline mixtures explain apparent frontier gain","statement":"On matched Euler or MathConstruct evaluations, RESTART's apparent advantage over individual baseline configurations disappears against the strongest measured baseline mixture at the same expected token cost.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["The population frontier gap g equals candidate accuracy minus the strongest baseline-mixture accuracy at the candidate cost and is at most zero."],"falsified_by":"A positive lower confidence bound for the fully charged prospective frontier gap rejects the comparator-mismatch explanation for the frozen baseline set and population.","source":"both"}
{"op":"add","id":"C-0118","kind":"hypothesis","title":"Evaluation artifacts explain apparent utility gain","statement":"Differential grading errors or missing execution costs explain the apparent positive utility gap between a RESTART-family policy and its matched baseline on Euler or MathConstruct.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["The independently audited correction 100 times the differential accuracy error plus 0.5 times the differential omitted thousands of tokens accounts for the recorded positive utility gap."],"falsified_by":"Audit bounds smaller than the recorded positive utility gap, together with a positive corrected gap, reject the artifact-only explanation.","source":"both"}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2401.10480","title":"Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning"}
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
```

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0117
    key_solution: null
    why: "Whether RESTART exceeds matched-cost baseline mixtures is the decisive unresolved question; no new solution has been established by this synthesis."
```

~~~brief
**What changed.** We separated RESTART’s recorded recovery of unfinished attempts from the shorter-answer successor, and retained encouraging descriptive frontier comparisons without treating them as confirmation.

**Question.** C-0100 asks whether RESTART improves accuracy per token beyond measured baselines on Euler and MathConstruct without answer-time checks.

**Result.** E-0100, the fresh Euler comparison, records +2.65 accuracy percentage points over one attempt for +3.75 thousand generated tokens across 170 problems and six cyclic seed rotations. RESTART is descriptively about 1.8 points above a matched-cost mixture of one attempt and agreement stopping, without an interval. Superiority over the complete baseline frontier remains unknown.

**Why we think so.** The policy and scoring records were inspected, but this is not a new audit. The shorter-attempt cutoff is already described in a verified paper. Mechanism explanations remain reasoning or pilot evidence.

**What would prove it wrong.** A properly matched, fully charged comparison could eliminate the apparent frontier advantage; audited traces could also overturn its proposed explanation.

**Disagreements.** The models differ on mechanism ranking, whether the third-attempt forecast is usable even as a lower bound, and whether existing records suffice.

**Next.** Design one bounded submission-and-cost diagnostic after checking record sufficiency: zero GPU-hours if existing fresh records suffice. We do not know the cost of missing generation yet; a dry run is the cheapest way to establish it.
~~~

~~~research-md
# Efficient LLM mathematics without answer-time checks — research overview

## Problem

The project seeks methods that maintain or improve mathematical accuracy while reducing computation. Part A studies inference-time answering, Part B studies reinforcement learning, and Part P studies hard natural-language proofs.

The standard setting excludes external verification, self-built tests, and model judging at answer time. Accuracy is evaluated offline. Reports show accuracy and fully charged tokens, with utility \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}\) as a secondary summary. Cross-model comparisons also require active parameters multiplied by tokens.

C-0100, the current Part A frontier question, asks whether RESTART or its successors outperform measured baseline mixtures on Euler and MathConstruct.

## What is established

- C-0042, hindsight opportunity, is backed by audited E-0035: perfect hindsight has more than 2.0 utility units of headroom on specified stored panels. This does not establish an implementable policy.
- C-0054, shorter-attempt discrimination, is backed by audited E-0040: on 276 MathConstruct problems with stored seeds 1–12, shorter attempts win discordant comparisons at rate 0.661 versus chance 0.5, with simultaneous interval 0.545–0.770. Euler and OR remained imprecise.
- C-0058, token-gated shorter selection, met its scoped MathConstruct efficiency criterion in audited E-0047. No corresponding Euler gain was established.
- C-0031, corrected PHP evaluation on OR, found no demonstrated utility advantage over the agreement baseline in audited E-0026; discarded failed-attempt costs remained outside the reported accounting.
- C-0002, the stored Lean proof baseline, records 17 of 120 G1 and zero of 116 G2 statements solved under eight attempts with a 16,000-token cap in E-0002.
- A paper verified this session, *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813), already describes sequential shorter-attempt stopping. The proposed cutoff alone is not a new contribution.

## Current hypotheses

E-0100, the fresh Euler RESTART comparison, records 53.3% accuracy at 14.28 thousand generated tokens, versus one attempt at 50.7% and 10.53 thousand. The paired gain is 2.65 percentage points, with interval 1.57–3.82, across 170 problems and six overlapping seed rotations. These inspected records are not a new independent audit.

A matched-cost mixture of one attempt and agreement stopping reaches approximately 51.5%; RESTART is descriptively 1.8 points higher, without an interval. Historical PHP interpolation is also encouraging but mixes seed populations. Complete frontier superiority remains unknown.

The proposed hypotheses are:

- C-0113, within-problem runaway: submission hazard declines within problems. A problem-conditioned hazard diagnostic can reject this.
- C-0114, problem heterogeneity: difficulty explains the pooled decline while within-problem hazard stays constant. The same diagnostic tests this restriction.
- C-0115, completed-answer shortness: length predicts correctness beyond termination on MathConstruct. Completed-pair comparisons test this; pilot evidence is suggestive.
- C-0116, hint-driven submission: hints improve submission on unfinished bases. The main thread’s matched hinted-versus-fresh comparison should test it.
- C-0117, comparator mismatch: baseline mixtures explain apparent frontier improvement. A prospective matched-cost comparison tests it.
- C-0118, evaluation artifacts: grading or omitted costs explain apparent utility gain. An independent disagreement and accounting audit tests it.

These are hypotheses, not established mechanisms. Commitment failure remains a lower-priority possibility requiring adequate full traces.

Part B retains untested reward-transfer, wrong-mode reinforcement, termination, reward-artifact, and generalization hypotheses. Part P retains cap censoring, early route lock-in, accumulated errors, wasted computation, difficulty composition, and evaluation-error hypotheses. Natural-language proof-generation capability remains unestablished. Other threads own selector ceilings and provenance censoring; the shortcut-mode thread is paused.

## Tried and dropped

The graveyard retains reduction menus, longer timeout replays, operator/witness arms, constraint compilation, zero-inflated explanations, hint-adoption mixtures, provenance-gated hints, proof refutation gates, donor recombination, single-hole repair, numerical-root hints, and the infeasible resource ladder.

This iteration drops unsupported numerical forecasts, not whole mechanisms: rescue correctness is only bounded; submission-time theory does not guarantee finite-budget accuracy; parallel completion time does not automatically equal token length.

## Open questions and next step

We do not know whether RESTART beats the strongest fully charged baseline mixture. The cheapest next step is a bounded record-sufficiency check followed by a problem-conditioned submission-and-cost diagnostic, costing zero GPU-hours if the fresh records suffice. Missing generation requires a dry-run cost estimate.

Power must be calibrated for each actual contrast. The existing rough 1.6-percentage-point detection threshold cannot be transferred automatically. Infeasible execution, falsified predictions, and imprecise results remain distinct outcomes.
~~~

Calibration is recorded as passed. The supplied Run info assigns this synthesis to S3 in thread T05 despite the global state file describing another iteration. This thread has no pending experiment or inbox result, so S8 is unavailable. S1 can turn the retained restrictions into a bounded executable diagnostic and calibrated baseline comparison without claiming a supported mechanism. [OBS:STATE.yaml] [OBS:PROMPT.md] [INFER]

```vote
next: S1
focus: [C-0100, C-0113, C-0114, C-0117, C-0118]
reason: "Design a bounded diagnostic for C-0100, the RESTART frontier question, that separates submission dynamics from difficulty and checks whether matched baselines or accounting explain the recorded gain."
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