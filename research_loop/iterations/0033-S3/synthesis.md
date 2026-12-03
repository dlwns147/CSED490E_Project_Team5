# Synthesis — Euler second-attempt hypotheses

The candidates explain the Euler gap through information timing, recoverable failures, evaluation errors, execution differences, and selective preservation; inadequate precision remains a separate explanation for inconclusive comparisons. None is established by E-0049, the stored Euler acquisition diagnostic, whose registered endpoints were withdrawn as infeasible. [OBS:experiment/exec_stdout.md] The synthesis retains the competing explanations, corrects their comparator and timing definitions, and preserves unresolved disagreements about submission conversion and the cheapest next measurement. [INFER]

## 1. Convergent

### Scope and evidence limits

Both candidates address **Part A: inference-time answering in the standard no-check setting**. Correctness validation is offline; neither validated labels nor an external checker becomes an answer-time signal. The focus comprises C-0047 (late-arriving acquisition information), C-0048 (grading and accounting distortion), C-0059 (failure-associated rescue), and C-0085 (the unresolved hinted-versus-fresh comparison). [OBS:candidates/A.md] [OBS:candidates/B.md]

Both acknowledge that the historical Euler comparison is descriptive. E-0049 lost full failure semantics through truncated tool outputs and omitted failed-call retry costs. Its retained `pass: true` conflicts with the executor’s withdrawal; neither that flag nor its partially corrected estimates establishes identification. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_feedback.md]

The following figures are reproduced from the retained report, not newly measured. They concern 170 Euler problems with gpt-oss-120b; six rotations reuse seeds 1–6 and are not six independent replications. [OBS:experiment/prereg.md] [OBS:experiment/results/report.json]

| Historical arm | Recorded accuracy | Mean recorded tokens per problem | Attempt provenance |
|---|---:|---:|---|
| ONE: retain the first attempt | 51.5% | 10.50 thousand | Six rotations |
| ASC-2: agreement-based continuation | 54.8% | 27.20 thousand | Six rotations |
| ALWAYS-SHORTER: buy two, retain the shorter | 52.0% | 21.00 thousand | Six rotations |
| ONE: retain the first attempt | 51.8% | 9.99 thousand | Seed 5 |
| PHP: Progressive-Hint Prompting | 59.4% | 23.54 thousand | Historical PHP panel paired with seed-5 base |

**ASC-2 is not a two-attempt selector.** The retained implementation stops when the first two nonempty answers agree; otherwise it purchases a third attempt and returns the last available parsable answer. Its token charge includes the purchased third attempt. [OBS:experiment/results/euler_identification_diagnostic.py]

Candidate A’s reported arithmetic is retained as descriptive: PHP versus its seed-5 ONE comparator is approximately +7.6 accuracy percentage points, +13.6 thousand tokens, and +0.8 utility units; ASC-2 versus six-rotation ONE is approximately +3.3 points, +16.7 thousand tokens, and −5.0 utility units. These are unmatched historical contrasts with incomplete accounting, not causal treatment effects. [OBS:candidates/A.md] [OBS:experiment/results/report.json]

Accuracy and fully charged tokens must be reported together, with
\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}
\]
as an additional summary. A positive accuracy difference alone does not establish a useful acquisition policy. [INFER]

### Shared mathematical foundation

For a genuine two-attempt comparison, let \(Y_1,Y_2\) be validated correctness, \(S=1\) when a frozen selector returns attempt 2, and \(K_2\) be all incremental tokens in thousands. The payoff over retaining attempt 1 is
\[
D=100S(Y_2-Y_1)-0.5K_2.
\]
This formula does not substitute for the full ASC-2 stopping rule. [INFER]

For a prespecified observable partition \(Z\), define
\[
A_Z=\sum_zP(Z=z)\max\{E[D\mid Z=z],0\},
\qquad H=E[D_+].
\]
Here \(A_Z\) is the best population acquisition value using only those categories, whereas \(H\) uses hindsight about realized payoff. Neither is an achieved policy result. [INFER]

The hypotheses can coexist. Their signatures distinguish mechanisms conceptually, but a single association need not identify one unique cause. [INFER]

### Late information: retain the acquisition boundary explicitly

Both candidates distinguish information available early from information revealed later. For nested information partitions and a fixed payoff,
\[
A_{\mathrm{early}}\le A_{\mathrm{late}}\le H.
\]
This inequality follows from conditional Jensen; it does not establish where useful information appears. [INFER]

