The candidates converge on a fresh, fully logged reward screen before reinforcement learning, but neither establishes fresh-model capability, adequate statistical power, or a training benefit. The reviews preserve the screen, a corrected forced-finalization diagnostic, and a later matched-update comparison while rejecting several stronger interpretations. The principal unresolved issues are the Qwen3-4B versus Qwen3-8B claim scope, the evaluation manifest, and endpoint-specific power; the preregistration below records those admission gates rather than certifying an executable experiment. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 1. Convergent

### Scope, evidence, and reporting

Both candidates address **Part B: reinforcement learning (RL) for lower-cost mathematical computation**, using fresh MathConstruct trajectories and separating training families from evaluation families. Generation remains in the standard no-check setting: correctness evaluation occurs offline and never informs generation or label-free reward construction. Both recommend tool-free generation for the initial diagnostic; that makes it a new experimental regime rather than a replication of historical tool-using results. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

C-0101, the open problem of label-free efficiency training, and C-0103, the hypothesis that efficiency learning harms unseen-family accuracy despite training-family improvement, currently specify **Qwen3-8B**. The current Part B plan instead selects **Qwen3-4B** for training and retains 8B as a capability reference. A 4B result cannot establish or falsify the existing 8B hypothesis without an explicit scope change. [OBS:knowledge/claims.jsonl] [OBS:process/directives.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

C-0054, historical shorter-attempt correctness discrimination, reports a rate of **0.661 versus chance 0.5**, with interval **[0.545, 0.770]**, on **276 MathConstruct problems with 12 stored seeds**. That observation motivates fresh measurement; it supplies neither an upper bound on Qwen3 alignment nor a prediction of training benefit. The historical panel also needs an actual validation manifest before every problem can be called statement-and-checker validated. [OBS:prev/synthesis.md] [OBS:knowledge/INDEX.md] [OBS:reviews/review_of_A.md]

Both candidates require:

- A **10-row end-to-end dry run**, followed by frozen checkpoint, tokenizer, prompt, decoding, parsing, and tool-access settings. The dry run tests instrumentation and throughput, not reward alignment. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Offline evaluation audits covering accepted, rejected, and unparsed outputs, including disagreements between comparison arms. Claude performs any new labeling or measurement. [OBS:reviews/review_of_A.md] [OBS:candidates/B.md]
- Complete traces, token probabilities where available, finish reasons, truncation, failure kinds, and execution provenance. Failed attempts, retries, prompt processing, and diagnostic continuations remain charged. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Accuracy–tokens comparisons alongside \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), active-parameter tokens, and measured GPU time. Training costs remain separate unless a deployment volume is specified for amortization. [OBS:candidates/B.md]
- Independent confirmation families that are not inspected to choose rewards or diagnostic settings. Multiple rollouts do not create additional independent families. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

### Shared diagnostic model

For problem \(x\), let \(Y\) denote offline specification-valid correctness, \(K\) fully charged thousands of tokens, \(R\) a frozen shortness score, and \(Z\) the joint termination, submission, and failure state. The proposed decomposition is

\[
C=\mathbb E_x\operatorname{Cov}(Y,R\mid x)=W+B,
\]

\[
W=\mathbb E_{x,Z}\operatorname{Cov}(Y,R\mid x,Z),
\qquad
B=\mathbb E_x\operatorname{Cov}_{Z\mid x}
\left(\mathbb E[Y\mid x,Z],\mathbb E[R\mid x,Z]\right).
\]

This separates within-state association from association between state means. It does not establish causal mediation. [OBS:candidates/B.md] [INFER]

For a reward fixed independently of the tilt,

\[
\pi_\eta(\tau\mid x)\propto\pi_0(\tau\mid x)e^{\eta R(\tau)},
\]

the initial derivatives satisfy

\[
A'(0)=C,\qquad
K'(0)=\mathbb E_x\operatorname{Cov}(K,R\mid x),\qquad
U'(0)=100C-0.5K'(0).
\]

