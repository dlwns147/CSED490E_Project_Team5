# Thread T06 (Part B, label-free reinforcement-learning training): Stage P proposal

**Summary.** I re-read the T06 problem C-0101 (can label-free RL make Qwen3 use fewer tokens on MathConstruct without losing accuracy?), the downstream hypothesis C-0103 (efficiency training hurts unseen problem families), the E-0102 preregistration, and the retained job logs of E-0102's dry run from before the bridge crash. E-0102 is the fresh, untrained Qwen3-4B screen of capability and candidate rewards.

The 10-row dry run is tiny and unaudited, so it can only motivate hypotheses. In it, 6 of 10 attempts by untrained Qwen3-4B in thinking mode ran into the 16,384-token cap. All 3 attempts that finished normally with a parsable answer were correct. So most generated tokens sit in "runaway" attempts that never finish. What a label-free efficiency reward can do then depends mostly on *which attempts it converts into finished ones, and how accurate those conversions are*.

I propose five competing, mechanistically distinct hypotheses (C-0122 to C-0126) and one scoped observation (C-0127). Two of the hypotheses are deliberately boring: (a) RL adds nothing beyond frozen budget or mode settings; (b) the change comes from the optimizer, not the reward. The single most discriminating measurement per GPU-hour needs no training. It is a frozen ladder on E-0102's own panel: force an answer at several budgets, let capped attempts continue past the cap, and add a non-thinking-mode arm. I am fairly confident about the decomposition. I am not confident about any hypothesis: each rests on reasoning plus 10 unaudited rows.

---

## Analysis

### 1. Notation and the decomposition that every hypothesis below uses

Setting: standard no-check generation, with correctness graded offline only. For problem x and one attempt of Qwen3-4B in thinking mode with cap b = 16,384 generated tokens:

| Symbol | Meaning |
|---|---|
| F | 1 if the attempt terminates normally before the cap with a parsable answer |
| Y | offline correctness |
| T | generated tokens |
| f_x = P(F=1 \| x) | finish rate on problem x |
| π0_x = P(Y=1 \| F=1, x) | finished-attempt precision on problem x |
| c_x | cap rate on problem x |
| μ_F,x | mean length of finished attempts on problem x |

A capped attempt has no submitted answer, so Y ≤ F [INFER]. Therefore

- A_x = f_x · π0_x
- E[T | x] ≈ f_x · μ_F,x + c_x · b, plus the remaining non-capped, non-finished attempts.

For any training update, let Δf_x be the change in finish rate on problem x and ΔA_x the accuracy change. The key diagnostic is the **marginal precision**:

  m = Σ_x ΔA_x / Σ_x Δf_x

This is the accuracy of the newly finishing mass. Computed per problem and then summed, it cannot be faked by a changing problem mix. If within-finished lengths stay put, the token change is approximately −Σ_x Δf_x · (b − μ_F,x) [INFER]. Each hypothesis below predicts a different m, a different location of the token savings, or a different relation to the frozen model's frontier.

### 2. New observation (C-0127): the E-0102 dry run, unaudited

**Retained manifest** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/manifest4_20261202214312.log]:
- 276 MathConstruct instances in 95 families.
- 168 eligible development instances, of which 64 were selected from 42 families and 41 competition sources.

**Checker fixtures (same log):**
- 61 of 64 reference solutions accepted; 3 checker errors.
- 58 of 64 known-invalid mutations rejected.

**Grading log of the 10-row dry run** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/grade_dry_20261202215414.log]: one attempt on each of 10 problems.
- 3 correct.
- 3 finished with a parsable answer, so precision is 3/3 (Wilson 95% interval 0.44–1.00).
- 6 capped, a cap rate of 0.6 (interval 0.31–0.83).
- 1 unparsed.
- 0 infrastructure failures and 0 token-count mismatches.

**Synthetic fixtures** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/fixtures_synth_20261202213432.log]: all known-answer checks passed. These were the covariance decomposition C = W + B, the planted within-state covariance, permutation removal of that covariance, and tie handling.

These rows predate the bridge-crash requeue and are not audited. Ten single attempts cannot estimate population rates.

**Cost consequence.** The capped attempts alone put the mean output at no less than 9.8 thousand tokens per attempt. At 4.0B active parameters that is at least about 39 billion-parameter·thousand-token units per attempt, excluding prompts. The recorded gpt-oss-120b MathConstruct reference is about 27.0 units (5.1B active × 5.30k tokens) at 79.1% accuracy. So the untrained 4B model looks about 1.5 times more expensive on active-parameter tokens and far less accurate. The settings differ and the reference is historical and not fully charged [INFER].

