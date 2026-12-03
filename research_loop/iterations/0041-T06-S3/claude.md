# T06 (Part B), stage S3: competing hypotheses for C-0101

## Summary
C-0101 asks whether label-free reinforcement learning (RL) can make Qwen3-8B use fewer tokens on MathConstruct while keeping its accuracy stable. The project has no Qwen3-8B data on MathConstruct and has never run a training job. The only signal measured so far comes from stored gpt-oss-120b rows: within a problem, the shorter answer is somewhat more often correct. This shortness signal shrinks by about half once termination state (whether the answer finished, stopped without an answer, or hit the token cap) is controlled for.

I propose seven mechanistically distinct hypotheses for what a shortness reward would actually exploit and why accuracy might or might not stay stable:
1. Escaping the token cap.
2. Cutting redundant re-verification after the answer is already found.
3. A difficulty-dependent sign flip, where on hard problems a short answer means giving up.
4. Sharpening toward the model's most common answer.
5. An optimizer artifact.
6. A capability floor that makes "stable accuracy" meaningless.
7. A checker or formatting artifact.

One fresh, fully logged Qwen3-8B screen on MathConstruct (8 samples per problem at a 32k cap) can test six of the seven at once, at an estimated 2–4 GPU-hours. Lower caps can be simulated from the same run by cutting off traces after the fact. Only the optimizer-artifact hypothesis needs a training arm: a shuffled-reward control. My confidence in the hypotheses is low to moderate throughout, because every number specific to Qwen is still unknown.

## Setup and the shared model
- **Target.** C-0101 is the T06 problem: fresh Qwen3-8B low-rank adaptation (LoRA) rollouts on MathConstruct, with problem families disjoint between training and test. The question is whether a label-free reward can lower tokens without lowering accuracy. The comparisons are gold-answer reinforcement learning with verifiable rewards (RLVR), the length-RL methods L1 and ShorterBetter, majority-vote reward as in TTRL, and the untrained model. The setting is the standard no-check one: rewards are label-free, and the MathConstruct checker is used only for offline evaluation.
- **Notation.** For problem x, a response z has length L (thousands of tokens), correctness Y ∈ {0,1}, and termination state T ∈ {finished with a submitted answer, finished without a parsable answer, cap-truncated}. S is its shortness rank within its group of G samples (higher means shorter). R is a reward.
- **Local model.** This is the replicator / KL-tilt model of C-0081 (replicator covariance screens label-free rewards). Under the tilt q_η(z|x) ∝ π₀(z|x)·exp(η·R):
  - dE[Y]/dη = Cov_x(Y,R)
  - dE[L]/dη = Cov_x(L,R)

  This is a distributional prediction, not a theorem about GRPO updates. A shortness reward always gives Cov(L,S) < 0, so tokens fall to first order; whether accuracy stays stable depends on the sign and size of Cov_x(Y,S). [INFER]
- **Termination decomposition, within a problem (law of total covariance):**

  Cov(Y,S) = E_T[Cov(Y,S|T)] + Cov(E[Y|T], E[S|T])

  The first term is the within-termination part; the second is the between-termination part. [INFER]

