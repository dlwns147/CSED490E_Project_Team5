# Thread T06 (Part B, label-free RL of Qwen3-4B on MathConstruct): Stage D, final version after the gate review

**Summary.** The reviewer found problems in the draft's two preregistrations. I checked each against the retained E-0102 records (calibration report, manifest, job log, Codex pre-flight, prior synthesis). I accept the reviewer's points on every issue but two. On C-0126 I take an alternative: I add the reviewer's within-completion-stratum shuffle as a third arm, but keep the full shuffle (C-0128) deferred, because a stratified shuffle cannot serve as a drift control. On the retained training dry run, I make it a hard gate before any counted run, because it cannot exist at design time. The retained calibration also changes the design's feasibility picture, and two findings matter most:

- **Power.** The ±0.15·Δf equivalence band that C-0124 predicts is probably much narrower than anything 64 problems can resolve. The gate must therefore test the actual verdict rules by simulation, not detect a nonzero effect.
- **Budget.** At the throughput measured in calibration, the draft's 8–18 GPU-h estimate was too low. The final design fixes a cost ladder, chosen from measured throughput, and trains only on problems that can give a gradient.

My confidence in the identity and bookkeeping is high. My confidence in any mechanism hypothesis is low: the only data are an unaudited 80-attempt calibration and a 10-row dry run.

## Response to the review

```response
- issue: "C-0124 compares quantities from different populations (precision term on problems with a frozen finisher, bands on finish-rate change over another set); 'all-capped' is a misnomer; 'new-finisher length density' is not identified."
  decision: accept
  reason: "Right on all three. The final design freezes one eligible set E (at least one frozen finisher among 8) from E-0102 before training, computes D, mean finish-rate change m, the bands and their uncertainty on E with equal problem weights, and reports whole-panel accuracy, tokens and U separately. The complement is renamed 'zero observed frozen finishers' (the calibration has 8 of 80 attempts that stopped normally but were unparsed, so F=0 is not 'capped'), and the density becomes a signed change in finished-length mass with no new-finisher reading."
- issue: "The forced-answer baseline has wrong branches (reuses capped attempts at the 16,384 grid point; discards an existing answer prefix), mixes originally-capped and merely still-thinking prefixes, uses pooled substitution for missing predictors, and conflates forced-answer accuracy with precision."
  decision: accept
  reason: "Step 0 is rewritten as a state-based rule: reuse an outcome only if the attempt terminated naturally by the cut; cut and close open thinking (including cap stops at 16,384); preserve and continue an existing answer prefix. The deployable budget-forcing curve (all attempts) is kept apart from the mechanism predictor kappa (correctness given forced completion, originally capped prefixes only). Missing per-problem kappa is bounded in [0,1], never pooled, and the test is applicable only if the resulting bound on the predicted precision term is narrow."
- issue: "The band-separation condition uses an unweighted precision gap and ignores uncertainty in the prediction bands and in the stopping position."
  decision: accept
  reason: "Separation is now assessed with the weighted quantities m and d = mean over E of (kappa_x - pi0_x)*Delta f_x, and the whole pipeline (including the updated median finished length t-tilde, which sets the forced-answer cut) is re-estimated in every bootstrap resample. A result that precisely excludes both bands is reported as 'both approximations fail', separate from 'imprecise'."
- issue: "C-0126 lacks a control that isolates shortness beyond termination (a within-completion-stratum shuffle), and its model predicts a conditional mean while the registered endpoint is a median."
  decision: alternative
  reason: "The reviewer is right that F x S versus F confounds shortness with reward magnitude, so I add arm SHUFW: S values permuted among the finishers of each group, which keeps the finishing incentive identical and removes only the shortness association. I do not replace the full shuffle with it as a drift control, because a stratum shuffle keeps stratum-mean rewards and so still rewards finishing at first order (the prior synthesis kept it as a second, separate control for exactly this reason). C-0128's full-shuffle arm is therefore deferred to its own preregistration. The model-linked endpoint becomes conditional mean finished length; quantiles are descriptive; covariance and outcome use the same equal-weighted problem set; and a registered local-regime criterion (importance-weight effective sample size on frozen finished attempts) must hold before a failed sign prediction counts as falsification."
- issue: "The draft overlooks retained calibration data and has unresolved cluster-count and GPU-accounting provenance."
  decision: accept
  reason: "The draft wrongly said E-0102 had produced no rows. calibration.json holds 80 attempts on 10 problems (9 source clusters) with its gates recorded as passed, planning clusters 42 (not 41), and the job log records the calibration generation job with 0 GPUs. A reconciliation step (R0) is now first in the design: cluster key and count, GPU and lane accounting, immutable checkpoint and tokenizer hashes, the checker-fixture timeouts and accepted mutations flagged by Codex, and retained token-level traces. The calibration's covariance power is not reused for training endpoints."
- issue: "The power simulation lacks length distributions and defensible training-run variance, and gates isolated nonzero effects rather than the joint decision rules."
  decision: accept
  reason: "The simulation now resamples complete attempt records (state, length, correctness) from the frozen panel, models a per-run random shift with a registered sensitivity grid in place of the arbitrary 1.25 factor, and gates on the probability of reaching the correct verdict under planted worlds for the actual decision inequalities. Back-of-envelope arithmetic (below) already suggests the equivalence-type C-0124 test will probably fail this gate at plausible finish-rate changes."
- issue: "Training configuration and total budget are not demonstrated by a retained dry run; minibatch and reward-reuse semantics are ambiguous; the per-trajectory update-sign test is wrong for shared parameters; the step formula omits shortfall cost."
  decision: alternative
  reason: "A training dry run cannot be retained before the design is locked, so it becomes a hard gate that Codex pre-flights before any counted run. The ambiguities are frozen in the prereg itself (two minibatches of 4 problem-groups each, rewards and shuffles drawn once per rollout batch, old log-probabilities recomputed by the trainer, constant loss normalizer). The per-trajectory sign test is replaced by a gradient fixture plus a first-order surrogate-increase check. The step rule becomes a fixed cost ladder driven by measured throughput that charges every prerequisite, and the 16 GPU-h cap stays."
- issue: "The continuation pilot's power ignores source-cluster dependence and baseline-precision uncertainty, over-reads a frozen yield, and lets a failed continuation gate cancel the non-thinking baseline."
  decision: accept
  reason: "The decision now uses the joint contrasts q - 0.5*pi0 and q - 0.8*pi0 under paired cluster resampling, with the gate computed from the cluster bootstrap and an intraclass-correlation sensitivity grid. The conclusion is restricted to the frozen checkpoint and continuation budget (the 'finish rewards gain tokens, not accuracy' inference is removed), and the non-thinking arm has its own execution gate."
```