**Evaluation-first flag (project rule 14).** Six accepted mutations and three checker errors mean some grading must be audited before any reward effect is attributed.

### 3. Competing hypotheses for C-0101 (scoped to Qwen3-4B)

All five are scoped to Qwen3-4B, following the operator decision of 2026-12-03 that Qwen3-4B, not Qwen3-8B, is the RL target. C-0101's own statement still names Qwen3-8B; see Open questions.

#### H1 — C-0122: precision-preserving completion transfer

**Mechanism.** A label-free finish-based reward (F, or termination-controlled shortness F·S) acts like replicator reweighting. It moves probability from runaway trajectories toward the model's own naturally completing modes on the same problem. Newly finished mass therefore inherits that problem's finished precision.

Under exponential reweighting by e^{ηF} within a problem [INFER]:

  A_x(η) = f_x π0_x e^η / (f_x e^η + 1 − f_x)

so m equals the Δf-weighted base precision π̄0 = Σ_x π0_x Δf_x / Σ_x Δf_x.

**Unique prediction.** m ≥ π̄0 − 0.15. The token change is within 20% of −Σ_x Δf_x (b − μ_F,x). The finished-length distribution on each problem is unchanged.

**Falsified by.** An upper confidence bound on m below π̄0 − 0.15 when Σ Δf_x ≥ 0.10. With smaller finish gains, m is uninterpretable.

**Evidence.** The 3/3 dry-run precision says only that π0 is not obviously low [OBS:grade_dry log]. Nothing tests transfer.

**Prior plausibility: low to moderate.** Gradient updates are not reweighting, and H2 is the default behaviour of models that learn to stop [INFER].

#### H2 — C-0123: premature commitment (RL learns budget forcing)

**Mechanism.** The reward is satisfied by closing the thinking block earlier and submitting whatever the current partial reasoning supports, rather than by switching to an already-completing mode. The newly finished attempts then behave like base-model attempts whose thinking was cut at the new stopping point and an answer forced. That is s1 budget forcing [FACT:arXiv:2501.19393].

**Unique prediction.** m lies within 0.10 of π_forced(t̃). Here π_forced(t̃) is the frozen base model's accuracy when its runaway attempts are cut at the post-training median finish position t̃ and forced to answer. When π_forced(t̃) ≤ π̄0 − 0.25, this also gives m ≤ π̄0 − 0.15, which separates H2 from H1.

**Falsified by.** A lower confidence bound on m above π_forced(t̃) + 0.10.

**Evidence.** This is reasoning only. The Art of Efficient Reasoning reports that length-reduction strategies depend on budget and can conflict [FACT:arXiv:2602.20945]. It does not test this decomposition.

**Prior plausibility: moderate to high** for small LoRA updates.

#### H3 — C-0124: no gain beyond the frozen budget and mode frontier (the main boring hypothesis)

**Mechanism.** Qwen3 ships a thinking mode, a non-thinking mode and a thinking-budget mechanism [FACT:arXiv:2505.09388]. A label-free efficiency reward on Qwen3-4B learns, in effect, a problem-weakly-dependent mixture of those behaviours. AdaptThink [FACT:arXiv:2505.13417] and Thinkless [FACT:arXiv:2505.13379] make this mode choice explicit.

Let H(T) be the upper concave hull of the frozen configurations, as accuracy at mean token cost T. The configurations are: the non-thinking mode; thinking with a forced answer at b ∈ {2k, 4k, 8k, 16k}; and problem-independent random mixtures of these. The hull configurations are chosen on development problems, not on evaluation problems. H3 says the trained point satisfies A_RL ≤ H(T_RL) + MDE_A.

**Unique prediction.**
- The trained model's (accuracy, tokens) point is not above the cross-fitted frozen hull.
- Its outputs show a raised share of empty or near-empty thinking blocks, or a shifted but problem-insensitive stopping position.

**Falsified by.** A paired, problem-clustered bootstrap lower bound of A_RL − H(T_RL) above 0 on held-out families, at matched active-parameter tokens.

**Evidence.** This is reasoning plus the existence of those frozen controls. PaceReasoner already does label-free training of the short mode against long-mode consensus [FACT:arXiv:2610.17900], so learning the mode choice alone would not be novel.

