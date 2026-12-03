I merged both candidates and their cross-reviews, checked the supplied experiment records, and fetched the cited papers. The surviving questions concern completion-controlled reward information, agreement between distinct valid constructions, and whether reward diagnostics predict actual training and transfer; none is established as a fresh Qwen3-4B failure. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] E-0102, the fresh Qwen3-4B capability and reward screen, has no usable result in this bundle: the earlier execution bridge failed before an experiment ran, and the project record says it was repaired and requeued. [OBS:experiment/exec_stdout.md.bridgebug] [OBS:experiment/audit.json.bridgebug] [OBS:process/directives.md]

## 1. Convergent

### Scope and evidence boundaries

Both candidates distinguish C-0101, the open problem of label-free efficiency training on MathConstruct, from C-0103, the hypothesis that efficiency training improves training families while harming unseen families. Both ledger statements still specify Qwen3-8B, whereas E-0102 specifies tool-free Qwen3-4B; the screen cannot silently resolve either 8B claim. [OBS:knowledge/claims.jsonl] [OBS:experiment/prereg.md]

The common setting is generation without answer-time checking or judging. Offline correctness evaluation is necessary to assess reward information, but it does not make a deployed policy a checking method. This synthesis proposes no solution method and reports no new measurements. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Completion-controlled shortness may have little correctness information

Both candidates retain the question of whether shortness distinguishes correctness among comparable completions, rather than merely separating completed answers from failed attempts. [OBS:candidates/A.md] [OBS:candidates/B.md]

For a problem \(x\), let \(Y\) indicate correctness, \(F\) indicate normal termination with a parsable answer, \(S\in[0,1]\) be the registered shortness rank, and \(R=FS\). Let \(Z\) record termination, submission, and failure state. The decomposition is

\[
C=\mathbb E_x\operatorname{Cov}(Y,R\mid x)=W+B,
\]

\[
W=\mathbb E_x\mathbb E_{Z\mid x}\operatorname{Cov}(Y,R\mid x,Z),
\quad
B=\mathbb E_x\operatorname{Cov}_{Z\mid x}
\bigl(\mathbb E[Y\mid x,Z],\mathbb E[R\mid x,Z]\bigr).
\]

Here \(W\) is within-state association and \(B\) is association arising from differences between states; neither identifies the causal effect of shortening. Since \(R=0\) when \(F=0\), non-finished states contribute zero within-state reward covariance. [OBS:experiment/prereg.md] [INFER]

For \(p_{xz}=P(Y=1\mid x,z)\),

\[
\operatorname{Cov}(Y,R\mid x,z)
=p_{xz}(1-p_{xz})
\left(\mathbb E[R\mid Y=1,x,z]-\mathbb E[R\mid Y=0,x,z]\right).
\]

Thus correctness information vanishes at both a capability floor and a ceiling. A lack of mixed outcomes does not distinguish those cases without inspecting accuracy. [INFER]