## Analysis

### What the retained E-0102 records say (correcting the draft)
E-0102 (the running screen of untrained Qwen3-4B, thinking mode, 16,384-token cap, on 64 MathConstruct development problems × 8 attempts) has already produced a calibration stage. It is not yet an audited experiment, and the Codex pre-flight lists blocking defects that must be repaired before the remaining rows are generated. [OBS:experiment/results/calibration.json] [OBS:experiment/results/preflight_codex.md]
- **Counts.** 80 attempts on 10 problems from 9 source clusters. 26 attempts (32.5%) finished with a parsable answer, and 20 of those were correct (precision 0.77 among finishers). Overall accuracy was 25%.
- **Failure kinds.** 46 attempts (57.5%) were cut at the cap; one of them had closed its thinking and was truncated mid-answer. 8 attempts (10%) stopped normally but gave no parsable answer. Mean generated length was 13.3k tokens.
- **Per-problem finish rates.** 5 of the 10 problems had zero finishers, 2 had all 8 finishing, and 3 were mixed (0.75, 0.375 and 0.125). Only 2 of 10 problems had mixed correctness.
- **Planning figures.** The recorded planning cluster count is 42. The job log shows the calibration generation (1.07M output tokens in 921 s of wall-clock on one lane) with the GPU field recorded as 0. Throughput is therefore about 1.2k tokens/s per lane, with the lane's GPU width unverified.
- **Caveat.** The finished-precision, finish-rate and capped-fraction figures above come from 10 problems. The calibration's covariance MDE (about 0.009) is for a different endpoint and says nothing about power for the training contrasts. [OBS:experiment/results/calibration.json]

Two consequences follow. First, groups in which no attempt finishes have F = 0 for every attempt, so group-mean-centred advantages are zero and they give no gradient under the finish-only or the shortness reward. In the calibration about half of the problems are like this. Second, the draft's plan of training on all 64 problems would spend about half of its rollouts on groups that cannot teach anything. [INFER]

### Populations and notation (one frozen eligible set)
For problem x, index 0 is the frozen policy and index 1 an updated policy. F is normal termination before the cap with a parsable answer. f_x = P(F=1|x), π_x = P(correct|F=1,x), and A_x = f_x·π_x. The identity ΔA_x = π0_x·Δf_x + f1_x·Δπ_x is exact. [INFER]
- **Eligible set E.** The problems with at least one frozen finisher among the 8 E-0102 attempts, frozen from E-0102 data before any training run and weighted equally. Every endpoint of the C-0124/C-0125 test is computed on E with these weights. This covers m = mean over E of Δf_x, D = mean over E of (Â1_x − π̂0_x·f̂1_x), and the bands and their uncertainty. Whole-panel accuracy, tokens and U are reported separately.
- **Zero observed frozen finishers (Z0).** The complement of E. It is called this, and not "all-capped", because normal but unparsed attempts also have F = 0. Finite samples with no finisher do not show that the population finish probability is zero, so Z0 is reported separately with no precision estimate and no pooled substitute.
- **Unbiasedness.** Given at least one frozen finisher, π̂0_x is unbiased for π_x. Frozen and updated samples are independent, so D̂ is unbiased on E. [INFER]
- **Selection effect on m.** Selecting E on f̂0 > 0 biases m̂ (by roughly +0.07 for a problem with f0 = 0.1 and 8 attempts [INFER]). The preregistration reports m raw and corrected by the simulated null bias. The bands use the corrected value.
- **Training pool.** Z0 problems give zero advantage in every arm. All arms therefore train on E only (equal for all arms, and chosen from frozen finish indicators, which are label-free). Z0 problems serve as a transfer stratum. Training and evaluating on the same problems is in-sample and labelled so.

### C-0124 (finish-only reward moves mass at base precision) vs C-0125 (premature forced answering)
Arm F (reward = F alone) is the decisive arm. Both claims need a resolved mean finish-rate change m ≥ 0.10 on E.
- **C-0124** predicts |D| ≤ 0.15·m. Equivalently, R1 = D/m lies in [−0.15, 0.15].
- **C-0125** predicts D = D_H2 within ±0.10·m, where D_H2 = mean over E of (κ_x(t̃) − π̂0_x)·Δf_x. Here κ_x(t) is the frozen model's correctness given forced completion, for originally capped frozen attempts of problem x cut at t. t̃ is the updated model's median finished length. This is budget forcing as defined in s1 [FACT:arXiv:2501.19393]. R2 = (D − D_H2)/m lies in [−0.10, 0.10].
- **Why κ and not forced accuracy.** An attempt that finishes after the update has F = 1 by definition, so its comparable quantity is correctness given a parsable forced answer. Forced completion probability is reported separately.
- **Why originally capped prefixes.** The claim concerns runaway attempts. The deployable budget-forcing curve (all attempts, every t) is kept as a frontier baseline.
- **Missing predictors.** Problems lacking a capped frozen attempt or a forced completion at the cut get κ bounded in [0, 1], which turns D_H2 into an interval. The test applies only if that interval's width is at most 0.05·m. Interpolation across the 2,048-token grid is linear, and a t̃ outside [2,048, 16,384] makes the test inapplicable.
- **Separation.** The bands are disjoint only if |d| > 0.25·m, where d = mean over E of (κ_x − π̂0_x)·Δf_x. This is computed with the weighted quantities, not a pooled precision gap. If forced answers are about as accurate as natural finishes, both claims predict D ≈ 0 and the experiment cannot discriminate, so it is dropped before training.
- **Observable length signature (secondary).** The signed change in finished-length mass, f1·p1(t) − f0·p0(t). C-0124 predicts the change matches the frozen finished-length distribution; C-0125 predicts mass piling up near t̃. It does not identify which attempts moved. It is read as consistency with a distributional model only.
- **Power warning (planning arithmetic, not a measurement).** If per-problem SD of D̂ is about 0.2 [SPEC] and E holds about 21 source clusters (about half of 42 [INFER from the 5-of-10 finisher rate]), then MDE_D ≈ 2.80 × 0.2/√21 ≈ 0.12. At m = 0.15 the C-0124 band is only ±0.02, so equivalence cannot be resolved. A rejection of C-0124 needs D below about −0.14, which needs m of roughly 0.3 or more. The gate below decides this from data. [SPEC]

