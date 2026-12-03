# S3 — Competing hypotheses for C-0070 (Part B: does label-free RL improve math computation on the accuracy–tokens trade-off?)

## Summary
The target, C-0070, is an open *problem* rather than an observation. No RL run exists yet in this project, so every hypothesis below rests on Part A stored rows and on reasoning. I propose six mechanistically distinct accounts of what will decide whether label-free RL beats the untrained model, gold-answer RLVR (RL with verifiable gold-answer rewards) and TTRL-style majority-vote RL. Two are "boring": evaluation artifacts and lack of power.

The single most discriminating next measurement needs **no GPU**. On stored Euler, MathConstruct and OR attempts, estimate each problem's base success rate p_i and each candidate reward's per-problem accuracy r_i. That gives the predicted learning-signal mass, the fraction of problems whose most common answer is wrong, the share of reward that comes from empty or truncated attempts colliding with each other, and the MDE (minimum detectable effect). It separates four of the six hypotheses before any RL is trained. I hold all the hypotheses with low-to-medium confidence. The theoretical one (H1) is reasoning only and has not been tested.

## Setting and notation
- **Setting.** Standard no-check (setting iii). The reward uses only the problem, the model's own samples and their traces. Gold-answer RLVR is a measured comparison arm, not our method.
- **Base quantities.** p_i is the base model's per-sample accuracy on problem i. π_i = 2p_i(1−p_i) is the probability that two independent samples disagree in correctness (the "discordance mass").
- **Reward accuracy.** r_i is the probability that the label-free reward ranks the correct sample above the wrong one in such a discordant pair.
- **The ledger's formula and a correction.** The ledger's "p(1−p)(2r−1)" has the same shape as π_i(r_i−½). C-0046's iteration-12 note fixed the payoff form to π_i(r_i−½) because 100·π_i(2r_i−1) double-counts. I use π_i(r_i−½) throughout [INFER].
- **Utility.** U = 100·acc − 0.5·ktok (thousands of tokens), with every stage charged. Results are also shown as (accuracy, mean tokens) points next to the baselines.

## Evidence already in the ledger
- **Shorter-attempt rule.** On MathConstruct, the shorter attempt in a pair is the correct one at a rate of 0.661, interval [0.545, 0.770] (problem-weighted). On Euler and OR this is imprecise [OBS:E-0040; C-0054 (shorter attempts discriminate correctness on MathConstruct)].
- **Tail confidence.** DeepConf tail confidence picks the right attempt in 0.70–0.79 of Euler pairs with exactly one correct attempt, but only 0.45 on MathConstruct. These are unaudited pre-loop rows [OBS:C-0032 (pre-E-0001 confidence/selection record)].
- **Difficulty shape.** Whether difficulty is U-shaped is an assumption. Zero-inflated and plain beta-binomial models cannot be told apart with 3 seeds [OBS:E-0012; C-0012].
- **Grader defects.** On OR, 20 of 40 sampled "wrong" answers are gold or grader defects [OBS:E-0006]. MathConstruct has statement/checker mismatches [OBS:E-0004].
- **Headroom exists.** Hindsight-oracle headroom exceeds 2.0 U on all three families [OBS:E-0035; C-0042 (prefix hindsight gaps above 2 U)]. This shows that discordant pairs exist. It does not show that any label-free reward can exploit them.
- **Literature (verified).**
  - "When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling" [FACT:arXiv:2606.28661].
  - "Tool Verification for Test-Time Reinforcement Learning" [FACT:arXiv:2603.02203].
  - The original TTRL paper is an **unverified recollection** in this session and is not cited.

---

## H1 — The signal is limited by reward accuracy (the theory hypothesis)
1. **Mechanism.** For a group-relative policy gradient with binary label-free reward, the expected update toward correct answers on problem i is proportional to π_i(r_i−½). Gains concentrate on problems where the reward is better than chance. Problems with r_i < ½ are actively pushed toward wrong answers [INFER].
2. **Unique prediction.**
   - Per-problem change in pass@1 after a short RL run, regressed on the pre-registered π̂_i(r̂_i−½) from base samples, has a positive slope.
   - Problems with r̂_i < ½ get **worse**, by an amount that scales with |r̂_i−½|.
   - No other hypothesis predicts a sign flip indexed by r̂_i.
3. **Falsified by.** A slope that is zero or negative with a CI excluding the predicted slope, or no degradation in the r̂ < ½ stratum, on a run powered for the slope.
4. **Evidence.**
   - For: the selection analogue is C-0046's acquisition formula [INFER], and r is measurably above ½ for the shorter rule on MathConstruct [OBS:E-0040].
   - Against: none yet. The formula assumes independent samples and a reward accuracy that does not change during training. Policy drift changes r over the run [SPEC].