The closest work already establishes broad capability dependence: [*You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models*](https://arxiv.org/abs/2511.04902), arXiv:2511.04902, reports dependence on initial reasoning strength and training difficulty. The narrower unresolved question is completion-controlled information in fresh constructive attempts. [FACT:arXiv:2511.04902] [INFER]

**Cheapest check:** retain E-0102’s fresh calibration and registered summaries, subject to its gates. The maximum panel is 64 development problems with eight fresh generation seeds per problem; the planning estimate is 2–4 GPU-hours, with a hard ceiling of 4 GPU-hours. Those seeds are sampling repetitions, not independent training runs. [OBS:experiment/prereg.md]

### Agreement may reward the wrong construction

Both candidates identify a fundamental concern beneath answer normalization: different valid mathematical objects need not belong to the same canonical-answer class. Parser repairs can remove superficial disagreement, but cannot legitimately merge every distinct construction. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

[*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*](https://arxiv.org/abs/2502.10197), arXiv:2502.10197, establishes the constructive-object setting. [*TTRL: Test-Time Reinforcement Learning*](https://arxiv.org/abs/2504.16084), arXiv:2504.16084, establishes majority-derived rewards as an existing training approach. Neither establishes harmful majority rewards on the fresh Qwen3-4B panel. [FACT:arXiv:2502.10197] [FACT:arXiv:2504.16084] [INFER]

For canonical answer probabilities \(q_a\), deterministic offline correctness \(y_a\), total correct probability \(p=\sum_aq_ay_a\), and a fixed population modal answer \(m\),

\[
\operatorname{Cov}(Y,\mathbf1\{a=m\})=q_m(y_m-p).
\]

A wrong population mode therefore has negative alignment when some correct probability exists. This identity does not establish how frequently that configuration occurs, whether valid-construction diversity causes it, or how the registered sample-derived mode behaves. [INFER]

The registered reward remains defined when parsable answers are all distinct: its lexicographic tie-break selects a singleton class. The surviving problem is arbitrary or incorrect pseudo-label reinforcement, not necessarily an undefined or all-zero reward. Frequent collisions are also insufficient reassurance because the repeated answer may be wrong. [OBS:experiment/prereg.md] [OBS:reviews/review_of_B.md] [INFER]

**Cheapest check:** use E-0102’s answer-class occupancy, tie behavior, and majority-reward alignment summaries, with offline inspection separating genuinely different valid objects from parser defects. This shares the screen’s generation expense and requires no additional generation only if usable panel data are retained. Mechanistic analyses beyond the registration must be declared separately. [OBS:experiment/prereg.md] [OBS:reviews/review_of_A.md]

### Frozen reward information does not establish training or transfer

Both candidates retain a distinction between associations on frozen attempts and changes caused by optimizing shared model parameters. E-0102 contains no parameter update and cannot establish reproducible shortening, unseen-family transfer, or a trained model’s advantage over measured baselines. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment/prereg.md]

For a fixed realized update direction \(u\), step size \(\eta\), accuracy \(A_q\), and mean tokens \(K_q\) on population \(q\),

\[
\Delta A_q=\eta\nabla A_q^\top u+O(\eta^2),
\qquad
\Delta K_q=\eta\nabla K_q^\top u+O(\eta^2).
\]

Positive trajectory-level reward covariance does not determine these parameter-space signs. The negative-transfer hypothesis specifically requires training-family improvement; unsuccessful optimization does not test that sign reversal. The expansion is explanatory bookkeeping, not yet a quantitative training prediction. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md] [INFER]