### C-0126 (shortness reward reorders finished precision)
- **Arms.** F×S, with S = (8 − midrank(L))/7 within a group of 8 and F = 0 zeroing capped, unparsed and errored attempts. Its control is SHUFW, in which the S values of each group's finishers are permuted among those finishers (non-finishers stay 0). SHUFW keeps the finishing incentive and the reward multiset, and removes only the link between shortness and the trajectory.
- **Model.** Under local exponential reweighting, dπ_x/dη = Cov_x(Y,S|F=1) and d(mean finished length)/dη = Cov_x(T,S|F=1) < 0 [INFER]. The endpoints are the contrasts FS − SHUFW in (i) conditional mean finished length (the model-linked endpoint; medians are descriptive) and (ii) mean finished precision Δπ.
- **Prediction.** The Δπ contrast has the sign of the frozen mean Cov_x(Y,S|F=1), when that mean's interval excludes zero. Both are equally weighted over the same set E_π, the problems with at least 2 frozen finishers. The finished-length contrast is negative.
- **Local-regime criterion.** For each adapter, teacher-force the frozen finished attempts under the adapter and the base model and compute sequence-level importance weights. If the self-normalized effective sample size ratio is below 0.5, the update is not local and a failed sign prediction is "outside the model's regime", not falsification. When it holds, the importance-weighted prediction of π1 and the mean finished length is compared with the realized values (secondary).
- **Context.** On stored gpt-oss-120b pairs the shorter attempt was correct 66.1% of the time (C-0054, E-0040). It is a different model and only motivates the hypothesis. [OBS:knowledge/INDEX.md]

### Deferred or out of this iteration
- **C-0128 (token change under a full within-problem shuffle).** It needs its own arm at about 1/3 more cost, and the pilot budget cannot carry it. Its full-shuffle control remains the right drift control, since a stratum shuffle still rewards finishing at first order. Known drift sources are GRPO's length bias [FACT:arXiv:2503.20783] and clipping effects under uninformative rewards in Qwen models [FACT:arXiv:2506.10947]. SHUFW covers drift in the finished subpopulation for the C-0126 endpoints. A separate preregistration will cover C-0128 once the first measured throughput shows spare budget.
- **C-0103 (loss on unseen families) and C-0127 (performance null on bucket 1).** Both need bucket-1 evaluation of trained models, which the training-panel pilot cannot provide. The pilot's accuracy–tokens plot shows only in-sample points next to the frozen budget-forcing points.

### Power and budget (rule 11, computed at the gate)
- **Simulation.** Complete attempt records (state, length, correctness) are resampled from E-0102's frozen panel. Under each planted world the updated sample is built by tilting the empirical attempt distribution:
  - H1: finish-only tilt exp(ηF), which leaves finished precision and lengths unchanged.
  - H2: the same mass moved to forced-answer records at κ_x(t̃).
  - H3: new finishers with precision π0 + δ.
  Each world is simulated at planted m ∈ {0.10, 0.15, 0.25}.
- **Run-to-run variance.** A shared per-run shift of log-odds of finishing, N(0, τ²), with τ ∈ {0, 0.25, 0.5} [SPEC]. The 1.25 multiplier is dropped.
- **Gate.** The gate computes the probability of reaching the correct verdict under the registered decision inequalities, not an MDE for a nonzero effect.
  - (a) C-0124/C-0125 test: correct-verdict probability ≥ 0.8 under H1 and under H2, and false-confirmation of the other ≤ 0.1, at planted m = 0.15 and τ = 0.25.
  - (b) C-0126 contrasts: the finished-length contrast is detectable at a planted shift of 800 tokens [SPEC], and the Δπ contrast at a planted Δπ of 0.10 [SPEC].
- **Arm plan from the gate.** Arm F runs only if (a) passes. Arms FS and SHUFW run only if (b) passes. If neither passes, nothing trains (infeasible as powered).
- **Cost ladder.** Throughput is measured in the dry run at production concurrency. The first rung whose projected cost fits is used, and below the last rung the run is infeasible.
  - Rungs: R1 (8 evaluation attempts per problem, K = 8 steps), R2 (6, K = 6), R3 (4, K = 6).
  - Rule: projected cost ≤ 16 − (step 0 + reconciliation + any E-0102 shortfall rows + dry run + 1.0 h failure reserve).
  - At the calibration throughput (about 1.2k tokens/s per lane), a nine-run grid at R2 projects to roughly 20 GPU-h. The draft's 8–18 was understated, and the ladder will most likely land at R3 unless measured production throughput is much higher. [INFER]

## Open questions
1. **Can E-0102 be repaired and finished?** The Codex pre-flight says not to start the remaining rows unchanged (no cumulative-budget enforcement, unresolved checker-fixture timeouts and accepted mutations, missing checkpoint provenance). If E-0102 stops on capability or instrumentation, both pilots are infeasible as designed; if it stops only on its own precision gate, the shortfall rows are generated here.
2. **Will 6–8 LoRA steps move the finish rate by ≥ 0.10?** Unknown; the cheapest check is the pilot's dry run plus arm F itself. A smaller move leaves C-0124/C-0125 inapplicable, not falsified.
3. **Will the Δ-finish gate pass?** My own arithmetic says it likely fails at m = 0.15. If so, arm F is not run and the C-0124/C-0125 discrimination waits for a larger panel or a stronger update.
4. **Contamination of MathConstruct for Qwen3-4B** is unchecked (parking lot).