Candidate B’s operational prediction survives review: a frozen partition available **after attempt 1 but before purchasing attempt 2** has \(A_{\mathrm{early}}<2\), whereas its refinement using attempt-2 observations has \(A_{\mathrm{late}}>2\), in utility units above ONE. These threshold crossings remain empirical hypotheses. [SPEC]

A validated first-attempt-measurable policy achieving at least 2 utility units contradicts the restricted early-information explanation. Adequately precise bounds placing the late partition at or below 2 contradict the proposed threshold crossing. An unsuccessful fitted predictor does not establish an information ceiling. [INFER]

**Prior plausibility: medium.** Recorded hindsight opportunity motivates the question, but no valid local timing result establishes the mechanism. If true, the relevant future solution space is sequential information acquisition with every acquired prefix charged. [OBS:knowledge/claims.jsonl] [INFER]

### Evaluation and accounting distortion

Both candidates retain C-0048 as a live explanation. For a fixed policy \(\pi\) and baseline \(b\), let \(e\) be recorded-minus-validated correctness and \(m\) omitted thousands of tokens. Then
\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100E[e_\pi-e_b]+0.5E[m_\pi-m_b].
\]
The identity establishes neither the sign nor the magnitude of distortion. Hindsight choices must be recomputed after correction. [INFER]

The substantive prediction is that correction removes the apparent margin above 2 utility units on unchanged trajectories. A valid contribution-weighted audit that bounds correction below that margin while preserving corrected headroom above 2 contradicts this explanation. Validation must sample concordant as well as discordant outcomes. [SPEC] [INFER]

**Prior plausibility: high for some measurement defect, unknown for enough differential distortion to explain the gap.** Missing accounting is documented; its differential effect is not. If true, subsequent methods must target opportunity that survives grading and full charging. [OBS:experiment/exec_stdout.md] [INFER]

### Execution confounding

Both candidates retain the possibility that seed, budget, reader, backend, or session differences create the historical hinted-versus-fresh contrast. Those mismatches are grounds for uncertainty, not evidence that confounding explains the entire difference. [OBS:experiment/results/report.json] [INFER]

**Prior plausibility: medium.** The execution populations are unmatched. If a controlled contrast disappears, a hint-specific mechanism need not explain the historical difference; if it persists, execution matching alone has not identified the mechanism. [INFER]

## 2. Divergent contributions retained after review

### B — Recoverable failures, separated from utility

Candidate B supplies the explicit model for C-0059. Let \(F\) denote documented process failure and \(N\) normal completion with a parsable answer. Failure takes precedence when both occur; missing required metadata remains unknown. Submission status alone is not equivalent to process-failure status. [OBS:candidates/B.md] [INFER]

Among wrong first attempts, define
\[
q_F=P(Y_2=1\mid Y_1=0,F),\qquad
q_N=P(Y_2=1\mid Y_1=0,N).
\]
With transient-failure shares \(\lambda_F,\lambda_N\), transient rescue \(q_T\), and persistent-error rescue \(q_P\),
\[
q_F-q_N=(\lambda_F-\lambda_N)(q_T-q_P).
\]
The existing quantitative hypothesis is a rescue advantage of at least 0.10, or 10 percentage points. The model’s latent parameters remain unestimated. [OBS:knowledge/claims.jsonl] [INFER]

A precise upper confidence limit below 0.10 contradicts that magnitude; an interval wholly within \([-0.05,0.05]\) meets the ledger’s practical-equivalence falsifier. The separate acquisition-ceiling prediction is contradicted by an upper bound below 2 utility units. [INFER]

The utility decomposition remains essential:
\[
E[D\mid F]
=100P(S=1,Y_1=0,Y_2=1\mid F)
-100P(S=1,Y_1=1,Y_2=0\mid F)
-0.5E[K_2\mid F].
\]
Higher rescue can coexist with negative utility because of selection harm and cost. Failure-associated rescue is a predictive signature, not proof of transient interruption without a suitable within-problem or matched analysis. [INFER]

**Prior plausibility: medium-low.** Failure may instead identify difficult problems. If the hypothesis holds, failure-aware acquisition becomes relevant; longer timeout replay is not proposed. [SPEC]

### A — Preservation versus rescue, with the actual comparator