[*PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning*](https://arxiv.org/abs/2610.17900), arXiv:2610.17900, already reports label-free brief-answer learning and cross-dataset transfer. The remaining target is family-disjoint constructive mathematics with the specified checkpoint and complete cost accounting, rather than label-free shortening in general. [FACT:arXiv:2610.17900] [INFER]

## 2. Divergent

### A — Capability floor versus ceiling

Under independent attempts with success probability \(p\), an eight-attempt panel contains both correct and incorrect outcomes with probability

\[
1-p^8-(1-p)^8.
\]

This explains why few mixed panels can arise from either low capability or near-perfect performance. It also makes the majority-reward question conditional on sufficient correctness variation. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

The registered \(W\) averages over all problems; constant-correctness problems contribute zero and remain in the denominator. The mixed-problem count is an information diagnostic, not a replacement for the independent-cluster count in a variance calculation already based on all problem contributions. [OBS:experiment/prereg.md] [OBS:reviews/review_of_B.md]

### A — Historical training variability warrants independent updates

Candidate A and its reviewer report that RFT-R2, corrected gold-reward reinforcement learning with tool-using gpt-oss-20b, produced opposite token directions in two independent training chains evaluated on the same 126 held-out instances from 44 source problems, using generation seeds 1–2. Both chains achieved 71.0% accuracy against 73.8% for the unchanged model; token changes were −2.90 thousand and +4.19 thousand tokens per attempt. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

The reported utility differences were −1.33, interval [−6.57, +4.01], and −4.87, interval [−11.89, +1.76], relative to the unchanged model. These are cross-reviewed historical reports, not newly audited results in this bundle. They motivate independent training replications but do not establish negative transfer, and their shared evaluation panel is not independent population replication. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

### B — Selection utility and training utility are different quantities

Buying an additional attempt incurs inference costs that a deployed trained policy might avoid. Therefore, a signal’s failure as an inference-time selector does not settle its usefulness as a training reward. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

For the candidates’ frozen-reward exponential-reweighting model,

\[
U'(0)=100C-0.5K'(0),
\qquad
K'(0)=\mathbb E_x\operatorname{Cov}(K,R\mid x),
\]

where \(K\) is measured in thousands of tokens. This is a hypothetical distributional derivative, not a measured trained-policy gain. [OBS:candidates/B.md] [INFER]

Within a fixed completion state, shortness rank has nonpositive covariance with generated length, potentially zero. Across states, multiplying by \(F\) removes the general sign guarantee: a short failed response can receive zero reward while a longer completed response receives positive reward. Completion-related alignment can be useful, but finishing more often need not improve accuracy. [OBS:reviews/review_of_B.md] [INFER]

A capped unchanged model and a finish-only reward remain useful previously contemplated controls; neither is assumed equivalent to learning to finish correctly. Historical rows cannot automatically supply the full-state, fully charged comparison because their metadata remain inadequate. [OBS:reviews/review_of_B.md]

### B — Precision and frontier questions survive as conditional concerns

The registered meaningful effect and equivalence half-width are 0.010 in bounded rank-reward covariance units. The preregistration quotes a historical residual of 0.0054 and historical planning minimum detectable effect of approximately 0.008, but explicitly denies that those values certify fresh-model power. Equivalence within ±0.010 cannot establish exact zero association or accuracy preservation after training. [OBS:experiment/prereg.md] [OBS:reviews/review_of_A.md] [INFER]

The separate one-percentage-point accuracy-preservation target needs its own noninferiority analysis. Neither an assumed variance nor a two-sided detection calculation establishes that every family-disjoint MathConstruct evaluation is impossible. Additional rollouts reduce generation noise but do not eliminate family dependence or training-run variability. [OBS:reviews/review_of_B.md] [INFER]

B also raises whether Qwen3-4B can reach a useful cost-normalized frontier. Active-parameter tokens means active model parameters multiplied by processed tokens, including input and output under a consistent accounting convention. Historical tool-using gpt-oss and fresh tool-free Qwen3 points are contextual comparisons until population, tooling, and costs are aligned. A ten-problem dry run can validate instrumentation and throughput, but cannot establish population-wide dominance or prove that training cannot create an advantage. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]

### B — Actual-update controls are necessary for mechanism attribution

Frozen reward permutations cannot identify optimizer clipping effects, prior amplification, or update variability. The surviving question is whether a gain depends on reward correctness information, beyond effects reproduced by finish-only, shuffled-reward, or other already contemplated controls. Such controls remain relevant even if frozen within-state covariance is near zero. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

The following papers were fetched in this session; their retained findings narrow novelty without settling the proposed Qwen3-4B experiment.