## Ranked shortlist
1. **Matched-update pilot (C-0125, C-0124, C-0126).** It is the only design here that separates finishing transfer, forced answering and shortness reordering, and its gates decide beforehand which arms are worth training.
2. **Frozen continuation and non-thinking pilot (C-0129; the frozen non-thinking point for C-0127).** About 1–2 GPU-h, with independently gated components.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0147","kind":"observation","title":"E-0102 calibration: low finish rate, mixed groups rare","statement":"In the retained, unaudited calibration stage of E-0102 (untrained Qwen3-4B, thinking mode, 16,384-token cap, 8 attempts on each of 10 MathConstruct development problems from 9 source clusters), 26 of 80 attempts (32.5%) finished with a parsable answer and 20 of those were correct, 46 (57.5%) hit the cap, 8 (10%) stopped normally without a parsable answer, mean generated length was 13.3k tokens, 5 problems had no finisher, 2 had all 8 finishing and only 2 had mixed correctness.","status":"observed","evidence":[{"type":"log","ref":"experiment/results/calibration.json"}],"parents":["C-0101"],"predictions":[],"falsified_by":"The record is revised only if the audited full E-0102 panel or a corrected grader changes these ten problems' attempt labels; later samples on other problems do not revise it.","source":"both"}
{"op":"update","id":"C-0124","status":"hypothesized","predictions":["On a frozen eligible set E (problems with at least one frozen finisher among 8), with equal problem weights, when the mean finish-rate change m (reported raw and corrected by the simulated null selection bias) is at least 0.10 with an interval excluding zero, the ratio R1 = D/m of the precision term D to m has absolute value at most 0.15.","Conditional mean finished length changes by at most 10 percent between the frozen and updated models; quantiles are descriptive."],"falsified_by":"Under the finish-only update with m at least 0.10 resolved above zero on E, the interval of D/m lies entirely below -0.15; an interval entirely above +0.15 is reported as a third mechanism, not as support for forced answering.","notes":"Iteration 62 (stage D, final after gate review): tested by the finish-only arm of the matched three-arm LoRA pilot, only if the simulated joint-verdict power gate passes; otherwise reported as untested because underpowered."}
{"op":"update","id":"C-0125","status":"hypothesized","predictions":["On the same eligible set E, the ratio R2 = (D - D_H2)/m lies within plus or minus 0.10, where D_H2 is the mean over E of (kappa_x - frozen finished precision) times that problem's finish-rate change and kappa_x is the frozen model's correctness given a parsable forced answer on originally capped frozen attempts of problem x cut at the updated median finished length; missing kappa is bounded in [0,1], never pooled, and the test applies only if the resulting interval for D_H2 has width at most 0.05 times m.","The signed change in finished-length mass concentrates near the updated median finished length, as an observable consistent with, not identifying, forced answering."],"falsified_by":"With m at least 0.10 resolved above zero and an applicable D_H2, the interval of D/m - D_H2/m lies entirely outside plus or minus 0.10 on the side of higher precision (D above D_H2 plus 0.10 times m).","notes":"Iteration 62 (stage D, final after gate review): predictor is computed from a state-based frozen forced-answer step (step 0) with forced completion reported separately from correctness given completion; tested in the finish-only arm."}
{"op":"update","id":"C-0126","status":"hypothesized","predictions":["Contrasting the termination-controlled shortness arm with the within-completion-stratum shuffled arm on the frozen eligible set of problems with at least 2 frozen finishers (equal weights), the contrast in mean finished-attempt precision has the sign of the frozen mean within-finished covariance between correctness and shortness when that covariance's interval excludes zero.","The same contrast in conditional mean finished length is negative, even when the mean finish-rate change is below 0.05; quantiles are descriptive."],"falsified_by":"When the update is local (importance-weight effective sample size ratio on frozen finished attempts at least 0.5) and the finished-length contrast is resolved negative, the interval of the finished-precision contrast excludes zero in the direction opposite to a resolved frozen covariance.","notes":"Iteration 62 (stage D, final after gate review): adds a within-stratum shuffle arm so shortness is isolated from the finishing incentive; the model-linked endpoint is conditional mean finished length."}
{"op":"update","id":"C-0128","status":"hypothesized","notes":"Iteration 62 (stage D, final after gate review): not designed this iteration. The full within-problem shuffle is the correct drift control because a within-stratum shuffle still rewards finishing at first order, but its extra arm exceeds the pilot budget at the measured calibration throughput; it needs its own preregistration."}
{"op":"update","id":"C-0129","status":"hypothesized","notes":"Iteration 62 (stage D, final after gate review): tested by the frozen continuation pilot with the joint contrasts of yield minus 0.5 and 0.8 times baseline finished precision under paired source-cluster resampling; conclusions restricted to the frozen checkpoint and continuation budget."}
```

```refs-jsonl
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
```

```concept
flowchart LR
  P["E-0102 frozen panel: 64 problems x 8"] --> R0["R0 reconciliation and eligible set E"]
  R0 --> FC["Step 0: state-based forced-answer curves (frozen)"]
  R0 --> G["Joint-verdict power gate and cost ladder"]
  FC --> G
  G --> U["LoRA update on E only; reward arm (changed): F / F·S / within-stratum shuffled F·S"]
  U --> EV["Fresh eval attempts per problem per run"]
  EV --> M["m, D, D_H2, finished precision and mean finished length contrasts"]
  FC --> M
  M --> V["Accuracy-tokens vs frozen budget points"]
