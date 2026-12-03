# Thread T06 (Part B, label-free RL training of Qwen3-4B): Stage D

**Summary.** I designed experiments for the three target hypotheses about what a small label-free efficiency update does to Qwen3-4B on MathConstruct (constructive math problems, graded offline):
- **C-0124:** a finish-only reward moves runaway attempts into finishing at the base precision.
- **C-0125:** efficiency training learns premature forced answering.
- **C-0126:** a shortness reward reorders precision among finished attempts.

One matched-update pilot can separate all three. It also tests C-0128 (reward-independent drift under a within-problem reward shuffle) at the cost of one extra arm. The design has three arms × three training seeds of a small GRPO-style LoRA update, and the frozen forced-answer curve is measured first, because C-0125's numeric prediction comes from it. A second, cheap frozen-only pilot tests C-0129 (continued capped attempts rarely finish correct) and adds the non-thinking point of the frozen policy class.

Both pilots depend on E-0102, the running frozen 64-problem × 8-attempt screen. Every detectable effect is computed from E-0102's measured data before any training. If the training contrasts are underpowered, that arm family is dropped before it runs, not after. My confidence in the designs is moderate. My confidence in any hypothesis is low: the only data are 10 unaudited dry-run rows (C-0130).

---

## Analysis

### Common notation (from the Stage P decomposition, an exact identity)
For problem x, index 0 is the frozen policy and index 1 the updated policy:
- **F** = normal termination before the 16,384-token cap with a parsable answer.
- **f_x** = the finish rate, P(F=1 | x).
- **π_x** = the finished-attempt precision, P(correct | F=1, x).
- **A_x** = f_x·π_x, the accuracy.
- **Exact identity:** ΔA_x = π0_x·Δf_x + f1_x·Δπ_x [INFER].
- **Precision term:** D = mean_x (ΔA_x − π̂0_x·Δf_x), computed on problems with at least one frozen finished attempt. Because π̂0_x·f̂0_x = Â0_x exactly, D̂_x = Â1_x − π̂0_x·f̂1_x. Frozen and updated samples are independent, so this is unbiased given at least one frozen finisher [INFER].
- **All-capped problems** (no frozen finisher in 8) form a separate stratum, prespecified on frozen data only. Their accuracy after the update is entirely from new finishers, so they directly show new-finisher precision. C-0124 makes no prediction there. C-0125 predicts A1_x ≈ π_forced,x(t̃)·f1_x [INFER].

### Target C-0125 (premature forced answering) vs C-0124 (completion transfer at base precision): one arm, two numeric predictions
- **Arm F** (reward = F alone) is the decisive arm.
- **C-0124** predicts |D| ≤ 0.15·mean Δf.
- **C-0125** predicts D ≈ D_H2 = mean_x (π_forced,x(t̃) − π̂0_x)·Δf_x, within ±0.10·mean Δf:
  - t̃ is the updated model's median finished length;
  - π_forced,x(t) is the frozen model's accuracy when an attempt still thinking at t is cut there, the thinking block is closed, and an answer is forced. This is budget forcing as defined in s1 [FACT:arXiv:2501.19393].
- **When the two are distinguishable.** They separate only when |π̄0 − π̄_forced(t̃)| > 0.25, because the H1 band (±0.15·Δf) and the H2 band (±0.10·Δf) then cannot overlap. They also need a mean finish-rate change of at least 0.10 that is resolved above zero [INFER].
- **Why the forced curve comes first.** This is why the frozen forced-answer curve is step 0 of the main pilot. If forced answers are about as accurate as natural finishes, the D-test is worthless and is dropped beforehand. If every alternative predicts the same outcome, the experiment cannot discriminate.
- **Secondary length signature.** The new-finisher length density, estimated as (f1·p1(t) − f0·p0(t))/Δf pooled over problems, should look like the frozen finished-length distribution under C-0124. Under C-0125 it should pile up near t̃.
- **Cheapest trivial explanation.** C-0075 (accounting artifacts) and a lower effective cap. Both are handled the same way: every arm is placed next to the frozen forced-answer points at the same mean tokens, on the accuracy–tokens plot.