| Verified paper | Retained relevance |
|---|---|
| [*Understanding and Mitigating Spurious Signal Amplification in Test-Time Reinforcement Learning for Math Reasoning*](https://arxiv.org/abs/2604.21327), arXiv:2604.21327 | Reports amplification of noisy consensus signals through group-relative advantage estimation; “majority rewards can be wrong” is already addressed. [FACT:arXiv:2604.21327] |
| [*Hi-TTRL: Regulating Consensus with Hints for Test-Time Reinforcement Learning*](https://arxiv.org/abs/2608.03545), arXiv:2608.03545 | Reports sensitivity to consensus strength, supporting attention to occupancy and reward contrast. [FACT:arXiv:2608.03545] |
| [*Can Large Reasoning Models Self-Train?*](https://arxiv.org/abs/2505.21444), arXiv:2505.21444 | Reports eventual reward hacking and collapse under prolonged majority-based self-training. [FACT:arXiv:2505.21444] |
| [*How Far Can Unsupervised RLVR Scale LLM Training?*](https://arxiv.org/abs/2603.08660), arXiv:2603.08660 | Reports prior-dependent sharpening and collapse; applying its theory to this reward requires checking its assumptions. [FACT:arXiv:2603.08660] [INFER] |
| [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*](https://arxiv.org/abs/2504.21370), arXiv:2504.21370 | Defines its target using the shortest correct response and reports shortening with maintained accuracy; it does not establish the label-free constructive case. [FACT:arXiv:2504.21370] |
| [*The Art of Efficient Reasoning: Data, Reward, and Optimization*](https://arxiv.org/abs/2602.20945), arXiv:2602.20945 | Reports length adaptation followed by reasoning refinement and warns about insufficient positive rewards and the short-is-correct trap. [FACT:arXiv:2602.20945] |
| [*Spurious Rewards: Rethinking Training Signals in RLVR*](https://arxiv.org/abs/2506.10947), arXiv:2506.10947 | Reports model-dependent gains with spurious rewards and an optimizer clipping explanation. [FACT:arXiv:2506.10947] |
| [*Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination*](https://arxiv.org/abs/2507.10532), arXiv:2507.10532 | Reports that random or incorrect rewards do not provide steady gains on clean arithmetic; the different evaluation population makes this a boundary question rather than a direct contradiction. [FACT:arXiv:2507.10532] [INFER] |

## 3. Conflicts

The synthesis preserves the disagreements below rather than resolving empirical questions by argument.

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| **Can the registered screen answer a worthwhile question?** | A accepts the large-effect screen conditionally; B argues the historical smaller effect makes it uninformative. The reviews reject declaring fresh underpower from assumed variance, while retaining the concern that 0.010 lacks a decision-scale justification. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] | Review the effect target’s scientific meaning at 0 GPU-hours, then let Claude compute fresh calibration variance. Use \( \mathrm{MDE}\approx2.80s_D/\sqrt n \), with independent source-problem clusters, and retain the registered stop if MDE exceeds 0.010 or is unestimable. Calibration is included in the existing 4 GPU-hour ceiling. [OBS:experiment/prereg.md] |
| **Is a one-point preservation claim feasible?** | A leaves endpoint precision unresolved; B asserts a population-wide limitation. The review retains only a conditional precision warning and distinguishes pilot screening from confirmation. [OBS:reviews/review_of_B.md] | Specify the actual noninferiority estimand, margin, family dependence, and allocation before training. Design review costs 0 GPU-hours; decisive trained-versus-base variance requires later fresh updates and evaluation, whose cost is not yet verified. [INFER] |
| **Which problem deserves priority?** | A prioritizes valid-construction diversity; B prioritizes power and frontier screening. A’s reviewer makes the diversity question conditional on sufficient capability. [OBS:reviews/review_of_A.md] | Use the shared fresh capability, precision, and occupancy evidence before assigning empirical priority. No separate generation allocation is justified for occupancy if E-0102 produces usable data. [INFER] |
| **What is the cheapest actual-update comparison?** | A cites an 8–16 GPU-hour planning estimate for an update diagnostic; B estimates 3–6 GPU-hours per arm for a matched control comparison. These are unmeasured and not specified as identical workloads. [OBS:candidates/A.md] [OBS:candidates/B.md] | Reconcile arms, update counts, and evaluation workload at 0 GPU-hours, then replace estimates with Claude’s measured throughput before allocation. No training allocation is approved by this synthesis. [INFER] |

## 4. Dropped

| Removed assertion or recommendation | Review reason and retained correction |
|---|---|
| **B: E-0102 “cannot decide anything,” and MathConstruct fundamentally cannot resolve preservation.** | Fatal overstatement: historical effects and assumed variances do not establish those conclusions. Conditional precision concerns remain. [OBS:reviews/review_of_B.md] |
| **B: a definitive historical-data pass is a zero-GPU prerequisite.** | Fatal executability/evidence problem: E-0050, the historical metadata inventory, leaves failure-state, cost, lineage, and configuration limitations. Historical seed splitting cannot establish future trained-versus-base variance. [OBS:reviews/review_of_B.md] |
| **B: majority rewards are undefined or generally zero without collisions.** | The registered tie-break rewards a selected singleton. Retain the arbitrary-supervision and correctness-alignment questions. [OBS:experiment/prereg.md] |
| **B: \(W\) averages only mixed problems, total token covariance is mechanically negative, or finishing necessarily improves accuracy.** | Incorrect denominator and unjustified sign/causal assertions; retain the corrected distinctions above. [OBS:reviews/review_of_B.md] |
| **B: a tiny dry run establishes frontier dominance or shows training cannot matter.** | Population scope, tooling, and complete cost accounting are unresolved. The illustrative cost crossover and accuracy tolerance are not decision gates. [OBS:reviews/review_of_B.md] |
| **Both: the old blocked report establishes current experimental infeasibility.** | The record identifies a repaired bridge failure before execution. The old attempt supplied no scientific outcome; the requeued experiment remains pending in Run info. [OBS:process/directives.md] [OBS:experiment/audit.json.bridgebug] |
| **A: the gradient expansion is a sufficient quantitative transfer prediction.** | It does not fix a numerical accuracy effect, step size, or remainder bound. Keep the open transfer question, not an executable prediction. [OBS:reviews/review_of_A.md] |
| **A: detailed ShorterBetter collapse/ablation claims and PaceReasoner replication/adaptation-cost limitations.** | Those specific claims were not adequately verified in review or by the abstract fetches here. Retain only the verified statements above. [OBS:reviews/review_of_A.md] |
| **B: the historical Euler fallback decomposition is an audited population mechanism.** | E-0052, the stored Euler selector-ceiling diagnostic, has unresolved evaluation, provenance, loader, and accounting objections. Its decomposition remains motivation only. [OBS:reviews/review_of_B.md] |
| **Generic weak-model failure, shortening, or wrong-mode reinforcement as new discoveries.** | Existing literature and the ledger already cover these broad directions. Retain their narrower constructive-task boundaries. [OBS:knowledge/INDEX.md] [INFER] |

No ledger claim is killed, no graveyard entry is revived, and inference-time cascade work remains with the separate Part A thread. [OBS:knowledge/graveyard.jsonl] [OBS:candidates/B.md]

## 5. Ranked shortlist

This is an operational ordering by shared cost and dependencies; the candidates’ disagreement about scientific priority remains explicit.

1. **Completion-controlled information and interpretable precision.** Establish whether the fresh panel has capability and variance sufficient for the registered question before interpreting reward mechanisms; use the existing shared 2–4 GPU-hour screen. [OBS:experiment/prereg.md] [INFER]
2. **Valid-construction diversity and modal-reward alignment.** This is the most specific surviving scientific distinction, conditional on sufficient correctness variation; its registered occupancy summaries share the same generation cost. [OBS:reviews/review_of_A.md] [INFER]
3. **Selection, completion, and actual-update effects.** Separate these quantities before attributing a trained-policy improvement to correctness information in shortness; conceptual clarification costs 0 GPU-hours, while training controls require a separately bounded design. [OBS:reviews/review_of_B.md] [INFER]
4. **Reproducible transfer and accuracy preservation.** Preserve the family-disjoint target, but require numerical predictions, endpoint-specific precision, and independent training runs before confirmation. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md] [INFER]
5. **Cost-normalized competitiveness.** Retain the small-model frontier question, using matched measured baselines and complete accounting; the dry run supplies instrumentation evidence, not a dominance conclusion. [OBS:reviews/review_of_B.md] [INFER]

These questions share prerequisites, so separate rollout budgets or research-thread splits are not justified now. Future comparisons must report accuracy and input/output tokens alongside \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), active-parameter tokens, and training costs; reward-score reweighting must not be plotted as a measured deployed policy. [OBS:experiment/prereg.md] [INFER]

Interpretation must include offline specification/grader disagreement audits, token probabilities, termination, truncation, submission and failure states, and execution provenance. Infeasible execution, failed predictions, and imprecise estimates remain separate outcomes. [OBS:experiment/prereg.md]

## 6. Knowledge updates

C-0121 below records the narrower open question of constructive-answer diversity. It refines C-0076, the existing hypothesis of degenerate-answer reward exploitation, rather than asserting that exploitation occurred. C-0101 and C-0103 retain their existing scope and status. [OBS:knowledge/INDEX.md] [OBS:knowledge/claims.jsonl]

```claims-jsonl
{"op":"add","id":"C-0121","kind":"problem","title":"Constructive diversity and modal reward alignment","statement":"For fresh tool-free Qwen3-4B attempts on MathConstruct, it remains unknown whether probability spread across distinct valid constructions makes canonical modal-answer rewards negatively aligned with correctness after parser defects, completion states, and finite-sample ties are distinguished.","status":"open","evidence":[{"type":"citation","ref":"arXiv:2502.10197"},{"type":"citation","ref":"arXiv:2504.16084"},{"type":"log","ref":"experiment/prereg.md"}],"parents":["C-0101","C-0076"],"predictions":[],"falsified_by":"The harmful-alignment concern would be contradicted on the specified evaluation population by sufficiently precise positive modal-reward correctness covariance together with validated answer classes; sparse collisions or an interval crossing zero would leave the concern unresolved.","source":"both"}
{"op":"update","id":"C-0101","status":"open","notes":"Iteration 53 retains the Qwen3-8B problem statement while treating the fresh tool-free Qwen3-4B screen as separately scoped. The earlier E-0102 execution bridge failed before experimental work and the project record reports repair and requeue; the supplied bundle contains no usable fresh result. Completion-controlled alignment, valid-construction diversity, actual-update controls, and complete accuracy-cost comparisons remain unresolved. Historical power calculations are conditional planning information rather than fresh-screen certification."}
{"op":"update","id":"C-0103","status":"hypothesized","notes":"Iteration 53 retains the Qwen3-8B negative-transfer hypothesis without empirical promotion. E-0102 contains no training update and cannot test transfer. A later separately scoped experiment must specify quantitative accuracy and token predictions, an accuracy-preservation margin, family dependence, update magnitude, and endpoint-specific precision. Failure to improve training-family accuracy leaves the specified sign-reversal hypothesis untested, and independent generation seeds do not replace independent training runs."}
```

```refs-jsonl
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2511.04902","title":"You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models"}
{"id":"arXiv:2610.17900","title":"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning"}
{"id":"arXiv:2604.21327","title":"Understanding and Mitigating Spurious Signal Amplification in Test-Time Reinforcement Learning for Math Reasoning"}
{"id":"arXiv:2608.03545","title":"Hi-TTRL: Regulating Consensus with Hints for Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.21444","title":"Can Large Reasoning Models Self-Train?"}
{"id":"arXiv:2603.08660","title":"How Far Can Unsupervised RLVR Scale LLM Training?"}
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2602.20945","title":"The Art of Efficient Reasoning: Data, Reward, and Optimization"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2507.10532","title":"Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination"}
```

```matrix-csv
arXiv:2502.10197,"MathConstruct: Challenging LLM Reasoning with Constructive Proofs","Constructive mathematics evaluation","Offline verification of mathematical objects","Evaluates constructions rather than only fixed answers","Abstract fetched this session","Does not establish reward failure on Qwen3-4B","Motivates the valid-construction diversity question"
arXiv:2511.04902,"You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models","Label-free reinforcement learning across model strengths","Initial capability and training difficulty affect learning","Reports weak-model limitations","Abstract fetched this session","Does not measure completion-controlled shortness on our panel","Prior work for capability and information limits"
arXiv:2610.17900,"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning","Label-free brief-answer training","Consensus between long and short responses supplies supervision","Learns short responses and reports cross-dataset transfer","Abstract fetched this session","Family-disjoint MathConstruct transfer and our complete cost endpoint remain untested","Limits novelty of generic label-free shortening"
arXiv:2604.21327,"Understanding and Mitigating Spurious Signal Amplification in Test-Time Reinforcement Learning for Math Reasoning","Consensus-reward mathematical reasoning","Pseudo-label reliability varies with consistency","Group-relative advantage estimation can amplify noisy signals","Abstract fetched this session","Constructive-answer multiplicity is not established for our model","Prior work for modal-reward failure"
arXiv:2608.03545,"Hi-TTRL: Regulating Consensus with Hints for Test-Time Reinforcement Learning","Majority-reward test-time training","Consensus strength affects reliability and advantage contrast","Regulates consensus during sampling","Abstract fetched this session","Does not establish the behavior of our canonical construction classes","Motivates occupancy and tie diagnostics"
arXiv:2603.08660,"How Far Can Unsupervised RLVR Scale LLM Training?","Intrinsic reward training","Sharpening behavior depends on initial confidence-correctness alignment","Reports prior-dependent improvement and collapse","Abstract fetched this session","Application to termination-controlled shortness requires checking theoretical assumptions","Motivates separating reward information from prior effects"
arXiv:2602.20945,"The Art of Efficient Reasoning: Data, Reward, and Optimization","Efficient reasoning through reward shaping","Positive reward density and token budgets affect learning","Reports length adaptation followed by reasoning refinement","Abstract fetched this session","Does not resolve label-free constructive-family transfer","Prior work for completion and reasoning distinctions"
arXiv:2507.10532,"Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination","Reinforcement learning evaluated on clean arithmetic","Contamination can change apparent reward effectiveness","Reports steady improvement only with accurate rewards on clean arithmetic","Abstract fetched this session","Different population from MathConstruct and MATH-500","Boundary evidence motivating actual-update controls"
```

~~~brief
**What changed.** Broad concerns about label-free training became narrower questions about completion, valid-construction diversity, and actual training effects; no fresh model result was established.

**Question.** Can a shortness or agreement reward help Qwen3-4B solve constructive mathematics with fewer tokens while preserving accuracy?

**Result.** First determine whether comparable completed attempts contain useful correctness information. Then examine whether different valid constructions weaken majority-based rewards. C-0121 (constructive diversity and modal-reward alignment) records that narrower open question.

**Why we think so.** Verified papers establish capability dependence, consensus-reward failures, and existing label-free shortening methods. The project-specific conclusions remain reasoning and cross-reviewed historical evidence. E-0102 (the fresh Qwen3-4B capability and reward screen) previously failed before execution because of a repaired bridge defect and was requeued; this bundle contains no usable result.

**What would prove it wrong.** Precise positive reward alignment would weaken the proposed information failures. Reproducible shortening with preserved unseen-family accuracy would weaken the transfer concern.

**Disagreements.** The models differ on whether the screen’s effect threshold is informative enough and whether reward diversity or precision deserves first priority. Historical calculations do not settle fresh power.

**Next.** Develop quantitative competing hypotheses while the existing screen proceeds through its registered gates. Hypothesis work needs no GPU time; the screen’s planning estimate is 2–4 GPU-hours. We do not yet know whether actual training helps; the cheapest decisive follow-up is a bounded update comparison after capability and instrumentation pass.
~~~

The calibration flag is passed, and useful hypothesis work remains while E-0102 is pending. [OBS:STATE.yaml]  
S3 can turn the surviving questions into quantitative competing predictions without duplicating the running screen or introducing a solution prematurely. [INFER]  
The rejected power conclusions and historical-data prerequisites are removed; uncertainty about fresh precision remains a measurement question. [OBS:reviews/review_of_B.md]  
The questions share data and prerequisites, so no split is warranted now. [INFER]

```vote
next: S3
focus: [C-0101, C-0103, C-0121]
reason: "Develop quantitative hypotheses for C-0101 (label-free efficiency training), C-0103 (harmful unseen-family transfer), and C-0121 (constructive diversity and modal rewards), keeping Qwen3-4B separate from the existing Qwen3-8B claims while the fresh screen proceeds."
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