```

~~~prereg
# Preregistration — Matched label-free LoRA update of Qwen3-4B: finish-only vs shortness vs within-stratum shuffled shortness

- Type: discriminative
- Tier: pilot (no claim promotion; registered falsifications are reported and proposed at stage A)
- Part and setting: Part B; standard no-check setting. No checker, judging or self-test at answer time; correctness is graded offline only.
- Target claims: C-0125 (premature forced answering), C-0124 (finish-only completion transfer at base precision), C-0126 (shortness reward reorders finished precision). Parent problem C-0101. C-0128 (full-shuffle drift control), C-0103 and C-0127 are not tested here.
- Depends on: E-0102
- Question: When a small LoRA update of Qwen3-4B is rewarded only for finishing, or for finishing short, do extra correct answers come from attempts finishing at the frozen model's own precision, from forced early answering, or from reordering among finished attempts?
- Execution ownership: Claude implements, runs and grades; Codex pre-flights the dry run and audits. Codex measures nothing.

## Hypotheses under test & predictions
All quantities are on the frozen eligible set E (at least 1 frozen finisher among E-0102's 8 attempts), equal problem weights, unless stated. m = mean Δf; R1 = D/m; R2 = (D − D_H2)/m.

| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0124: finish-only reward moves mass at base precision | Arm F: m ≥ 0.10 resolved; CI(R1) within ±0.15; conditional mean finished length changes ≤ 10% | CI(R1) entirely below −0.15 (entirely above +0.15 = third mechanism) |
| C-0125: premature forced answering | Arm F: CI(R2) within ±0.10 where D_H2 uses κ (correctness given forced completion, originally capped prefixes); signed finished-length mass concentrates near t̃ | CI(R2) entirely above +0.10 |
| C-0126: shortness reorders finished precision | FS − SHUFW: mean finished length contrast < 0 (resolved); Δπ contrast has the sign of frozen mean Cov(Y,S\|F=1) on E_π when that interval excludes 0 | Local update (ESS ratio ≥ 0.5), length contrast resolved < 0, and Δπ contrast excludes 0 opposite to a resolved frozen covariance |

Definitions:
- F = finish_reason "stop" before 16,384 generated tokens with a parsable submitted answer. Y = offline correctness under the E-0102 frozen grader.
- S = (8 − midrank(L))/7 within a group of 8, L = generated tokens (E-0102 definition).
- E = problems with ≥ 1 frozen finisher; E_π = problems with ≥ 2 frozen finishers. Both are fixed from E-0102 rows before any training. Problems that the R0 reconciliation marks grader-unreliable are excluded from primary endpoints and reported in a sensitivity run.
- Z0 = problems with zero observed frozen finishers (not "all capped": unparsed normal stops also have F = 0).
- π̂0_x, f̂0_x from the 8 frozen attempts; D = mean over E of (Â1_x − π̂0_x·f̂1_x); Δπ = mean over problems with finishers in both samples of (π̂1_x − π̂0_x).
- κ_x(t) = P(correct | forced answer completes and parses) for frozen originally capped attempts of problem x cut at t, linearly interpolated on the 2,048-token grid. D_H2 = mean over E of (κ_x(t̃) − π̂0_x)·Δf_x, with missing κ bounded in [0,1] (no pooling). Applicable only if the resulting D_H2 interval has width ≤ 0.05·m.
- t̃ = updated model's median finished length (per run, then averaged). It is re-estimated inside every bootstrap resample.

```predictions
setting: no_check
model_scope: Qwen3-4B, thinking mode, 16384-token cap, MathConstruct E-0102 development panel (64 problems; cluster count to be reconciled in R0, planning value 42)
arms: [F, FS, SHUFW]
training_seeds: [11, 12, 13]
eval_attempts_per_problem: "8, 6 or 4 by the registered cost ladder"
applicability:
  C-0124_C-0125: "m >= 0.10 with CI excluding 0 (raw and null-bias-corrected), AND D_H2 interval width <= 0.05*m, AND |d| > 0.25*m with d = mean_E((kappa_x - pi0_x)*df_x), AND power gate (a) passed"
  C-0126: "power gate (b) passed AND local-regime criterion (ESS ratio >= 0.5) holds for the run"
C-0124:
  R1_abs_lte: 0.15
  falsified_if: "CI(D/m) entirely below -0.15"
C-0125:
  R2_abs_lte: 0.10
  falsified_if: "CI((D - D_H2)/m) entirely above +0.10"
C-0126:
  finished_length_contrast_FS_minus_SHUFW_lt: 0
  dpi_contrast_sign_equals_frozen_cov_sign: true
  falsified_if: "local update, length contrast resolved < 0, CI(dpi contrast) excludes 0 opposite to resolved frozen mean Cov(Y,S|F=1)"