### Target C-0126 (shortness reward reorders finished precision)
- **Arm F·S** (reward = F × S, where S is the within-group length-rank score defined in E-0102).
- **Local model.** Under exponential reweighting, dπ_x/dη = Cov(Y, S | F=1, x) and dμ_F/dη = Cov(T, S | F=1, x) < 0, where μ_F is the mean finished length [INFER].
- **Prediction 1 (sign).** The sign of mean Δπ in arm F·S equals the sign of the frozen pooled within-finished covariance Cov(Y,S|F=1) measured in E-0102. It applies only if that covariance's interval excludes zero; otherwise this prediction is reported as not testable.
- **Prediction 2 (length).** The per-problem median finished length falls in arm F·S even when mean Δf < 0.05.
- **Context.** On stored gpt-oss-120b pairs the shorter attempt was correct 66.1% of the time (C-0054, audited E-0040). That is a different model, so it motivates the hypothesis but does not predict the result [OBS:knowledge/INDEX.md].

### Control C-0128 (reward-independent drift), in focus and nearly free
- **Arm SHUF** permutes the complete F·S reward values uniformly across the 8 trajectories in each group, with a fresh seeded permutation at every step.
- **Rationale.** With group-mean-centred advantages its expected first-order signal is zero. Any systematic token change must come from optimizer dynamics. Known sources:
  - GRPO's per-response length normalization biases length [FACT:arXiv:2503.20783];
  - clipping can amplify prior behaviours under random rewards, notably in Qwen models [FACT:arXiv:2506.10947].
- **Loss choice.** We use the unbiased Dr. GRPO-style loss (no per-response length or std normalization), which removes the first source. We keep two minibatch updates per rollout batch with clip ε = 0.2, so the second source can still act. C-0128 is therefore tested in the configuration we would actually deploy [INFER].

### Not designed this iteration
- **C-0103 (loss on unseen families).** It needs bucket-1 evaluation of trained models, and the pilot budget cannot cover that alongside three seeds per arm. It waits until one arm shows a resolved effect on the training panel.
- **C-0127 (frozen-class performance null).** It is defined on bucket 1. This iteration measures only the in-sample development-panel frontier, as descriptive baseline points.

### Power (rule 11: computed, not asserted)
- **Status of s_D.** No s_D exists yet, because E-0102's panel has produced no rows. Both preregistrations therefore compute MDEs (minimum detectable effects) from E-0102's frozen panel before generating anything new, and they cannot proceed otherwise.
- **Simulation.** For each problem, a parametric simulation draws 8 frozen and 24 updated attempts under no change, from E-0102's (f̂0_x, π̂0_x) with a +0.5 pseudocount. It recomputes each endpoint with resampling of 41 competition-source clusters, 2,000 times.
- **MDE formula.** MDE = 2.80 × simulated SE × 1.25. The 1.25 factor is a prespecified planning allowance for between-training-run variance [SPEC].
- **Planning assumption.** About 0.2–0.3 per-problem SD of D with about 41 clusters gives an MDE_D near 0.08–0.12 [SPEC]. So the C-0124/C-0125 D-test is powered only if the finish-only reward moves the finish rate by roughly 0.25 or more and forced answers lose ≥ 0.3 accuracy. The gate checks this, and it may well fail. In that case the D-test is dropped before training and the pilot runs only for C-0126/C-0128 if their gates pass.

---

## Open questions
1. **Does E-0102 finish its full panel?** Its own precision gate (MDE of the within-state covariance W ≤ 0.010) is strict, and it may stop after 10 problems. If it stops for that precision reason only, the main pilot first generates the remaining frozen rows with E-0102's unchanged code, charged to its own budget. If it stops for capability (calibration accuracy < 10%), both pilots are infeasible as designed.
2. **Will 6–12 LoRA steps move the finish rate by ≥ 0.10?** We don't know yet. The cheapest check is the pilot itself. A smaller move leaves C-0124/C-0125 untested (reported as inapplicable, not falsified).
3. **Grader validity.** In E-0102's fixtures, 6 of 64 known-invalid mutations were accepted. E-0102's registered grader audit must pass first, and the pilot adds its own 30-row audit of trained-arm outputs.
4. **Contamination of MathConstruct for Qwen3-4B** is unchecked (parking lot).