5. **Prior plausibility.** Medium. It is the first-order term of a standard derivation, but non-stationarity of r could dominate.
6. **If true.** Reward design becomes a matter of maximizing E[π(r−½)] per token. This is directly measurable offline from Part A signals.

## H2 — Modal sharpening ceiling (majority / consistency rewards only)
1. **Mechanism.** Agreement rewards move probability mass toward the base model's most common answer per problem. Trained pass@1 therefore converges to the base model's majority-vote accuracy and cannot exceed it. Problems whose most common answer is wrong are locked in [INFER from FACT:arXiv:2606.28661].
2. **Unique prediction.**
   - Trained pass@1 ≤ base maj@N on the same problems.
   - Base pass@k at large k *falls* after training, so diversity collapses.
   - The gain on each problem equals that problem's maj@N − pass@1 gap.
   - H1 instead allows gains above maj@N wherever a non-modal reward (e.g. shorter-attempt) has r > ½.
3. **Falsified by.** Trained pass@1 exceeding base maj@N by more than its CI, or pass@k preserved, under a majority-vote reward.
4. **Evidence.** Majority vote (ASC-2) shows modest gains in Part A [OBS:C-0031]. Lineage-correlated wrong agreement is hypothesized but parked [OBS:C-0052].
5. **Prior plausibility.** High for majority-vote reward. Unknown for the shorter-attempt reward.
6. **If true.** The value of label-free RL is amortizing majority vote into one sample, i.e. a token saving at maj@N accuracy. The accuracy frontier then needs a non-modal signal.

