**The project has two credible recent leads, but it has not yet met the full objective.** RESTART improves fresh-seed Euler accuracy at moderate additional cost. GATE-NC improves the stored MathConstruct trade-off. Neither establishes accuracy non-inferiority with lower tokens against the strongest relevant baseline. Part B has a promising reward signal but no training result. Part P has useful formal-proof failure evidence, but no demonstrated improvement for hard natural-language proofs.

This assessment is independent of the other model’s review. I checked the requested records and searched primary research sources. Proposed effects and budgets below are predictions, not measurements; novelty remains unverified unless explicitly established.

**1. What the results actually support**

Accuracy changes below are percentage points; tokens are mean generated tokens per problem. Utility is \(U=100A-0.5K\), with \(K\) in thousands.

| Method and evidence | Measured comparison | Honest conclusion |
|---|---|---|
| **RESTART, fresh Euler**, E-0100 | ONE **50.7% / 10.53k** → RESTART **53.3% / 14.28k**. Paired accuracy gain **+2.65 [1.57, 3.82]**, cost **+3.75k [2.97, 4.58]** | A replicated accuracy gain, with point-estimate \(\Delta U\approx+0.78\). No utility CI was reported. Fresh seeds on the same 170 problems establish seed replication, not a new problem population. |
| **RESTART versus ASC-2**, E-0100 | ASC-2 **54.1% / 27.09k**. RESTART accuracy difference **−0.78 [−2.16, 0.69]**, tokens **−12.80k** | Strong efficiency candidate, but fails the registered 1-point non-inferiority test. **47% fewer tokens**, not 53%; 53% is the fraction remaining. PHP, PROV2 and full DeepConf were absent from this confirmation. |
| **GATE-NC / GATE-SHORT, MathConstruct**, E-0047, C-0058 | ONE **80.2% / 5.17k** → GATE **82.1% / 7.05k**. Accuracy **+1.87 [0.89, 2.94]**, tokens **+1.88k [1.21, 2.62]** | Supported, scoped improvement over ONE under its registered efficiency criterion; point-estimate \(\Delta U\approx+0.93\). Stored-data cross-fitting, not fresh confirmation. Bootstrap intervals did not refit the gate. |
| **GATE-NC versus ASC-2, MathConstruct**, E-0047 | ASC-2 **82.2% / 14.71k**; difference **−0.12 [−1.22, 0.96]**, tokens **−7.65k** | About **52% fewer tokens**, with unresolved accuracy difference. “Matches accuracy” is stronger than the evidence. |
| **RESTART, MathConstruct pilot**, P01 | ONE **80.2% / 5.17k** → **82.0% / 6.29k**. Accuracy **+1.78 [0.75, 2.95]**, tokens **+1.12k** | Possibly better than GATE-NC at this operating point. Pilot only; needs a direct prospective comparison. |
| **PROV2, historical Euler**, PREREG_DIFF PROV/PROV-CONF; baseline context C-0032 | Initial pooled accuracy **+4.22 [2.45, 6.08]**, utility **+1.93 [0.15, 3.81]** over ONE. Fresh seeds 4–5: accuracy **+3.24 [1.47, 5.29]**, utility **+0.88 [−0.85, 2.86]** | A material baseline that RESTART must beat. Accuracy improvement replicated; utility superiority did not. Historical provenance censoring prevents treating it as clean contemporary evidence. |
| **PHP, Euler baseline**, E-0001 | Paired base **51.8% / 9.99k** → **59.4% / 23.54k**; accuracy **+7.65 [3.53, 12.35]** | The important measured high-accuracy comparator. This is published baseline performance, not our method contribution. |
| **PHP, corrected OR**, E-0026, C-0031 | ONE **82.82% / 1.17k**; PHP **83.78% / 2.37k**; ASC-2 **83.78% / 2.54k**. PHP–ONE utility **+0.36 [−0.13, 1.32]** | Accuracy improves; utility superiority is unshown. Failed-and-resumed work was incompletely charged. |
| **Earlier aggregation recipes**, E-0001 and RECIPE3/EUL-AGG entries | Euler aggregation beat equal-compute plurality by **+4.71 [1.47, 8.53]** and **+3.82 [0.29, 7.65]** on two pools. RECIPE3 Euler: **57.1% / 25.8k**, versus PHP **59.4% / 23.5k** | Genuine improvements over weaker comparators, but no demonstrated advantage over PHP. Original OR recipe comparisons remain unvalidated after grading corrections. |