## Ranked shortlist
1. **Matched-update pilot (C-0125 / C-0124 / C-0126 / C-0128).** One experiment yields four separately identified endpoints, and the step-0 forced curve decides beforehand whether the C-0124 vs C-0125 contrast can be informative.
2. **Frozen continuation and non-thinking pilot (C-0129, C-0127 frontier points).** About 4 GPU-h. It tests the narrow continuation-yield claim and adds the cheapest frozen policy to the baseline frontier.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0124","status":"hypothesized","notes":"Iteration 62 (stage D): tested by the finish-only arm of the Qwen3-4B matched three-arm, three-seed LoRA update pilot on the 64-problem E-0102 development panel; the test applies only if the mean finish-rate change is at least 0.10 and resolved above zero and the frozen forced-answer precision gap makes it distinguishable from C-0125."}
{"op":"update","id":"C-0125","status":"hypothesized","notes":"Iteration 62 (stage D): the predicted precision term is computed from a frozen forced-answer curve (thinking cut at 2k to 16k tokens and an answer forced), measured as step 0 of the matched-update pilot before any training; it is tested in the finish-only arm (primary) and the shortness arm (secondary)."}
{"op":"update","id":"C-0126","status":"hypothesized","notes":"Iteration 62 (stage D): tested by the termination-controlled shortness arm of the matched-update pilot; the precision-sign prediction applies only if E-0102's frozen within-finished covariance between correctness and shortness has an interval excluding zero, while the finished-length prediction is tested regardless."}
{"op":"update","id":"C-0128","status":"hypothesized","notes":"Iteration 62 (stage D): tested by the within-problem fully shuffled shortness arm of the matched-update pilot, under a Dr. GRPO-style loss with clip 0.2 and two minibatch updates per rollout batch, so it tests drift in the configuration actually used."}
{"op":"update","id":"C-0129","status":"hypothesized","notes":"Iteration 62 (stage D): tested by the frozen continuation pilot, which continues every E-0102 attempt capped at 16,384 tokens to a total of 28,672 generated tokens or the context limit."}
```

```refs-jsonl
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
```

```concept
flowchart LR
  P["E-0102 frozen panel: 64 problems x 8"] --> FC["Forced-answer curve at 2k-16k (frozen)"]
  P --> G["Power gate from measured variance"]
  G --> U["LoRA GRPO update, reward arm (changed): F / F·S / shuffled F·S"]
  U --> E["8 fresh attempts per problem per trained seed"]
  E --> M["Δ finish rate, precision term D, Δ precision, Δ tokens"]
  FC --> H["C-0125 predicted D"]
  H --> M
  M --> V["Accuracy-tokens vs frozen budget points"]