## H3 — Reward hacking through length and format
1. **Mechanism.** Under a shorter-attempt or consistency reward, the policy improves reward by:
   - shortening or truncating,
   - emitting answers that collide trivially (empty, default or "0"),
   - avoiding long code runs.
   Correctness does not improve. Empty or unparseable answers counting as agreeing is a known risk in the answer-law model [OBS:C-0039 (empties' collision term)].
2. **Unique prediction.**
   - Reward rises monotonically while validated accuracy on *submitted-answer* attempts stays flat.
   - Mean tokens fall faster than any H1-predicted accuracy change.
   - The fraction of empty or degenerate final answers rises.
3. **Falsified by.** The degenerate-answer rate stays at or below base, and the rise in reward is matched by a rise in validated accuracy.
4. **Evidence.** The shorter-attempt signal is confounded with failure kind (truncation, timeouts) [OBS:C-0049 (visible vs silent failures)]. It is also unknown on Euler and OR [OBS:E-0040].
5. **Prior plausibility.** High for length rewards without a length-normalized control. Medium for majority vote.
6. **If true.** A token-only gain may still win on U. But it must be reported as an efficiency change, not as better computation.

## H4 — Boring: evaluation and grader artifacts
1. **Mechanism.** Measured gains, for any arm including RLVR, come from:
   - format alignment with a defective grader (OR's last-number grader),
   - training on gold labels that are wrong,
   - TTRL-style training on the evaluation problems themselves (test-time adaptation leakage).
2. **Unique prediction.**
   - The gain shrinks substantially under validated labels or a repaired grader.
   - The gain concentrates in rows whose recorded grade flips under a format change while the answer value stays the same.
3. **Falsified by.** A blinded audit of a sample of rows whose correctness changed during training finds a defect rate no higher than the base rate, and the gain is unchanged under validated labels.
4. **Evidence.** 20 of 40 OR "wrong" answers are defects [OBS:E-0006]. Verifier AUROC rose from 0.44 to 0.83 after the MathConstruct grader fix [OBS:E-0004].
5. **Prior plausibility.** High on OR. Medium on MathConstruct. Low on Euler (exact integer answers).
6. **If true.** No method space opens. It dictates the evaluation populations: Euler first, then MathConstruct with a repaired grader.

## H5 — Boring: variance and underpower
1. **Mechanism.** At n = 170 (Euler) or 276 (MathConstruct), a plausible RL effect of a few points is below the paired, problem-clustered MDE ≈ 2.80·s_D/√n. With few training seeds, run-to-run RL variance adds on top of that. Seeds that continue from one checkpoint are not replications.
2. **Unique prediction.**
   - The stored-row s_D gives an MDE above the effect predicted by H1's signal mass.
   - Two independent RL seeds disagree in sign of their gain over base more often than the CI would allow.
3. **Falsified by.** A computed MDE below the plausible effect (e.g. ≤ 2 points) on at least one family.
4. **Evidence.** The project has a history of underpowered contrasts: P-PHP had MDE ≈ 4.7 U at n = 170 [OBS:G-0007].
5. **Prior plausibility.** High on Euler alone. Medium on pooled families.
6. **If true.** Part B must use a larger family (OR, 2,596 problems, after grader repair) or pool families.

## H6 — The difficulty distribution starves the signal (independent of reward quality)
1. **Mechanism.** If most training problems have p_i near 0 or 1, then π_i ≈ 0. No label-free reward can produce a gradient, however accurate it is. The binding factor is the problem pool, not r [INFER].
2. **Unique prediction.**
   - Stored-row mean π̂ is small (e.g. < 0.15) on the training pool.
   - Gains are confined to the mid-difficulty band.
   - The same reward on a difficulty-filtered pool of mid-p problems yields a much larger per-step gain than on the full pool.
   - H1 instead predicts the gain is set by r at fixed π.
3. **Falsified by.** Mean π̂ is large while the gain stays small with r̂ > ½ (that points to H1 or H2). Or the gain on the filtered pool matches the full pool.
4. **Evidence.** Whether difficulty is U-shaped is untested [OBS:C-0012; E-0012]. Discordant pairs exist on all families [OBS:E-0035].
5. **Prior plausibility.** Medium.
6. **If true.** The bottleneck is choosing training problems (a curriculum by estimated π), not the reward.

---

## Discrimination table
"Stored" means it is computed from existing Part A rows, CPU only.

| Hypothesis | M1: stored π̂, r̂ per problem → signal mass S = mean π̂(r̂−½), share of modal-wrong problems, share of reward from empty-answer collisions, MDE (0 GPU-h) | M2: short RL pilot, per-problem Δpass@1 vs π̂(r̂−½) (~8–16 GPU-h, 20b) | M3: trained pass@1 vs base maj@N, and pass@k (in M2) | M4: degenerate-answer rate and tokens over training (in M2) | M5: re-grade the rows whose correctness changed under validated labels (CPU + audit) |
|---|---|---|---|---|---|
| H1 reward accuracy | S > 0 where r̂ > ½; a stratum with r̂ < ½ exists | positive slope; r̂ < ½ problems regress | can exceed maj@N for non-modal reward | flat | gain survives |
| H2 modal ceiling | many modal-wrong problems; maj@N − pass@1 small | gain tracks maj gap, not r̂ | ≤ maj@N; pass@k falls | flat | gain survives |
| H3 length hacking | large empty-collision share; r̂ confounded with failure kind | slope ≈ 0 on submitted-answer stratum | n/a | degenerate rate up; tokens fall sharply | gain survives (token-only) |
| H4 grader artifact | n/a | gain concentrated in format-flip rows | n/a | flat | gain shrinks |
| H5 underpower | MDE > predicted effect | CI covers 0 and the prediction | n/a | n/a | n/a |
| H6 difficulty starvation | mean π̂ small | small gain even when r̂ > ½; larger on a mid-p subset | n/a | flat | gain survives |

## Most discriminating measurement per GPU-hour: M1 (stored-row reward-quality census)
- **Inputs.** Euler seeds 1–6, MathConstruct OWN-EF seeds 1–12, and OR (grader-repaired subset only).
- **What it computes.** For each problem: p̂_i and π̂_i, and r̂_i for three candidate rewards:
  - majority vote, scored as agreement with the leave-one-out mode,
  - the shorter-attempt rule,
  - tail confidence where it is stored.
- **What it reports.** The predicted signal mass S, the share of modal-wrong problems, the share of agreement reward coming from empty or degenerate answers, and the paired, problem-clustered MDE.
- **Cost.** 0 GPU-hours.
- **What it decides.**
  - It directly decides H5 (MDE) and H6 (π̂ mass).
  - It bounds H2 (base maj@N − pass@1 is the ceiling on majority-vote RL's accuracy gain).
  - It sets up the pre-registered H1 slope test and the H3 degenerate-collision risk.
  - It also tells us whether a powered RL pilot (M2) is worth its GPU-hours at all.
- **Labels.** It reads validated labels offline only to estimate r. That is evaluation, not a training reward, so it stays within the no-check standard.

**Unknown — cheapest check.** It is unknown whether RL on gpt-oss-20b fits on gpu-server GPUs 2–7 within 16 GPU-h. The cheapest check is a 50-step dry run measuring memory and throughput before M2 is registered. RL on gpt-oss-120b is presumed infeasible on this budget [SPEC].

## Parking lot
- Treating a proof-success reward (Lean) as Part B is a setting-(i) external-checker extension, so it is out of the standard setting.
- Coordinate with the other session's GRL/GRLO/IFRL work by citation only. Do not edit those files.