Candidate A’s useful distinction is between preserving correct first answers and rescuing wrong ones. Its two-attempt approximation for ASC-2 does not survive review, but the decomposition can be stated for the actual final output of each arm. [OBS:reviews/R2.md] [INFER]

For arm \(T\), let
\[
r_T=P(Y_{\mathrm{final},T}=1\mid Y_1=0),\qquad
b_T=P(Y_{\mathrm{final},T}=0\mid Y_1=1),
\]
and let \(p=P(Y_1=1)\). Applying the candidates’ rescue-minus-harm decomposition to matched hinted and fresh arms gives
\[
\Delta\mathrm{accuracy}
=(1-p)(r_{\mathrm{hint}}-r_{\mathrm{fresh}})
+p(b_{\mathrm{fresh}}-b_{\mathrm{hint}}).
\]
The fresh arm must include its actual stopping and selection rule, including ASC-2’s possible third attempt. [INFER]

The preservation explanation predicts that reduced destruction of correct first answers accounts for the hinted advantage. Candidate A proposed at least 95% answer retention among correct first attempts and no higher hinted rescue rate; these are **provisional effect-size hypotheses, not derived numerical predictions**. Its proposed 5-percentage-point rescue falsifier cannot alone exclude simultaneous preservation. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Preservation can improve over a comparator that discards correct answers. It cannot improve correctness over retaining the same already-correct first answer. The accounting distinction is retained; a numerically complete mechanism test still needs review. [INFER]

**Prior plausibility: medium, with no valid local measurement.** This opens consideration of dependence between successive attempts, without reviving an adoption-only mixture. [SPEC]

### B — Standardization makes execution confounding testable

Let \(T\) identify hinted or fresh generation, \(Z\) execution conditions, and \(O\) validated accuracy or fully charged utility. Under pure execution confounding,
\[
E[O\mid T,Z=z]=\mu_z.
\]
The historical contrast is generated by different execution-condition weights:
\[
\Delta O_{\mathrm{historical}}
=\sum_z\{P(z\mid\mathrm{hint})-P(z\mid\mathrm{fresh})\}\mu_z,
\]
whereas common weights \(w_z\) yield \(\Delta O_{\mathrm{standardized}}=0\). [INFER]

Candidate A’s operational targets—matched accuracy within ±2 percentage points versus a retained difference of at least 4 points—are preserved as proposed practical margins. They are not consequences of the identity, and the intermediate region remains undecided. Precision must be specified before either becomes a decision rule. [SPEC]

### A — Checkpoint localization remains a useful diagnostic

Candidate A’s checkpoints at 25%, 50%, 75%, and 100% of attempt-1 length can distinguish gradual information accumulation from a terminal jump. Its proposed values below 1 utility unit at the first quarter and above 2 at termination are exploratory magnitudes without a supplied parameter derivation. [OBS:candidates/A.md] [OBS:reviews/R2.md]

A jump at the end of **attempt 1** is still information available before purchasing attempt 2. It therefore cannot, by itself, support the claim that useful information arrives after that purchase. A second-attempt checkpoint must be identified separately, and any deployable continuation decision must charge the prefix already obtained. [INFER]

The verified paper *Deep Think with Confidence*, arXiv:2508.15260, filters reasoning traces during or after generation. That establishes relevant prior work, not a local Euler timing result. [Deep Think with Confidence](https://arxiv.org/abs/2508.15260). [FACT:arXiv:2508.15260]

### A — Precision is a distinct unresolved explanation

Candidate A’s power concern survives as a planning hypothesis, not evidence that the true effect is zero. Its proposed minimum detectable effect of at least 4 utility units and unstable accuracy sign are unmeasured targets. A small utility effect can coexist with a reproducible accuracy gain when token costs offset that gain. [OBS:candidates/A.md] [INFER]

For each paired problem-level endpoint,
\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n.
\]
The variance must belong to that endpoint. E-0049’s failure-cell variance cannot justify power for hinted-versus-fresh accuracy or utility. Nonlinear ceilings and rescue contrasts additionally require estimator-specific calibration and cell-frequency information. [INFER]

**Prior plausibility: substantial concern for utility precision, unquantified for this comparison.** A defensible MDE at or below the plausible effect would remove the particular underpower objection. A single replication within an arbitrary tolerance would not. [INFER]

## 3. Conflicts and cheapest resolving actions