interval: "95% two-way bootstrap, 20000 resamples: source clusters, then training runs within arm (3 per arm; per-run estimates always shown)"
seed_consistency: "a verdict also requires at least 2 of 3 per-run point estimates on the predicted side"
claim_promotion: false
```

## Design
- **Manipulated variable:** the reward used in the update.
  - F (finish only);
  - FS = F × S (termination-controlled shortness);
  - SHUFW: within each group, the S values of the finishers are permuted among the finishers; non-finishers keep 0. This keeps the finishing incentive and the reward multiset and removes the shortness association. Permutations are seeded per step, with states sorted for reproducibility, and drawn once per rollout batch.
- **Controlled variables, identical across arms and fixed a priori (not tuned):**
  - checkpoint and tokenizer hashes recorded by R0, identical to those used for E-0102;
  - LoRA rank 32, α 64, dropout 0, on q/k/v/o/gate/up/down;
  - AdamW, learning rate 5e-5 constant, gradient-norm clip 1.0;
  - Dr. GRPO-style loss: advantage = R − group mean, no std scaling, token-sum loss divided by the constant (trajectories per minibatch × 16,384);
  - group size 8, 8 problems per rollout batch (64 trajectories), split into 2 minibatches of 4 problem-groups (32 trajectories) with one optimizer step each, so no group straddles minibatches; PPO clip ε = 0.2, KL coefficient 0;
  - old-policy log-probabilities recomputed teacher-forced by the trainer at the start of each rollout batch; rewards and shuffles fixed across both minibatches of a batch;
  - training pool = E, sampled by a seeded permutation per epoch (Z0 problems carry zero advantage in every arm);
  - rollout sampling as in E-0102 (temperature 0.6, top-p 0.95, top-k 20, cap 16,384, no tools, thinking on);
  - the same step count K for every run.
- **Strongest simple baselines (measured, same problems):**
  - the frozen model (E-0102's 8 attempts per problem);
  - the frozen state-based budget-forcing points at 2k, 4k, …, 16k tokens from step 0 (no training). The non-thinking point comes from the companion prereg if complete.

  Trained points are placed on the accuracy–tokens plane against the frozen points at equal mean tokens. This is in-sample on the training problems and labelled so. Gold-answer RLVR, ShorterBetter / L1 and TTRL arms belong to a later PoC.
- **Model and data:** Qwen3-4B; the 64 E-0102 development problems (hash buckets 2–4). Buckets 0 and 1 are not touched.
- **Seeds:** 3 independent training runs per arm (training seeds 11, 12, 13 set LoRA init, problem order, rollout sampling and shuffles); evaluation generation seeds 101–108 (first e used). Training runs are replications; evaluation seeds are samples.
- **R0 reconciliation (first, before any generation).** Claude writes one record covering:
  - the source-cluster key and count from the manifest (calibration planning value 42; the draft's 41 is not used);
  - lane and GPU accounting for calibration and any failed or unmatched starts (the job log shows 0 GPUs for calibration generation);
  - immutable checkpoint and tokenizer hashes shared by calibration and every later run;
  - the checker-fixture timeouts and accepted mutations flagged by Codex (imo-shortlist-2023-c2 g4, imo-shortlist-2017-n6 g4/g5, tot-2018-1, imc-2018-6), with affected problems marked grader-unreliable;
  - confirmation that token-level traces (ids, finish reasons, </think> positions) are retained for every E-0102 attempt.

  Any missing item makes the experiment infeasible, not falsified.
- **Step 0 (frozen, no training): state-based forced-answer curves.** For each E-0102 attempt and each cut t ∈ {2,048, 4,096, …, 16,384}:
  1. If the attempt terminated naturally (finish_reason "stop") at L ≤ t, reuse its own outcome, including unparsed normal stops.
  2. If thinking is still open at t (including cap stops at t = 16,384), keep the exact token prefix through t, append the registered closing string "\n</think>\n\n", and generate an answer of up to 2,048 tokens at E-0102's sampling settings.
  3. If thinking closed before t, keep the exact prefix through t including the answer prefix and continue the answer for up to 2,048 more tokens with no extra closing string.

  Retain injected tokens, finish reasons, answer truncation and full cost (prefix up to t plus generated answer). Report, separately: forced-completion probability, correctness given forced completion (κ, on originally capped prefixes), and unconditional accuracy and mean tokens on all attempts (the deployable budget-forcing curve).
- **Power gate (after step 0 and the dry run, before training).** Simulate complete problem-group records resampled from the frozen panel, with a per-run shift of log-odds of finishing ~ N(0, τ²), τ ∈ {0, 0.25, 0.5} [SPEC]. Worlds: H1 (finish-only tilt exp(ηF)), H2 (mass moved to forced-answer records at κ_x(t̃)), H3 (new finishers with precision π0 + δ). Planted m ∈ {0.10, 0.15, 0.25}; resample source clusters and runs as in the final analysis. Gates:
  - (a) arm F runs only if, at planted m = 0.15 and τ = 0.25, the registered decision rules return the correct verdict with probability ≥ 0.8 under H1 and under H2, and the wrong verdict with probability ≤ 0.1;
  - (b) arms FS and SHUFW run only if the finished-length contrast is detectable at a planted 800-token shift and the Δπ contrast at a planted 0.10 [SPEC] with probability ≥ 0.8.

  If neither passes, nothing trains: infeasible as powered. Power at all grid cells is reported.
- **Cost ladder (outcome-independent).** Measure throughput (tokens/s per GPU at production concurrency) and per-step training cost in the dry run. Use the first rung whose projected total ≤ 16 − (step 0 + R0 + any E-0102 shortfall rows + dry run + 1.0 GPU-h failure reserve). Rungs: R1 (e = 8 evaluation attempts per problem, K = 8 steps), R2 (e = 6, K = 6), R3 (e = 4, K = 6). Below R3, stop as infeasible. The gate is re-run at the chosen rung.
- **E-0102 shortfall rule.** If E-0102 stops after calibration only for its own precision gate (capability and instrumentation passed), generate its remaining frozen rows with E-0102's unchanged code after the Codex pre-flight defects are repaired; the cost is charged here. If it stops for capability or instrumentation, this pilot is infeasible.
- **Known-answer and sanity tests (before any run is counted):**
  1. **Zero-LoRA identity.** A B = 0 adapter served through the LoRA path gives teacher-forced token log-probabilities on 10 E-0102 rows within mean absolute 0.02 nats/token of the base path.
  2. **Reward fixtures.** Capped, unparsed and errored attempts get F = 0 and F×S = 0; ties use midranks; SHUFW preserves the multiset of finisher S values per group and leaves non-finishers at 0; shuffle seeds are reproducible.
  3. **Gradient fixture.** On a tiny random-LoRA model, the loss gradient equals a finite-difference gradient, and after one small step the batch surrogate Σ A_i·logπ(τ_i)/normalizer increases. (Per-trajectory log-probabilities need not each move with their advantage under shared parameters.)
  4. **Analysis fixtures on synthetic panels.** Pure exponential tilt by e^{ηF} gives R1 inside ±0.15; a planted forced-answer mixture gives R2 inside ±0.10; a planted Δπ = +0.1 is recovered; the identity ΔA_x = π0Δf + f1Δπ holds exactly; the planted null selection bias of m is recovered by the simulated correction.
  5. **Training dry run (hard gate).** One full rollout-update-adapter-serving-evaluation cycle on 2 problems, with retained logs and measured costs. Codex pre-flights it before any counted run.
  6. **Evaluation audit (rule 14).** E-0102's registered grader audit must have passed. In addition, Claude audits 30 trained-model outputs (10 per arm, seed 11; 5 accepted and 5 rejected finished attempts per arm, preferring attempts shorter than the frozen median finished length) and flags degenerate or empty constructions. Any unresolved grading discrepancy blocks attribution.

## Metrics
- **Primary (per arm, pooled over runs, paired with frozen by problem on E):** m (raw and corrected), D, D_H2 and its bound width, R1, R2, Δπ, ΔL_fin (conditional mean finished length), mean ΔT (generated tokens). The decision uses the jointly bootstrapped R1 and R2.
- **Hypothesis-specific:**
  - signed change in finished-length mass (f1p1 − f0p0)(t);
  - κ and forced-completion probability by cut;
  - the FS − SHUFW contrasts in ΔL_fin and Δπ on E_π;
  - the importance-weight effective sample size ratio per adapter, and importance-weighted predictions of π1 and mean finished length versus realized;
  - the Z0 stratum's A1, f1 and signed finished-length mass, with no precision estimate;
  - median finished length (descriptive).
- **Accuracy and cost (rule 10):** whole-panel accuracy and mean charged tokens (prompt + generated) per arm and per frozen budget point; active-parameter tokens (4.0B × tokens); U = 100·acc − 0.5·ktok; the accuracy–tokens plot with all frozen points; training GPU-h and training tokens reported separately.
- **Traces (rule 13):** finish reasons, cap rate, unparsed rate, </think> position, mean chosen-token log-probability before and after the update, repetition rate in capped attempts.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| R0, a sanity test, fixture, dry run or grader audit fails; E-0102 unusable; below rung R3 | Infeasible as designed or run | None | D (repair) |
| Power gates (a) and (b) both fail | Infeasible as powered; no training | None | D (redesign: larger panel or stronger update) |
| Arm F ran; m < 0.10, unresolved, or D_H2 bound too wide, or \|d\| ≤ 0.25·m | C-0124/C-0125 inapplicable: not falsified | None | A, then P |
| Applicable; CI(R1) within ±0.15 and CI(R2) outside ±0.10 on the higher-precision side... or R2 band excluded | Completion transfer at base precision | C-0124 consistent (pilot); propose C-0125 refuted | A → P: a finish-reward solution vs frozen budget points |
| Applicable; CI(R2) within ±0.10 and CI(R1) below −0.15 | Training learns forced answering | Propose C-0124 refuted; C-0125 consistent (pilot) | A → P: is the gain beyond budget forcing? (C-0127) |
| Applicable; both CIs exclude their bands | Both approximations fail: a third mechanism | Propose both refuted as stated | A → P |
| Applicable; CIs too wide to exclude or confirm either band | Imprecise | None | A |
| FS − SHUFW: Δπ contrast resolves in the frozen covariance's sign and ΔL_fin contrast < 0, local regime holds | Reordering among finished attempts | C-0126 consistent (pilot) | A |
| Same, but Δπ contrast opposite to a resolved frozen covariance, local regime holds | Local reweighting model fails | Propose C-0126 refuted | A |
| ESS ratio < 0.5 | Update not local: outside the model's regime | None | A (smaller step) |
| Any trained arm lies below the frozen budget-forcing points at equal tokens | Training dominated by free budget forcing | Note for C-0127 | A |

Infeasible, falsified and imprecise outcomes are reported separately. No outcome supports a solution. Bucket 0 and bucket 1 stay untouched.

## Budget
- Estimated: set by the cost ladder from measured throughput (not by a prior estimate). At the calibration throughput (about 1.2k tokens/s per lane, lane width unverified) a nine-run grid at R2 projects to roughly 20 GPU-h, so rung R3 is the most likely [INFER].
- Max GPU-hours: 16, including step 0, R0, any E-0102 shortfall rows, the dry run and failures. No exception is requested.
- Max wall-clock: 10 hours on gpu-server GPUs 0–7 (runs in parallel, one GPU per run); queue time logged separately.
- Every job runs through the project job wrapper (jobs.jsonl rows with t, cmd, rc, secs, gpus, log). Adapters, rollouts and logs are retained under results/. GPU memory and temporary files are cleaned on exit.

## Pseudocode
```
R0: reconcile cluster key/count, lane and GPU accounting, hashes, checker-fixture flags, trace retention; any miss -> INFEASIBLE
load E-0102 frozen rows; freeze E, E_pi, Z0 from frozen data only
if E-0102 stopped only on its precision gate: generate remaining frozen rows (unchanged code, defects repaired)
step0: state-based forced-answer curves (3 branches, t in 2k..16k); grade; compute kappa, completion prob, budget points
run fixtures 1-4; training dry run + throughput measurement; Codex pre-flight
cost ladder -> rung (e, K); if none fits: INFEASIBLE
power gate (a),(b) on the chosen rung; decide which arms run; if none: INFEASIBLE_AS_POWERED
for arm in planned arms, seed in [11,12,13] (parallel, one GPU each):
    for step in 1..K: sample 8 problems from E; 8 rollouts each; reward(arm); recompute old log-probs;
        two minibatch Dr.GRPO updates (clip 0.2)
    save adapter; ESS check on frozen finished attempts; generate e eval attempts per panel problem
