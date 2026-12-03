# Thread T06 (Part B, label-free RL training): Stage P, final version after the gate review

**Summary.** I went through all six issues the reviewer raised against my Stage P draft for C-0101 (can label-free RL make Qwen3-4B use fewer tokens on MathConstruct without losing accuracy?). I also checked the retained E-0102 logs, the E-0102 preregistration and the graveyard. I accept five issues as stated. On the sixth (the dry-run observation and the escalation) I accept the fix and replace the escalation with a dated open question that has a concrete trigger. All of the reviewer's points held up when checked:
- the "marginal precision" ratio is not the precision of any identifiable group of attempts;
- the termination-stratified shuffle still carries a reward for finishing;
- the manifest log shows 19 diagnostic families and 19 untouched confirmation families, not about 38 pooled families.

The final version therefore makes these changes:
- the mechanism hypotheses are stated as separate changes in accuracy (ΔA), finish rate (Δf) and finished-attempt precision (Δπ);
- completion transfer (C-0124) is restricted to the finish-only reward, and a separate within-finished compression hypothesis (C-0126) covers the shortness-weighted reward;
- reward-independent drift (C-0128) is tested with an unstratified within-problem shuffle;
- C-0129 is narrowed to a frozen-policy continuation yield;
- the frozen frontier (C-0127) becomes a performance null with no mechanism attached.

My confidence in the decomposition is now high, because it is an algebraic identity. My confidence in every hypothesis is low: each rests on reasoning plus 10 unaudited dry-run rows.

```response
- issue: "The accuracy-to-finish-change ratio does not identify the correctness of newly finishing attempts, and finish-only reweighting predictions do not carry over to a shortness-weighted reward."
  decision: accept
  reason: "The identity ΔA_x = π0_x·Δf_x + f1_x·Δπ_x is exact, so the ratio mixes newly finishing mass with precision changes among existing finishers; and under exponential reweighting by F·S the finished precision moves at rate Cov(Y,S|F=1,x), so it is not preserved. The final version reports ΔA, Δf and Δπ separately, keeps the ratio only as a secondary statistic gated on a mean finish-rate change whose interval excludes zero, restricts C-0124 to the finish-only reward, and adds C-0126 (within-finished compression under F·S) with covariance-based local predictions."
- issue: "Shuffling rewards within termination strata keeps termination information and cannot identify reward-independent optimizer drift."
  decision: accept
  reason: "Stratum means survive that shuffle, so finishing is still rewarded at first order. C-0128 now uses complete reward values shuffled across all trajectories within each problem, which has zero expected first-order signal under group-normalized advantages. The within-stratum shuffle is kept as a separate control for residual shortness information, and both are framed as controls for trajectory–reward association, not as proof of a specific optimizer term."
- issue: "Low frozen continuation yield does not establish unsolvability or an accuracy ceiling for every termination-based reward."
  decision: accept
  reason: "A frozen-policy continuation yield cannot bound what parameter updates learn, and dropping all-capped problems discards exactly the hard population. C-0129 is narrowed to frozen-checkpoint correct-completion yield at a stated continuation budget, reported as completion probability and correctness given completion, with all-capped problems kept and bounded. The narrowed claim measures a yield directly and identifies no unreachable-mass component, so it does not revive graveyard entry G-0005 (zero-inflated failure model)."
- issue: "Beating a problem-independent frozen mixture does not identify improved reasoning, and the mechanisms can coexist."
  decision: accept
  reason: "C-0127 becomes a performance null over a registered frozen policy class. Mixture weights are frozen on development data, superiority is stated only relative to that class, and the mechanism clause and the empty-thinking prediction are removed. A development-trained generation-only router is added only if a later claim goes beyond adaptive budget allocation."
- issue: "The precision discussion pools diagnostic and untouched confirmation families, and alternative endpoints cannot establish accuracy preservation."
  decision: accept
  reason: "The manifest log confirms 19 families in bucket 0 (untouched confirmation, 55 instances) and 19 in bucket 1 (diagnostic, 53 instances). Bucket 0 stays untouched. C-0103 is restated as accuracy and token contrasts between fresh training-family problems and bucket 1. MDEs are computed at stage D from E-0102's measured clustering, and an unresolved accuracy margin is reported as imprecise, never as preserved."
- issue: "The dry-run observation has an invalid future-sample falsifier, and the historical cross-model comparison cannot support a target change."
  decision: accept
  reason: "C-0130 now cites the retained logs and can be revised only by record or grading corrections. The escalation and the target-change suggestion are withdrawn. The cross-model cost question remains an open question to be settled by a matched, fully charged comparison on the same problems, not by 10 rows set against a historical number."
```

---

## Analysis

### 1. Notation and the exact decomposition

The setting is standard no-check generation, with correctness graded offline only. Take one attempt of Qwen3-4B in thinking mode with a cap of b = 16,384 generated tokens, on problem x. Index 0 is the frozen policy and index 1 is the updated policy.