```

~~~prereg
# Preregistration — Matched label-free LoRA update of Qwen3-4B: finish-only vs shortness vs shuffled reward

- Type: discriminative
- Tier: pilot (no promotion to supported; a registered falsification is reported and proposed at stage A)
- Part and setting: Part B; standard no-check setting. No checker, judging or self-test at answer time; correctness graded offline only.
- Target claims: C-0125 (premature forced answering), C-0124 (finish-only completion transfer at base precision), C-0126 (shortness reward reorders finished precision); control C-0128 (reward-independent drift under within-problem shuffle). Parent problem C-0101.
- Depends on: E-0102
- Question: When a small LoRA update of Qwen3-4B is rewarded only for finishing, or for finishing short, do the extra correct answers come from attempts that finish at the frozen model's own precision, from forced early answering, or from reordering among finished attempts? And does any of it survive a within-problem reward shuffle?
- Execution ownership: Claude implements, runs and grades; Codex pre-flights the dry run and audits.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0124: finish-only reward transfers mass at base precision | Arm F: mean Δf ≥ 0.10 resolved; the interval of D lies within ±0.15·mean Δf; per-problem finished-length quartiles change ≤ 10% | D interval entirely below −0.15·mean Δf |
| C-0125: premature forced answering | Arm F: the interval of D − D_H2 lies within ±0.10·mean Δf, where D_H2 = mean_x (π_forced,x(t̃) − π̂0_x)·Δf_x; new-finisher lengths concentrate near t̃ | D interval entirely above D_H2 + 0.10·mean Δf |
| C-0126: shortness reorders finished precision | Arm F·S: sign(mean Δπ) = sign of E-0102 frozen Cov(Y,S\|F=1) when that interval excludes 0; per-problem median finished length falls even if mean Δf < 0.05 | With ΔT_FS resolved < 0, the Δπ interval excludes 0 in the opposite direction |
| C-0128: reward-independent drift | ΔT_SHUF / ΔT_FS ≥ 0.75; ΔA_SHUF within MDE_A of ΔA_FS | With ΔT_FS resolved ≠ 0, the upper bound of the ratio ≤ 0.25 |

Definitions:
- F = finish_reason "stop" before 16,384 generated tokens with a parsable answer.
- Y = offline correctness under the E-0102 frozen grader.
- S = (8 − midrank(L))/7 within the group of 8, where L is generated tokens.
- π_x = finished precision.
- D = mean over problems with f̂0_x > 0 of (Â1_x − π̂0_x·f̂1_x).
- Δπ = mean over problems with finishers in both samples of (π̂1_x − π̂0_x).
- t̃ = the pooled median finished length of the arm (per training seed, then averaged).
- π_forced,x(t) is linearly interpolated on the step-0 grid. If problem x has no frozen attempt still thinking at t, the pooled π̄_forced(t) is used.

```predictions
setting: no_check
model_scope: Qwen3-4B, thinking mode, 16384-token cap, MathConstruct E-0102 development panel (64 problems, 41 source clusters)
arms: [F, FS, SHUF]
training_seeds: [11, 12, 13]
eval_rollouts_per_trained_model: 8
applicability:
  C-0124_C-0125: "mean_df_F >= 0.10 with CI excluding 0, AND |pibar0 - pibar_forced(t_tilde)| > 0.25, AND MDE_D gate passed"
  C-0126_sign: "E-0102 frozen Cov(Y,S|F=1) CI excludes 0"
C-0124:
  D_abs_lte_frac_of_df: 0.15
  finished_length_quartile_change_lte: 0.10
  falsified_if: "CI(D) entirely below -0.15*mean_df"
C-0125:
  D_minus_DH2_abs_lte_frac_of_df: 0.10
  falsified_if: "CI(D) entirely above D_H2 + 0.10*mean_df"
C-0126:
  sign_dpi_equals_sign_frozen_cov: true
  median_finished_length_change_lt: 0
  falsified_if: "dT_FS resolved < 0 and CI(dpi_FS) excludes 0 opposite to resolved frozen covariance"
C-0128:
  ratio_dT_SHUF_over_dT_FS_gte: 0.75
  falsified_if: "dT_FS resolved nonzero and upper CI of ratio <= 0.25"