| Unresolved conflict | Cheapest resolving action | Cost and limitation |
|---|---|---|
| A ranks stored cross-tabs first; B ranks fresh fully logged generation first. | Have the executor check whether matched first attempts, final answers, budgets, lineage, and relevant metadata actually exist; estimate precision and throughput for the fresh alternative. | Zero generation GPU-hours for availability review; labor is unestimated. Missing retry costs cannot be reconstructed. |
| A proposes hint-driven submission conversion; B excludes adoption, preservation, and termination explanations together. | Separate a descriptive submission decomposition from the retired adoption mechanism; check whether a materially distinct quantitative mechanism exists or the graveyard revival condition has already been met. | Zero GPU-hours for conceptual and artifact review. A causal three-arm comparison has unknown generation cost. |
| A locates useful information late in attempt 1; B locates it after purchase of attempt 2. | Prespecify partitions at the end of attempt 1 and within attempt 2 on the same fully logged panel. | Reuses panel trajectories; logging and analysis costs remain unestimated. |
| A treats the hinted difference as preservation; B emphasizes execution confounding. | Compare hinted and fresh conditions sharing the first attempt, with controlled budgets and readers, then report rescue and breakage for each final-output rule. | Fresh generation GPU-hours unknown until throughput and arm counts are supplied. |

**Submission conversion is retained as an unresolved question, not a revived mechanism.** Candidate A proposed that at least 60% of the PHP-versus-ONE accuracy gain lies among initial non-submissions and that a random-number hint reproduces at least half of that cell’s gain. Its proposed opposing outcomes were at least 60% of gain among submissions or an upper bound below 25% reproduction by random hints. Review found those magnitudes stipulated and the historical support overstated. They remain exploratory targets only. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

G-0006, the retired adoption-only or closeness-based hint mixture, requires an adoption-plus-recomputation model predicting held-out hint-perturbation outcomes within 8 percentage points. No supplied evidence meets that condition. The random-number-hint arm remains a potentially discriminating manipulation to consider after this scope issue is resolved; it is not an authorized revival or a ready experiment. [OBS:knowledge/graveyard.jsonl] [INFER]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| A’s two-attempt selection-harm formula as an explanation of reported ASC-2 performance. | Fatal comparator mismatch: ASC-2 can purchase a third attempt. |
| A’s combined late-information prediction and falsifier. | Fatal timing inconsistency: terminal attempt-1 information is available before the second purchase. |
| “Any number helps” as an established E-0014 result. | Unsupported attribution: C-0014, the audited hint-perturbation finding, records unresolved contrasts. |
| E-0013 as validation of the adoption mechanism. | C-0013, the adoption-mixture result, failed its registered calibration requirement. |
| E-0049’s negative failure/submission contributions as evidence against rescue or submission conversion. | Withdrawn endpoints; population-weighted contributions are not conditional rescue rates or means. |
| Automatic inflation of headroom from the correction identity, or a twofold discordant defect rate as proof of it. | Neither the sign nor the value-weighted magnitude follows from the identity or defect frequency. |
| A’s submission-conversion claim as a live adoption-mixture hypothesis. | Graveyard revival condition is not demonstrated; retain the question only. |
| B’s blanket exclusion of any preservation decomposition. | The reviews preserve correct-answer protection as an accounting distinction, without endorsing a retired causal mixture. |
| “Zero GPU” as proof of highest information per cost, and a fresh-only panel as a hinted-versus-fresh test. | Essential stored information may be absent; a treatment contrast requires an explicit hinted arm. |
| Low power as evidence of a null effect, or one similar replication as decisive falsification of noise. | Statistical reasoning flaw; endpoint-specific uncertainty is required. |

These are removals or restrictions of arguments, not newly measured refutations. No new graveyard entry or scientific status promotion follows. [INFER]

## 5. Ranked shortlist and discrimination plan

1. **Execution confounding versus preservation for C-0085.** A matched hinted-versus-fresh comparison directly addresses the Euler anomaly while retaining the distinction between rescue and damage to correct answers. [INFER]
2. **C-0048: grading and accounting distortion.** Attach offline validation and complete charging to every comparison because correction can change the target itself. [INFER]
3. **C-0047: information after purchase.** Freeze both sides of the acquisition boundary; this distinguishes inaccessible hindsight opportunity from usable first-attempt information. [INFER]
4. **C-0059: failure-associated rescue.** Retain the 10-percentage-point prediction and separate it from the 2-utility-unit acquisition criterion. [INFER]
5. **Endpoint-specific precision.** Determine whether any proposed comparison can distinguish its declared effect; imprecision is not a mechanism result. [INFER]
6. **Submission conversion.** Keep the question and random-hint manipulation visible, but defer a live causal claim until the quantitative and graveyard issues are cleared. [INFER]