| Symbol | Meaning |
|---|---|
| F | 1 if the attempt terminates normally before the cap with a parsable answer |
| Y | offline correctness (Y ≤ F, because a capped attempt submits nothing) |
| S | shortness score of a finished attempt (for example its length rank inside the group) |
| f_x | P(F=1 \| x), the finish rate |
| π_x | P(Y=1 \| F=1, x), the finished-attempt precision |
| A_x | f_x·π_x, the accuracy |

**Exact identity** (the reviewer's correction, which I adopt):

  ΔA_x = π0_x·Δf_x + f1_x·Δπ_x

The second term is the change in precision among everything that finishes after the update. That includes attempts that already finished before. So the ratio R = ΣΔA_x / ΣΔf_x equals π̄0 + Σ f1_x Δπ_x / ΣΔf_x, where π̄0 is the Δf-weighted base precision. R can be negative or above 1, and it is **not** the accuracy of an identifiable group of "newly finishing attempts." [INFER]

**Primary endpoints are therefore reported separately**, all as problem-clustered paired differences:
- mean ΔA;
- mean Δf;
- the precision term D = mean_x f1_x·Δπ_x;
- mean token change ΔT.

R, now called the *accuracy-to-completion-change ratio*, is a secondary statistic. It is reported only when the interval for mean Δf excludes zero and mean Δf ≥ 0.10. That threshold is on the mean, so its meaning does not depend on sample size. [INFER]

### 2. Observation C-0130: the E-0102 dry run, unaudited

E-0102 is the fresh, untrained Qwen3-4B capability and reward screen. Its retained logs show:
- **Manifest** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/manifest4_20261202214312.log]:
  - 276 MathConstruct instances in 95 families, split into five hash buckets of 19 families each;
  - bucket 0 (untouched confirmation) has 55 instances and bucket 1 (diagnostic unseen families) has 53;
  - 168 development instances in buckets 2–4 are eligible, and 64 of them were selected from 42 families and 41 competition sources;
  - the checker accepted 61 of 64 reference solutions (3 checker errors) and rejected 58 of 64 known-invalid mutations.
- **Grading of the 10-row dry run** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/grade_dry_20261202215414.log]: one attempt on each of 10 problems. Results:
  - 3 correct;
  - 3 finished with a parsable answer;
  - 6 capped;
  - 1 unparsed;
  - 0 infrastructure failures, 0 token-count mismatches and 0 prompt mismatches.
- **Full calibration run.** Its log (gen_calib_20261202221325.log) is still empty, so the full 64×8 panel has produced no rows yet [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/gen_calib_20261202221325.log].

These rows predate the bridge-crash requeue and have not been audited. They are a descriptive record, not a capability estimate. Ten single attempts cannot estimate population rates. Project rule 14 (evaluation first) applies: the 6 accepted mutations and 3 checker errors must be resolved by Claude's registered E-0102 grader audit before any reward effect is attributed.

The draft's comparison with gpt-oss-120b (10 selected rows set against a historical 79.1% under different accounting) is withdrawn as evidence. It survives only as an open question (Open question 1 below).

### 3. Competing hypotheses for C-0101 (scoped to Qwen3-4B, per the operator decision of 2026-12-03)

#### H1 — C-0124: completion transfer under the finish-only reward

**Mechanism.** The reward is F alone. Under exponential reweighting π ∝ π0·e^{ηF} within a problem, the conditional distribution of finished trajectories is unchanged, so Δπ_x = 0 and ΔA_x = π0_x·Δf_x exactly. Probability mass moves from runaway attempts to the model's own completing modes [INFER]. A LoRA update is not literal reweighting. H1 claims it is close enough to it in this regime.

**Unique prediction.** At mean Δf ≥ 0.10 with an interval excluding 0:
- |D| ≤ 0.15·mean Δf, meaning the precision term is small compared with the completion gain;
- per-problem finished-length quantiles move by no more than 10%.

**Falsified by.** An interval for D lying entirely below −0.15·mean Δf.

**Prior plausibility: low to moderate.** Gradient updates generalize across trajectories, and H2 is the usual behaviour when a model learns to stop. [INFER]

#### H2 — C-0125: premature commitment (training learns budget forcing)

**Mechanism.** The reward is met by closing the thinking block earlier and answering from partial reasoning. That is what budget forcing does at inference time [FACT:arXiv:2501.19393].

**Model.** Mass that newly finishes on problem x has the frozen model's forced-answer precision π_forced,x(t̃). Here t̃ is the post-update median finish position, and π_forced,x(t̃) is measured by cutting frozen runaway attempts at t̃ and forcing an answer. This gives:
- predicted ΔA = mean_x π_forced,x(t̃)·Δf_x;
- predicted D = mean_x (π_forced,x(t̃) − π0_x)·Δf_x.