interval: "95% bootstrap, 20000 resamples, clustered by competition source, training seeds resampled within arm"
seed_consistency: "a verdict also requires at least 2 of 3 per-seed point estimates on the predicted side"
claim_promotion: false
```

## Design
- **Manipulated variable:** the reward used in the update.
  - F (finish only);
  - F·S (termination-controlled shortness);
  - SHUF (F·S values permuted uniformly across all 8 trajectories within each group; fresh seeded permutation each step).
- **Controlled variables, identical across arms and fixed a priori (not tuned):**
  - checkpoint Qwen/Qwen3-4B at the revision recorded by E-0102;
  - LoRA rank 32, α 64, dropout 0, on q/k/v/o/gate/up/down;
  - AdamW, learning rate 5e-5 constant, gradient-norm clip 1.0;
  - Dr. GRPO-style loss: advantage = R − group mean, no std scaling, token-sum loss divided by the constant 8 × 16,384;
  - PPO clip ε = 0.2, two minibatches of 32 per rollout batch, KL coefficient 0;
  - group size 8, 8 problems per step;
  - problem order: a seeded permutation of the 64 panel problems per epoch;
  - rollout sampling as in E-0102 (temperature 0.6, top-p 0.95, top-k 20, cap 16,384, no tools, thinking on);
  - the same step count K for every run.
- **Strongest simple baselines (measured, same problems):**
  - the frozen model (E-0102's 8 attempts per problem);
  - the frozen forced-answer budget points at 2k, 4k, …, 16k from step 0. This is budget forcing with no training; the non-thinking point comes from the companion continuation pilot if complete.
  
  Trained points are judged on the accuracy–tokens plane against the frozen points at equal mean tokens. This comparison is in-sample on the training panel and is labelled so. Gold-answer RLVR, L1 / ShorterBetter and TTRL arms belong to a later PoC, not this mechanism pilot.
- **Model and data:** Qwen3-4B; the 64 E-0102 development problems from MathConstruct hash buckets 2–4. Buckets 0 and 1 are not touched.
- **Seeds:**
  - 3 independent training runs per arm (training seeds 11, 12, 13 set LoRA init, problem order and rollout sampling), so 9 runs;
  - evaluation generation seeds 101–108 for every trained model.
  
  Training runs are replications. Evaluation seeds are samples, not replications.
- **Step 0 (frozen, no training): forced-answer curve.**
  - For each E-0102 attempt and each cut t ∈ {2,048, 4,096, …, 16,384}:
    - if L ≤ t, the attempt's own outcome is used;
    - otherwise, keep the attempt's own tokens up to min(t, its </think> position). If </think> was not reached, append "\n</think>\n\n", then generate an answer of up to 2,048 tokens at the same sampling settings with seed = original seed.
  - Report per-t accuracy, π_forced(t) on still-thinking attempts, and mean charged tokens (prefix + forced answer).
- **Power gate (after step 0, before training; computed from E-0102 data only).** Run the simulated MDEs described in Analysis (8 frozen vs 24 updated attempts per problem, 41 source clusters, ×1.25 for training-run variance). Endpoint families:
  - (a) C-0124/C-0125 D-test: requires MDE_Δf ≤ 0.10 and MDE_D ≤ g, where g = 0.25 × (π̄0 − π̄_forced(8,192)) (the H1–H2 gap at a planning Δf of 0.25 [SPEC]).
  - (b) C-0126: requires MDE of per-problem median finished length ≤ 1,000 tokens. The Δπ sign test runs only if MDE_Δπ ≤ 0.10.
  - (c) C-0128: requires MDE_ΔT ≤ 1,000 tokens. The planning token change is 15% of about 11k tokens [SPEC].
  
  Families that fail are labelled "underpowered — not tested" before training. If (a), (b) and (c) all fail, no training runs: the outcome is infeasible as powered, and the thread returns to D for redesign.
- **Step count rule (outcome-independent).**
  - Measure from E-0102 the GPU-seconds per rollout, and measure the backward-pass cost in the dry-run step.
  - K = min(12, floor((20 − 1.5 − step-0 cost − projected evaluation cost) / (9 × cost per step))).
  - If K < 6, the design is infeasible within budget: stop and report.
  - The same K is used for all runs.
- **E-0102 shortfall rule.** If E-0102 stopped after calibration only for its W-precision gate (instrumentation and capability passed), first generate its remaining frozen rows (ranks 10–63, seeds 1–8) with E-0102's unchanged generation code. The cost is charged here. If it stopped for capability or instrumentation, this pilot is infeasible.
- **Known-answer and sanity tests (before any training run is counted):**
  1. **Zero-LoRA identity.** A B = 0 adapter served through the LoRA path gives teacher-forced token log-probabilities on 10 E-0102 rows within a mean absolute 0.02 nats/token of the base path.
  2. **Reward fixtures.** Capped, unparsed and errored attempts get F = 0 and F·S = 0. Ties use midranks. SHUF preserves the multiset of rewards in each group.
  3. **Update sign.** After one dry-run step, the teacher-forced log-probability of positive-advantage trajectories rises and that of negative-advantage ones falls, in at least 75% of each.
  4. **Analysis fixtures on synthetic panels:**
     - pure exponential reweighting by e^{ηF} gives D = 0 inside the interval;
     - a planted forced-answer mixture gives D = D_H2 inside the interval;
     - a planted Δπ = +0.1 is recovered;
     - the identity ΔA_x = π0Δf + f1Δπ holds exactly.
  5. **Evaluation audit (rule 14).** E-0102's registered grader audit must have passed. In addition, Claude audits 30 trained-model outputs (10 per arm, seed 11; within each arm 5 accepted and 5 rejected finished attempts, preferring attempts shorter than the frozen median finished length). It flags degenerate or empty constructions. Any unresolved grading discrepancy blocks attribution.

## Metrics
- **Primary (per arm, pooled over seeds; paired with frozen by problem):**
  - mean Δf;
  - D (stratum with f̂0 > 0);
  - mean Δπ;
  - mean ΔT (generated tokens);
  - change in per-problem median finished length.
- **Hypothesis-specific:**
  - D_H2 and D − D_H2;
  - the new-finisher length density (f1p1 − f0p0)/Δf;
  - the all-capped stratum's A1 vs π_forced(t̃)·f1;
  - the ratio ΔT_SHUF/ΔT_FS.
- **Accuracy and cost (rule 10, the user's 12-02 trade-off rule):**
  - accuracy and mean charged tokens (prompt + generated) per arm and per frozen budget point;
  - active-parameter tokens (4.0B × tokens);
  - U = 100·acc − 0.5·ktok;
  - the accuracy–tokens plot with all frozen points;
  - training GPU-h reported separately.
- **Traces (rule 13):**
  - finish reasons, cap rate, unparsed rate;
  - </think> position;
  - mean chosen-token log-probability before and after the update;
  - repetition rate in capped attempts.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any sanity, identity, fixture or grader audit fails; E-0102 unusable; K < 6 | Infeasible as designed or run | None | D (repair) |
| All three power families fail at the gate | Infeasible as powered; no training run | None | D (redesign, e.g. larger panel) |
| Arm F mean Δf < 0.10 or not resolved | Update too small for C-0124/C-0125: inapplicable, not falsified | None | A, then P (stronger update or different reward) |
| Applicable; D within ±0.15·Δf and D − D_H2 outside ±0.10·Δf | Completion transfer at base precision | C-0124 consistent (pilot); propose C-0125 refuted | A → P: a finish-reward solution vs the frozen budget points |
| Applicable; D − D_H2 within ±0.10·Δf and D below −0.15·Δf | Training learns forced answering | Propose C-0124 refuted; C-0125 consistent (pilot) | A → P: is the gain beyond budget forcing? (C-0127) |
| D intervals cover both bands, or neither prediction met | Imprecise, or a third mechanism | None | A |
| Arm F·S Δπ resolves in the sign of the frozen covariance; finished lengths fall | Reordering among finished attempts | C-0126 consistent (pilot) | A |
| Arm F·S Δπ resolves opposite to a resolved frozen covariance, with ΔT_FS < 0 | Local reweighting model fails | Propose C-0126 refuted | A |
| Ratio upper bound ≤ 0.25 with ΔT_FS resolved | Token change depends on the reward | Propose C-0128 refuted | A |
| Ratio ≥ 0.75 | Token change is largely optimizer drift; attribution to shortness void | C-0128 consistent (pilot); flag C-0126 attribution | A |
| Any trained arm lies below the frozen forced-answer points at equal tokens | Training is dominated by free budget forcing | Note for C-0127 | A |

Infeasible, falsified and imprecise outcomes are reported separately. No outcome supports a solution. Bucket 0 and bucket 1 stay untouched.

## Budget
- Estimated: 8–18 GPU-h (unmeasured planning estimate), dominated by 9 × K × 64 training rollouts and 9 × 512 evaluation rollouts.
- Max GPU-hours: 20 (above the 16 GPU-h default, justified by the computed power gate and stated falsifiers), including step 0, any E-0102 shortfall rows, the dry run and failures.
- Max wall-clock: 10 hours of execution on gpu-server GPUs 0–7 (runs in parallel, one GPU per run); queue time logged separately.
- Every job runs through the project job wrapper (jobs.jsonl rows with t, cmd, rc, secs, gpus, log). Adapters, rollouts and logs are retained under results/. GPU memory and temporary files are cleaned on exit.

## Pseudocode
```
load E-0102 manifest, frozen rows, grader, audit status; if capability/instrument stop -> INFEASIBLE
if E-0102 stopped only on W-precision: generate its remaining frozen rows (unchanged code)
step0: for each frozen attempt, each t in 2k..16k: own outcome if L<=t else cut, close think, force answer (<=2048 tok)
grade step0; compute pi_forced(t), frozen budget points
simulate MDEs (8 vs 24 per problem, 41 clusters, x1.25); mark families a/b/c powered or not
if none powered: stop, report INFEASIBLE_AS_POWERED
run fixtures; dry-run 1 step (zero-LoRA identity, update-sign check); Codex pre-flight
K = step rule from measured costs; if K<6: stop INFEASIBLE
for arm in [F, FS, SHUF], seed in [11,12,13] (parallel, one GPU each):
    for step in 1..K: sample 8 problems; 8 rollouts each via vLLM+LoRA; reward(arm); Dr.GRPO update (2 minibatches, clip 0.2)
    save adapter; generate 8 eval attempts per panel problem (seeds 101-108)