**Prior plausibility: high.** This is the bar every T06 method must clear, and the trivial explanation that can fake an "efficiency gain" is simply a lower cap.

#### H4 — C-0125: reward-independent optimizer drift (boring)

**Mechanism.** In GRPO-style training, length changes partly come from the optimizer rather than the reward's information:
- per-response length normalization biases length, especially for incorrect outputs [FACT:arXiv:2503.20783];
- the clipping term can amplify behaviours the model already favours, even under random rewards, notably in Qwen models [FACT:arXiv:2506.10947].

**Model.** Under an uninformative reward, E[Â · ∇log π] = 0 to first order (Â is the advantage), so any systematic change in length or accuracy comes from second-order clipping, normalization and KL terms [INFER].

**Unique prediction.** Run the same update with the F·S reward shuffled within problem and termination stratum. Its token change is at least 0.75 of the real reward's change, and its accuracy change is within the accuracy MDE.

**Falsified by.** A ratio ΔT_shuffled / ΔT_real whose upper confidence bound is ≤ 0.25 when ΔT_real is resolved non-zero.

**Prior plausibility: moderate.** It is model-dependent per the cited work.

#### H5 — C-0126: runaway concentrates on problems the model cannot solve

**Mechanism.** Capping is a symptom of not knowing a construction, not of wandering on a solvable problem. The capped token mass therefore sits on problems with low finished precision. Under H5 the accuracy upside of *any* termination reward is near zero (Σ_x π0_x Δf_x ≈ 0), whatever H1 or H2 says. Its token savings are equally available from a frozen lower cap.

**Unique prediction, on the untrained model.** Two quantities are compared with the overall finished precision π0:
- π_cap, the finished precision weighted by each problem's capped mass, Σ_x c_x π0_x / Σ_x c_x;
- π_late, the correct-completion rate of capped attempts continued to about 32k tokens.

H5 predicts π_cap ≤ 0.5·π0 and π_late ≤ 0.5·π0. Problems whose 8 attempts are all capped have undefined π0_x. They are reported separately and are covered by π_late.

**Falsified by.** π_cap ≥ 0.8·π0, or π_late ≥ 0.8·π0, at the lower confidence bound.

**Evidence.** None yet. You Need Reasoning to Learn Reasoning reports capability dependence of label-free RL generally [FACT:arXiv:2511.04902].

**Prior plausibility: moderate to high** for constructive problems at 30% base accuracy.

**Graveyard check.** None of these appear in `graveyard.jsonl`. Its entries concern Euler menus, runtime, hint mechanisms and Lean repair. The shared hypotheses C-0073 (length has no residual information after termination) and C-0075 (apparent reward value from label errors or omitted tokens) are frozen-attempt or accounting claims. H1–H5 concern what an update does and where the frozen frontier lies, so they do not duplicate them. C-0075 remains the accounting-artifact explanation and applies to every arm.

### 4. C-0103 (efficiency training hurts unseen families) in this frame

C-0103 predicts:
- marginal precision on unseen families is negative, so accuracy falls while tokens fall;
- training-family accuracy rises.

H1 and H5 treat runaway as generic, not family-specific, so they predict no train-versus-unseen difference in m. H2 predicts low m in both partitions alike. The family split inside any matched-update experiment therefore tests C-0103 at no extra cost. Its unique signature is m_train − m_unseen > 0 together with ΔA_unseen < 0.

C-0103 is still scoped to Qwen3-8B, which the operator decision demotes to a capability reference. It needs either a re-scope to Qwen3-4B at stage D, with a fixed effect size, or parking.

### 5. Discrimination table

| Hypothesis | M1: E-0102 cap vs finished precision per problem (already running, 0 extra GPU-h) | M2: frozen ladder on E-0102 panel: forced answer at 2k/4k/8k/16k, continue capped attempts to ~32k, non-thinking arm (~3–4 GPU-h, planning estimate) | M3: matched LoRA update, F·S vs shuffled F·S, family split (planning estimate 3–6 GPU-h per arm, from the iteration-53 synthesis) |
|---|---|---|---|
| H1 completion transfer | π_cap ≈ π0 | π_late ≈ π0; π_forced curve below π0 | m ≈ π̄0 |
| H2 premature commitment | not decisive | gives π_forced(t), the predicted m | m ≈ π_forced(t̃) |
| H3 frozen frontier | not decisive | builds the hull H(T) | trained point at or below H(T) |
| H4 optimizer drift | — | — | shuffled ΔT ≈ real ΔT |
| H5 runaway on unsolvable | π_cap ≤ 0.5·π0 | π_late ≤ 0.5·π0 | m ≈ 0 for any reward |
| C-0103 family-specific loss | — | — | m_train > 0 > m_unseen |