**Unique prediction.** D lies within ±0.10·mean Δf of that prediction. H2 also predicts that newly finishing attempts cluster near t̃ rather than reproducing the base finished-length distribution. That second prediction separates H2 from H1 even if π_forced turns out close to π0.

**Falsified by.** An interval for D lying entirely above the H2 prediction + 0.10·mean Δf.

**Evidence.** Reasoning only. The Art of Efficient Reasoning reports that length-reduction strategies depend on budget [FACT:arXiv:2602.20945]. It does not test this decomposition.

**Prior plausibility: moderate to high** for small LoRA updates.

#### H6 — C-0126: within-finished compression under the shortness-weighted reward (new, from the review)

**Mechanism.** With reward F·S, reweighting also reorders mass among finished trajectories. Locally:
- dπ_x/dη = Cov(Y, S | F=1, x);
- dμ_F,x/dη = Cov(T, S | F=1, x) < 0, where μ_F,x is the mean finished length.

So finished precision rises or falls according to whether shorter finished attempts are more or less often correct [INFER]. On stored gpt-oss-120b MathConstruct pairs, the shorter attempt was correct 66.1% of the time (C-0054, audited E-0040). That makes a positive covariance plausible, but it was measured on a different model [OBS:knowledge/claims.jsonl] [INFER].

**Unique prediction.** The direction of Δπ matches the sign of the problem-pooled within-finished covariance Cov(Y,S | F=1) measured in E-0102's reward screen. Finished-length quantiles fall even when Δf ≈ 0. This conditional prediction holds only to the extent that the reweighting approximation holds.

**Falsified by.** Under an F·S update with resolved ΔT < 0, the opposite sign: an interval for Δπ excluding 0 in the direction opposite to the measured covariance, provided the covariance's own interval excludes 0.

**Prior plausibility: moderate.**

#### H3 — C-0127: performance null, no gain beyond the registered frozen policy class

**Content.** This is a performance null, with no mechanism claimed. Qwen3 ships a non-thinking mode and a thinking budget [FACT:arXiv:2505.09388]. The frozen policy class contains:
- the non-thinking mode;
- thinking with a forced answer at 2k, 4k, 8k and 16k tokens;
- problem-independent random mixtures of these.

Mixture weights are frozen on development problems and then evaluated on bucket-1 families. H3 says the trained point does not beat this class's hull at matched mean tokens and matched active-parameter tokens.

**Falsified by.** A paired, problem-clustered lower bound above 0 for (A_RL − frozen-class accuracy at T_RL) on bucket 1.

**Interpretation limits.** Beating the class shows only that it was beaten. Problem-dependent budget allocation is a sufficient explanation unless a development-trained routing comparator that uses only generation is also beaten. Mode learning without labels already exists in PaceReasoner [FACT:arXiv:2610.17900], and gold-reward mode selection exists in AdaptThink [FACT:arXiv:2505.13417] and Thinkless [FACT:arXiv:2505.13379].

**Prior plausibility: high.** A lower cap is the trivial explanation that can fake an "efficiency gain."

#### H4 — C-0128: reward-independent change in training dynamics (boring)

**Mechanism.** Length and accuracy can change because of the optimizer rather than the reward:
- per-response length normalization biases length [FACT:arXiv:2503.20783];
- clipping can amplify behaviours the model already favours, even under random rewards, notably in Qwen models [FACT:arXiv:2506.10947].

**Control (corrected).** The F·S reward values are shuffled across *all* eligible trajectories within each problem, with no termination stratification. Initialization, update budget, normalization, clipping and KL are matched. Group-normalized advantages then have zero expected first-order correlation with the trajectory, so any systematic ΔT comes from higher-order or finite-sample dynamics [INFER].

**Unique prediction.** ΔT_shuffled / ΔT_real ≥ 0.75, and ΔA_shuffled lies within the computed MDE of ΔA_real.

**Falsified by.** With ΔT_real resolved non-zero, an upper bound ≤ 0.25 on the ratio.

**Second, separate control.** The within-termination-stratum shuffle is kept as a test of whether shortness carries information beyond termination. A result from it is not read as evidence about drift.

**Prior plausibility: moderate.**

#### H5 — C-0129: low frozen continuation yield of capped attempts (narrowed)