grade all; Claude audits 30 trained outputs
compute df, D, D_H2, dpi, dT, length quantiles, ratio, intervals, per-seed estimates, accuracy-tokens plot, U, active-param tokens
apply decision table; release GPUs, clean temp files
```
~~~

~~~prereg
# Preregistration — Frozen Qwen3-4B continuation of capped attempts and non-thinking point

- Type: discriminative
- Tier: pilot
- Part and setting: Part B (frozen baseline for training); standard no-check setting; correctness graded offline.
- Target claims: C-0129 (capped frozen attempts rarely finish correct when continued); supplies the non-thinking point of the frozen policy class (C-0127, descriptive only on the development panel).
- Depends on: E-0102
- Question: If the frozen model's capped attempts are given more room, how often do they finish, and how often correctly, compared with attempts that finished within the cap?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0129: low continuation yield | Correct-completion yield q_c·q_y of continued capped attempts ≤ 0.5·π0 (π0 = overall frozen finished precision on the panel) | Lower bound of q_c·q_y ≥ 0.8·π0 |
| Alternative: capped attempts were merely short of room | q_c·q_y ≥ 0.8·π0 | ≤ 0.5·π0 |

```predictions
setting: no_check
model_scope: Qwen3-4B frozen, E-0102 development panel (64 problems x 8 attempts)
primary_metric: correct_completion_yield_ratio  # q_c*q_y / pi0
C-0129:
  yield_ratio_lte: 0.5
  falsified_if: "lower CI of q_c*q_y >= 0.8*pi0"