### Discrimination table

| Explanation | Correct unchanged trajectories | Match hinted and fresh execution | Decompose rescue and breakage | Compare information across purchase | Precision assessment |
|---|---|---|---|---|---|
| Evaluation distortion | Corrected useful headroom falls to at most 2 U. | Matching alone is insufficient. | Signed corrections explain apparent components. | Apparent timing value may disappear after correction. | Must bound the correction, not just count defects. |
| Pure execution confounding | Correction alone need not remove the gap. | Population standardized contrast is zero. | Historical component differences disappear under matching. | No timing prediction follows. | Proposed ±2-point equivalence needs adequate precision. |
| Selective preservation | Lower breakage survives validation. | Hinted advantage persists. | Reduced breakage accounts for the advantage; rescue difference remains explicit. | No necessary timing crossing. | Cell precision is currently unknown. |
| Recoverable failures | Rescue signature survives validation. | Failure association survives suitable matching. | Failure-minus-normal rescue is at least 10 points. | Failure status is available before purchase. | Rare failure cells may prevent a decision. |
| Late information | Corrected timing contrast persists. | Timing contrast survives common execution. | No particular rescue ordering is required. | \(A_{\mathrm{early}}<2<A_{\mathrm{late}}\) for fixed partitions. | Calibrate the nonlinear ceiling estimator. |
| Underpower concern | No direction of correction is predicted. | No treatment effect is implied. | Component intervals remain too wide. | Threshold crossings remain undecided. | Detectable effect exceeds plausible effect. |

All predicted signatures are unestablished; several can hold together. [SPEC]

**Provisional highest-value measurement:** one matched, fully logged Euler panel with a shared first attempt and explicit fresh and real-hint conditions, analyzed for rescue, breakage, failure status, and information timing. Existing ONE, PHP, ASC-2, provenance-based selection (PROV2), and tail-confidence selection (CONF-TAIL) remain the comparison targets; their exact implementation and trajectory requirements must be frozen before execution. This is a qualitative ranking, not a measured information-per-GPU-hour optimum. [INFER]

The panel must retain call-level tokens including retries, token identities and log-probabilities, raw finish reasons, truncation, full tool outputs, failure kinds, and session provenance. Offline validation must cover contribution-weighted concordant and discordant outcomes. [INFER]

The cheapest immediate preparation uses zero generation GPU-hours: executor review of available fields, endpoint-specific planning inputs, and throughput evidence. No defensible fresh-run GPU-hour estimate is supplied, so the synthesis does not repeat earlier speculative costs. Missing prerequisites mean **infeasible**; a valid precise contradiction means **falsified**; a wide interval means **imprecise**. No experiment, extraction, labeling, or measurement was performed here. [INFER]

The other threads retain their scopes: T01 handles label-free reinforcement learning, T02 selector limitations, T03 confident shortcuts, and T04 provenance censoring. Main-thread accounting corrections may affect their evidence, but this synthesis does not duplicate their experiments. [OBS:PROMPT.md]

## 6. Knowledge updates

Only execution confounding receives a new hypothesis identifier. Preservation remains a retained decomposition within the open hinted-versus-fresh question until its quantitative mechanism is complete. Existing hypotheses receive clarifying notes without empirical status changes.