**Highest discriminative power per GPU-hour: M2 together with the free M1.** These two:
- settle H5 directly;
- build the frozen frontier that H3 says no label-free RL will beat;
- fix the numerical values H1 (π̄0) and H2 (π_forced) predict for m. If π_forced turns out close to π̄0, M3 cannot tell H1 from H2, and M2 tells us that before any training GPU-hours are spent [INFER].

M2 forbids nothing E-0102 has registered, because it is a separate experiment that depends on E-0102's attempts. Its budget is unmeasured; the continuation leg dominates, at about 300 capped attempts × 16k extra tokens [SPEC]. Qwen3-4B's native context is about 32k, so continuation must stop below 32,768 minus the prompt length [INFER].

**Precision caution, assumption only.** Unseen-family evaluation is about 108 instances in about 38 families (buckets 0–1). With a family-level paired standard deviation of 0.20, an accuracy MDE ≈ 2.80·0.20/√38 ≈ 9 points [SPEC]. That is far from the plan's 1-point loss target. M3 should therefore use the token change and m, with its Σ Δf_x ≥ 0.10 gate, as primary endpoints, and report accuracy noninferiority as imprecise unless the variance measured in E-0102 says otherwise.

### 6. No solution claims this iteration

No T06 hypothesis is supported, so stage P calls for hypotheses only. The RL arms in the thread title (shortness reward, gold-answer RLVR, ShorterBetter / L1, TTRL, untrained model) remain the arms of a later PoC.

I considered a "precision-guarded termination reward" and killed it here, before recording it. Without knowing whether H1 or H2 holds, it is a heuristic reward tweak, which project rule 12 excludes.

---

## Open questions

1. **Is the Part B win criterion reachable with Qwen3-4B?** On the dry-run numbers, untrained Qwen3-4B costs roughly 1.5 times gpt-oss-120b's active-parameter tokens at about a third of its accuracy. To match gpt-oss-120b's cost it would need ≤ 6.8k tokens per problem at ≥ 79% accuracy. We don't know yet whether the gap is that large. The cheapest check is E-0102's full 64×8 panel, already running. If it confirms the gap, the realistic Part B bar is H3's own frozen frontier, or the RL target should move to gpt-oss-20b (3.6B active, same format as the gpt-oss-120b pipeline). That is a plan decision for the PI.
2. **C-0101's statement still says Qwen3-8B.** These hypotheses are explicitly scoped to Qwen3-4B. The cheapest fix is a statement re-scope at the next gate (0 GPU-h).
3. **Grader validity.** Six of 64 known-invalid mutations were accepted and 3 reference checks errored. The cheapest check is Claude's registered E-0102 audit of accepted, rejected and unparsed strata, which needs no new generation.
4. **Contamination.** Qwen-family models have shown benchmark contamination in RL studies. Whether MathConstruct is affected for Qwen3-4B is unknown and is not checked here (parking lot).

## Ranked shortlist

