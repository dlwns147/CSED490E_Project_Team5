I reviewed the target claims, prior decision, graveyard, and retained Euler diagnostic. Four distinct explanations remain worth separating: late information, recoverable process failures, distorted evaluation, and unmatched execution conditions; none is established by the withdrawn diagnostic. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md] The most informative next measurement is a matched, fully logged fresh-attempt panel with offline validation, subject to endpoint-specific power checks. [INFER]

## Scope and evidential limits

This is **Part A, inference-time answering in the standard no-check setting**. Correctness validation below happens offline and never supplies an answer-time signal. No architecture or method change is proposed.

The targets are:

- **C-0047:** useful acquisition information arrives too late.
- **C-0048:** grading or accounting errors inflate apparent headroom.
- **C-0059:** observable process failures identify unusually recoverable first attempts.
- **C-0085:** hinted and fresh second attempts may differ, but the historical comparison does not identify why. [OBS:knowledge/claims.jsonl]

**E-0049, the stored Euler acquisition diagnostic, is infeasible for its registered failure-partition and fully charged endpoints.** Its retained `pass: true` conflicts with the executor’s withdrawal; it cannot substantiate any hypothesis below. [OBS:experiment/exec_stdout.md] [OBS:experiment/results/report.json] [OBS:experiment/audit_feedback.md]

The hypotheses can coexist. “Distinctive prediction” therefore means a signature not implied by the other explanations, rather than a guarantee that one observation identifies a unique cause. [INFER]

## Common mathematical setup

Let \(Y_j\) denote validated correctness of attempt \(j\), \(K_2\) its fully charged acquisition cost in thousands of tokens, and \(S\) a frozen existing selector’s decision to retain attempt 2. Its incremental payoff over retaining attempt 1 is

\[
D=100S(Y_2-Y_1)-0.5K_2.
\]

For an observable, prespecified partition \(Z\), define

\[
A_Z=\sum_z P(Z=z)\max\{E[D\mid Z=z],0\},
\qquad H=E[D_+].
\]

Here \(A_Z\) is a partition-restricted acquisition ceiling, whereas \(H\) assumes hindsight about the realized payoff. Neither is an achieved method result. [INFER]

All comparisons must report accuracy, mean fully charged tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), with paired contrasts and an accuracy–tokens view. [INFER]

## Hypothesis 1: Useful information is revealed after payment

**Mechanism.** First-attempt observations poorly identify profitable acquisitions, while the second attempt reveals information useful for selecting an answer. This is a restricted, operational version of C-0047, not a claim that every conceivable early feature is uninformative. [SPEC]

**Model and distinctive prediction.** Let \(Z_0\) be a frozen first-attempt partition and \(Z_1\) its refinement using second-attempt observations. Conditional Jensen gives

\[
A_{Z_0}\le A_{Z_1}\le H.
\]

The substantive prediction is the threshold crossing

\[
A_{Z_0}<2<A_{Z_1},
\]

in utility units above retaining attempt 1, after label and cost correction. The inequality alone is mathematics; the threshold crossing is the empirical hypothesis. [INFER] [SPEC]

Holding the payoff, selector, population, and evaluation fixed makes the distinguishing signature **additional acquisition information from the second trace**, rather than a change in scoring or execution conditions. [INFER]

**Falsifier.** A validated first-attempt-measurable decision achieves at least 2 utility units, or adequately precise bounds place \(A_{Z_1}\) at or below 2. These outcomes reject the stated restricted explanation; an unsuccessful fitted predictor does not establish an early-information ceiling. [INFER]

**Evidence.** E-0035, the priced hindsight experiment, supports headroom under recorded labels and costs, but does not establish its timing or accessibility. E-0049 cannot supply the missing identification evidence. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md]

**Prior: medium.** The distinction between hindsight and available information is plausible, but the required corrected threshold crossing remains unmeasured. [INFER]

**Solution space if true.** Sequential information acquisition becomes relevant; any later solution must charge the prefix required to obtain that information. [INFER]

## Hypothesis 2: Process failures are recoverable interruptions

**Mechanism.** A wrong first attempt caused by an execution interruption can occur on a problem the model can otherwise solve; a normally submitted wrong answer more often reflects persistent computational difficulty. Observable failure status consequently predicts rescue before another attempt is purchased. [SPEC]

**Model and distinctive prediction.** Define \(F\) as a documented process failure and \(N\) as normal completion with a parsable submission. Give documented failure precedence when both occur; missing metadata remains unknown. For wrong first attempts, define

\[
q_F=P(Y_2=1\mid Y_1=0,F),\qquad
q_N=P(Y_2=1\mid Y_1=0,N).
\]