A group-derived reward needs a frozen reference group or explicitly defined expected reward. These identities describe trajectory reweighting, not an actual low-rank adaptation (LoRA) update. [OBS:candidates/B.md] [OBS:prev/synthesis.md] [INFER]

| Explanation retained by the synthesis | Discriminating prediction |
|---|---|
| Completion composition explains shortness alignment. | Raw alignment may be positive while \(W=0\); the association is accounted for by between-state differences. [INFER] |
| Shortness contains residual correctness information. | \(W>0\), resolved against a meaningful effect fixed before evaluation. [INFER] |
| Accuracy-neutral compression remains possible. | Residual alignment meets a prespecified equivalence criterion while the token derivative is negative; actual training must separately demonstrate accuracy noninferiority. [INFER] |
| Shortness rewards harmful abbreviation. | \(W<0\) with resolved uncertainty despite a negative token derivative. [INFER] |
| Capability or sampling provides little reward information. | Few useful correctness contrasts occur; accuracy, all-correct problems, all-wrong problems, and mixed problems must distinguish low capability from a ceiling. [INFER] |
| Evaluation artifacts explain the apparent signal. | The association changes materially after specification, grader, parsing, or accounting corrections. [INFER] |

The shared ledger already contains C-0071, correctness-aligned reward transfer; C-0073, termination explains shortness; C-0075, reward-evaluation artifacts; C-0077, difficulty limits reward information; and C-0081, covariance under idealized reweighting. Fresh-model findings should inform that shared work without duplicating thread T01’s historical metadata audit. The supplied records do not establish exclusive T01 ownership of C-0081. [OBS:knowledge/INDEX.md] [OBS:STATE.yaml] [OBS:reviews/review_of_B.md]

### Power is an admission requirement

Both candidates retain paired, problem-clustered uncertainty and the planning approximation

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

where MDE is the minimum detectable effect, \(s_D\) the problem-level contrast standard deviation, and \(n\) the number of independent problems. Unseen-family inference additionally needs family-level uncertainty. None of the supplied fresh-model quantities establishes that a substantive run passes this gate. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

The previous synthesis reports historical residual covariance **0.0054**, historical MDE approximately **0.008**, and a fresh-design extrapolation approximately **0.010**, all on a historical rank-score scale. These are attributed planning evidence, not independently inspected fresh-model measurements. They warn that a **64-problem, eight-rollout-per-problem** screen may resolve only larger residual effects. [OBS:prev/synthesis.md] [OBS:reviews/review_of_B.md]

A’s illustrative calculation gives an MDE of approximately **0.10 in shorter-is-correct probability relative to 0.5**, assuming about **100 eligible problems** and \(s_D\approx0.35\). Those eligibility and variance assumptions are unmeasured. Likewise, its approximately **2.9-percentage-point** accuracy MDE concerns a hypothetical allocation of **16 evaluations per policy per problem** and about **138 unseen-family problems**, before additional family uncertainty. Neither calculation proves that MathConstruct inherently cannot support a one-percentage-point noninferiority test. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

## 2. Divergent

### A: A larger reusable panel and an 8B reference

A proposes **276 problems × eight rollouts per model**, using Qwen3-4B and Qwen3-8B, with a **16k-token generation cap**. It adds shorter-is-correct discrimination among pairs where both attempts finished, descriptive family heterogeneity, and modal-answer statistics. Its estimated **4–5 GPU-hours total** is a planning estimate that requires workload-specific throughput measurement. [OBS:candidates/A.md]

For the pair statistic, a correctness-discordant pair contains exactly one correct attempt. The retained endpoint is the problem-weighted probability that the shorter attempt is correct among eligible discordant pairs, with ties explicitly defined before execution. Family heterogeneity in that endpoint describes untrained behavior; it is not evidence of harmful transfer after training. [OBS:reviews/review_of_A.md] [INFER]