```claims-jsonl
{"op":"add","id":"C-0088","kind":"hypothesis","title":"Execution confounding explains hinted Euler contrast","statement":"On Euler with gpt-oss-120b in the no-check setting, the historical hinted-versus-fresh accuracy difference may arise entirely from different execution-condition distributions rather than hint conditioning, implying zero population contrast after matching generation conditions and applying common weights.","status":"hypothesized","evidence":[{"type":"log","ref":"experiment/results/report.json"}],"parents":["C-0085"],"predictions":["Under pure execution confounding, the validated hinted-minus-fresh accuracy contrast standardized to common execution conditions equals zero.","Candidate A proposes an operational matched-accuracy equivalence band of plus or minus 2 percentage points; this margin is provisional and requires endpoint-specific precision before use."],"falsified_by":"An adequately precise matched comparison establishes a nonzero population accuracy contrast; candidate A's proposed retained difference of at least 4 percentage points is a provisional practical contradiction target, not a derived effect prediction.","source":"both"}
{"op":"update","id":"C-0047","notes":"Iteration 33 retains the restricted prediction A_early < 2 < A_late utility units for a frozen selector, population, payoff and prespecified nested partitions. Early includes all information available after attempt 1 and before purchasing attempt 2; late adds attempt-2 observations. A terminal jump within attempt 1 does not establish post-purchase information. Late partition value is retrospective, and deployable continuation value must charge acquired prefixes. No empirical status change is made."}
{"op":"update","id":"C-0048","notes":"Iteration 33 retains the fixed-policy signed grading-and-cost correction identity without asserting its sign. The empirical hypothesis requires correction sufficient to remove the margin above 2 utility units; hindsight choices must be recomputed. Contribution-weighted validation must include concordant and discordant outcomes. E-0049's missing costs establish measurement defects but not differential distortion of a particular contrast."}
{"op":"update","id":"C-0059","notes":"Iteration 33 retains the 10-percentage-point failure-associated rescue prediction and the separate 2-utility-unit acquisition-ceiling prediction. Documented process failure takes precedence over submission, and missing required metadata remains unknown. The transient-mixture identity explains a possible rescue association but does not identify a causal transient-failure mechanism. Rescue, selection harm and token cost must be reported separately; withdrawn population-weighted E-0049 cell contributions do not measure conditional rescue."}
{"op":"update","id":"C-0085","notes":"Iteration 33 retains selective preservation as a final-output rescue-minus-breakage decomposition, not as a validated adoption mechanism. ASC-2 can purchase a third attempt and must be modeled with its actual stopping and selection rule. Preservation can explain advantage over a destructive comparator but cannot improve correctness over retaining the same correct first answer. The proposed 95-percent retention, submission-concentration and random-hint targets remain exploratory and are not derived predictions. Graveyard G-0006 remains unrevived because no qualifying held-out calibration evidence is supplied. A matched fresh panel must explicitly contain both hinted and fresh conditions; stored submission metadata requires field-level review rather than inference from tool-output censoring."}
```

The existing overview’s reinforcement-learning baseline is independently verified here: *TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084, studies learning from unlabeled data using majority-derived rewards and reports improvement beyond initial majority-vote performance. This is external evidence, not a local training result. [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084). [FACT:arXiv:2504.16084]

```refs-jsonl
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
```

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0048
    key_solution: null
    why: "Grading and accounting distortion remains relevant to the open OR feedback-policy evaluation problem, but the Euler synthesis supplies no new OR result or validated solution."
  - problem: C-0070
    key_hypothesis: C-0071
    key_solution: null
    why: "Whether validated label-free reward information transfers to correctness remains central to Part B, which continues in its own thread without a training-benefit claim from this synthesis."