grade all; Claude audits 30 outputs
compute m, D, D_H2, R1, R2, dpi, dL_fin, contrasts, intervals, per-run estimates, plot, U, active-param tokens
apply decision table; release GPUs, clean temp files
```
~~~

~~~prereg
# Preregistration — Frozen Qwen3-4B continuation of capped attempts and non-thinking baseline

- Type: discriminative
- Tier: pilot
- Part and setting: Part B (frozen baseline for training); standard no-check setting; correctness graded offline.
- Target claims: C-0129 (capped frozen attempts rarely finish correct when continued). Component 2 supplies the frozen non-thinking point for the later C-0127 frontier (descriptive only on the development panel).
- Depends on: E-0102
- Question: If the frozen model's capped attempts are given more room, how often do they finish, and how often correctly, relative to attempts that finished within the cap?
- Execution ownership: Claude implements, runs and grades; Codex pre-flights and audits.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0129: low continuation yield | Correct-completion yield q (= q_c·q_y) of continued capped attempts satisfies upper CI of (q − 0.5·π0) ≤ 0 | Lower CI of (q − 0.8·π0) ≥ 0 |
| Alternative: capped attempts were merely short of room | q ≥ 0.8·π0 | q ≤ 0.5·π0 |

π0 is the overall frozen finished precision on the panel, estimated from the same resampled problems, so its uncertainty enters the contrasts.

```predictions
setting: no_check
model_scope: Qwen3-4B frozen, E-0102 development panel (64 problems x 8 attempts); conclusions restricted to this checkpoint and continuation budget
primary_metric: joint contrasts q - 0.5*pi0 and q - 0.8*pi0
C-0129:
  upper_ci_of_q_minus_half_pi0_lte: 0
  falsified_if: "lower CI of q - 0.8*pi0 >= 0"