### A: Forced-finalization intervention

A alone proposes probing stored thinking prefixes at fractions **0.25, 0.5, and 0.75**, plus full-prefix or cap controls, provisionally costing **about one GPU-hour** after the rollout panel exists. The review preserves this as a **forced-finalization intervention diagnostic**, not a direct measurement of removable reasoning. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

The corrected contrast is

\[
D_f=A_{\mathrm{forced}}(f)-A_{\mathrm{forced}}(1),
\]

using the same finalization procedure at shortened and full prefixes. A separate contrast measures how full-prefix forced finalization differs from natural completion. Answer-budget truncation must be resolved before interpretation. [INFER]

| Possible observation | Interpretation that survives review |
|---|---|
| Shortened prefixes meet a powered noninferiority criterion. | The specified finalization intervention preserves accuracy within its margin on the evaluated population. It does not establish that the removed text was causally redundant. [INFER] |
| Shortened prefixes have a resolved accuracy loss. | The intervention is harmful; changed context, answer serialization, and finalization behavior remain possible explanations. [INFER] |
| Earlier forced answers recover naturally incorrect outputs. | Finalization can change correctness; this does not independently establish that shortness-reward training will help. [INFER] |
| Recovery concentrates among naturally truncated traces. | Completion behavior remains a relevant explanation, subject to the matched controls. [INFER] |

The proposed earliest-successful-prefix statistic remains descriptive and selected on the probed traces. It does not show that later stopping points also succeed. [OBS:reviews/review_of_A.md] [INFER]

### B: Explicit actual-update controls and local parameter tests

B preserves the distinction between reward alignment and actual optimization. For a realized parameter direction \(u\),

\[
\theta_\eta=\theta_0+\eta u,\qquad
\Delta A_q=\eta G_q+O(\eta^2),\qquad
\Delta K_q=\eta H_q+O(\eta^2),
\]

where \(G_q=\nabla A_q^\top u\), \(H_q=\nabla K_q^\top u\), and \(q\) denotes training-family or unseen-family evaluation. [OBS:candidates/B.md] [INFER]

C-0103’s negative-transfer prediction is

\[
G_{\mathrm{train}}>0>G_{\mathrm{unseen}},
\qquad
H_{\mathrm{train}}<0,\quad H_{\mathrm{unseen}}<0.
\]

A positive training-versus-unseen gap alone is insufficient because both populations might improve. Failure to improve training-family accuracy leaves the stated transfer mechanism untested. [OBS:knowledge/claims.jsonl] [INFER]

B proposes finish-before-cap-only, shuffled-reward, and gold-correctness update controls alongside shortness training and the unchanged checkpoint. It also retains independent optimizer seeds, zero-update checks, full and half interpolation along the same realized direction, and matching or reporting Kullback–Leibler divergence from the initial policy. The permitted nonlinear remainder must be fixed in advance. [OBS:candidates/B.md]

Shuffled rewards have zero alignment **in expectation over permutations**. Shortening in a shuffled run challenges exclusive attribution to meaningful reward alignment, but does not uniquely identify optimizer bias. [OBS:reviews/review_of_A.md] [INFER]