```

~~~brief
**What changed.** The Euler gap now has distinct explanations with clearer tests, but no new mechanism is established.

**Question.** Why does hindsight suggest useful second attempts while reliable acquisition gains remain elusive, and why do hinted attempts appear different from fresh resampling?

**Result.** Keep information timing, failure-associated rescue, grading and cost distortion, execution confounding, and protection of correct first answers separate. Precision is an additional concern. The agreement baseline can purchase a third attempt, so a two-attempt selection formula cannot explain its reported result.

**Why we think so.** The mechanism comparisons are reasoning only. E-0049, the stored Euler acquisition diagnostic, was withdrawn for its registered endpoints. Its historical single-seed hinted comparison reports about +7.6 accuracy percentage points but only +0.8 utility units over one attempt; omitted costs and unmatched execution prevent a causal conclusion.

**What would prove it wrong.** Matched generation could remove the hinted difference. Corrected headroom could fall below 2 utility units, or a valid decision using only first-attempt information could achieve at least 2 units.

**Disagreements.** The models differ on stored versus fresh measurement priority and on whether submission conversion is distinct from a retired hint-adoption explanation.

**Next.** Prepare a matched, fully logged panel with explicit hinted and fresh conditions. Availability and precision preparation use zero generation GPU-hours; fresh-run cost remains unknown. The cheapest cost check is executor review of throughput and endpoint-specific variance.
~~~

~~~research-md
# Mathematical computation without a checker — research overview

## Problem

The project seeks methods that improve mathematical computation on the accuracy–tokens trade-off. Part A changes inference-time generation, selection, or stopping. Part B changes the model through reinforcement learning. The standard setting provides only problems, attempts, and traces, with no external checker or assumed self-built test.

Report accuracy and fully charged tokens together. Utility is an additional summary: \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}\). Offline grading validates research conclusions; it is not an answer-time signal.

## What is established

C-0042 (recorded hindsight opportunity), supported by audited E-0035 (stored-attempt hindsight analysis), establishes opportunity above the registered 2-utility-unit threshold under recorded labels and tokens. It does not establish an implementable policy or fully corrected opportunity.

C-0054 (shorter-attempt discrimination), supported by audited E-0040 (stored trace comparison), reports a MathConstruct selection rate of 0.661 against chance 0.5, with simultaneous interval [0.545, 0.770], on observed correctness-discordant pairs. The stored panel contains 276 problems and 12 inference seeds, not independent training replications.

C-0058 (token-gated shorter-answer selection), supported by audited E-0047 (stored policy evaluation), met its scoped MathConstruct efficiency criterion. The ledger does not establish a corresponding Euler improvement.

C-0031 (corrected OR hint-prompting comparison), supported by audited E-0026 (gold-independent reader evaluation), does not establish utility superiority over its baseline or superiority over agreement-based continuation. Discarded failed-attempt costs remain excluded.

C-0013 (hint-adoption mixture calibration) and C-0014 (hint-perturbation contrasts) are audited findings: the mixture failed calibration, and the perturbation contrasts were unresolved. They do not establish that any numerical hint helps.

The verified paper [Deep Think with Confidence](https://arxiv.org/abs/2508.15260), arXiv:2508.15260, filters traces during or after generation. The verified paper [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084), arXiv:2504.16084, supplies a majority-derived label-free training baseline. Neither paper establishes a local project mechanism.

## Current hypotheses

The main Part A focus remains Euler:

- C-0047 (late acquisition information), hypothesized: test whether a prespecified first-attempt information partition has value below 2 utility units while a refinement using the second trace exceeds 2. A late jump within the first attempt is still available before purchasing the second.
- C-0048 (grading and accounting distortion), hypothesized: test whether contribution-weighted validation and complete costs remove useful headroom on unchanged trajectories.
- C-0059 (failure-associated rescue), hypothesized: test a rescue advantage of at least 10 percentage points after documented failure, separately from selection harm and acquisition cost.
- C-0085 (hinted versus fresh attempts), open: determine whether any matched difference reflects rescue, preservation of correct answers, or execution differences.
- C-0088 (execution confounding), newly hypothesized: test whether the hinted-versus-fresh contrast disappears under common execution conditions.

Preservation is a retained accounting explanation, not an established adoption mechanism. The agreement baseline ASC-2 may purchase a third attempt, so comparisons must use its actual stopping rule. Submission conversion and its random-hint manipulation remain unresolved.

Part B continues under C-0070 (label-free training benefit). Reward transfer, wrong-mode reinforcement, termination effects, evaluation artifacts, degenerate rewards, difficulty, and training precision remain unestablished; shared-parameter interference remains parked. The training thread retains ownership.

Separate Part A threads retain selector limitations, confident shortcuts, and provenance censoring.

## Tried and dropped

E-0049 (stored Euler acquisition diagnostic) is infeasible for its registered failure-partition and fully charged endpoints. Its retained estimates are descriptive; the contradictory passing flag does not validate them.

The graveyard retains reduction menus, longer timeout replays, unsuccessful operator and witness approaches, constraint compilation, unidentified zero-success explanations, failed hint mixtures, imprecise provenance-gated prompting, proof refutation gates, donor-lemma recombination, single-hole repair, numeric-root hints, and the infeasible proof resource ladder.

The retired hint mixture requires held-out perturbation prediction within 8 percentage points before revival. No evidence here meets that condition.

## Open questions and next step

We do not know yet which Euler explanation is correct or whether the proposed contrasts are affordable and precise enough.

Prepare one matched, fully logged panel with shared first attempts and explicit hinted and fresh conditions. Preserve retries, all costs, finish reasons, truncation, complete outputs, token-level confidence records, and session lineage. Validate concordant and discordant outcomes offline.

The cheapest immediate preparation uses zero generation GPU-hours to assess availability, endpoint-specific precision, and throughput. Fresh generation cost remains unknown. Missing prerequisites mean infeasible; wide intervals mean imprecise; only a valid precise contradiction falsifies a prediction. No new method or training benefit is claimed.
~~~