### Existing evidence
- **Raw shortness signal on gpt-oss-120b.** In pilot P01 (stored rows; pilot tier, unaudited), the within-problem Cov(correctness, shortness rank) on MathConstruct is 0.0103 [0.0047, 0.0162]. This is gpt-oss-120b with tool calls, 276 instances × 12 seeds. After adjusting for termination state it falls to 0.0054 [0.0007, 0.0101]. On Euler and OR it is about 0. [OBS:pilots/P01/README.md] So roughly half of the gpt-oss covariance is between-termination. [INFER]
- **Pairwise version (audited).** In E-0040 (audited stored-trace comparison), the shorter member of a correctness-discordant pair is the correct one 0.661 of the time, against 0.5 by chance. The simultaneous interval is [0.545, 0.770], on MathConstruct. [OBS:C-0054]
- **Why stored rows cannot settle this.** E-0050 (T01's audit of stored MathConstruct metadata) found that the stored rows carry no session lineage. Strictly termination-matched pairs therefore cannot be formed from stored data, and fresh rollouts are required. [OBS:experiments/E-0050/exec_stdout.md]
- **Expected accuracy gain is small.** With the tilt model at η = 0.5, the residual covariance of 0.0054 implies only about +0.27 accuracy points. This is why the merged plan aims at fewer tokens at stable accuracy rather than higher accuracy. [OBS:host/rloop/review/review_codex.md] [INFER]
- **Transfer to Qwen is untested.** The gpt-oss rows used tool-integrated reasoning. Qwen3-8B rollouts are planned in thinking mode, probably without tools. Whether the signal transfers is unknown.

## Hypotheses

### H1 — Escape from the token cap (the termination channel dominates)
1. **Mechanism.** On Qwen3-8B at a fixed cap, responses that hit the cap are the longest ones and are almost always wrong. Raw shortness then correlates with correctness mainly *between* termination states, so a shortness reward helps by teaching the model to finish before the cap, not by teaching it to reason more concisely. Under the decomposition above, the between-termination term is approximately τ_x(1−τ_x)·(E[Y|finished] − E[Y|truncated])·(E[S|finished] − E[S|truncated]), where τ_x is the per-problem truncation rate. [INFER]
2. **Unique prediction.**
   - In the screen, the between-termination share β_T = Cov(E[Y|T], E[S|T]) / Cov(Y,S), averaged over problems, is at least 0.8.
   - When the same 32k-cap traces are cut off after the fact at 8k and 16k, the raw covariance falls steadily as the cap rises. At 32k it should be at most half its value at 8k.
   - In training, a reward that only says "finished before the cap" reproduces at least 80% of raw-shortness RL's accuracy change at matched KL.
3. **Falsified if** β_T is at most 0.5 with an interval excluding 0.8, or the covariance stays roughly flat across caps (ratio of the 32k value to the 8k value at least 0.8).
4. **Evidence.**
   - For: about half of the gpt-oss covariance is between-termination (0.0103 raw versus 0.0054 residual). [OBS:pilots/P01/README.md]
   - For: on Euler, the gain from RESTART (restart a failed attempt, stop at the first submitted answer) comes entirely from replacing 138 of 1,020 first attempts that never finished. [OBS:host/rloop/review/review_claude.md]
   - Against: the residual on gpt-oss is above 0 (lower limit 0.0007), so the termination channel is not everything there. [OBS:pilots/P01/README.md]
5. **Prior: medium.** Qwen3-8B in thinking mode probably hits caps more often than gpt-oss with tools, but this is unmeasured.
6. **If true:** the space becomes budget-aware stopping or finish rewards, close to RESTART in thread T05 (the Part A frontier thread). Any length penalty would do equally well, so the shortness reward would bring nothing new.

### H2 — Redundant re-verification after the answer is found
1. **Mechanism.** In finished responses, a large share of tokens comes *after* the final answer first appears: re-checks, re-derivations and loops. These tokens carry no information about correctness given the problem. Model: L = A + V, where A is the token index at which the final answer first appears and V is the post-answer tail, with V ⟂ Y given (x, A). Shortness RL can remove V for free, while all of the within-finished correctness signal sits in A. [INFER]
2. **Unique prediction.**
   - Among finished responses, the median post-answer fraction φ = V/L is at least 0.3.
   - Cov_x(Y, −V) has an interval containing 0, while Cov_x(Y, −A) is at least as large as the within-finished part of Cov(Y,S).
   - After shortness RL, at least 70% of the token reduction comes from V, and A is unchanged within ±10%.
3. **Falsified if** median φ is below 0.1, or Cov_x(Y, −V) is reliably nonzero (the tail then carries information either way).
4. **Evidence.** ShorterBetter reports 50–80% length cuts at maintained accuracy, and its trace analysis attributes them to less repetition and less excessive self-verification. [FACT:arXiv:2504.21370] Concise Reasoning via RL argues that excess length is a product of RL optimization rather than a need of the task. [FACT:arXiv:2504.05185] No project data on Qwen exists.
5. **Prior: medium.** Matching the "final answer first appears" for constructions (sets, sequences, graphs) needs normalized string matching, so A is measured with error.
6. **If true:** the space becomes reasoning shortening that preserves the answer, for example Codex's answer-marginal constraint (B2 in its review) or an early exit after the answer first appears.

### H3 — Difficulty-dependent sign (on hard problems, short means giving up)
1. **Mechanism.** On easy problems the shorter response is the correct one. On hard problems a short response is a guessed construction or premature commitment, so shortness predicts error there. Model: logit P(Y=1 | S, x) = α_x + γ(p_x)·S, with γ(p) = γ₀ + γ₁·logit(p), where γ₁ > 0 and γ(p) < 0 for small p. A shortness reward then moves accuracy up on easy problems and down on hard ones. The pooled "stable accuracy" hides this redistribution and a loss of coverage. [INFER]
2. **Unique prediction.**
   - In the screen, the per-problem covariance c_x = Cov_x(Y,S) increases with the estimated success rate p̂_x (positive slope), and the mean c_x in the bottom tercile (0 < p̂ ≤ 1/3) is below 0.
   - After training, accuracy and pass@8 drop on the bottom tercile while the top tercile compresses without loss.
3. **Falsified if** the bottom-tercile mean c_x is at least 0 with a lower limit above 0, or the slope interval sits at or below 0.
4. **Evidence.**
   - C-0086 (open question: does shorter-is-right depend on difficulty?) raises exactly this. It may reconcile 0.661 on MathConstruct with a near-zero gain from keep-the-shorter selection on Euler (52.0% versus 51.5%). [OBS:C-0086]
   - The project's literature matrix notes that short-m@k may reverse on hard problems "where short means giving up". [FACT:arXiv:2505.17813]
   - RLVR tends to narrow coverage at large k. [FACT:arXiv:2504.13837]
5. **Prior: medium.** MathConstruct mixes easy and hard construction families, so sign heterogeneity is plausible. Power for the slope is unknown.
6. **If true:** the space becomes a difficulty-gated shortness reward, applied only where label-free agreement indicates a high p̂.

### H4 — Answer-mode sharpening (shortness is a proxy for agreeing with the mode)
1. **Mechanism.** Responses that give the group's plurality answer are both shorter (less exploration and backtracking) and more often correct. Shortness then carries correctness information only *through* membership in the modal answer M. A shortness reward acts like a majority-vote reward: it sharpens the answer distribution, and length falls because entropy falls. [INFER]
2. **Unique prediction.**
   - In the screen, Cov(S, M) > 0, and the partial covariance Cov(Y, S | M) has an interval containing 0.
   - In training, the TTRL majority-reward arm, which has no length term, reduces tokens by at least 50% of the shortness arm's reduction at matched KL. Across problems, the change in tokens tracks the change in answer entropy (rank correlation at least 0.3).
3. **Falsified if** Cov(Y, S | M) stays positive with its lower limit above 0.
4. **Evidence.**
   - Majority-vote self-reward works initially and then collapses to a fixed answer. [FACT:arXiv:2505.21444] [FACT:arXiv:2504.16084]
   - No project measurement links length to mode membership. [SPEC]
5. **Prior: low to medium.** Valid constructions are often non-unique, so modal classes may be singletons. **Untestable** if the modal class has at most one member in more than 70% of groups; the screen reports this.
6. **If true:** "label-free shortness RL" collapses into TTRL. There is no separate method, and the work moves to entropy control.

### H5 — Optimizer artifact (boring)
1. **Mechanism.** Length moves because of how GRPO aggregates its loss and how it clips (per-sequence length normalization, standard-deviation normalization, clipping bias), plus the LoRA/KL setup, not because of what the reward says. Under a reward shuffled within each group, Cov(Y,R) = Cov(L,R) = 0, so the tilt model predicts no first-order change. Any change measures the optimizer's own bias. [INFER]
2. **Unique prediction.** A shuffled-shortness arm (same reward values, randomly permuted within each group) changes mean tokens by at least 50% of the change in the shortness arm, at matched KL and rollouts. Switching to Dr. GRPO aggregation changes the gold-RLVR token trajectory by at least 10%.
3. **Falsified if** the shuffled arm's change in tokens is at most 20% of the shortness arm's, with an interval excluding 50%.
4. **Evidence.**
   - GRPO's normalization inflates length, especially for incorrect outputs, and Dr. GRPO removes the bias. [FACT:arXiv:2503.20783]
   - Random and spurious rewards raise accuracy in Qwen-family models through a clipping bias, but not in Llama or OLMo. [FACT:arXiv:2506.10947] This matters directly because Qwen3-8B is a Qwen-family model.
5. **Prior: medium-high**, given the Qwen-specific spurious-reward evidence.
6. **If true:** no new method follows. A shuffled-reward control and Dr. GRPO aggregation become mandatory baselines, and any shortness method must beat them.

### H6 — Capability floor (boring: "stable accuracy" with nothing to lose)
1. **Mechanism.** If Qwen3-8B without tools rarely solves MathConstruct, most training groups contain no correct response. A shortness reward then acts as a pure length penalty with no correctness content, and accuracy looks "stable" only because it is near zero. The correctness signal scales with E_x[p_x(1−p_x)]. [INFER]
2. **Unique prediction.** In the screen:
   - held-out accuracy is below 10%;
   - the fraction of problems with 0/8 correct is at least 0.6;
   - E_x[p̂(1−p̂)] is below 0.03.

   In training, gold RLVR also shows no accuracy change distinguishable from 0, while every length arm cuts tokens.
3. **Falsified if** accuracy is at least 25% and E[p̂(1−p̂)] is at least 0.08.
4. **Evidence.**
   - State-of-the-art models solve about 54% of MathConstruct. [FACT:arXiv:2502.10197]
   - gpt-oss-120b with tools reaches about 80% on the project set (single attempt 80.2% at 5.17k tokens). [OBS:pilots/P01/README.md]
   - Qwen3-8B on MathConstruct is unmeasured. This overlaps C-0077 (difficulty limits the correctness signal), which thread T01 owns. T06 measures it on Qwen rather than re-deriving it.
5. **Prior: medium.** We don't know yet; the screen settles it.
6. **If true:** change the model or problem pool before any RL, for example easier families or gpt-oss-20b.

### H7 — Checker or formatting artifact (boring)
1. **Mechanism.** Shorter responses change the answer format: they omit the required final block, abbreviate a construction, or put it in a form the checker parses differently. Checker verdicts then move with format, not with the mathematics. The project has a history of checker/statement mismatches on MathConstruct, where the verifier's AUROC went from 0.44 to 0.83 after the grading fix (E-0004). [OBS:CHARTER.md §6]
2. **Unique prediction.**
   - Among finished responses, the parse-failure rate depends on shortness: Cov(parse failure, S | finished) is nonzero.
   - A hand audit of 30 parsed answers that the checker rejected finds at least 20% valid-but-rejected or misparsed constructions.
   - After training, at least 50% of the change in accuracy comes from transitions in parse status.
3. **Falsified if** the audit finds 2 or fewer of 30 defective verdicts and the parse-failure rate is flat in S.
4. **Evidence.** The E-0004 history is evidence for this. Nothing about Qwen output formats is known.
5. **Prior: low to medium.**
6. **If true:** fix the grader and the format contract first (rule 14). Gains measured before that are void.

## Discrimination table
The measurements are:

- **M1.** The fresh Qwen3-8B screen at a 32k cap, with lower caps simulated by cutting traces off after the fact. This cut-off is exact because the cap only stops sampling; it does not change it.
- **M2.** Small KL-matched updates comparing shortness reward, shuffled shortness, and a finish-before-cap-only reward.
- **M3.** A majority-reward arm with the answer entropy of each problem tracked.
- **M4.** pass@8 before and after training, by difficulty tercile (p̂).
- **M5.** A CPU audit of checker verdicts on M1 rows, with labels done by Claude.

| Hypothesis | M1a: β_T share and covariance across caps | M1b: post-answer fraction φ, Cov(Y,−V) | M1c: c_x versus p̂_x slope | M1d: Cov(Y,S\|M), Cov(S,M) | M1e: accuracy, 0/8 fraction, E[p̂(1−p̂)] | M2: shuffled arm, finish-only arm | M3: majority arm Δtokens, Δentropy | M4: pass@8 by tercile | M5: checker audit |
|---|---|---|---|---|---|---|---|---|---|
| H1 cap escape | β_T ≥ 0.8; falls with cap | φ is irrelevant | no prediction | no prediction | accuracy at least moderate | finish-only arm reaches ≥ 80% of shortness Δacc | small | flat | clean |
| H2 post-answer redundancy | β_T < 0.8; flat with cap | φ ≥ 0.3; Cov(Y,−V) ≈ 0 | no prediction | no prediction | accuracy at least moderate | shortness arm cuts V; A unchanged | small | flat | clean |
| H3 sign by difficulty | no prediction | no prediction | positive slope; bottom tercile < 0 | no prediction | mixed problems common | shortness arm Δacc < 0 on bottom tercile | no prediction | bottom tercile drops | clean |
| H4 mode sharpening | no prediction | no prediction | no prediction | Cov(Y,S\|M) ≈ 0; Cov(S,M) > 0 | modal classes non-trivial | no prediction | ≥ 50% of shortness Δtokens; tracks Δentropy | coverage drops | clean |
| H5 optimizer artifact | not testable | not testable | not testable | not testable | not testable | shuffled arm \|Δtok\| ≥ 50% of shortness arm | Δtokens even without length term | no prediction | clean |
| H6 capability floor | covariances ≈ 0 | no prediction | few mixed problems | no prediction | accuracy < 10%; ≥ 60% at 0/8; E[p̂(1−p̂)] < 0.03 | all arms Δacc ≈ 0, including gold | no prediction | ≈ 0 | no prediction |
| H7 checker / format | no prediction | no prediction | no prediction | no prediction | no prediction | Δacc mostly from parse-status transitions | no prediction | no prediction | ≥ 20% defective verdicts; parse failures depend on S |

## The single most discriminating measurement per GPU-hour: M1, the fresh Qwen3-8B screen
- **Design.** Qwen3-8B in thinking mode, G = 8 samples on each MathConstruct instance, 32k cap. Full logging: text, per-token log-probabilities, finish reason, truncation flag, parse status, checker verdict. Lower caps of 8k and 16k are obtained by cutting traces off after the fact. Clustering is by problem family.
- **Cost.** Roughly 2–4 GPU-hours. This is my estimate, not a measurement; the merged plan budgets 1–2 GPU-hours for 4 samples. A 10-row dry run measures throughput first.
- **Coverage.** It tests H1, H2, H3, H4, H6 and, through the M5 audit on the same rows, H7. It also fixes which training arms (M2) are worth paying for.
- **Gaps.**
  - It cannot test H5. The shuffled-shortness arm should therefore be compulsory in any M2 update experiment.
  - **Power (rule 11).** On the P01 design, the interval half-width of 0.0058 implies a standard error of about 0.0029 and an MDE ≈ 2.8 × 0.0029 ≈ 0.008 on P01's rank scale. With 8 samples instead of 12 seeds and clustering by family, the MDE is probably about 0.010. [INFER]

    The screen can therefore detect a raw covariance as large as gpt-oss's (0.0103) only marginally, and **cannot** resolve a residual as large as gpt-oss's (0.0054). The ratio β_T will be imprecise unless the raw covariance is large. The comparison across caps is paired within the same traces, and the descriptive quantities (truncation rate, φ, the floor statistics) will be precise.

    H1 and H2 should therefore be decided mainly by M1a's trend across caps and by M1b. A result of "imprecise" must be kept separate from "falsified".
- **Effect on other threads.** M1 answers C-0086 (the difficulty-dependent sign of shorter-is-right) for Qwen3-8B. It supplies fresh termination-matched data that E-0050 showed stored rows cannot provide for T01's C-0073 (termination explains shortness). It also bears on T05's RESTART story if H1 holds.

## Parking lot
- Whether Qwen3-8B should be run with tool calls to match the gpt-oss rows. This changes what "termination" means and is a design choice for the S4/S6 synthesis, not a hypothesis.

## Sources located this session
- Understanding R1-Zero-Like Training: A Critical Perspective — arXiv:2503.20783
- Spurious Rewards: Rethinking Training Signals in RLVR — arXiv:2506.10947
- Concise Reasoning via Reinforcement Learning — arXiv:2504.05185
- ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning — arXiv:2504.21370
- L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning — arXiv:2503.04697
- Can Large Reasoning Models Self-Train? — arXiv:2505.21444
- MathConstruct: Challenging LLM Reasoning with Constructive Proofs — arXiv:2502.10197
- Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? — arXiv:2504.13837
- Already verified in the ledger: TTRL — arXiv:2504.16084; Don't Overthink it — arXiv:2505.17813

Search result pages: [arxiv.org/abs/2503.20783](https://arxiv.org/abs/2503.20783), [arxiv.org/abs/2506.10947](https://arxiv.org/abs/2506.10947?context=cs), [arxiv.org/abs/2504.05185](https://arxiv.org/abs/2504.05185), [arxiv.org/html/2504.21370v4](https://arxiv.org/html/2504.21370v4), [arxiv.org/abs/2503.04697](https://arxiv.org/abs/2503.04697), [arxiv.org/abs/2505.21444v2](https://arxiv.org/abs/2505.21444v2), [arxiv.org/abs/2502.10197v1](https://arxiv.org/abs/2502.10197v1), [arxiv.org/abs/2504.13837](https://arxiv.org/abs/2504.13837)