report_separately: [q_c, q_y, all_capped_problems_pi0_bounds_0_1]
interval: "95% paired bootstrap, 20000 resamples, clustered by source cluster, resampling q and pi0 together"
power_gate_component_1: "MDE of the contrasts from the cluster bootstrap on E-0102 capped-attempt records, with an intraclass-correlation sensitivity grid {0, 0.3, 0.6}; contrast MDE must be <= 0.3*pi0 at ICC 0.3, else component 1 does not run"
power_gate_component_2: "none beyond capability and token-accounting checks (descriptive point)"
claim_promotion: false
```

## Design
- **Component 1 (continuation).** Each capped attempt is continued from its stored token prefix up to a total of min(28,672, 32,768 − prompt length − 64) generated tokens, with sampling as in E-0102 and seed = original seed + 1,000; no tools, no hint, no forced finish. All-capped problems are retained with π0 bounded in [0, 1].
- **Component 2 (non-thinking baseline), independent gate.** Non-thinking mode (enable_thinking = False), 8 attempts per problem, seeds 1–8, cap 16,384, same sampling as E-0102 (held equal deliberately). It runs whether or not component 1 passes its power gate.
- **Controlled variables:** the checkpoint and tokenizer hashes, prompts, parser and grader from E-0102 (as reconciled in the companion pilot's R0).
- **Strongest simple baseline:** the frozen thinking model at 16,384 tokens (E-0102), and, if complete, the frozen state-based budget-forcing points from the companion pilot. All points go on one accuracy–tokens plot.
- **Seeds:** continuation uses one continuation seed per E-0102 attempt; non-thinking uses seeds 1–8. These are generation samples; the inference unit is the source cluster.
- **Known-answer and sanity tests:**
  - **Continuation identity.** Teacher-forced log-probabilities of the last 256 stored tokens of 5 capped attempts, re-scored through the continuation path, are within mean absolute 0.02 nats/token of the stored values.
  - **Planted-yield fixture.** A synthetic panel with q_c = 0.5, q_y = 0.6 and within-cluster dependence at ICC 0.3 is recovered inside the interval.
  - **Charging.** Tokens include the full prefix plus continuation.
  - **Evaluation audit.** Claude audits 10 continued attempts that finished (5 accepted, 5 rejected).

## Metrics
- **Primary:** q_c, q_y, q = q_c·q_y, and the two joint contrasts with π0.
- **Secondary:** continued-finish length distribution; repetition rate in still-capped continuations; non-thinking accuracy, finish rate and mean tokens.
- **Cost:** charged tokens, active-parameter tokens (4.0B × tokens), U, GPU-h.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Component 1: power gate fails, fixtures fail, or fewer than 40 capped attempts | Infeasible or underpowered | None | A (note) |
| Upper CI of (q − 0.5·π0) ≤ 0 | Capped attempts of this frozen checkpoint rarely finish correct at this budget | C-0129 consistent (pilot) | A |
| Lower CI of (q − 0.8·π0) ≥ 0 | Capped attempts were mostly short of room, for this checkpoint and budget | Propose C-0129 refuted | A: a longer cap is a frozen baseline for every T06 arm |
| Neither condition | Imprecise | None | A |
| Component 2: non-thinking dominates thinking-16k on accuracy at fewer tokens | The frozen-class bar is high | Note for C-0127 | A |

Nothing here is read as evidence about what training can learn.

## Budget
- Estimated: at calibration throughput, continuation of about 300 capped attempts (about 12k tokens each) is roughly 1 GPU-h; non-thinking roughly 0.3–1 GPU-h (unmeasured planning estimate).
- Max GPU-hours: 4. Max wall-clock: 4 hours on one or two gpu-server GPUs.
- Uses the project job wrapper; all rows and logs retained; cleanup on exit.

## Pseudocode
```
load E-0102 rows; verify trace retention (R0 record from the companion pilot)
component 2: fixtures; non-thinking generation seeds 1..8; grade (always runs)
component 1: compute power gate (cluster bootstrap, ICC grid); if fails or capped<40: skip
fixtures: continuation identity, planted yield
for each capped attempt: continue from stored token prefix to budget; grade
Claude audits 10 continued finishers
compute q_c, q_y, q, pi0 jointly by paired cluster bootstrap; contrasts; plot all frozen points on accuracy-tokens
apply decision table; release GPU, clean temp files
```
~~~

~~~brief
**What changed.** The two Part B pilot designs now rest on the real calibration data from the untrained-model screen, and we found that the key finishing-versus-forced-answering test may be too weak to run on 64 problems.

**Question.** When a small label-free update teaches Qwen3-4B to finish, or to finish short, on MathConstruct (constructive math problems), where do accuracy changes come from, and does it beat cutting the frozen model's thinking short?

**Result.** The training pilot now has three reward types (finish only, finish-short, and finish-short with the shortness ranking shuffled among finished attempts). It trains only on problems that give a learning signal. A step 0 and a simulated power check decide beforehand which arms are worth running. A cost ladder keeps it under 16 GPU-hours. The cheap frozen pilot continues capped attempts and adds the non-thinking baseline, each gated separately.

**Why we think so.** The accuracy decomposition is exact algebra. Calibration on 10 problems (80 attempts, not yet audited) shows only 32.5% of attempts finish and 57.5% hit the cap. All hypotheses remain reasoning only.

**What would prove it wrong.** Newly finishing answers being much more accurate than the frozen model's forced early answers, or precision moving against the frozen shortness–correctness relation when the update is local.

**Disagreements.** The reviewing model wanted the stratified shuffle to replace the full shuffle; we added it but kept the full shuffle as a separate, deferred experiment.

**Next.** Queue both pilots: up to 16 and 4 GPU-hours. If the simulated power is too low, the finish-only arm is cancelled before training.
~~~

## Vote

- E-0102 is running and belongs to this thread, so analysis is valid, and both new pilots depend on its repaired completion.
- More idea work would wait on the same data. The cheapest informative step is to analyze E-0102's results once they land.
- No split: one matched pilot separates the three live training hypotheses.

```vote
next: A
focus: [C-0101, C-0124, C-0125, C-0126, C-0129]
reason: "Analyze the untrained Qwen3-4B screen (E-0102) when it lands, then the two queued pilots: a three-reward LoRA update (finish only, shortness, within-stratum shuffled shortness) gated by a simulated power check, and a frozen continuation check of capped attempts."
est_cost_gpu_h: 20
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