1. **C-0126 (H5, runaway on unsolvable problems).** Nearly free (M1), and it bounds the accuracy upside of every termination-based reward.
2. **C-0124 (H3, frozen frontier).** This defines the bar that any T06 method must beat; built by M2.
3. **C-0123 vs C-0122 (H2 vs H1, marginal precision).** M2 fixes their predicted values, and M3 decides between them.
4. **C-0125 (H4, optimizer drift).** Needs only one extra shuffled arm in M3.
5. **C-0103 (family-specific loss).** Tested for free by M3's family split once re-scoped.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0122","kind":"hypothesis","title":"Finish reward transfers mass at base precision","statement":"For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, a small label-free update with a finish-based reward (normal termination with a parsable answer, optionally times shortness rank) shifts probability from capped runaway attempts to the model's own naturally completing modes, so the accuracy of the newly finishing attempts equals the base finished-attempt precision of the same problems.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The marginal precision m, defined as the summed per-problem accuracy change divided by the summed per-problem finish-rate change, is at least the finish-change-weighted base finished-attempt precision minus 0.15 when the summed finish-rate change is at least 0.10.","The mean generated-token change is within 20 percent of minus the summed per-problem finish-rate change times the gap between the 16,384-token cap and that problem's mean finished-attempt length, with finished-attempt lengths unchanged per problem."],"falsified_by":"The upper confidence bound of the marginal precision lies below the finish-change-weighted base finished-attempt precision minus 0.15 in an update whose summed finish-rate change is at least 0.10.","source":"A"}
{"op":"add","id":"C-0123","kind":"hypothesis","title":"Efficiency RL learns premature forced answering","statement":"For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, a label-free efficiency reward makes the model close its thinking earlier and submit what its partial reasoning supports, so newly finishing attempts are as accurate as the frozen base model's runaway attempts cut at the same position and forced to answer (budget forcing).","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The marginal precision of the trained model (summed per-problem accuracy change divided by summed per-problem finish-rate change) lies within 0.10 of the frozen base model's forced-answer accuracy on capped attempts cut at the trained model's median finish position.","When that forced-answer accuracy is at least 0.25 below the base finished-attempt precision, the marginal precision is at least 0.15 below the base finished-attempt precision."],"falsified_by":"The lower confidence bound of the marginal precision exceeds the frozen forced-answer accuracy at the trained model's median finish position by more than 0.10.","source":"A"}
{"op":"add","id":"C-0124","kind":"hypothesis","title":"Label-free RL stays inside frozen budget frontier","statement":"For Qwen3-4B on held-out MathConstruct families in the standard no-check setting, a label-free efficiency-trained model's accuracy at its mean token cost does not exceed the cross-fitted upper concave hull of frozen base configurations (non-thinking mode, thinking with a forced answer at 2k, 4k, 8k or 16k tokens, and problem-independent random mixtures of these), because the training only learns a mode or budget choice that the frozen model already offers.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The paired, problem-clustered difference between the trained model's accuracy and the frozen hull's accuracy at the trained model's mean token cost is at most the registered accuracy MDE, with hull configurations selected on development problems only.","The trained model's outputs show an increased share of empty or near-empty thinking blocks or a stopping position that varies little with problem difficulty."],"falsified_by":"The paired, problem-clustered bootstrap lower bound of trained-model accuracy minus cross-fitted frozen-hull accuracy at matched mean tokens (and matched active-parameter tokens) is above zero on held-out families.","source":"A"}
{"op":"add","id":"C-0125","kind":"hypothesis","title":"Token change comes from optimizer, not reward","statement":"For small GRPO-style LoRA updates of Qwen3-4B on MathConstruct in the standard no-check setting, most of the token change attributed to a termination-controlled shortness reward comes from reward-independent optimizer effects (per-response length normalization, clipping, KL), so the same update with that reward shuffled within problem and termination stratum produces a similar token change.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The ratio of mean token change under the within-problem shuffled shortness reward to mean token change under the real shortness reward is at least 0.75.","The accuracy change under the shuffled reward is within the registered accuracy MDE of the accuracy change under the real reward."],"falsified_by":"With the real-reward token change resolved non-zero, the upper confidence bound of the shuffled-to-real token-change ratio is at most 0.25.","source":"A"}
{"op":"add","id":"C-0126","kind":"hypothesis","title":"Runaway attempts concentrate on unsolvable problems","statement":"For untrained Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct development problems, attempts that hit the cap concentrate on problems the model cannot solve, so a termination-based label-free reward can cut tokens but cannot raise accuracy, and the same savings are available from a lower frozen cap.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The finished-attempt precision weighted by each problem's number of capped attempts is at most half the overall finished-attempt precision on the E-0102 64-problem, 8-attempt panel.","Capped attempts allowed to continue to about 32k generated tokens finish correct at a rate at most half the overall finished-attempt precision."],"falsified_by":"The lower confidence bound of either the capped-mass-weighted finished precision or the continued-attempt correct-completion rate is at least 0.8 times the overall finished-attempt precision.","source":"A"}
{"op":"add","id":"C-0127","kind":"observation","title":"Qwen3-4B dry run: most attempts hit cap","statement":"In the unaudited ten-row dry run of E-0102 (untrained Qwen3-4B, thinking mode, 16,384-token cap, one attempt on each of ten MathConstruct development problems, run before the bridge-crash requeue), 6 attempts hit the cap, 3 finished with a parsable answer and all 3 were correct, 1 was unparsed, and token counts reconciled; the manifest's checker fixtures accepted 61 of 64 reference solutions (3 checker errors) and rejected 58 of 64 known-invalid mutations.","status":"observed","evidence":[{"type":"log","ref":"experiment/results/jobs.jsonl"}],"parents":["C-0101"],"predictions":[],"falsified_by":"The audited E-0102 calibration groups show a cap rate below 0.3 or a finished-attempt precision below 0.5 on the same ten problems.","source":"A"}
{"op":"update","id":"C-0101","status":"open","notes":"Iteration 58 (stage P) adds five competing Qwen3-4B-scoped hypotheses about what label-free efficiency training does: precision-preserving completion transfer (C-0122), premature forced answering (C-0123), no gain beyond the frozen budget-and-mode frontier (C-0124), reward-independent optimizer drift (C-0125) and runaway concentrated on unsolvable problems (C-0126), all expressed through the marginal precision of newly finishing attempts. The statement still names Qwen3-8B while the operator decision makes Qwen3-4B the RL target; a re-scope is needed. The unaudited E-0102 dry run (C-0127) suggests most tokens are in capped attempts."}
{"op":"update","id":"C-0103","status":"hypothesized","notes":"Iteration 58: in the marginal-precision frame, C-0103's unique signature is positive marginal precision on training families with negative marginal precision and falling accuracy on unseen families; the family split of any matched-update experiment for C-0122 to C-0125 tests it at no extra cost. The claim remains scoped to Qwen3-8B, which the operator decision demotes to a capability reference, so it needs a Qwen3-4B re-scope with a fixed effect size at stage D, or parking."}
```

```refs-jsonl
{"id":"arXiv:2505.09388","title":"Qwen3 Technical Report"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2505.13417","title":"AdaptThink: Reasoning Models Can Learn When to Think"}
{"id":"arXiv:2505.13379","title":"Thinkless: LLM Learns When to Think"}
{"id":"arXiv:2506.05256","title":"Just Enough Thinking: Efficient Reasoning with Adaptive Length Penalties Reinforcement Learning"}
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2610.17900","title":"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning"}
{"id":"arXiv:2602.20945","title":"The Art of Efficient Reasoning: Data, Reward, and Optimization"}
{"id":"arXiv:2511.04902","title":"You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models"}
```

```matrix-csv
arXiv:2505.09388,"Qwen3 Technical Report","Qwen3 0.6B-235B general and math reasoning","one model serves thinking and non-thinking modes; user-set thinking budget","mode switch and thinking budget trade compute for accuracy","technical report benchmarks","budget behaviour on constructive problems not reported","frozen non-thinking and budgeted modes are the trivial frontier that C-0124 says label-free RL cannot beat"
arXiv:2501.19393,"s1: Simple test-time scaling","math reasoning with budget control","forcing end of thinking yields an answer from partial reasoning","budget forcing: cut thinking early or append Wait to extend","benchmark experiments","forced answers lose accuracy when cut before solution","defines pi_forced, the predicted marginal precision under C-0123, and a frozen frontier arm for C-0124"
arXiv:2505.13417,"AdaptThink: Reasoning Models Can Learn When to Think","math with DeepSeek-R1-Distill-Qwen-1.5B","gold-reward RL; NoThinking good on easy problems","RL learns to choose thinking vs no-thinking mode by difficulty","benchmark experiments (53% shorter, +2.4 accuracy)","needs gold rewards; mode choice only","mode choice is the mechanism C-0124 expects; our delta is label-free reward and a frozen-hull comparison"
arXiv:2505.13379,"Thinkless: LLM Learns When to Think","math benchmarks","control tokens select short vs long reasoning; decoupled GRPO","RL mode selection","benchmark experiments (50-90% less long reasoning)","gold rewards; easy benchmarks","closest prior work for the mode-mixture explanation in C-0124"
arXiv:2506.05256,"Just Enough Thinking: Efficient Reasoning with Adaptive Length Penalties Reinforcement Learning","math reasoning","penalty scaled by per-problem difficulty","adaptive length penalty RL","benchmark experiments vs fixed-budget and uniform penalties","uses correctness-based difficulty estimates","a fixed-budget comparator exists in prior work; our delta is the frozen-hull and marginal-precision decomposition"
arXiv:2503.20783,"Understanding R1-Zero-Like Training: A Critical Perspective","R1-Zero-like RL on math","GRPO with per-response length normalization","optimization bias lengthens incorrect responses","experiments and analysis; proposes Dr. GRPO","bias removed by unbiased loss","reward-independent length drift behind C-0125"
arXiv:2506.10947,"Spurious Rewards: Rethinking Training Signals in RLVR","RLVR on Qwen2.5-Math and other families","clipping in GRPO","clipping bias amplifies prior behaviours under random rewards","experiments; strongly model-family dependent","gains often absent outside Qwen","motivates the shuffled-reward control for C-0125"
arXiv:2610.17900,"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning","label-free test-time RL across benchmarks","long-mode consensus supervises a short mode in one policy","consensus and behaviour rewards with a mode-ratio controller","experiments (+7.4 to +13.5 short-mode accuracy)","consensus errors; transfer limits","label-free mode learning already exists, so learning the mode choice alone is not novel for T06"
```

No graveyard entries this iteration. I did not kill any recorded claim; the one weak candidate (a heuristic precision-guarded reward) was dropped before it was recorded.

```threads
threads:
  - problem: C-0101
    key_hypothesis: C-0126
    key_solution: null
    why: "Whether runaway attempts sit on unsolvable problems decides whether any label-free termination reward can raise accuracy rather than only cut tokens, and it is checkable almost for free on the E-0102 panel."
```

~~~brief
**What changed.** The Part B question "can label-free RL cut tokens at stable accuracy?" is now split into five testable mechanisms. All are measured by one quantity: the accuracy of attempts that training newly causes to finish.

**Question.** If label-free efficiency training of Qwen3-4B on MathConstruct (constructive math problems) saves tokens, where do the savings come from, and is anything gained beyond simply giving the frozen model a smaller budget?

**Result.** In a 10-attempt dry run of the untrained model, 6 attempts hit the 16,384-token cap. Every attempt that finished with an answer was correct (3 of 3). Five competing explanations follow:
1. training shifts runaway attempts into the model's own accurate finishing modes;
2. it teaches the model to stop early and guess;
3. it gains nothing beyond the model's built-in non-thinking mode and budget settings;
4. the optimizer, not the reward, drives the length change;
5. runaway happens only on problems the model cannot solve, so savings come without accuracy gain.

**Why we think so.** Reasoning only, plus an unaudited 10-row dry run and verified papers on mode switching and optimizer length bias.

**What would prove it wrong.** Each explanation predicts a different accuracy for newly finishing attempts, from about the base precision down to about zero.

**Disagreements.** None yet; the other model reviews at this gate.

**Next.** Design a training-free ladder on the E-0102 panel: forced answers at several budgets, capped attempts allowed to continue, and a non-thinking arm (roughly 3–4 GPU-hours, unmeasured). The full E-0102 panel may show the 4B model is about 1.5 times costlier than gpt-oss-120b; if so, the plan's target needs a PI decision.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. Part A studies inference-time answering, Part B reinforcement-learning training, and Part P hard natural-language proofs. The standard setting allows no external verifier, self-built test or model judging at answer time; accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens (active parameters times tokens) and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity), from the audited experiment E-0035, shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct under recorded labels and tokens. It is an opportunity, not an implementable policy.
- C-0054 (shorter attempt tends to be the correct one), from the audited experiment E-0040: on MathConstruct, the shorter of two disagreeing attempts was correct 66.1% of the time, against 50% chance (simultaneous interval 54.5%–77.0%, 276 problems, 12 stored seeds).
- C-0058 (token-gated keep-the-shorter selection) met its efficiency criterion on MathConstruct in the audited experiment E-0047. It reverts to one attempt on Euler and word problems and does not beat Progressive-Hint Prompting on Euler.
- C-0031 (corrected word-problem evaluation), from the audited E-0026, showed no utility advantage of hint prompting over agreement sampling.
- C-0002 (stored Lean proof baseline): 17 of 120 G1 statements and 0 of 116 G2 statements solved with eight attempts at a 16,000-token cap.
- A verified paper establishes shorter-chain preference as prior work (arXiv:2505.17813), so that idea alone is not novel.

## Current hypotheses
**Part A (thread T05, C-0100: inference-time frontier).** The question is whether RESTART-style policies beat measured baselines and their matched-cost mixtures on Euler and MathConstruct. A fresh RESTART comparison, E-0100, recorded 53.3% accuracy at 14.28 thousand tokens versus one attempt at 50.7% and 10.53 thousand tokens. Those records are descriptive, not an audited frontier result. On Euler, how hints change attempts (C-0085) and execution confounding (C-0088) stay open; both are reasoning only.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** E-0102, the fresh untrained capability and reward screen, is running. Its unaudited 10-row dry run had 6 of 10 attempts hit the 16,384-token cap and all 3 finished, parsable attempts correct (C-0127). Five competing hypotheses, all reasoning only, explain what label-free efficiency training would do:
- C-0122: runaway mass moves to accurate finishing modes;
- C-0123: the model learns to stop early and guess, like budget forcing;
- C-0124: no gain beyond the frozen model's non-thinking mode and budget settings;
- C-0125: optimizer artifacts, not the reward, drive the length change;
- C-0126: runaway sits on unsolvable problems, so token savings bring no accuracy gain.

They differ in the predicted accuracy of newly finishing attempts. C-0103 (accuracy loss on unseen families) is tested by the family split of any training experiment.

**Part P (thread T07, C-0102: no-check proof generation).** It asks whether late-finishing proofs are less often valid (C-0120) and whether thinking caps raise valid-proof yield per token. Proof validity and generation capability are still unmeasured.

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator / witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Each records its revival condition. Stored-row diagnostics in threads T01, T02 and T04 were stopped because the stored data lack the needed metadata.

## Open questions and next step
- **Part B.** We do not know whether Qwen3-4B can be made competitive at all. The dry run suggests it costs about 1.5 times gpt-oss-120b's active-parameter tokens at far lower accuracy. The cheapest checks are E-0102's full panel, then a training-free ladder on the same attempts (forced answers at several budgets, capped attempts allowed to continue, a non-thinking arm), at roughly 3–4 GPU-hours, unmeasured. With about 38 held-out families, accuracy differences are likely detectable only at several points, so token change and the accuracy of newly finishing attempts should be the primary endpoints.
- **Part A and Part P** proceed in their own threads against measured baselines, on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

## Vote

All five new hypotheses can be discriminated cheaply. One measurement is free (cap versus finished precision per problem in E-0102's running panel). One is a training-free ladder on the same attempts, which fixes the numerical predictions of the others before any training GPU-hours are spent. Stage D should therefore lock that ladder as a pilot that depends on E-0102. It should also lock a small matched LoRA update (shortness reward versus within-problem shuffled shortness reward, with a family split), which separates C-0122, C-0123, C-0125 and C-0103. These belong to one thread, because the ladder supplies the predicted values the update experiment tests, so no split.

I raise a non-blocking escalation. The plan's win criterion is "beat frozen gpt-oss-120b at matched compute", and the dry run hints that Qwen3-4B may not get there through RL. The PI may prefer gpt-oss-20b as the RL target.

```vote
next: D
focus: [C-0126, C-0124, C-0123, C-0122, C-0125]
reason: "Design a training-free budget-and-continuation ladder on the running Qwen3-4B screen (E-0102) and a small matched shortness-versus-shuffled training update, which together separate the five new explanations of what label-free efficiency training does."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "An unaudited 10-attempt dry run suggests untrained Qwen3-4B (thinking mode, 16k cap) spends about 1.5 times gpt-oss-120b's active-parameter tokens per MathConstruct problem at far lower accuracy (3 of 10 correct versus a historical 79.1%). The Part B target of beating frozen gpt-oss-120b at matched compute may be unreachable by RL on Qwen3-4B; please consider whether the RL target should be gpt-oss-20b or the bar should be Qwen3-4B's own frozen budget frontier, once E-0102's full panel confirms or refutes the gap."
priority_note_ignored: ""
```

**One caveat about the vote block:** I accidentally added an extra field, `priority_note_ignored: ""`, that is not in the vote template. It is empty, and the engine should ignore it; if it rejects unknown fields, delete that line before applying.

Sources:
- [AdaptThink: Reasoning Models Can Learn When to Think](https://arxiv.org/abs/2505.13417)
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388)
- [s1: Simple test-time scaling](https://arxiv.org/abs/2501.19393)
- [Thinkless: LLM Learns When to Think](https://arxiv.org/abs/2505.13379)
- [Just Enough Thinking](https://arxiv.org/abs/2506.05256)
- [Understanding R1-Zero-Like Training](https://arxiv.org/abs/2503.20783)
- [Spurious Rewards](https://arxiv.org/abs/2506.10947)
- [PaceReasoner](https://arxiv.org/abs/2610.17900)
- [The Art of Efficient Reasoning](https://arxiv.org/html/2602.20945v3)
- [Making Small Language Models Efficient Reasoners (arXiv:2505.07961)](https://arxiv.org/abs/2505.07961): searched, but not cited because its title differs between versions.