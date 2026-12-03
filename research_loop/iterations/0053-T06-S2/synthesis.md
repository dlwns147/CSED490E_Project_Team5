I merged both candidates and their reviews, retaining six research questions while removing unsupported conclusions about power and infeasibility. E-0102 (the fresh Qwen3-4B capability and reward screen) has no usable results: the earlier execution bridge failed before experimentation, was repaired, and the experiment was requeued. [OBS:process/directives.md] The strongest scientific questions concern reward information, actual optimization, and transfer; their prevalence and practical value remain unknown. [INFER]

## 1. Convergent

### Scope and evidence status

Both candidates distinguish the intended **tool-free Qwen3-4B** work from C-0101 (label-free efficiency training on MathConstruct) and C-0103 (efficiency training harms unseen-family accuracy), whose statements still specify Qwen3-8B. Neither claim can be resolved or silently reinterpreted through a Qwen3-4B experiment. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

The retained E-0102 artifacts record zero jobs, no passed sanity test, and a failed audit after three rounds. These concern an empty execution, not measured model capability or a falsified scientific prediction; the latest project record explicitly reports repair and requeue. [OBS:experiment/audit.json.bridgebug] [OBS:experiment/exec_stdout.md.bridgebug] [OBS:process/directives.md]

All retained questions concern generation without answer-time checking or candidate judging. Correctness checks occur offline. Future comparisons must report accuracy, input/output tokens, and
\[
U=100\,\mathrm{acc}-0.5\,\mathrm{ktok},
\]
with every incurred stage charged. Active-parameter tokens mean the sum of active model parameters multiplied by input-plus-output tokens; training expenditure must also be reported separately with its amortization assumptions. [OBS:experiment/prereg.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

### Completion, shortness, and training value are different quantities

Both candidates retain the question of whether shorter answers carry correctness information after controlling for completion state. Let \(Y\) denote correctness, \(F\) normal termination with a parsable answer, \(S\in[0,1]\) shortness rank, \(R=FS\), and \(Z\) the recorded termination/submission/failure state. The relevant decomposition is
\[
C=\mathbb E_x\operatorname{Cov}(Y,R\mid x)=W+B,
\]
where
\[
W=\mathbb E_{x,Z}\operatorname{Cov}(Y,R\mid x,Z)
\]
is within-state association, and \(B\) is association between state-level means. This separates completion composition from residual association; it does not identify the causal effect of shortening. [INFER]

Because \(R=0\) when \(F=0\), nonfinished states contribute no within-state shortness covariance. E-0102 averages across **all problems**, retaining zero contributions, and separately reports how many problems contribute mixed outcomes. Its empirical eight-rollout statistic is not an unbiased estimate of unlimited-sampling covariance. [OBS:experiment/prereg.md]

Both candidates also distinguish trajectory reweighting from parameter updates. Positive reward–correctness covariance does not establish that reinforcement learning will improve accuracy, shorten outputs, or generalize across families. E-0102 contains no training and cannot decide those questions. [OBS:experiment/prereg.md] [INFER]

### Majority-reward alignment needs measurement

Both candidates question whether agreement supplies useful supervision for constructive answers, but they differ on whether the principal obstacle is canonicalization or genuine solution multiplicity. Their common surviving question is whether the **registered modal reward** aligns with correctness after parser and tie behavior are accounted for. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

The reward is defined even when every parsable answer differs: the registration selects a canonical class by lexicographic tie-break, so a selected singleton receives reward. Sparse collisions therefore raise an arbitrary-supervision concern, not an automatically undefined or all-zero reward. Repeated wrong answers can also create a strong mode. [OBS:experiment/prereg.md] [INFER]

## 2. Divergent

### A — Genuine construction multiplicity may defeat consensus

A identifies a potentially fundamental distinction between equivalent textual representations and genuinely different valid objects. B describes canonicalization as the main engineering issue, with a fundamental core conditional on constructions rarely colliding; this stronger interpretation is therefore **not a convergent conclusion**. [OBS:candidates/A.md] [OBS:candidates/B.md]

For answer probabilities \(q_a\), correctness \(y_a\), overall correctness \(p=\sum_aq_ay_a\), and a fixed population modal answer \(m\),
\[
\operatorname{Cov}(Y,\mathbf1\{a=m\})=q_m(y_m-p).
\]
A wrong modal construction has negative alignment when valid probability mass exists elsewhere. This identity establishes a possible mechanism, not its prevalence or the behavior of the registered finite-sample modal reward. [INFER]

[MathConstruct: Challenging LLM Reasoning with Constructive Proofs](https://arxiv.org/abs/2502.10197), arXiv:2502.10197, establishes the constructive-object setting. [FACT:arXiv:2502.10197] [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084), arXiv:2504.16084, already uses majority-derived rewards, while [Understanding and Mitigating Spurious Signal Amplification in Test-Time Reinforcement Learning for Math Reasoning](https://arxiv.org/abs/2604.21327), arXiv:2604.21327, studies noisy pseudo-label amplification. [FACT:arXiv:2504.16084] [FACT:arXiv:2604.21327] The potentially unresolved contribution is consequently **valid-construction multiplicity after separating parsing errors, weak capability, and finite-sample ties**, rather than the generic observation that majority rewards can be wrong. [INFER]

The concern weakens if canonicalization removes the apparent diversity and majority reward retains precise positive correctness alignment. Its cheapest check shares E-0102’s rollout panel, provided that panel passes its gates; no additional generation is needed only under that condition. [INFER]

### A — Capability floors, ceilings, and training-run variation matter

Within a problem and state,
\[
\operatorname{Cov}(Y,R\mid x,z)
=p_{xz}(1-p_{xz})
\left(\mathbb E[R\mid Y=1,x,z]-\mathbb E[R\mid Y=0,x,z]\right).
\]
Bounded-reward alignment vanishes at both correctness extremes. Under independent attempts, the probability of mixed correctness in eight attempts is \(1-p^8-(1-p)^8\); few mixed groups can therefore reflect a floor or a ceiling. [INFER]

[You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models](https://arxiv.org/abs/2511.04902), arXiv:2511.04902, already reports capability and difficulty dependence. The remaining local question is whether fresh constructive attempts contain useful shortness information **within comparable completion states**. [FACT:arXiv:2511.04902] [INFER]

A also preserves a reproducibility warning from RFT-R2, the historical corrected gold-reward training experiment on tool-using gpt-oss-20b. Two independent training chains were evaluated on the **same 126 held-out instances from 44 source problems**, with generation seeds 1–2. Both recorded **71.0% accuracy versus 73.8% for the unchanged model**, but token changes were **−2.90 thousand** and **+4.19 thousand per attempt**; utility differences were **−1.33 [−6.57, +4.01]** and **−4.87 [−11.89, +1.76]**. These stored results motivate replication; they do not establish Qwen3 behavior or independent population replication. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]

For a realized parameter update \(u\),
\[
\Delta A_q=\eta\nabla A_q^\top u+O(\eta^2),\qquad
\Delta K_q=\eta\nabla K_q^\top u+O(\eta^2).
\]
The negative-transfer question requires improved training-family accuracy, reduced accuracy on unseen families, and reduced tokens in both. These sign conditions remain an interpretation framework, not a complete quantitative experimental prediction: effect sizes, step size, and acceptable remainder still need specification. [OBS:knowledge/claims.jsonl] [INFER]

### B — Power targets may not answer the practical question

B’s surviving concern is the **decision relevance of the precision target**, not an established impossibility. E-0102 targets a covariance magnitude of **0.010**, whereas its registration attributes a historical residual covariance of **0.0054** to a different setup. B’s illustrative calculation requiring roughly **220 clusters** is conditional on reconstructed variance and transfer of that historical effect; it is not a fresh measurement. [OBS:experiment/prereg.md] [OBS:candidates/B.md] [INFER]

Likewise, B’s illustrative requirement of roughly **1,960 problem clusters** for a one-percentage-point detectable difference assumes a paired standard deviation of **0.15**. It does not prove that MathConstruct cannot support accuracy-preservation testing. A noninferiority analysis requires its own alternative, paired variance, evaluation units, and allocation; a two-sided minimum detectable effect alone is insufficient. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

The plan’s **observed accuracy loss of at most one percentage point** is a pilot screening target, not an already powered confirmation criterion. C-0103 does not fix that numerical margin. Moreover, equivalence within ±0.010 covariance units cannot be translated directly into accuracy preservation or utility gain. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [INFER]

### B — The small model’s cost advantage needs an explicit comparison

B’s conditional calculation is retained. The Part B plan assigns **4 billion active parameters** to Qwen3-4B, **5.1 billion** to gpt-oss-120b, and **3.6 billion** to gpt-oss-20b. The recorded gpt-oss-120b MathConstruct reference is **79.1% accuracy at 5.30 thousand tokens per problem**. Using those recorded inputs, B obtains approximately **27.0 billion-parameter·thousand-token units per problem**, corresponding to approximately **6.8 thousand Qwen3-4B tokens at equal cost**. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [OBS:process/directives.md] [OBS:candidates/B.md]

This is a conditional cost crossover, not a verified frontier threshold: the historical accounting is incomplete, the reference and fresh models use different generation settings, and the candidate does not supply the reference row’s exact seed manifest. Equal cost also does not imply equal accuracy. [OBS:reviews/review_of_B.md] [INFER]

B proposes plotting the Qwen3-4B point beside the larger-model references, with an **approximately 0.2 GPU-hour planning estimate** for the initial dry-run check and completion of its rollout groups. That estimate is unmeasured. A small dry run can establish instrumentation, throughput, and a preliminary point; a representative paired evaluation is needed for a population frontier claim. This last restriction is a **reviewer caution**, not an assertion that B claimed ten problems prove dominance or that training cannot close a gap. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [SPEC]

### B — Selection utility and training utility require separate interpretation

Buying a second attempt incurs inference cost that a trained single-attempt policy may avoid. Consequently, poor utility from shorter-attempt selection does not determine whether shortness is useful for training. [INFER]

Under the candidates’ frozen-reward exponential-reweighting model,
\[
U'(0)=100C-0.5K'(0),\qquad
K'(0)=\mathbb E_x\operatorname{Cov}(K,R\mid x),
\]
where \(K\) is charged cost in thousands of tokens. Within a fixed completion state, shortness rank has nonpositive covariance with generated length. Across states, \(R=FS\) is not globally monotone in length, so the total cost derivative need not be negative. [INFER]

Completion-related alignment can have practical value without demonstrating residual reasoning improvement. However, more completed answers can simply mean more parsable wrong answers, and a capped base model is a comparator whose equivalence to learned termination must be tested. [INFER]

[The Art of Efficient Reasoning: Data, Reward, and Optimization](https://arxiv.org/abs/2602.20945), arXiv:2602.20945, already distinguishes length adaptation from reasoning refinement and warns against treating shortness as correctness. [FACT:arXiv:2602.20945]

### B — Frozen diagnostics cannot attribute optimizer effects

B retains the need to distinguish correctness information from optimizer or prior effects through actual matched updates. Frozen reward permutations cannot test the behavior of parameter optimization. Finish-only, shuffled-reward, and gold-reward controls were already contemplated; the unresolved issue is their execution and interpretation. [OBS:reviews/review_of_B.md] [INFER]

[Spurious Rewards: Rethinking Training Signals in RLVR](https://arxiv.org/abs/2506.10947), arXiv:2506.10947, reports model-dependent gains from uninformative rewards and attributes them to clipping bias. [FACT:arXiv:2506.10947] [Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination](https://arxiv.org/abs/2507.10532), arXiv:2507.10532, reports that only accurate rewards yield steady improvement on its clean arithmetic population. These establish a boundary question across settings, not a resolved contradiction on Qwen3-4B MathConstruct. [FACT:arXiv:2507.10532] [INFER]

Related consensus limitations are already studied in [Hi-TTRL: Regulating Consensus with Hints for Test-Time Reinforcement Learning](https://arxiv.org/abs/2608.03545), arXiv:2608.03545; [Can Large Reasoning Models Self-Train?](https://arxiv.org/abs/2505.21444), arXiv:2505.21444; and [How Far Can Unsupervised RLVR Scale LLM Training?](https://arxiv.org/abs/2603.08660), arXiv:2603.08660. Their reported consensus sensitivity, prolonged-training collapse, and prior dependence motivate controls but do not establish failure of the present reward. [FACT:arXiv:2608.03545] [FACT:arXiv:2505.21444] [FACT:arXiv:2603.08660] [INFER]

## 3. Conflicts

These disagreements remain open; the merge does not choose an empirical answer by argument.

| Disagreement | Cheapest resolving action and cost |
|---|---|
| **A prioritizes construction diversity; B initially prioritizes power and frontier position.** The majority question also depends on observable correctness variation. | Use E-0102’s fresh capability and variance calibration, followed by modal occupancy and correctness alignment if gates pass. Shared estimate: **2–4 GPU-hours total**, hard ceiling **4 GPU-hours**, not separate allocations. [OBS:experiment/prereg.md] |
| **A treats 0.010 as an unresolved fresh-screen target; B argues the historical 0.0054 effect makes the screen inadequate.** | Review the scientific justification for the target at **0 GPU-hours**, then obtain fresh variance from the registered completed calibration groups. Compute \(\mathrm{MDE}\approx2.80s_D/\sqrt n\), with independent source-problem clusters; stop before the remaining panel if the gate fails. Calibration is inside the existing ceiling. [OBS:experiment/prereg.md] |
| **A emphasizes genuine valid-object multiplicity; B emphasizes canonicalization and sparse collisions.** | Claude audits canonicalization, distinct valid constructions, ties, and modal correctness on retained fresh outputs. No additional generation if the panel exists; review time is unestimated. Occupancy alone cannot decide alignment. [INFER] |
| **B’s precision argument questions one-point accuracy preservation; A retains a downstream transfer experiment.** | Specify the family-level target and paired noninferiority calculation before training. Design review costs **0 GPU-hours**; empirical calibration and actual-update costs remain unverified. More generation samples do not replace independent families or training runs. [INFER] |
| **B prioritizes the cost-normalized frontier; A does not make it a leading problem.** | Retain B’s frontier-plot check: place a fresh Qwen3-4B point beside explicitly qualified gpt-oss references, audit token conventions, then obtain matched comparisons where needed. B estimates **about 0.2 GPU-hours** for the initial check; that is unmeasured and overlaps calibration. [OBS:candidates/B.md] [SPEC] |
| **A emphasizes transfer and run variability; B emphasizes reward-specific versus optimizer-driven gains.** | A later matched-update diagnostic must measure training-family and unseen-family accuracy/tokens while retaining relevant controls. B estimates **3–6 GPU-hours per arm**; A cites **8–16 GPU-hours** for an update diagnostic. These are different, unverified planning estimates, not interchangeable approved budgets. [OBS:candidates/A.md] [OBS:candidates/B.md] [SPEC] |

## 4. Dropped

| Removed assertion or recommendation | Review reason and retained replacement |
|---|---|
| B’s “near-certain” screen inadequacy and population-wide impossibility of accuracy-preservation testing. | **Fatal inference flaw:** assumed variances and historical effects cannot establish fresh power or noninferiority impossibility. Retain conditional precision concerns. [OBS:reviews/review_of_B.md] |
| B’s definitive zero-GPU historical recomputation as a prerequisite for the registered endpoints. | **Fatal executability flaw:** E-0050 (the historical matching-metadata inventory) leaves failure categories, full costs, lineage, and configuration unresolved. Historical rows may support weaker descriptive analyses, not the registered fresh estimands. [OBS:reviews/review_of_B.md] |
| B’s undefined/all-zero modal reward and mixed-only covariance denominator. | The registered tie-break rewards a selected singleton, and zero-contribution problems remain in the mean. Retain tie-induced supervision and information limitations. [OBS:experiment/prereg.md] |
| B’s guaranteed negative total token derivative, automatic accuracy benefit from finishing, and assumed equivalence to a capped base model. | These conclusions do not follow for \(R=FS\). Retain the within-state result and empirical comparator questions. [OBS:reviews/review_of_B.md] |
| The stale diagnosis that E-0102’s missing repair-workspace directory establishes current design infeasibility. | The bridge defect was repaired and the experiment requeued; the empty execution establishes no scientific result. [OBS:process/directives.md] |
| A’s stronger ShorterBetter collapse/ablation claims and PaceReasoner limitation claims. | The reviews did not establish those specific passages. Retain only verified claims: [ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning](https://arxiv.org/abs/2504.21370), arXiv:2504.21370, uses a shortest-correct-response target; [PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning](https://arxiv.org/abs/2610.17900), arXiv:2610.17900, already reports label-free brevity learning and cross-dataset transfer. [FACT:arXiv:2504.21370] [FACT:arXiv:2610.17900] |
| B’s precise reduction range for *The Art of Efficient Reasoning*. | The review identified a version-dependent numerical mismatch. Retain the qualitative findings without that range. [OBS:reviews/review_of_B.md] |
| B’s Euler fallback decomposition as an established population mechanism. | E-0052 (the historical Euler selector-ceiling diagnostic) has unresolved evaluation, provenance, loader, and accounting audit issues. Retain it only as motivation. [OBS:reviews/review_of_B.md] |
| A’s sign expansion as a ready quantitative training prediction. | The expansion lacks the effect magnitude and remainder needed for a discriminating experiment. Retain the question for S3 hypothesis specification. [OBS:reviews/review_of_A.md] |

No scientific claim is killed or promoted, and no graveyard direction is revived. B’s conditional frontier calculation and proposed plot are retained rather than dropped. [OBS:knowledge/graveyard.jsonl] [INFER]

## 5. Ranked shortlist

| Rank | Retained problem | Reason, cheapest check, and disconfirming outcome |
|---|---|---|
| **1** | **Does completion-controlled shortness contain decision-relevant information?** | This determines whether the reward screen can inform training. Use the registered capability, covariance, and fresh-power calibration; **2–4 GPU-hours shared**. A precise residual association weakens completion-only explanations; inadequate variation or precision leaves the question unresolved. [INFER] |
| **2** | **Does valid-construction diversity undermine modal supervision?** | This is the most distinctive scientific question, conditional on capability. Use the same fresh panel plus parser/specification audit. Reliable positive modal alignment after canonicalization would weaken it. [INFER] |
| **3** | **Where does Qwen3-4B sit on the fully charged cost frontier?** | This establishes the practical gap training must close. Retain the preliminary **approximately 0.2 GPU-hour** check, then matched evaluation; a competitive measured point would weaken the concern. [SPEC] |
| **4** | **Do selection utility, completion alignment, and training utility diverge?** | The distinction prevents importing an inference-time verdict into training. Use fresh covariance and cost decomposition, sharing screen costs. Actual matched updates are still needed to establish deployed value. [INFER] |
| **5** | **Can efficiency gains survive optimization and transfer to unseen families?** | This directly addresses the project objective but requires successful training and endpoint-specific precision. A later update diagnostic has an unverified **8–16 GPU-hour** estimate; reliable unseen-family gains under successful training would contradict the negative-transfer prediction. [SPEC] |
| **6** | **Are gains reward-specific or driven by optimizer/prior effects?** | This is scientifically important but needs actual controls, estimated by B at **3–6 GPU-hours per arm**. Failure of shuffled controls to match a reproducible informative-reward gain would weaken the nonspecific explanation. [SPEC] |

The order separates immediate information value from novelty: capability and precision condition the interpretation of the more distinctive multiplicity question. The frontier check is retained because training must eventually beat measured alternatives. Transfer and optimizer attribution remain live but require costlier updates; their planning costs must not be double-counted or treated as measured throughput. [INFER]

## 6. Knowledge updates

The existing model scopes and claim statuses remain unchanged. These updates record interpretation limits rather than new empirical findings.

```claims-jsonl
{"op":"update","id":"C-0101","status":"open","notes":"Iteration 53 retains the Qwen3-8B problem statement while distinguishing the intended tool-free Qwen3-4B work. E-0102, the fresh capability and reward screen, was requeued after an execution-bridge failure and supplies no usable experimental result in this bundle. The retained questions concern completion-controlled reward information, modal-reward alignment under valid-construction diversity, fully charged cost-frontier position, and the distinction between frozen reward diagnostics and actual training benefit. Historical power calculations and active-parameter cost crossovers remain conditional; no claim is promoted."}
{"op":"update","id":"C-0103","status":"hypothesized","notes":"Iteration 53 retains the Qwen3-8B negative-transfer hypothesis without treating the Qwen3-4B reward screen as a test. A separately scoped actual-update experiment must establish training-family improvement, specify quantitative accuracy and token predictions and endpoint-specific precision, preserve untouched confirmation families, and distinguish unsuccessful optimization, imprecision, and variation across independent training runs. The Part B plan's observed one-percentage-point accuracy-loss target is a pilot criterion, not established noninferiority power or the hypothesis's fixed effect size."}
```

All following papers were fetched in this synthesis session and cited above.

```refs-jsonl
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2604.21327","title":"Understanding and Mitigating Spurious Signal Amplification in Test-Time Reinforcement Learning for Math Reasoning"}
{"id":"arXiv:2511.04902","title":"You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models"}
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2610.17900","title":"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning"}
{"id":"arXiv:2602.20945","title":"The Art of Efficient Reasoning: Data, Reward, and Optimization"}
{"id":"arXiv:2608.03545","title":"Hi-TTRL: Regulating Consensus with Hints for Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.21444","title":"Can Large Reasoning Models Self-Train?"}
{"id":"arXiv:2603.08660","title":"How Far Can Unsupervised RLVR Scale LLM Training?"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2507.10532","title":"Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination"}
```

~~~brief
**What changed.** We retained six research questions while withdrawing unsupported claims that the planned screen is necessarily underpowered or that accuracy preservation is impossible to test.

**Question.** Can label-free reinforcement learning make Qwen3-4B cheaper on constructive mathematics without sacrificing accuracy, and what must be measured before training?

**Result.** First establish capability, reward information, and cost. Then distinguish completion effects, valid-answer diversity, optimizer effects, and transfer to unseen families. E-0102 (the fresh capability and reward screen) has no usable result; its execution bridge was repaired and the experiment requeued.

**Why we think so.** The distinctions follow from mathematical reasoning, verified papers, and historical records. No fresh experiment establishes a training benefit. Historical training runs motivate caution because their token changes went in opposite directions.

**What would prove it wrong.** Reliable positive reward alignment, competitive fully charged costs, and reproducible accuracy-preserving shortening on unseen families would weaken the corresponding concerns.

**Disagreements.** One model prioritizes valid-construction diversity; the other prioritizes precision and cost. They also differ on how much answer normalization explains weak consensus.

**Next.** Develop quantitative Qwen3-4B hypotheses while the existing screen proceeds through its gates. We do not know fresh power or frontier position yet. The cheapest empirical check is the registered calibration, inside the screen’s estimated 2–4 GPU-hours and hard 4 GPU-hour ceiling; hypothesis work requires no GPU time.
~~~

Calibration is recorded as passed, and E-0102 is pending without usable results. [OBS:STATE.yaml]  
S3 can specify quantitative Qwen3-4B alternatives while the existing experiment proceeds, without duplicating its registration. [INFER]  
The discarded fatal arguments do not block hypothesis development; execution must still satisfy the registered gates. [INFER]

```vote
next: S3
focus: [C-0101, C-0103]
reason: "Develop separately scoped Qwen3-4B hypotheses for C-0101, label-free efficiency training, and the transfer question behind C-0103 while the requeued capability and reward screen supplies fresh evidence; retain the existing Qwen3-8B claim scopes."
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