The historical PROV2 absolute rows illustrate why pooling different harnesses is unsafe: on its initial dev/fresh split, ONE was **50.8%/7.93k** and **28.0%/12.26k**, versus PROV2 **55.0%/11.60k** and **32.3%/18.98k**. These are not directly interchangeable with E-0100.

The authoritative recent evidence is in [PREREG_DIFF](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2821), [P01](~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md), and the [claim ledger](~/SJ/POSTECH/nlp/host/rloop/knowledge/claims.jsonl).

**What is missing from the frontier claim.** A method can improve accuracy while costing more and still extend a frontier. But “better than ONE” alone does not establish that: it must beat the envelope of competing methods, including randomized mixtures of cheap and expensive policies. Neither a positive utility point estimate nor a nonsignificant accuracy difference establishes maintained accuracy at lower cost.

**Part B:** P01’s MathConstruct shortness covariance is **0.0103 [0.0047, 0.0162]**, falling to **0.0054 [0.0007, 0.0101]** after termination adjustment. Euler and OR are approximately zero. This supports a small training experiment on MathConstruct—not an RL benefit, and not a transferable universal reward.

**Part P:** no hard-NL-proof frontier result exists. Relevant formal results are:

- E-0022/C-0022: FILL, WHOLE and SHOW each close **0/30** KIT-G statements.
- E-0024/C-0030: numeric hints and fresh whole-proof generation each close **0/57** G2 statements.
- E-0021/C-0021: six donor implications met a nominal screen, but only **1/51** obligations had a genuinely dependency-free useful donor.
- SPLICE closed **one of 14** open T2 statements; it used kernel checking and is now within the teammate’s algorithmic remit. It is not a no-check NL-proof result.

**Useful diagnostics versus diagnostic noise**

E-0040/C-0054 was useful because it yielded an executable policy: shorter attempts identify the correct member of MathConstruct discordant pairs at **0.661 [0.545, 0.770]**.

By contrast:

- **Oracle headroom is not a method.** E-0035/C-0042’s **+7.14/+2.85/+6.45 U** two-attempt hindsight gaps on Euler/OR/MathConstruct establish opportunity under recorded labels and costs.
- **A richer explanation is not necessarily a better intervention.** Shortcut modes, logger composition, route heterogeneity and finish-selection effects may all matter. Repeatedly expanding C-0053 into competing explanations has not yet improved answering.
- **Pooled prediction can reflect problem difficulty.** AUROC, provenance coverage and correlation are insufficient without within-problem policy gains.
- **Compliance is not correctness.** E-0045 returned no checker verdict on **58%** of cases and rejected **95%** of correct answers among explicit verdicts; repairing the interface would not establish mathematical discrimination.
- **Proof fragments are not proofs.** E-0023’s 29/40 standalone-false obligations include many downstream of earlier false claims. They are neither 29 independent errors nor 29 failed entailments from consistent contexts.

There is also a mathematical correction worth making immediately. With independent equal-accuracy attempts, correctness probability \(p\), and selector accuracy \(r\) conditional on exactly one being correct,

\[
A_{\mathrm{select}}=p^2+2p(1-p)r,
\]

so

\[
\Delta U=100p(1-p)(2r-1)-c.
\]

The **gain in accuracy** is \(p(1-p)(2r-1)\). Accordingly, the break-even rule is

\[
r>\tfrac12+\frac{c}{200p(1-p)}.
\]

C-0046’s displayed utility formula is consistent with this derivation, but the associated E-0040 prose’s **Euler numerical substitution is not**: with \(c=4.5\) and \(p=0.5\), the threshold is **0.59**, as recorded. The safer general expression is \(100P(\text{discordant})(r-\tfrac12)-c\), as in C-0087. **My intermediate suggestion that C-0046 was missing a factor of two was incorrect; the final algebra checks out.** The actual concern is applying its independence and symmetry assumptions to gated, heterogeneous pairs.

**2. Checked related research and the real gaps**

The following titles and arXiv IDs were verified. Reported external performance is evidence about those papers’ settings, not a result on our datasets.