report_separately: [q_c, q_y, all_capped_problems_pi0_bounds_0_1]
interval: "95% bootstrap, 20000 resamples, clustered by competition source"
power_gate: "MDE of q_c*q_y (2.80*SE from E-0102 capped-attempt counts, Bernoulli worst case p=0.5 per attempt within clusters) must be <= 0.3*pi0, else do not run"
claim_promotion: false
```

## Design
- **Manipulated variable:** the generation budget for attempts capped at 16,384 tokens. Each is continued from its full stored token prefix up to a total of min(28,672, 32,768 − prompt length − 64) generated tokens. Sampling stays as in E-0102, with seed = original seed + 1,000. No tools, no hint and no forced finish.
- **Second arm:** the non-thinking mode (enable_thinking = False), 8 attempts per problem, seeds 1–8, cap 16,384, same sampling as E-0102 (held equal deliberately, not tuned).
- **Controlled variables:** the checkpoint revision, prompts, parser and grader from E-0102.
- **Strongest simple baseline:** the frozen thinking model at 16,384 tokens (E-0102). Forced-answer budget points come from the matched-update pilot if it is complete. All points go on one accuracy–tokens plot.
- **Model and data:** Qwen3-4B; the 64 development problems only.
- **Seeds:**
  - continuation uses one continuation seed for each of E-0102's 8 independent attempts per problem;
  - non-thinking uses seeds 1–8.
  
  These are generation samples; the inference unit is the problem (41 source clusters).
- **Known-answer and sanity tests:**
  - **Continuation identity.** Teacher-forced log-probabilities of the last 256 stored tokens of 5 capped attempts, re-scored through the continuation path, are within a mean absolute 0.02 nats/token of the stored values.
  - **Planted-yield fixture.** A synthetic panel with q_c = 0.5 and q_y = 0.6 is recovered inside the interval.
  - **All-capped handling.** π0 bounds [0, 1] are reported for problems with no frozen finisher.
  - **Charging.** Tokens include the full prefix plus continuation.
  - **Evaluation audit.** Claude audits 10 continued attempts that finished, 5 accepted and 5 rejected.

## Metrics
- **Primary:** q_c (completion probability of continued capped attempts), q_y (correctness given completion), and the ratio q_c·q_y / π0.
- **Secondary:**
  - continued-finish length distribution;
  - repetition rate in still-capped continuations;
  - non-thinking accuracy, finish rate and mean tokens.
- **Cost:** charged tokens, active-parameter tokens (4.0B × tokens), U, GPU-h.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Power gate fails, fixtures fail, or E-0102 has too few capped attempts (< 40) | Infeasible or underpowered | None | A (note), no redesign unless training needs it |
| Upper CI of ratio ≤ 0.5 | Capped mass is mostly unproductive for the frozen model | C-0129 consistent (pilot) | A: finish rewards gain mainly tokens, not accuracy |
| Lower CI of ratio ≥ 0.8 | Capped attempts were mostly short of room | Propose C-0129 refuted | A: a longer cap is a strong frozen baseline for every T06 arm |
| Interval spans 0.5–0.8 | Imprecise | None | A |
| Non-thinking dominates thinking-16k on accuracy at fewer tokens | The frozen class bar is high | Note for C-0127 | A |

## Budget
- Estimated: 1.5–3 GPU-h (unmeasured planning estimate).
- Max GPU-hours: 4. Max wall-clock: 4 hours on one or two gpu-server GPUs.
- Uses the project job wrapper; all rows and logs retained; cleanup on exit.

## Pseudocode
```
load E-0102 rows; compute power gate; if fails or capped<40: stop
fixtures: continuation identity, planted yield
for each capped attempt: continue from stored token prefix to budget; grade
for each problem, seeds 1..8: non-thinking generation; grade
Claude audits 10 continued finishers
compute q_c, q_y, ratio vs pi0 with clustered bootstrap; plot all frozen points on accuracy-tokens
apply decision table; release GPU, clean temp files
```
~~~

~~~brief
**What changed.** The six Part B explanations now have two runnable pilots, and each prediction is tied to a number that will be measured before any training starts.

**Question.** When a small label-free update teaches Qwen3-4B to finish, or to finish short, on MathConstruct (constructive math problems), where does the change in accuracy come from? Does it beat simply cutting the frozen model's thinking short?

**Result.** Two designs, both waiting on the running untrained screen (E-0102, 64 problems × 8 attempts):
1. A training pilot. It first measures how accurate the frozen model is when forced to answer early. It then runs three reward types (finish only, finish-short, and finish-short with rewards shuffled within each problem), each with three training seeds. The outcome splits finishing gains from changes in precision, and real effects from optimizer drift.
2. A cheap frozen check. It continues attempts that hit the 16,384-token cap and adds the non-thinking mode as a baseline.

**Why we think so.** The decomposition is exact algebra. The hypotheses are reasoning only. Verified papers cover forced early answering and reward-independent length change. The only data are 10 unaudited untrained attempts.

**What would prove it wrong.** For forced answering, newly finished answers are much more accurate than the frozen model's forced answers at the same length. For shortness reordering, precision moves against the frozen model's shortness–correctness relation.

**Disagreements.** None yet; the other model reviews at this gate.

**Next.** Queue both pilots: about 8–18 GPU-hours (capped at 20) and about 1.5–3 GPU-hours (capped at 4). If the measured detectable effects are too large, training is cancelled before it runs.
~~~

## Vote

- E-0102 is running and belongs to this thread, so the analysis stage is valid.
- Both new pilots depend on E-0102 and will queue behind it.
- More hypothesis work would wait on the same data, so analysis is the cheapest next step.
- No split: all four training hypotheses are separated by one experiment.

```vote
next: A
focus: [C-0101, C-0124, C-0125, C-0126, C-0128, C-0129]
reason: "Analyze the untrained Qwen3-4B screen (E-0102) when it lands, then the two queued pilots: a three-reward, three-seed LoRA update that separates forced early answering from finishing at base precision and from shortness reordering, and a frozen continuation check of capped attempts."
est_cost_gpu_h: 24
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

Sources:
- [arXiv:2503.20783 — Understanding R1-Zero-Like Training: A Critical Perspective](https://arxiv.org/abs/2503.20783)
- [arXiv:2501.19393 — s1: Simple test-time scaling](https://arxiv.org/abs/2501.19393)
- [arXiv:2506.10947 — Spurious Rewards: Rethinking Training Signals in RLVR](https://proceedings.mlr.press/v306/shao26d.html)