**Content.** For the frozen checkpoint, capped attempts allowed to continue from 16,384 tokens up to a fixed budget (below 32,768 tokens minus the prompt, Qwen3-4B's native context) rarely finish correct. Two quantities are reported separately:
- the completion probability q_c;
- correctness given completion, q_y.

The prediction is that the correct-completion yield q_c·q_y is at most 0.5 times the overall finished precision π0.

All-capped problems stay in the target population. Their π0_x is reported as the bound [0, 1], not dropped.

**Falsified by.** A lower bound of q_c·q_y ≥ 0.8·π0.

**What it does and does not say.** It bounds what *frozen* extra thinking yields. It says nothing about what an update can learn. It makes no claim about "any termination reward" and no claim that a lower cap gives equal savings; the latter is C-0127's job. It identifies no unreachable-success component, so it does not touch graveyard entry G-0005 (zero-inflated failure model) [OBS:knowledge/graveyard.jsonl].

**Evidence.** None yet. You Need Reasoning to Learn Reasoning motivates looking at capability dependence [FACT:arXiv:2511.04902]. It is not an impossibility result for this checkpoint.

**Prior plausibility: moderate.**

**Graveyard check.** No hypothesis above duplicates a graveyard entry. C-0073 (no residual length information after termination) and C-0075 (accounting artifacts) are frozen-attempt claims. C-0075 still applies to every arm as the accounting explanation.

### 4. C-0103 (efficiency training hurts unseen families), restated in accuracy terms

C-0103 concerns families, which none of H1–H5 addresses, so it needs direct contrasts:
- training-family accuracy change ΔA_train, measured on fresh problems from buckets 2–4 that were not used in the update;
- unseen-family change ΔA_unseen, measured on bucket 1 only.

Prediction: ΔA_train > 0, ΔA_unseen < 0, ΔT < 0 in both partitions, and the interaction ΔA_train − ΔA_unseen > 0. Bucket 0 is never used before confirmation.

On assumed numbers (a family-level paired SD of 0.20 and 19 bucket-1 families), the MDE would be about 2.80·0.20/√19 ≈ 13 accuracy points [SPEC]. That is an assumption, not a gate. Claude computes the real endpoint-specific MDEs at stage D from E-0102's measured clustering. If the accuracy margin stays unresolved, the result is reported as an exploratory cost result with an "imprecise" accuracy outcome. It is never reported as preserved accuracy.

### 5. Discrimination table

| Hypothesis | M1: E-0102 panel, per-problem f, π, Cov(Y,S\|F=1), Cov(T,S\|F=1) (running, 0 extra GPU-h) | M2: frozen class on the E-0102 problems (non-thinking arm; forced answer at 2k/4k/8k/16k) plus a narrow continuation probe (planning estimate 3–4 GPU-h, unmeasured) | M3: matched LoRA updates with F, F·S, within-problem shuffled F·S and within-stratum shuffled F·S; evaluated on fresh training-family problems and bucket 1 (planning estimate 3–6 GPU-h per arm) |
|---|---|---|---|
| H1 / C-0124 | gives π0_x | — | arm F: D ≈ 0, finished lengths unchanged |
| H2 / C-0125 | — | gives π_forced,x(t) | D ≈ predicted; new finishers cluster near t̃ |
| H6 / C-0126 | gives covariance signs | — | arm F·S: sign of Δπ matches the covariance |
| H3 / C-0127 | — | builds the frozen-class hull | trained point vs hull on bucket 1 |
| H4 / C-0128 | — | — | within-problem shuffled ΔT ≈ real ΔT |
| H5 / C-0129 | — | gives q_c and q_y | — |
| C-0103 | — | — | ΔA_train > 0 > ΔA_unseen |

**Priority (adopting the reviewer's ordering).** First comes the frozen-class frontier from M2, because it is the performance bar for every T06 arm. Second is one matched-update experiment (M3); its arms separate H1, H2, H6 and H4, and its partitions test C-0103. The continuation probe is a narrow auxiliary. M2 alone cannot settle the training mechanisms: it only supplies the values (π_forced, hull) that M3's predictions are tested against [INFER].

### 6. No solution claims this iteration

No T06 hypothesis is supported. The arms in the thread title (shortness reward, gold-answer RLVR, ShorterBetter / L1, TTRL, untrained model) remain the arms of a later PoC. The heuristic "precision-guarded termination reward" was dropped before it was recorded, under project rule 12 (no heuristic changes without a mathematical model).

---

## Open questions

1. **Can Qwen3-4B reach the Part B bar on cost-normalised accuracy?** We don't know yet. The cheapest check is a matched, fully charged comparison on the same E-0102 problems, with active-parameter tokens and all stages charged. Claude computes it from E-0102's audited panel and fresh gpt-oss-120b attempts on those problems. It is not computed from historical rows. No target change is proposed before that comparison exists.
2. **Re-scope C-0101 and C-0103 from Qwen3-8B to Qwen3-4B** (0 GPU-h). The update rows below do this.
3. **Grader validity.** Six of 64 known-invalid mutations were accepted and 3 reference checks errored. Claude's registered E-0102 audit of the accepted, rejected and unparsed strata comes before any attribution.
4. **Is the reweighting approximation adequate for LoRA updates?** H1, H2 and H6 depend on it. M3's arm F is its direct test.
5. **Contamination** of MathConstruct for Qwen3-4B is unchecked (parking lot).

## Ranked shortlist

1. **C-0127 (frozen-class performance null).** It is the bar every T06 arm must clear, and it is built cheaply by M2 without training.
2. **C-0125 vs C-0124 (premature commitment vs completion transfer).** M3's finish-only arm separates them through D and the finished-length distribution, and M2 supplies H2's predicted value.
3. **C-0126 (within-finished compression).** This is the only hypothesis under which the shortness reward could raise precision. M1 gives its predicted sign for free.
4. **C-0128 (reward-independent drift).** It needs one extra within-problem shuffled arm and protects every M3 attribution.
5. **C-0129 (frozen continuation yield).** A narrow auxiliary measurement in M2.
6. **C-0103 (unseen-family loss).** Tested by M3's partition contrasts at no extra generation cost.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0124","kind":"hypothesis","title":"Finish-only reward transfers mass at base precision","statement":"For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, a small label-free LoRA update with a finish-only reward (normal termination with a parsable answer) moves probability from capped runaway attempts to the model's own completing modes while leaving each problem's finished-attempt precision and finished-length distribution unchanged.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["When the problem-clustered mean finish-rate change is at least 0.10 with an interval excluding zero, the precision term (the mean over problems of the updated finish rate times the change in finished-attempt precision) has absolute value at most 0.15 times the mean finish-rate change.","Per-problem quantiles of finished-attempt length change by at most 10 percent between the frozen and updated models."],"falsified_by":"Under the finish-only update with a mean finish-rate change of at least 0.10 resolved above zero, the interval of the precision term lies entirely below minus 0.15 times the mean finish-rate change.","source":"A"}
{"op":"add","id":"C-0125","kind":"hypothesis","title":"Efficiency RL learns premature forced answering","statement":"For Qwen3-4B in thinking mode with a 16,384-token cap on MathConstruct in the standard no-check setting, a label-free efficiency reward makes the model close its thinking earlier and answer from partial reasoning, so attempts that newly finish after the update are as accurate as the frozen model's runaway attempts cut at the updated median finish position and forced to answer.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The precision term (mean over problems of updated finish rate times change in finished-attempt precision) lies within plus or minus 0.10 times the mean finish-rate change of the predicted value, the mean over problems of (frozen forced-answer accuracy at the updated median finish position minus frozen finished-attempt precision) times that problem's finish-rate change.","Attempts that finish after the update but would have been capped before concentrate near the updated median finish position instead of reproducing the frozen finished-length distribution."],"falsified_by":"With a mean finish-rate change of at least 0.10 resolved above zero, the interval of the precision term lies entirely above the forced-answer prediction plus 0.10 times the mean finish-rate change.","source":"A"}
{"op":"add","id":"C-0126","kind":"hypothesis","title":"Shortness reward reorders precision among finished attempts","statement":"For Qwen3-4B in thinking mode on MathConstruct in the standard no-check setting, a small label-free LoRA update with a termination-controlled shortness reward (finish indicator times shortness score) changes finished-attempt precision in the direction of the within-finished covariance between correctness and shortness, and shortens finished attempts even when the finish rate barely changes, as predicted by local exponential reweighting.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The sign of the change in finished-attempt precision under the shortness-reward update equals the sign of the problem-pooled within-finished covariance between correctness and shortness measured on the frozen model in the E-0102 reward screen, when that covariance's interval excludes zero.","Finished-attempt length quantiles fall under the shortness-reward update even when the mean finish-rate change is below 0.05."],"falsified_by":"Under a shortness-reward update with a resolved negative token change, the interval of the finished-precision change excludes zero in the direction opposite to a resolved frozen within-finished covariance between correctness and shortness.","source":"A"}
{"op":"add","id":"C-0127","kind":"hypothesis","title":"Label-free RL stays inside frozen policy class","statement":"For Qwen3-4B on diagnostic unseen MathConstruct families (hash bucket 1) in the standard no-check setting, a label-free efficiency-trained model's accuracy at its mean token cost and active-parameter token cost does not exceed the hull of a registered frozen policy class (non-thinking mode, thinking with a forced answer at 2k, 4k, 8k or 16k tokens, and problem-independent mixtures whose weights are frozen on development problems); this is a performance null and makes no mechanism claim.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The paired, problem-clustered difference between trained-model accuracy and frozen-class hull accuracy at the trained model's mean token cost on bucket 1 is at most the accuracy MDE computed at stage D."],"falsified_by":"The paired, problem-clustered bootstrap lower bound of trained-model accuracy minus frozen-class hull accuracy at matched mean tokens and matched active-parameter tokens on bucket-1 families is above zero; such a result shows only that the registered frozen class was beaten, not improved reasoning, unless a development-trained generation-only routing comparator is also beaten.","source":"A"}
{"op":"add","id":"C-0128","kind":"hypothesis","title":"Token change persists under within-problem reward shuffle","statement":"For small GRPO-style LoRA updates of Qwen3-4B on MathConstruct in the standard no-check setting, most of the token change attributed to a termination-controlled shortness reward also appears when the complete reward values are shuffled across all eligible trajectories within each problem (no termination stratification) under matched initialization, update budget, normalization, clipping and KL, so the change does not depend on the trajectory-reward association.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["The ratio of mean token change under the within-problem fully shuffled shortness reward to mean token change under the real shortness reward is at least 0.75.","The accuracy change under the fully shuffled reward is within the stage-D accuracy MDE of the accuracy change under the real reward."],"falsified_by":"With the real-reward token change resolved non-zero, the upper confidence bound of the fully shuffled to real token-change ratio is at most 0.25.","source":"A"}
{"op":"add","id":"C-0129","kind":"hypothesis","title":"Capped frozen attempts rarely finish correct when continued","statement":"For the frozen, untrained Qwen3-4B checkpoint in thinking mode on the E-0102 MathConstruct development panel, attempts that hit the 16,384-token cap and are allowed to continue to a fixed budget below the 32,768-token context have a correct-completion yield (completion probability times correctness given completion) at most half the overall finished-attempt precision; the claim bounds frozen extra thinking only and says nothing about what training can learn.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["On the E-0102 64-problem, 8-attempt panel, the problem-clustered correct-completion yield of continued capped attempts is at most 0.5 times the overall finished-attempt precision, with completion probability and correctness given completion reported separately and problems whose attempts are all capped retained with their finished precision bounded in [0, 1]."],"falsified_by":"The lower confidence bound of the continued capped attempts' correct-completion yield is at least 0.8 times the overall finished-attempt precision.","source":"A"}
{"op":"add","id":"C-0130","kind":"observation","title":"Qwen3-4B dry run: most attempts hit cap","statement":"In the unaudited ten-row dry run of E-0102 (untrained Qwen3-4B, thinking mode, 16,384-token cap, one attempt on each of ten MathConstruct development problems, run before the bridge-crash requeue), 6 attempts hit the cap, 3 finished with a parsable answer and all 3 were correct, 1 was unparsed, and token and prompt counts reconciled; the manifest's checker fixtures accepted 61 of 64 reference solutions (3 checker errors) and rejected 58 of 64 known-invalid mutations.","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/grade_dry_20261202215414.log"},{"type":"log","ref":"~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/manifest4_20261202214312.log"}],"parents":["C-0101"],"predictions":[],"falsified_by":"The record is revised only if a re-read of the retained dry-run records or a corrected grader changes these ten rows' finish, cap, parse or correctness labels; later samples do not revise this historical record.","source":"A"}
{"op":"update","id":"C-0101","status":"open","statement":"Part B: with fresh Qwen3-4B LoRA rollouts on MathConstruct (families disjoint between train and test, bucket 0 kept untouched for confirmation), can label-free RL reduce tokens and active-parameter tokens at stable accuracy in the standard no-check setting? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model, all compared with a frozen policy class. A reward screen and small matched updates come first.","notes":"Iteration 58 (stage P, after gate review): re-scoped from Qwen3-8B to Qwen3-4B per the 2026-12-03 operator decision. Six competing hypotheses are expressed through separately reported accuracy, finish-rate and finished-precision changes: finish-only completion transfer (C-0124), premature forced answering (C-0125), shortness-reward precision reordering (C-0126), frozen-class performance null (C-0127), reward-independent change under within-problem shuffle (C-0128) and low frozen continuation yield (C-0129). C-0130 records the unaudited E-0102 dry run."}
{"op":"update","id":"C-0103","status":"hypothesized","statement":"For label-free Qwen3-4B LoRA training on MathConstruct in the no-check setting, an efficiency reward can improve accuracy on fresh problems from training families (hash buckets 2-4) and reduce tokens while reducing accuracy on diagnostic unseen families (hash bucket 1) because the learned solution behavior is family-specific.","notes":"Iteration 58: re-scoped from Qwen3-8B to Qwen3-4B. Tested by direct accuracy and token contrasts in the matched-update experiment: training-family accuracy change above zero, bucket-1 accuracy change below zero, token change below zero in both, and a positive interaction. Bucket 0 (untouched confirmation) is not used. The MDE is computed at stage D from E-0102's measured clustering; an unresolved accuracy margin is reported as imprecise."}
```

```refs-jsonl
{"id":"arXiv:2505.09388","title":"Qwen3 Technical Report"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2505.13417","title":"AdaptThink: Reasoning Models Can Learn When to Think"}
{"id":"arXiv:2505.13379","title":"Thinkless: LLM Learns When to Think"}
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2610.17900","title":"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning"}
{"id":"arXiv:2602.20945","title":"The Art of Efficient Reasoning: Data, Reward, and Optimization"}
{"id":"arXiv:2511.04902","title":"You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models"}
```

```matrix-csv
arXiv:2505.09388,"Qwen3 Technical Report","Qwen3 0.6B-235B general and math reasoning","one model serves thinking and non-thinking modes; user-set thinking budget","mode switch and thinking budget trade compute for accuracy","technical report benchmarks","budget behaviour on constructive problems not reported","non-thinking and budgeted modes define the frozen policy class of the C-0127 performance null"
arXiv:2501.19393,"s1: Simple test-time scaling","math reasoning with budget control","forcing end of thinking yields an answer from partial reasoning","budget forcing: cut thinking early or append Wait to extend","benchmark experiments","forced answers lose accuracy when cut before a solution","defines the forced-answer accuracy that C-0125 predicts for newly finishing attempts, and forced-answer arms of the frozen class"
arXiv:2505.13417,"AdaptThink: Reasoning Models Can Learn When to Think","math with DeepSeek-R1-Distill-Qwen-1.5B","gold-reward RL; NoThinking good on easy problems","RL learns to choose thinking vs no-thinking by difficulty","benchmark experiments","needs gold rewards; mode choice only","gold-reward mode selection is prior work; our delta is label-free reward judged against a frozen policy class"
arXiv:2505.13379,"Thinkless: LLM Learns When to Think","math benchmarks","control tokens select short vs long reasoning; decoupled GRPO","RL mode selection","benchmark experiments","gold rewards; easy benchmarks","prior work for problem-dependent mode allocation, which is the sufficient explanation if C-0127's frozen class is beaten"
arXiv:2503.20783,"Understanding R1-Zero-Like Training: A Critical Perspective","R1-Zero-like RL on math","GRPO with per-response length normalization","optimization bias lengthens incorrect responses","experiments and analysis; proposes Dr. GRPO","bias removed by unbiased loss","reward-independent length change behind C-0128"
arXiv:2506.10947,"Spurious Rewards: Rethinking Training Signals in RLVR","RLVR on Qwen2.5-Math and other families","clipping in GRPO","clipping bias amplifies prior behaviours under random rewards","experiments; strongly model-family dependent","gains often absent outside Qwen","motivates the within-problem shuffled-reward control for C-0128"
arXiv:2610.17900,"PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning","label-free test-time RL across benchmarks","long-mode consensus supervises a short mode in one policy","consensus and behaviour rewards with a mode-ratio controller","experiments","consensus errors; transfer limits","label-free mode learning already exists, so T06 novelty must come from the reward mechanism or a measured frontier gain"
arXiv:2602.20945,"The Art of Efficient Reasoning: Data, Reward, and Optimization","efficient reasoning RL","length rewards and optimization choices interact","length-reduction strategies are budget-dependent","empirical study","does not decompose accuracy into finish rate and finished precision","context for C-0125; our delta is the exact finish-rate and finished-precision decomposition"
arXiv:2511.04902,"You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models","label-free RL on weaker base models","label-free signals depend on base capability","capability limits label-free RL gains","experiments","not an impossibility result for a specific checkpoint","motivates the capability-dependent C-0129, narrowed to frozen continuation yield"
```

No graveyard entries this iteration. No recorded claim was killed. The heuristic precision-guarded reward was dropped before it was recorded.

```threads
threads:
  - problem: C-0101
    key_hypothesis: C-0127
    key_solution: null
    why: "Whether label-free training beats the frozen model's own non-thinking and budget settings is the bar every Part B arm must clear, and it can be built without any training."
```

~~~brief
**What changed.** The Part B question is now split into six testable explanations. Each is stated as separate changes in accuracy, finish rate and the accuracy of finished attempts, after the other model showed that the single ratio we proposed mixed these up.

**Question.** If label-free efficiency training of Qwen3-4B on MathConstruct (constructive math problems) saves tokens, where do the savings come from? And does it beat simply giving the frozen model a smaller budget or its non-thinking mode?

**Result.** In a 10-attempt dry run of the untrained model, 6 attempts hit the 16,384-token cap and all 3 attempts that finished with an answer were correct. Six competing explanations:
1. a finish-only reward moves runaway attempts into the model's own accurate finishing modes;
2. training teaches the model to stop early and guess;
3. a shortness reward changes which finished answers survive, so precision moves with how shortness relates to correctness;
4. nothing is gained beyond the frozen model's built-in modes and budgets;
5. the length change appears even when rewards are shuffled within each problem;
6. continuing capped attempts rarely produces correct answers.

**Why we think so.** Reasoning only, plus an unaudited 10-row dry run and verified papers on mode switching, budget forcing and optimizer length bias.

**What would prove it wrong.** Each explanation predicts a different sign or size of the precision change among finished attempts, a different length pattern, or a different result from the shuffled-reward arm.

**Disagreements.** None remaining. All six review issues were accepted, and the escalation about switching the training model was withdrawn until a matched comparison exists.

**Next.** Design the frozen frontier (non-thinking mode, forced answers at 2k to 16k tokens, roughly 3–4 GPU-hours, unmeasured), then one matched training experiment with four reward arms (planning estimate 3–6 GPU-hours per arm).
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. Part A covers inference-time answering, Part B reinforcement-learning training and Part P hard natural-language proofs. In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as:
- accuracy;
- fully charged tokens;
- active-parameter tokens (active parameters times tokens);
- the secondary utility U = 100·accuracy − 0.5·thousands of tokens.

They are always shown next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity): the audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct, under recorded labels and tokens. It is an opportunity, not an implementable policy.
- C-0054 (the shorter attempt tends to be the correct one): in the audited experiment E-0040 on MathConstruct with gpt-oss-120b, the shorter of two disagreeing attempts was correct 66.1% of the time against 50% chance (simultaneous interval 54.5%–77.0%, 276 problems, 12 stored seeds).
- C-0058 (token-gated keep-the-shorter selection): met its efficiency criterion on MathConstruct in the audited experiment E-0047. It reverts to one attempt on Euler and word problems and does not beat Progressive-Hint Prompting on Euler.
- C-0031 (corrected word-problem evaluation): the audited E-0026 showed no utility advantage of hint prompting over agreement sampling.
- C-0002 (stored Lean proof baseline): 17 of 120 G1 statements and 0 of 116 G2 statements were solved with eight attempts at a 16,000-token cap.
- A verified paper establishes shorter-chain preference as prior work (arXiv:2505.17813), so that idea alone is not novel.

## Current hypotheses
**Part A (thread T05, C-0100: inference-time frontier).** The question is whether RESTART-style policies beat measured baselines and their matched-cost mixtures on Euler and MathConstruct. A fresh RESTART comparison, E-0100, recorded 53.3% accuracy at 14.28 thousand tokens, against one attempt at 50.7% and 10.53 thousand tokens. Those records are descriptive, not an audited frontier result.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct, re-scoped from Qwen3-8B).** E-0102, the fresh untrained capability and reward screen, is running; its full panel has produced no rows yet. Its unaudited 10-row dry run had 6 of 10 attempts hit the 16,384-token cap, and all 3 finished, parsable attempts were correct (C-0130). Six competing hypotheses, all reasoning only, are stated through separately reported changes in accuracy, finish rate and finished-attempt precision:
- C-0124: a finish-only reward keeps finished precision unchanged;
- C-0125: training learns early forced answering;
- C-0126: a shortness reward moves precision in the direction of the frozen model's shortness–correctness covariance;
- C-0127: a performance null, no gain beyond a frozen policy class of non-thinking mode, forced-answer budgets and their mixtures;
- C-0128: the length change persists when rewards are shuffled within each problem;
- C-0129: capped frozen attempts rarely finish correct when continued.

C-0103 (accuracy loss on unseen families) is tested by comparing fresh training-family problems with diagnostic hash bucket 1. Bucket 0 (19 families, 55 instances) stays untouched for confirmation.

**Part P (thread T07, C-0102: no-check proof generation).** It asks whether late-finishing proofs are less often valid (C-0120) and whether thinking caps raise valid-proof yield per token. Proof validity and generation capability are still unmeasured.

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Each records its revival condition. Stored-row diagnostics in threads T01, T02 and T04 were stopped because the stored data lack the needed metadata.

## Open questions and next step
- **Part B.** We don't know yet whether Qwen3-4B can be competitive on cost-normalised accuracy. The cheapest check is a matched, fully charged comparison on the same E-0102 problems, not historical numbers. Next comes stage D:
  - first, the frozen policy-class frontier, roughly 3–4 GPU-hours, unmeasured;
  - then one matched training experiment with a finish-only arm, a shortness arm and two shuffled-reward controls, at a planning estimate of 3–6 GPU-hours per arm.

  Detectable effects are computed from E-0102's measured clustering. An unresolved accuracy margin is reported as imprecise, never as preserved.
- **Part A and Part P** proceed in their own threads against measured baselines, on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

## Vote

- Every live T06 hypothesis now has a separately identified endpoint.
- The frozen policy-class frontier needs no training and sets the bar every Part B arm must clear, so stage D should lock it first, as a pilot that depends on E-0102.
- One matched update with four arms then separates C-0124, C-0125, C-0126 and C-0128, and its partitions test C-0103. The four arms are finish-only, shortness, a within-problem full shuffle and a within-stratum shuffle.
- These belong in one thread because the frontier supplies the predicted values the update tests, so no split.
- The escalation is withdrawn because 10 unaudited rows set against a historical number cannot support a target change.

```vote
next: D
focus: [C-0127, C-0124, C-0125, C-0126, C-0128, C-0129, C-0103]
reason: "Design the training-free frozen frontier for Qwen3-4B (non-thinking mode and forced answers at 2k to 16k tokens, built on the running E-0102 screen) and one matched training experiment whose four reward arms separate the six explanations of what label-free efficiency training does."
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