**Part A: inference-time efficiency**

| Verified work | Implication for this project |
|---|---|
| [*Self-Consistency Improves Chain of Thought Reasoning in Language Models* — **2203.11171**](https://arxiv.org/abs/2203.11171) | Fixed-budget majority voting is mandatory. |
| [*Let’s Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs* — **2305.11860**](https://arxiv.org/abs/2305.11860) | Adaptive sample counts are established; our ASC-2 is not the entire published baseline. |
| [*Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning* — **2401.10480**](https://arxiv.org/abs/2401.10480) | Stopping after stable answer agreement is established. |
| [*s1: Simple test-time scaling* — **2501.19393**](https://arxiv.org/abs/2501.19393) | Budget-forcing provides a basic sequential-compute comparator. |
| [*Deep Think with Confidence* — **2508.15260**](https://arxiv.org/abs/2508.15260) | Measure online confidence pruning and aggregation, not merely a terminal CONF-TAIL selector. |
| [*Reliability-Aware Adaptive Self-Consistency for Efficient Sampling in LLM Reasoning* — **2601.02970**](https://arxiv.org/abs/2601.02970) | Confidence-informed stopping is already a direct competitor. |
| [*Adaptive Self-Consistency: From Black-Box Sampling to Distribution-Valued Feedback* — **2609.38931**](https://arxiv.org/abs/2609.38931) | Distribution-valued mode identification is established. Its strongest applicability is where answer-distribution observations are available; arbitrary construction outputs require care. |
| [*Progressive-Hint Prompting Improves Reasoning in Large Language Models* — **2304.09797**](https://arxiv.org/abs/2304.09797) | Answer-conditioned resampling must be measured early. |
| [*Recursive Self-Aggregation Unlocks Deep Thinking in Large Language Models* — **2509.26626**](https://arxiv.org/abs/2509.26626) | Aggregating independent attempts without an external verifier is established. |

**Already addressed:** adaptive sampling, confidence weighting, early termination, budget control, and answer-conditioned aggregation.

**Real gap:** deciding whether another trajectory is worth its cost when completion, confidence and agreement can all accompany wrong reasoning. RESTART’s observable process failure gives a particularly inexpensive starting point. It does not solve silent wrong answers.

The strongest practical baseline suite is **ONE at several caps, RESTART, PROV2, PHP, fixed self-consistency, published ASC/ESC, and online DeepConf**; add GATE-NC on MathConstruct and RSA at larger budgets. Select the strongest on development data, then freeze it. No paper is universally the strongest without measurement.

**Part B: efficient RL and unlabeled rewards**

| Verified work | Implication |
|---|---|
| [*L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning* — **2503.04697**](https://arxiv.org/abs/2503.04697) | Accuracy–length control through RL is established. |
| [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning* — **2504.21370**](https://arxiv.org/abs/2504.21370) | Shortest-correct-response length rewards are established. This uses correctness information; “without human intervention” does not mean label-free. |
| [*TTRL: Test-Time Reinforcement Learning* — **2504.16084**](https://arxiv.org/abs/2504.16084) | Majority-derived rewards on unlabeled inputs are established. |
| [*Right Question is Already Half the Answer: Fully Unsupervised LLM Reasoning Incentivization* — **2504.05812**](https://arxiv.org/abs/2504.05812) | EMPO already optimizes unsupervised semantic concentration. |
| [*Learning to Reason without External Rewards* — **2505.19590**](https://arxiv.org/abs/2505.19590) | Intuitor already uses intrinsic self-certainty rewards. |
| [*Tool Verification for Test-Time Reinforcement Learning* — **2603.02203**](https://arxiv.org/abs/2603.02203) | Wrong popular answers are an explicit known failure mode. Its tool-supported correction is outside the strict label-free/no-check reward setting. |

**Already addressed:** RL length penalties, budget-conditioned training, majority rewards, entropy rewards and confidence rewards.

**Real gap:** whether MathConstruct’s small residual shortness signal survives **on-policy distribution change and shared-parameter optimization**, improving accuracy or reducing tokens without collapsing into malformed or prematurely terminated answers.

Two distinctions matter:

1. No checker **at answer time** allows offline gold-supervised RLVR. Fully label-free training is a stronger, separate claim.
2. TTRL on evaluation prompts is transductive. Compare it separately from training on disjoint problems, and charge adaptation cost.

A crucial citation correction: **TTRL is 2504.16084; 2603.02203 is the tool-verification extension.**

**Part P: NL proof generation and evaluation**

- [*DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning* — **2511.22570**](https://arxiv.org/abs/2511.22570) explicitly trains proof verifiers and generators and studies self-verification, refinement and high-compute search. “Train a proof generator with an LLM grader” is not a new direction by itself.
- [*Winning Gold at IMO 2025 with a Model-Agnostic Verification-and-Refinement Pipeline* — **2507.15855**](https://arxiv.org/abs/2507.15855) establishes a direct self-verification/refinement baseline. The current title differs from the earlier “Gemini 2.5 Pro…” title.
- [*Reliable Fine-Grained Evaluation of Natural Language Math Proofs* — **2510.13888**](https://arxiv.org/abs/2510.13888) introduces **ProofBench** and **ProofGrader**, including reference solutions, marking schemes and fine-grained evaluation.
- [*Towards Robust Mathematical Reasoning* — **2511.01846**](https://arxiv.org/abs/2511.01846) introduces **IMO-ProofBench**, **IMO-GradingBench** and **ProofAutoGrader**.
- [*Can LLMs Reliably Grade Olympiad Proofs? A Study of Mathematical Verification with LLMs* — **2610.36767**](https://arxiv.org/abs/2610.36767) supplies expert-graded USAMO candidates, adversarial proofs through TROJAN, and **MABGrader**. This is especially relevant to grader exploitation.
- [*Learning to Reason Efficiently with A\* Post-Training* — **2605.24597**](https://arxiv.org/abs/2605.24597) studies correct, efficient proofs using search-derived supervision. It does not establish efficient hard olympiad NL proofs, but prevents claiming search-based efficiency supervision as novel.

**Already addressed:** strong NL proof generation, grader-supervised training, iterative self-verification and automated partial-credit evaluation.

**Real gap:** maintaining **whole-proof validity** while reducing total generation and revision tokens on hard, varied olympiad problems, with **no runtime grader** and evaluation robust to persuasive incomplete proofs.

The strongest baselines should include a capable proof model in one-shot mode, matched-cap generation, same-model self-refinement, RSA, and verifier-trained generation without deployment-time verification. External-grader best-of-\(N\) is a useful secondary comparator, not a standard-setting headline.

**3. Part P: a concrete direction**

I recommend **learning a budget-conditioned proof policy from offline counterfactual continuations**: spend training-time grading on determining whether to continue an argument, replace an earlier passage, or start again; deploy only the learned generator.

This builds on the first-error observation from E-0023 without reviving false-hole repair or conditional-fragment splicing. It does not assume an online model can identify its own first false step.

Let:

- \(x\): problem;
- \(s\): current proof draft and generation history;
- \(b\): remaining token budget;
- \(a\): continue, revise from a chosen boundary, restart, or submit;
- \(Y\): whether the submitted proof is complete and mathematically valid;
- \(K\): all generated tokens, including discarded drafts.

Optimize

\[
\min_\pi E_\pi[K]
\quad\text{subject to}\quad
P_\pi(Y=1)\ge A_{\mathrm{baseline}}-\epsilon.
\]

The corresponding finite-budget decision model is

\[
V_\lambda(s,b)=
\max_a E\!\left[
-\lambda\,\Delta K+
V_\lambda(s',b-\Delta K)
\mid s,a
\right],
\]

with terminal value \(V_\lambda(s_{\rm submitted},b)=P(Y=1\mid s)\).

**How this becomes an experiment rather than a restatement of RL:**

1. Generate draft proofs on training problems.
2. Offline graders identify complete validity and, where possible, the first unsupported claim in the **final written argument**.
3. At sampled boundaries, obtain matched continuations for retaining the prefix, replacing the suspect passage, and restarting.
4. Grade the resulting complete proofs. Estimate action values from these outcomes, rather than declaring a locally plausible lemma correct.
5. Train the actor on those counterfactual action advantages, conditioned on remaining budget. Remove graders and training critics at deployment.

Earlier false claims do not imply all subsequent reasoning is useless; an explicit revision can fix them. Consequently, train on final-proof outcomes, not an absorbing “one error means permanent failure” label.

The proposed contribution is **efficient credit assignment for revision decisions under a whole-proof accuracy constraint**. The Bellman formulation and offline actor training are established ideas. The specific novelty of this combination for hard NL proofs remains **unverified**.

**Offline measurement**

Use separate datasets for generator evaluation and grader validation:

| Purpose | Verified candidate |
|---|---|
| Primary proof-generation evaluation | **IMO-ProofBench**, including its advanced subset, from **2511.01846** |
| Grader calibration | **ProofBench**: 145 problems and 435 expert-rated generated solutions, from **2510.13888** |
| Independent grader validation | **IMO-GradingBench**, containing 1,000 human gradings, from **2511.01846** |
| Adversarial grading stress test | Expert-graded USAMO candidates and TROJAN-generated adversarial proofs, **2610.36767** |
| Additional generation population | Proof problems from [*OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems* — **2402.14008**](https://arxiv.org/abs/2402.14008), explicitly selecting proof tasks rather than the commonly used short-answer subset |

Freeze ProofGrader or ProofAutoGrader after validating it on human-rated data. Compare MABGrader on the same calibration panel. Paper existence and methodology are verified; deployment compatibility and local operating cost are not yet tested.

Report:

- **Primary:** complete-proof validity rate, with expert adjudication of a blinded audit sample.
- **Secondary:** 0–7 score, major-gap rate and total tokens.
- Grader false acceptance on incorrect proofs, especially confident near-proofs.
- Results by competition/topic and problem, not by treating multiple proofs of one problem as independent.
- A sensitivity analysis for grader error. If the claimed gain is smaller than plausible grading bias, call it unresolved.

References and marking schemes belong only to the offline evaluator. A higher partial-credit score is not automatically higher complete-proof accuracy.

**Minimal PoC**

- **Model:** Qwen3-8B LoRA for economical training; gpt-oss-120b as a measured capability reference. First establish that the training model produces enough valid proofs to learn from.
- **Population:** 64 development/training proof problems and 64 disjoint test problems, deduplicated across sources and split by source/topic where feasible.
- **Data:** four drafts per training problem; counterfactual branches at one sampled boundary on a bounded subset.
- **Controls:** untrained model; correct-proof SFT; whole-proof outcome RL with the same length constraint; the counterfactual method. At inference, compare fixed caps and one same-model refinement pass.
- **Budget:** cap initial generation at roughly **8 million tokens**, then **16 GPU-hours** for the first training screen; record offline judging separately. These are proposed limits, not throughput estimates.
- **Prediction:** at least **15% fewer deployment tokens** with no more than **2 points** observed loss in full-proof validity, and an advantage over ordinary outcome RL.
- **Kill:** no usable valid-proof pool; no action-value separation; savings come from omitted justification; or the effect disappears under independent/human grading. A 64-problem pilot cannot certify 2-point non-inferiority—only justify a powered confirmation.

All of this is **ours**. The teammate’s frozen-statement algorithms remain separate, as specified in [BOUNDARY.md](~/SJ/POSTECH/nlp/host/proof/BOUNDARY.md).

**4. Three highest-value Part A PoCs**

All three use development-only fitting, fresh problem-level evaluation where available, full token accounting and a shared baseline bank. GPU-hour figures are provisional caps; a short throughput measurement should determine attainable panel size.

| Priority | Model, method and prediction | Baselines | Cost and kill criterion |
|---|---|---|---|
| **A1. Confirm the completion-restart frontier** | **gpt-oss-120b**. Freeze E-0100’s Euler rule; prospectively test P01’s MathConstruct rule. Predict Euler’s **+2–3 points** over ONE replicates, and MathConstruct reaches roughly GATE-NC accuracy with fewer tokens. | ONE, ASC-2, PHP, PROV2, GATE-NC, online DeepConf; randomized policy mixtures at matched expected cost. | Reuse fresh rows when valid; **6–12 GPU-h** incremental cap. Kill the claimed frontier advantage if it disappears against the measured envelope or depends on submission/extraction defects. |
| **A2. Optimal stopping for the shorter-answer selector** | **gpt-oss-20b**, then 120b only if positive. On MathConstruct, after buying a second attempt, terminate it once its output length exceeds the first attempt’s length: it can no longer win a fixed shorter-answer selector. Preserve any separately defined failure fallback. Predict unchanged selection accuracy with lower tokens. | E-0047 GATE-SHORT, ALWAYS-SHORTER, RESTART, ONE, PHP and DeepConf. | Replay for exact savings, then **2–4 GPU-h** online validation. Kill if savings are negligible, fallback behavior changes the result, or total-token semantics prevent exact implementation. A component improvement alone is not a paper. |
| **A3. Cross-trace evidence for silent Euler failures** | **gpt-oss-120b**. Score each candidate answer under another attempt’s pre-answer prefix, correcting for the problem-only answer prior. Predict at least **+1 point at matched total cost** over the best measured selector; this is speculative. | Own-trace likelihood, CONF-TAIL, PROV2, DeepConf, PHP, RESTART and shuffled-prefix control. | **4–8 GPU-h** cap including fresh logs and scoring. Kill if held-out within-problem ranking fails, prior correction alone explains the gain, or scoring cost consumes the accuracy benefit. |

A2 is deliberately the cheapest operational extension of what already works. It follows from an exact decision condition rather than another threshold search. It only yields a scientific contribution if embedded in a policy that beats the broader frontier.

For A3, do not evaluate only oracle-selected discordant pairs and then imply deployment performance. Those pairs can diagnose discrimination; the policy must run on all eligible problems and pay for discovering disagreement.

**5. Three highest-value Part B PoCs**

Use **Qwen3-8B LoRA**, MathConstruct family-disjoint splits, and fresh on-policy traces. The stored gpt-oss reward signal does not automatically transfer to Qwen.

Shared controls: untrained model, gold-answer RLVR, RLVR with a ShorterBetter-style length reward, majority-reward RL, and raw-shortness RL. Add Intuitor/EMPO for confirmation of a winning internal-reward method. Match rollout tokens and optimizer effort, and report training cost separately from deployment cost.

**B1. Termination-controlled shortness RL — first priority.**

Within a problem, let \(S\) be shortness rank and \(Z\) termination state. Use

\[
R=S-E_{\pi_0}[S\mid x,Z],
\]

with an explicit constraint or penalty on changing termination-state frequencies, plus a KL bound.

Under a frozen-reward distributional tilt,

\[
\left.\frac{dE[Y]}{d\eta}\right|_{\eta=0}
=\operatorname{Cov}(Y,R).
\]

This is a local distributional prediction, not a theorem about GRPO updates.

- **Prediction:** on the P01 reward scale, covariance \(0.0054\) and tilt \(\eta=0.5\) imply only about **+0.27 accuracy points**, not an automatic +2. The practical target is **10–20% fewer tokens with stable accuracy**.
- **Cost:** fresh reward screen, then up to **12 GPU-h** for a small update experiment.
- **Kill:** fresh residual covariance is nonpositive; termination becomes pathological; or reward increases without a favorable accuracy–tokens change.

**B2. Preserve the answer distribution while shortening its reasoning.**

Target

\[
q_\beta(a,z\mid x)=
\pi_0(a\mid x)
\frac{\pi_0(z\mid x,a)e^{-\beta L(z)}}
{Z_a(x,\beta)}.
\]

In this idealized distribution,

\[
q_\beta(a\mid x)=\pi_0(a\mid x),
\]

so answer-based accuracy is preserved exactly, while

\[
\frac{dE[L\mid x,a]}{d\beta}
=-\operatorname{Var}(L\mid x,a)\le0.
\]

Implement an approximate answer-marginal constraint during length-reward RL. Include malformed outputs as distinct outcomes; do not normalize them away.

- **Prediction:** **15% token reduction**, with substantially less answer-distribution drift than raw-shortness RL.
- **Baselines:** B1, raw-shortness RL, majority RL and gold length-reward RL.
- **Cost:** **12–16 GPU-h** cap.
- **Kill:** the finite-sample marginal constraint cannot be estimated, construction-answer classes are too sparse, or accuracy loss exceeds the measured marginal-drift explanation.

The exact guarantee belongs to the distributional model. A neural implementation must demonstrate that it approximates the constraint. This guarantee also **does not transfer to proofs**, where identical conclusions can have invalid derivations.

**B3. Test reward transfer through actual parameter updates before long RL.**

Compare shortness, termination-residual shortness and majority rewards under several small, KL-matched updates. For model parameters,

\[
\Delta A\approx
\eta\,\nabla_\theta A^\top d_R,
\]

where \(d_R\) is the actual reward-driven update. Positive per-problem covariance alone does not ensure this inner product is positive.

- **Prediction:** residual shortness yields a better accuracy–tokens movement than majority reward on MathConstruct; expect a small effect, not a large benchmark jump.
- **Baselines:** zero update, shuffled reward, raw shortness, TTRL-style reward, matched RLVR update.
- **Cost:** **8–12 GPU-h** cap across a few small updates; extend only the qualifying reward.
- **Kill:** no reproducible favorable movement across update seeds, or the effect vanishes after matching update KL and rollout cost.

This is a short training PoC, not another metadata census. It directly resolves C-0071/C-0074’s transfer uncertainty.

Defer collision-corrected majority RL until it beats these controls. A fitted posterior that the popular answer is correct introduces another identification problem; answer consensus alone cannot establish mathematical truth.

**6. Process changes that would produce results faster**

The largest identifiable waste is **review and diagnosis churn**, followed by late baseline measurement and repeated attempts to recover inadequate historical data. A precise wall-time ranking is unavailable because the ledgers are incomplete.

Evidence is unusually direct:

- E-0035 followed E-0030/32/34 and multiple pre-flights.
- E-0042 required four pre-flight rounds, then produced underpowered/imprecise endpoints and found grading defects.
- G-0012 records repeated Lean ladder registrations, instrument failures and **no target checked**.
- Iterations 21–35 repeatedly return to S1; iteration 26 discovered a filter using a finish label the logger never writes.
- [HISTORY.md](~/SJ/POSTECH/nlp/host/rloop/HISTORY.md) reports rejected syntheses applied anyway, diagnostics still “running,” substantial model usage, and zero ledger GPU usage despite separate generation results.
- The preregistration narrative explicitly admits PHP was measured too late and would have saved aggregation-design runs.

I recommend these changes:

1. **Make the unit of progress one executable frontier comparison.** Every pilot has a policy, exact population, strongest available comparator, token budget and decision. A diagnosis is admitted only if its result changes a named action.

2. **Time-box historical recovery.** One bounded check for missing lineage, tokens or outputs. If the needed evidence does not exist, narrow the claim or generate fresh data. Re-running old code cannot reconstruct historical execution.

3. **Keep pilot and confirmation requirements separate.** A pilot needs valid measurement and bounded cost, not power to distinguish every mechanism. Confirmation needs adequate power, independent evaluation and locked hypotheses. “Underpowered for a 1-point claim” must not become “forbidden to learn whether the effect is 10 points.”

4. **Pre-flight the actual program.** Run a tiny end-to-end panel before scientific review: schema, finish labels, parsing, retries, token totals and complete output. E-0045 and the finish-label failure were discoverable this way.

5. **Measure the obvious strong baseline first.** PHP for answer-conditioned resampling; DeepConf for confidence stopping; ShorterBetter/L1 for length RL; DeepSeekMath-V2-style training and self-refinement for proofs.

6. **Separate review findings by severity.** Leakage, wrong estimand, missing costs and invalid evaluation block execution. Mechanism ambiguity blocks the corresponding claim, not necessarily a bounded policy pilot. Give each review one actionable defect list.

7. **Stop applying rejected syntheses.** Preserve disputed statements as hypotheses. Machine-readable experiment status, claim status and the narrative must agree; an infeasible experiment cannot remain indefinitely “running.”

8. **Use one evidence manifest.** Record immutable model, prompt, dataset, parser, grader, decoding, lineage and cost hashes. Store raw completion state and complete tool outputs. Missing costs stay missing, never zero.

9. **Report the frontier before the story.** Every result begins with accuracy, tokens, paired uncertainty, matched-budget mixtures and the strongest comparator. Non-significance is not equivalence. Multiple seeds reduce sampling uncertainty but do not create new problem families.

10. **Reserve confirmation for actual winners.** First run A1/A2, B1/B3 and the Part P capability/evaluator screen. Broader causal explanations become worthwhile once a method changes the accuracy–tokens frontier.