A two-component model with transient-failure shares \(\lambda_F,\lambda_N\), transient rescue probability \(q_T\), and persistent-error rescue probability \(q_P\) gives

\[
q_F-q_N=(\lambda_F-\lambda_N)(q_T-q_P).
\]

C-0059’s existing quantitative prediction is \(q_F-q_N\ge0.10\), or at least 10 percentage points. The mixture model explains what must generate that contrast; its parameters have not been estimated. [INFER] [OBS:knowledge/claims.jsonl]

The distinctive signature is a corrected rescue advantage associated with **observable first-attempt failure**, not merely an advantage from inspecting the second trace. [INFER]

Rescue alone does not establish utility:

\[
E[D\mid F]
=100P(S=1,Y_1=0,Y_2=1\mid F)
-100P(S=1,Y_1=1,Y_2=0\mid F)
-0.5E[K_2\mid F].
\]

Selection harm and cost can eliminate a genuine rescue advantage. [INFER]

**Falsifier.** A sufficiently precise upper confidence limit below 0.10 contradicts the stated magnitude. An interval wholly inside \([-0.05,0.05]\) additionally meets the ledger’s practical-equivalence falsifier. Failure of the utility ceiling is a separate conclusion. [INFER]

**Evidence.** The ledger retains C-0059 as hypothesized. Its intended stored-data test lost failure semantics through truncated logs and omitted retry accounting. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md]

**Prior: medium-low.** Transient interruptions are plausible, but failure status could instead identify the hardest problems, reversing the predicted rescue ordering. [SPEC]

**Solution space if true.** Failure-aware acquisition warrants investigation without extending runtime or replaying timed-out code. [INFER]

## Hypothesis 3: Selection amplifies grading or accounting errors

**Mechanism.** Hindsight selection favors attempts whose recorded correctness is too favorable or whose costs are understated. Apparent opportunity then exceeds specification-valid, fully charged opportunity. This is the principal boring explanation. [SPEC]

**Model and distinctive prediction.** For a fixed policy \(\pi\) and comparator \(b\), let \(e\) be recorded-minus-validated correctness and \(m\) omitted thousands of tokens. Then

\[
\Delta U_{\rm recorded}-\Delta U_{\rm validated}
=100E[e_\pi-e_b]+0.5E[m_\pi-m_b].
\]

This is an exact identity for fixed choices, not evidence that the correction is positive. [INFER]

The hypothesis predicts a positive differential correction large enough to eliminate the apparent margin above 2 utility units. For hindsight ceilings, choices must be recomputed after correction; the fixed-policy identity cannot silently substitute for that recomputation. [SPEC] [INFER]

Its distinctive signature is **loss of apparent value after correcting the same generated trajectories**, without changing generation conditions. [INFER]

**Falsifier.** Contribution-weighted validation and complete accounting bound the correction below the useful-effect margin, while corrected headroom remains above 2 utility units. A small clean sample or an unweighted defect count is insufficient. [INFER]

**Evidence.** E-0049 documents missing retry costs and unauditable historical endpoint semantics. These establish measurement defects, but do not establish differential distortion between a policy and its comparator. [OBS:experiment/exec_stdout.md]

**Prior: high for some distortion; unknown for sufficient distortion.** Missing accounting is documented, but its sign and magnitude in the relevant contrast are not. [OBS:experiment/exec_stdout.md] [INFER]

**Solution space if true.** Scientifically defensible methods must target opportunity that survives specification-valid grading and complete charging. [INFER]

## Hypothesis 4: Historical execution conditions create the hinted-versus-fresh contrast

**Mechanism.** Hinted and fresh attempts were drawn from different execution conditions or session populations. A difference attributed to conditioning may instead reflect budget, backend, lineage, or population composition, even if every answer is graded correctly. [SPEC]

**Model and distinctive prediction.** Let \(T\) identify hinted or fresh generation, \(Z\) denote execution conditions, and \(O\) be validated accuracy or fully charged utility. Under a pure execution-confounding model,

\[
E[O\mid T,Z=z]=\mu_z.
\]

The historical marginal contrast is then

\[
\Delta O_{\rm historical}
=\sum_z\{P(z\mid T=\mathrm{hint})-P(z\mid T=\mathrm{fresh})\}\mu_z,
\]

whereas a common standardized distribution \(w_z\) yields

\[
\Delta O_{\rm standardized}
=\sum_z w_z\{E[O\mid \mathrm{hint},z]-E[O\mid \mathrm{fresh},z]\}=0.
\]

Thus the distinctive prediction is disappearance of the contrast under matched execution and common weighting **without label or token-accounting corrections**. [INFER] [SPEC]