The verified paper [*Understanding R1-Zero-Like Training: A Critical Perspective*, arXiv:2503.20783](https://arxiv.org/abs/2503.20783), reports response-length inflation from Group Relative Policy Optimization. It motivates optimizer controls; it does not identify the mechanism of any future shuffled-reward result here. [FACT:arXiv:2503.20783] [INFER]

### Retained review addition: majority-reward alignment

The review of B restores a cheap comparison using the same generated panel: measure majority-reward correctness alignment and the association between shortness and modal-answer membership. This bears on C-0072, wrong-mode reinforcement, without additional generation. Answer normalization must respect distinct valid MathConstruct constructions; identical normalized answers cannot ordinarily contain correctness-discordant pairs under a deterministic grader. [OBS:reviews/review_of_B.md] [OBS:reviews/review_of_A.md] [INFER]

[*TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084](https://arxiv.org/abs/2504.16084), supplies the majority-derived training comparator. A training-family-only adaptation must be distinguished from its test-time training protocol. [FACT:arXiv:2504.16084] [INFER]

Later method comparisons also retain gold-answer reinforcement learning with verifiable rewards and correctness-informed length baselines. [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*, arXiv:2504.21370](https://arxiv.org/abs/2504.21370), uses the shortest correct response as a training target; [*L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning*, arXiv:2503.04697](https://arxiv.org/abs/2503.04697), optimizes accuracy and length compliance. Neither should be presented as a label-free comparator. [FACT:arXiv:2504.21370] [FACT:arXiv:2503.04697]

## 3. Conflicts

The synthesis preserves these differences rather than resolving them through argument.

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Model-scope bookkeeping | A proposes revising C-0101 to 4B; B preserves the 8B claims and creates a separate 4B scope. | Inspect the ledger relationships against the explicit 4B plan and record the scope decision before attaching results; **0 GPU-hours**. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| Screen size and models | A proposes 276 problems on both 4B and 8B; B proposes an initial 64-problem 4B screen. | Claude checks eligible families and measures intended-workload throughput and endpoint variance from calibration evidence. Choose an allocation only after comparing its MDE and cost with the registered effect; **CPU inspection plus the shared dry run**, whose runtime is unmeasured. [INFER] |
| Primary reward endpoint | A prioritizes shorter-is-correct discrimination among finished discordant pairs; B prioritizes within-state covariance \(W\). | Freeze reward normalization and estimate the precision of both endpoints from calibration evidence; **CPU analysis after the shared calibration**, with no additional generation if evidence suffices. [INFER] |
| Training controls and replication | A proposes two arms with one training seed each; B proposes more controls and independent optimizer seeds. | Produce an explicit checkpoint, seed, rollout, and cost manifest before choosing a diagnostic scope; **CPU planning plus measured throughput**, not another full training run. [INFER] |
| Follow-up priority | A places the inexpensive prefix probe before training; B proceeds from the screen to matched updates. | Use the admitted screen’s completion patterns, precision, and actual runtime to determine which unresolved question is cheapest to answer. The prefix estimate is **about one GPU-hour**; update estimates are **8–16 or 14–16 GPU-hours**, neither validated. [OBS:candidates/A.md] [OBS:candidates/B.md] |

A’s purported benchmark-wide noninferiority impossibility is **not** retained as an unresolved scientific conflict: review identifies a faulty inference from assumed variance and one allocation. The allocation remains uncertain; the impossibility claim is dropped. [OBS:reviews/review_of_A.md]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| “MathConstruct alone cannot confirm stable accuracy within one percentage point.” | **Fatal inferential flaw:** more independent rollouts reduce sampling variance, while unknown problem and family treatment-effect variation determines the remaining limit. Noninferiority also requires power relative to its boundary. [OBS:reviews/review_of_A.md] |
| Correctness-discordant comparison within one identical modal-answer class. | **Fatal endpoint flaw:** deterministic correctness makes that conditional statistic undefined. Discordance would instead indicate normalization or evaluation problems. [OBS:reviews/review_of_A.md] |
| Forced finalization identifies redundant reasoning or proves safe compression. | **Fatal attribution flaw:** prefix length, finalization, decoding, and answer budget change together in the original proposal. [OBS:reviews/review_of_A.md] |
| Accuracy below 10% or mixed-problem frequency below 15% automatically invokes the plan’s kill rule. | **Misapplied scope:** the cited near-zero-validity rule concerns proofs, and few mixed problems can also arise near an accuracy ceiling. [OBS:reviews/review_of_A.md] |
| Three times as many optimization steps must produce three times the token change. | **Invalid local-model interpretation:** step count does not hold the realized update direction or optimizer state fixed. [OBS:reviews/review_of_A.md] |
| Historical discrimination bounds fresh-model alignment, or prior logs establish the proposed throughput. | **Unsupported transfer of evidence:** model, adapter, context length, tool access, and logging differ. [OBS:reviews/review_of_A.md] |
| Pilot outcomes automatically support or refute ledger hypotheses. | **Evidence-tier error:** pilots remain descriptive and cannot promote claim status. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] |

No fabrication was alleged by either review. No graveyard proposal is revived, and no new graveyard entry follows from correcting these design interpretations. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

| Rank | Diagnostic | Why retain it | Readiness and estimated cost |
|---|---|---|---|
| 1 | Fresh capability and reward screen | It distinguishes completion composition from residual alignment and supplies shared traces before expensive training. | Admission-gated; B estimates **2–4 GPU-hours** for its smaller screen, while A estimates **4–5 GPU-hours** for its larger two-model panel. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| 2 | Corrected forced-finalization probe | It reuses the panel to test a generation intervention with matched full-prefix controls. | Deferred pending traces, answer-budget validation, and power; A estimates **about one GPU-hour**. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] |
| 3 | Matched actual-update transfer diagnostic | It directly tests successful optimization versus harmful unseen-family transfer. | Deferred pending scoped claims, update settings, power, and a complete cost manifest; proposed totals approach the **16 GPU-hour experiment cap**. [OBS:candidates/A.md] [OBS:candidates/B.md] |

These ranks express a provisional preparation order. They do not establish measured information gain per GPU-hour. The prefix probe may have the better marginal ratio once its input traces exist; the reward screen comes first because it supplies those traces and addresses capability and reward feasibility. B’s preference for training as the next substantive discriminator remains preserved. [INFER]

### Admission-gated preregistration

The supplied candidates do not specify an exact reward, complete manifest, numerical covariance effect threshold, or measured fresh-model power. Consequently, the following is a **preregistration draft, not a runnable queue ticket**. Its unresolved fields must be completed and reviewed before locking; inventing those values during synthesis would conceal the remaining design work. No dependent training or prefix experiment is queued under an invented experiment identifier. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

~~~prereg
# Preregistration — Fresh Qwen3 capability and reward screen

- Type: discriminative
- Tier: pilot
- Admission status: BLOCKED; complete and review the listed admission artifacts before locking or substantive generation.
- Target claims: C-0101, the open label-free efficiency-training problem, with its model scope explicitly reconciled before attachment of results.
- Related shared hypotheses: C-0073, termination explains shortness; C-0077, difficulty limits correctness information; C-0071, correctness-aligned reward transfer; C-0072, wrong-mode reinforcement; C-0075, reward-evaluation artifacts.
- Question: On fresh tool-free Qwen3 MathConstruct trajectories, does shortness contain correctness information beyond completion state, or does its apparent alignment reflect completion composition, harmful abbreviation, or inadequate reward information?
- Scope limitation: The screen does not test actual parameter-update transfer or falsify C-0103, the existing Qwen3-8B negative-transfer hypothesis.

## Hypotheses under test & predictions

Let Y be offline specification-valid correctness, K fully charged thousands of tokens, R the frozen shortness score, and Z the joint termination, submission, and failure state.

Define C = E_x Cov(Y,R|x), W = E_x,Z Cov(Y,R|x,Z), and B = C-W.

| Hypothesis | Predicted outcome if true | Outcome challenging the prediction |
|---|---|---|
| Completion composition explains alignment. | W=0 while B can explain positive C. | A resolved nonzero W rejects the pure composition account. |
| Residual correctness alignment exists. | W is positive at the preregistered meaningful scale. | A sufficiently precise nonpositive W challenges positive residual alignment. |
| Accuracy-neutral reweighting remains possible. | W meets the frozen equivalence criterion and the token derivative is negative. | Resolved harmful alignment challenges this local reweighting interpretation. |
| Harmful abbreviation dominates. | W<0 despite a negative token derivative. | A resolved positive W challenges the harmful-alignment prediction. |
| Reward information is insufficient. | Correctness variation or comparable completion strata provide insufficient precision. | Adequately precise residual discrimination contradicts insufficiency for this endpoint and population. |

```predictions
setting: no_check_generation
model_scope: Qwen3-4B_pending_explicit_ledger_reconciliation
primary_quantity: "W = E_x,Z Cov(Y,R | x,Z)"
quantitative_predictions:
  - hypothesis: completion_composition
    prediction: "W = 0"
  - hypothesis: residual_correctness_alignment
    prediction: "W > 0 at the prespecified meaningful-effect scale"
  - hypothesis: harmful_abbreviation
    prediction: "W < 0 at the prespecified meaningful-effect scale"
  - hypothesis: neutral_reweighting
    prediction: "W lies within the prespecified equivalence band and K_prime < 0"
identities:
  - "C = W + B"
  - "A_prime(0) = C for a fixed reward under exponential trajectory reweighting"
  - "U_prime(0) = 100*C - 0.5*K_prime(0)"
meaningful_effect_W: null
equivalence_margin_W: null
measured_s_D: null
admitted_problem_count: null
computed_MDE: null
admission_rule: "No substantive run while required fields remain null or computed MDE exceeds the justified plausible effect."
claim_promotion: false
```

## Design

- Manipulated variable: Offline diagnostic reward definition and idealized reweighting; model weights remain frozen.
- Controlled variables: Checkpoint and tokenizer revisions, prompt template, tool-free thinking mode, decoding settings, token cap, parser, answer normalization, failure-state mapping, and cost accounting.
- Strongest simple baseline: The measured unchanged target model under the same generation conditions.
- Diagnostic controls: Finish-before-cap-only reward, within-problem reward permutations, and majority-derived reward alignment using the same trajectories.
- Model / data: Qwen3-4B is the current primary target. The 64-problem initial screen and the larger panel drawn from the historical 276-problem population remain alternative allocations until power and cost resolve the choice. Qwen3-8B is a separately reported capability reference if admitted.
- Seeds: Eight fresh rollout seeds per admitted problem. Retain exact seed identifiers and session provenance. Rollout seeds are not independent training replications.
- Generation cap: The proposed 16k-token cap must be expressed as an exact token count in the frozen configuration.
- Family protection: Freeze training, diagnostic, and untouched confirmation families before generation. Diagnostic families cannot later be called untouched confirmation families.

### Required admission artifacts

1. A manifest containing problem IDs, family IDs, validation evidence, split membership, and deterministic selection and weighting rules.
2. Exact checkpoint, tokenizer, prompt, decoding, parser, answer-normalization, and termination-state configurations.
3. Executable definitions of the shortness and termination-controlled scores, including orientation, normalization, ties, singleton strata, invalid outputs, and group-reference semantics.
4. A completed 10-row instrumentation dry run with intended-workload throughput and complete token reconciliation.
5. Endpoint-specific power using independent calibration evidence: problem-level s_D, independent problem count, meaningful alternative, equivalence margin, and MDE approximately 2.80*s_D/sqrt(n).
6. A cost projection covering calibration, generation, failed jobs, retries, logging, and evaluation within the selected hard ceiling.
7. A reviewed execution entry point and job-provenance configuration.

A 10-row instrumentation dry run alone does not certify covariance power. If suitable calibration evidence is absent, stop at admission and redesign the calibration stage; do not treat the substantive screen as an already-powered experiment.

### Known-answer / sanity tests

- Synthetic termination-only trajectories must recover zero within-state covariance and the analytically specified between-state covariance.
- A second synthetic fixture must recover planted positive within-state association; permutation must remove alignment in expectation.
- Reference constructions and seeded invalid constructions test the offline grader against their known expected outcomes.
- Audit accepted, rejected, and unparsed model outputs. A proposed audit sample is 40 outputs: 15 accepted, 15 rejected, and 10 unparsed, with unavailable strata documented.
- Reconcile server token accounting with tokenizer counts and the declared special-token convention.
- Synthetic checks establish pipeline behavior, not fresh-model capability.

## Metrics

- Primary: Within-state covariance W, subject to completion of its effect threshold and power gate.
- Secondary: Total covariance C, between-state covariance B, accuracy, all-correct/all-wrong/mixed-problem fractions, completion and submission rates, and failure-kind distributions.
- Additional diagnostic: Problem-weighted shorter-is-correct rate among finished correctness-discordant pairs, with explicit ties and eligibility.
- Majority comparison: Reward–correctness alignment and shortness–modal-membership association; do not compute correctness-discordance within identical deterministic answer classes.
- Cost: Input and output tokens, U = 100*accuracy - 0.5*ktok, active-parameter tokens, GPU time, and latency.
- Uncertainty: Preserve all rollouts from each problem together during resampling. Add family-level uncertainty for any family-generalization statement.
- Interpretation: Reweighted estimates describe hypothetical trajectory distributions, not deployed or trained policy performance.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Admission artifacts or power are missing. | The substantive experiment is not admitted. | None. | S2 or revised S1 design. |
| Instrumentation, validation, or execution fails. | The experiment is infeasible as run. | None. | Repair the instrument before interpretation. |
| Positive W is resolved at the registered scale. | Residual alignment merits an actual-update diagnostic; trainability remains unknown. | None at pilot tier. | S2 interpretation, then scoped update design. |
| Equivalence near zero and favorable token reweighting are resolved. | Neutral compression remains plausible; correctness-alignment evidence is weakened. | None at pilot tier. | S2 interpretation. |
| Negative W is resolved. | The screened shortness score is adversely aligned on the evaluated population. | None at pilot tier. | S2 redesign. |
| Intervals are broad or strata cannot identify the endpoint. | The result is imprecise or the endpoint is unidentifiable at this design. | None. | Redesign before training. |
| Grading or accounting corrections remove the signal. | The apparent result is attributable to the evaluation instrument. | None. | Repair and reassess. |

## Budget

- Max GPU-hours: The smaller-screen proposal has a hard total ceiling of 4 GPU-hours. The larger two-model alternative has a provisional 4–5 GPU-hour estimate and requires separate admission; it is not an automatic expansion.
- Max wall-clock: Unspecified in the candidates; freeze before admission using measured throughput and the execution configuration.
- Charge every attempted job and generation stage. No per-arm reinterpretation of a total ceiling is permitted.

## Pseudocode

```text
Claude prepares the manifest, frozen configuration, and implementation.
Claude runs known-answer tests and the 10-row instrumentation dry run.
Claude supplies independent endpoint-variance calibration and computes power.
Codex reviews retained artifacts without producing new labels or measurements.

If scope, validation, configuration, power, or cost admission fails:
    retain the failure reason and stop before substantive generation.

Otherwise:
    lock the completed preregistration
    generate fresh trajectories with full provenance and cost accounting
    evaluate correctness offline without feeding verdicts into generation
    compute registered reward diagnostics and problem-clustered uncertainty
    report measured baseline accuracy, tokens, utility, and trace failures
    retain pilot results without promoting claim status
```
~~~

```concept
flowchart LR
  D["Frozen family manifest"] --> G["Fresh Qwen3 generation (changed)"]
  G --> T["Outputs and full traces"]
  T --> R["Frozen reward diagnostics"]
  T --> V["Offline validity audit"]
  R --> C["Within / between-state covariance"]
  V --> C
  T --> K["All-stage cost accounting"]
  C --> P["Power and interpretation"]
  K --> P
  P --> N["Later update diagnostic"]
```

## 6. Knowledge updates

Only explanatory notes are updated. No measurement was performed, no hypothesis is promoted, and the unresolved scope decision is not silently implemented. The existing research overview is not replaced at this S1 iteration. [OBS:knowledge/claims.jsonl] [INFER]

```claims-jsonl
{"op":"update","id":"C-0101","status":"open","notes":"Iteration 47 retained a fresh capability and reward screen before training, but the candidates do not supply a complete executable configuration or measured endpoint-specific power. The current Part B plan targets Qwen3-4B while this problem statement names Qwen3-8B; an explicit scope decision is required before attaching fresh results. The proposed tool-free screen is a new regime relative to historical tool-using MathConstruct trajectories. Pilot evidence must not promote claim status."}
{"op":"update","id":"C-0103","status":"hypothesized","notes":"Iteration 47 retained the actual-update test of training-family accuracy improvement accompanied by unseen-family accuracy loss and token reductions in both populations. Untrained reward covariance and family heterogeneity cannot test that prediction. Qwen3-4B measurements cannot falsify this Qwen3-8B hypothesis without an explicit scope revision. The proposed evaluation allocation has not demonstrated adequate power; no benchmark-wide impossibility of one-percentage-point noninferiority has been established."}
```

The following papers were fetched and their titles verified in this session. Their external findings do not establish fresh Qwen3 results for this project. [INFER]

```refs-jsonl
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2503.04697","title":"L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning"}
```

~~~brief
**What changed.** We retained a fresh reward screen before training, corrected three overstated conclusions, and identified the remaining scope and execution gaps.

**Question.** Does rewarding shorter MathConstruct answers provide correctness information beyond simply rewarding completion, and could subsequent training preserve accuracy on unseen families?

**Result.** Both models favor fresh, fully logged trajectories before reinforcement learning. A corrected forced-finalization probe and matched training updates remain useful follow-ups. The current plan targets Qwen3-4B, while C-0101 (label-free efficiency training) and C-0103 (harmful transfer to unseen families) still name Qwen3-8B.

**Why we think so.** The diagnostic equations are reasoning only. Historical shorter-answer discrimination motivates measurement but does not establish fresh-model reward alignment or training benefit. No experiment was run here.

**What would prove it wrong.** Precisely negative residual alignment would challenge the screened shortness reward. Actual training that improves accuracy and reduces tokens on both training and unseen families would contradict the appropriately scoped negative-transfer prediction.

**Disagreements.** The models differ on sample size, whether to include an 8B reference, training controls, and follow-up priority.

**Next.** Reconcile model scope, freeze the data and reward definitions, and have Claude complete instrumentation and power calibration. The smaller screen is provisionally estimated at 2–4 GPU-hours; its power is not established. We do not know yet whether it is worth running. The cheapest check is the shared dry run and calibration review before substantive generation.
~~~

## Independent next-stage vote

S2 can reconcile the model scope and evaluation population without spending GPU time or treating an incomplete preregistration as executable. [INFER]  
The reward screen remains the first experimental candidate once its admission gaps are resolved. [INFER]  
The supplied run information contains no T06 results or pending experiments that justify an S8 vote. [OBS:PROMPT.md]

```vote
next: S2
focus: [C-0101, C-0103]
reason: "Reconcile the Qwen3-4B training plan with C-0101 (label-free efficiency training) and C-0103 (unseen-family accuracy loss), and specify the evaluation population before admitting the fresh reward screen; capability, reward alignment, and training benefit remain unknown."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The fresh reward screen lacks a frozen executable reward definition, validated family manifest, and complete generation configuration."
  - "Endpoint-specific meaningful effects, equivalence margins, and measured fresh-model power are missing, so the substantive reward screen is not admitted."
  - "The current Qwen3-4B target does not match the Qwen3-8B scope of the existing problem and transfer hypothesis."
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