**Falsifier.** A valid matched comparison retains a nonzero contrast with precision sufficient for the prespecified practical margin. Such a result rejects pure execution confounding but does not identify a hint mechanism. [INFER]

**Evidence.** The retained report separates seed-5 Progressive-Hint Prompting from six-rotation resampling results. That mismatch prevents causal interpretation; it does not itself prove confounding. [OBS:experiment/results/report.json]

**Prior: medium.** Unmatched provenance is documented, but its explanatory contribution is unknown. [OBS:experiment/results/report.json] [INFER]

**Solution space if true.** Any subsequent conditioning theory must explain a reproducible contrast under common execution conditions. [INFER]

## Discrimination table

Each cell describes the prediction under the named explanation alone; combinations remain possible. [INFER]

| Hypothesis | Correct labels and costs on unchanged trajectories | Compare early and late information using the same payoff | Compare failure versus normal-wrong rescue | Match execution conditions |
|---|---|---|---|---|
| Late information | The timing gap persists. | \(A_{Z_0}<2<A_{Z_1}\). | No rescue ordering is required. | The timing gap persists. |
| Recoverable failures | The rescue advantage persists. | Failure status already supplies an early signal; a threshold crossing is not required. | \(q_F-q_N\ge0.10\). | The rescue advantage persists within the declared population. |
| Evaluation distortion | Corrected useful headroom disappears. | Recorded timing gaps may disappear after correction. | Recorded rescue differences may change after correction. | Matching alone need not remove the distortion. |
| Execution confounding | Correcting evaluation alone need not remove the contrast. | Historical information differences may reflect execution strata. | Historical rescue differences may reflect execution strata. | The hinted-versus-fresh contrast becomes zero under the pure model. |

## Highest-value next measurement

**Choose one matched, fully logged fresh Euler panel that records the joint distribution of acquisition payoff, first-attempt failure status, and early-versus-late trace information.** Use independent fresh sessions and frozen existing comparators; retain the first attempt shared by any paired comparison. This panel can distinguish the first three hypotheses directly and provide the controlled comparison needed for the fourth. [INFER]

Retain all call-level token usage, retries, raw finish reasons, truncation flags, complete tool outputs, session lineage, execution configuration, and token identities with log-probabilities. Offline validation must include contribution-weighted samples of both concordant and discordant outcomes. [INFER]

This is the strongest **qualitative** information-per-GPU-hour choice because the same trajectories serve several contrasts. A numerical ranking is unknown: the supplied record contains no defensible fresh-generation throughput estimate. [INFER]

Before generation, Claude must supply endpoint-specific planning variance and compute

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n
\]

for paired problem-level endpoints, with problem-clustered resampling. Rescue-rate differences and nonlinear partition ceilings additionally need calibration for their actual estimators and cell frequencies. E-0049’s failure-contribution variance cannot be reused as the variance of a hinted-versus-fresh contrast. If the detectable effect exceeds the defensible predicted effect, redesign rather than run. [INFER]

The currently unknown quantities are variance, failure prevalence, and throughput. The cheapest permissible next step is executor preparation of these planning inputs from suitable retained evidence; missing inputs leave the pilot unready, not the hypotheses falsified. [INFER]

## Boundaries and disposition

**G-0006, the retired hint-adoption mixture, remains retired.** Its revival requires an adoption-plus-recomputation model predicting held-out perturbation outcomes within 8 percentage points; the supplied material does not demonstrate that condition. I therefore propose no new adoption, preservation, or termination mixture as an explanation of the hinted arm. [OBS:knowledge/graveyard.jsonl] The fourth hypothesis tests a confound, not that retired mechanism. [INFER]

The reinforcement-learning thread, selector-comparison thread, shortcut-confidence thread, and provenance-censoring thread retain their existing scopes. Main-thread corrections could change their usable evidence, but do not justify duplicating their experiments. [OBS:PROMPT.md]

No measurements, labels, code changes, or claim promotions were made. Missing prerequisites mean **infeasible**; a valid precise contradiction means **falsified**; a wide interval means **imprecise**.

~~~brief
The current Euler evidence cannot decide why hindsight opportunity has not become a reliable improvement. The stored diagnostic lost essential failure and retry information, so its numbers remain descriptive.

Four explanations remain open: useful information arrives after payment; observable failures identify recoverable attempts; grading or missing costs inflate opportunity; or historical execution differences create the hinted-versus-fresh contrast. Their mathematical predictions differ, but none has been established here.

The recommended next measurement is a matched fresh panel with complete logs and offline validation. We do not yet know whether it can distinguish the explanations at affordable cost; the cheapest next step is to establish endpoint-specific precision and throughput before generation. The retired hint-adoption model remains retired.
~~~