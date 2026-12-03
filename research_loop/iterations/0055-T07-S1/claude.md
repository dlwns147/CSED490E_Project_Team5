# Iteration 55, stage S1 (diagnose), thread T07: Part P, generation-side efficiency for natural-language proofs

## Summary

Thread T07 owns C-0102. C-0102 asks whether a method that only changes how gpt-oss-120b *generates* hard competition proofs can raise the number of valid proofs per token. The setting has no checking or judging at answer time, and validity is graded offline. No proof from our own generator exists yet [OBS:knowledge/claims.jsonl C-0102 notes].

I propose three experiments. They depart from iteration 52's design in one important way.

**The planned "coupled-cap" screen does not need a continuation instrument.** A plain `max_tokens` cap does not change sampling. So one generation to 48k tokens per attempt, truncated offline at any cap b, gives exactly the coupled trajectories [INFER]. This removes the "validated continuation instrument" that Codex listed as an unresolved fatal issue.

**The forked token budget is better spent elsewhere.** At 16k tokens, every attempt that is still thinking is forked once: we close the thinking channel and force the model to write its proof. This gives a *within-trajectory, paired* contrast: continue to 48k versus force the proof at 16k, on the same 16k-token prefix. It is the first interventional test that separates three hypotheses:
- "thinking past 16k does real work";
- "long thinking is waste" (C-0107);
- "more thinking degrades the proof" (the causal core of C-0121).

Under stated assumptions it also has better power than the between-attempt late-versus-early contrast (R4) on which the iteration-52 plan rested.

The two other proposals cost no GPU:
- an audit of the stored grader verdicts (C-0111, C-0119), which is a prerequisite under rule 14 and has been planned since iteration 48 but never run;
- a planted-mechanism simulation that settles the two identification conflicts left open in iteration 52 and acts as the known-answer test for the screen.

Confidence: high that the redesign is valid as an instrument. The effect sizes are unknown, so the GPU run is gated on a 10-problem dry run.

Note: the iteration-52 synthesis was recorded with `approved: false` (Codex's check did not pass) [OBS:prev/decision.yaml]. I use the claim statements as they stand in the ledger and do not rely on that synthesis's unapproved reasoning beyond what the claims record.

---

## Vocabulary (used below)

**Attempt quantities**
- **Attempt**: one independent gpt-oss-120b generation for a problem. It has a thinking ("analysis") channel followed by a final proof channel, in OpenAI's harmony format.
- **T**: the total generated tokens at which an attempt finishes naturally. It is censored at 48k.
- **Alive at 16k**: the attempt is still in its thinking channel after 16,000 generated tokens.
- **V**: validity of a submitted proof, graded offline. An attempt with no proof has V = 0.

**The two arms on a trajectory that is alive at 16k**
- **FORCE16**: the proof generated after we close the thinking channel at exactly 16k tokens.
- **CONT48**: the natural continuation of the same trajectory up to 48k.

**Contrasts and summaries**
- **D_cont** (new primary contrast): V(CONT48) − V(FORCE16) on the same trajectory. It is averaged within problem, then across problems.
- **R_LE** (iteration 52's R4): within-problem, precision-weighted validity of attempts finishing between 16k and 48k minus validity of attempts finishing by 16k. These are different attempts.
- **Q′**: recorded mixedness, the mean over problems of S_i(8−S_i)/56, where S_i is the number of valid attempts out of 8.
- **Yield Y(b)**: valid proofs per thousand charged tokens at cap b.
- **U** = 100·accuracy − 0.5·(thousands of charged tokens). Every stage's tokens are charged.
- **Active-parameter-weighted tokens**: tokens × active parameters. That is 5.1B for gpt-oss-120b and 3.6B for gpt-oss-20b [FACT:arXiv:2508.10925].
- **MDE** ≈ 2.80·s_D/√n, with s_D from a problem-clustered bootstrap.

**Claims referenced**
- C-0104: pure cap censoring.
- C-0105: early route lock-in.
- C-0107: long thinking wastes tokens.
- C-0109: few mixed problems.
- C-0110: grading or cost artifacts.
- C-0111: grader false accepts depend on proof length.
- C-0119: grader false accepts are proof-specific.
- C-0120: late-finishing proofs are less often valid.
- C-0121: validity degrades with thinking length reached.

---

## Proposal 1 (top): fresh single-pass 48k screen with a paired forced-proof fork at 16k

**Part P, standard no-check setting. Pilot tier; no claim promotion without the confirm tier.**

### 1. Targets
This proposal targets C-0120, C-0107, C-0121, C-0104 and C-0109. It also answers an open question that is new to the ledger: **does thinking past 16k do useful proof work?**

I suggest entering that question as candidate claim **C-0122**, "thinking past 16k does proof work". Its statement: for gpt-oss-120b on hard proofs, among trajectories still thinking at 16k tokens, letting the trajectory continue to 48k yields a valid proof at least 15 points more often than forcing the proof at 16k. This is the substantive negation of C-0107's waste mechanism.

### 2. What is measured
**Trace data, for each of 100 problems × 8 attempts.** One generation per attempt to a 48k-token cap. We log:
- token IDs;
- the sampled-token log-probability and the top-5 log-probabilities;
- channel boundaries, so thinking tokens and proof tokens are counted separately;
- finish reason, timestamps and sampling seed.

**Forced-proof fork.** For every attempt alive at 16k, we take the exact 16k token-ID prefix, append the harmony end-of-analysis and final-channel header tokens, and generate the proof with a 6k cap. The prefix is passed as token IDs, not re-encoded text. The injection is fixed in advance; there is no prompt-wording search. Attempts that are already in the final channel at 16k are logged as a separate stratum and are not forked.

**Primary readout: D_cont over all trajectories alive at 16k.** A trajectory that does not finish by 48k has V(CONT48) = 0. Membership in this population ("alive at 16k") is observed before the fork, so the contrast is defined without conditioning on anything after the fork [INFER]. Both arms are single draws from the model's conditional distribution given the same prefix, so their difference estimates the causal effect of continuing versus forcing *for that prefix* [INFER].

**Secondary readouts:**
- R_LE (between-attempt);
- D_cont restricted to trajectories that complete by 48k (descriptive, because completion is post-fork);
- Y(16k), Y(48k) and Y(FORCE);
- Q′ with a clustered bootstrap;
- policy replays, each with accuracy, charged tokens, active-parameter-weighted tokens and U, next to the measured baselines (ONE@16k, ONE@48k, first-finished-of-k from the short-m@k family [FACT:arXiv:2505.17813], and RESTART with up to 3 × 16k).

The policy replays are *reported, not adopted*. Proposing a method is not S1 work.

**Grading.** The stored PR-SEL first-reading gpt-oss-120b judge prompt at medium effort is used, frozen after Proposal 2 passes. This judge agreed with OPC human labels on 85.6% of proofs from other generators [OBS:host/PROOF.md PR-SEL5]. Judging is offline only.

### 3. Predictions under the competing hypotheses

| Hypothesis | D_cont (continue minus force, same prefix) | R_LE (late minus early natural, between attempts) | Yield |
|---|---|---|---|
| **C-0122 (thinking past 16k does proof work)** | ≥ +15 points | Not constrained | Y(48k) can exceed Y(FORCE) |
| **C-0107 (long thinking is waste)** | Within ±8 points: forcing at 16k loses nothing | Not constrained | Y(FORCE) > Y(48k) |
| **C-0121, causal core (more thinking degrades the same prefix)** | ≤ −8 points: forcing beats continuing | ≤ −15 points | Y(FORCE) > Y(48k) |
| **C-0120 (late finishers less valid)** | Not constrained | ≤ −15 points | — |
| **C-0104 (pure censoring)** | Not constrained by itself | Within ±8 points. Accuracy gain from 16k to 48k = ℓ_i·p_E,i per problem | — |
| **C-0109 (low mixedness)** | — | — | Q′ ≤ 0.04. Falsified if Q′ ≥ 0.08 with a lower bound above 0.04 |

The joint patterns carry the information:

- **R_LE ≤ −15 and D_cont ≥ +8.** Late attempts are worse because of something already present in their first 16k (an early state, or within-problem heterogeneity), not because extra thinking hurts. This weakens the causal reading of C-0121 and points toward early-state accounts such as C-0105. It does not identify lock-in [INFER].
- **R_LE ≤ −15 and D_cont ≤ −8.** This supports degradation causally. It is the strongest possible support for C-0121.
- **D_cont within ±8, with yield favouring FORCE.** Forcing the proof at 16k saves about the post-16k tokens at no validity cost. This is the observation that would justify an S2/S3 method proposal on budget-forced proof generation, a no-check generation-side change [INFER].

The hypotheses differ on at least one readout, so the experiment is not worthless.

**Novelty.** Forcing an answer early has been studied for final-answer tasks: budget forcing [FACT:arXiv:2501.19393], and answer forcing after each reasoning step [FACT:arXiv:2509.26522, "Entropy After </Think> for reasoning model early exiting"]. Two searches this session found no study of thinking-budget effects on human- or offline-graded *proof validity*. That means "not found", not "does not exist".

### 4. Smallest setup
- **Model:** gpt-oss-120b, high reasoning effort, temperature 1.0 (the model card's default).
- **Problems:** 100 OPC problems drawn by a fixed seed from those with at least 2 human-labelled proofs. The PR-SEL S1 set is excluded, so the grader is calibrated on problems with known labels while the generator's population stays random.
- **Contamination stratification:** problems are split by competition date relative to the model's June 2024 knowledge cutoff [FACT:arXiv:2508.10925]. This tests the recall-mixture alternative: fast, valid recall would give R_LE < 0 and D_cont ≥ 0 only on pre-cutoff problems. Whether OPC has enough post-cutoff problems is unknown. The cheapest check is a zero-GPU lookup of competition years in the stored OPC items. If fewer than 30 are post-cutoff, IMO-ProofBench [FACT:arXiv:2511.01846] fills the stratum.
- **Fork-point rule, fixed before data:** if the dry run shows fewer than 25% of attempts alive at 16k, the fork moves to 8k. This rule reads completion statistics only, never validity.
- **Dry run:** 10 problems × 8 attempts, all logging and grading included.
- **Power gate:** go to the full screen only if the dry-run clustered bootstrap projects MDE ≤ 15 points for D_cont at n = 100. Otherwise expand to the largest n that fits the cap, or stop and record the outcome as *infeasible as designed*.

**Planning illustration, not a gate.** Assume 60 eligible problems with about 3 alive trajectories each, a discordance rate of 0.3 and a within-problem correlation of 0.1. Then s_D per problem ≈ 0.35 and the MDE ≈ 2.8 × 0.35 / √60 ≈ 12.6 points. The between-attempt R_LE needs about 115–146 late completions for 15 points [OBS:knowledge/claims.jsonl C-0120 notes]. The paired design wins because it removes between-attempt variance [INFER]. All of these inputs are [SPEC] until the dry run.

### 5. Known-answer and sanity checks
- **Prefix identity.** For 20 random forks, re-score the 16k prefix and confirm that the token IDs and log-probabilities match the original generation. Any mismatch means the fork is not on the same trajectory, and the run is stopped.
- **Replay equivalence.** On 20 attempts, a separate run with `max_tokens` = 16k and the same seed reproduces the first 16k tokens of the 48k run exactly. This verifies the single-pass coupled-cap claim; vLLM batching non-determinism could break it. If it fails, the claim is downgraded to "statistically equivalent", and that must be stated.
- **Planted effect in the analysis pipeline.** Flip validity labels so that D_cont = +15 on a copy of the dry-run rows. The clustered estimator must recover it inside its interval (shared with Proposal 3).

### 6. Cost
- **Tokens (assumptions):** 800 attempts × about 20k mean ≈ 16M, plus about 300 forks × about 5k ≈ 1.5M, plus grading of about 1,100 proofs.
- **Throughput:** assumed at 1.5–3k output tokens per second per GPU, which gives about 3–6 GPU-h. This is [SPEC]; the dry run measures it.
- **Hard cap:** 12 GPU-h, below CHARTER's 16 GPU-h per experiment. The dry run costs about 0.6 GPU-h.
- **Hosts:** gpu-server GPUs via `python -m rloop job`, with GPU memory and temporary-file cleanup in the wrapper.

### 7. What each outcome changes

| Outcome | Ledger change | Next stage |
|---|---|---|
| D_cont ≥ +15 with lower bound > 0 | C-0122 gains pilot support; C-0107's waste mechanism is contradicted for this model and cap; thinking caps are dead as a Part P method | S2/S3: method search moves to allocation or restart across attempts |
| D_cont within ±8, MDE ≤ 15 | C-0122 falsified at this cap; C-0107 gains support | S3 → S4: budget-forced proof generation becomes a method candidate, tested on U against ONE@16k, ONE@48k and first-finished-of-k |
| D_cont ≤ −8 | C-0121's causal core gains support; C-0120 is read causally if R_LE ≤ −15 as well | Same as the previous row, with stronger motivation |
| R_LE within ±8 (MDE ≤ 15) | C-0120 falsified only; C-0104 is consistent | No effect on C-0105 or C-0107 |
| Any interval wider than ±MDE | Recorded as *imprecise*, not falsified | Decide on expansion using the dry-run variance |
| Q′ result | Applies the C-0109 rule as registered | — |

Pilot results do not promote claims. Promotion needs the confirm tier.

---

## Proposal 2: zero-GPU audit of the stored grader verdicts (C-0111, C-0119; prerequisite for C-0110)

### 1. Targets
C-0111, C-0119, and the evaluation-first gate (rule 14) for Proposal 1.

### 2. What is measured
The stored PR-SEL runs hold about 2,800 OPC proofs with human labels and gpt-oss-120b first-reading verdicts: S1 458, S2test 470, S3 916, S4 1,418 [OBS:host/PROOF.md PR-SEL, PR-SEL3, PR-SEL6]. On these we compute:
- **false-accept rate by within-problem length tercile** (C-0111 registered criterion d_f, clustered by problem);
- **one-way intraclass correlation of false accepts across problems** (C-0119);
- **false-accept rate by source generator model**, as a proxy for whether the judge is biased toward a style.

**Arm-bias check on the dry run.** This is the C-0110 artifact specific to D_cont. Claude adjudicates all FORCE16 proofs and a matched number of CONT48 proofs, blinded to arm. Arm markers are stripped; the forced proofs' possibly hedged style cannot be hidden, and this is stated. The output is the per-arm difference between grader and adjudicator. Claude's adjudication is not independent ground truth [INFER].

### 3. Predictions

| Hypothesis | Length-tercile false-accept difference d_f | False-accept ICC |
|---|---|---|
| C-0111 true | at least 10 points, interval excludes 0 | — |
| C-0111 false | under 5 points, interval inside ±8 | — |
| C-0119 true | — | below 0.3 |
| C-0119 false | — | lower bound above 0.5 |
| Arm bias present (C-0110 for D_cont) | — | grader-minus-adjudicator accept rate differs by at least 10 points between FORCE16 and CONT48 |

### 4. Setup, check and cost
- **Setup:** stored rows only. The CPU script runs in minutes; adjudication is Claude's tokens only.
- **Known-answer check:** plant a 15-point tercile difference by flipping labels in a copy of the data, and check that it is recovered.
- **Cost:** 0 GPU-h.

### 5. What each outcome changes
- **Length-dependent or arm-dependent false accepts found:** the Proposal 1 grader gets a second reading (stored OPC-R1-8B, 79–82% agreement [OBS:host/PROOF.md PR-SEL5]). D_cont is then reported with sensitivity bounds, and the confirm tier requires blinded adjudication of every discordant pair.
- **Neither found:** the grader is frozen as is. C-0111 is falsified on the stored instrument only, because those proofs come from other generators.

---

## Proposal 3: planted-mechanism simulation (resolves the iteration-52 identification conflicts)

### 1. Target
The two iteration-52 conflicts:
- what the screen can separate;
- whether the matched-proof-length contrast diagnoses anything.

It also chooses between R_LE, G and W, now alongside D_cont.

### 2. What is measured
Synthetic trajectories, with parameters taken from the dry run (completion-time distribution, base validity), under seven planted mechanisms:
1. pure censoring;
2. degradation with thinking tokens reached;
3. constant per-step hazard with informative stopping;
4. route lock-in with route-dependent duration;
5. recall mixture (fast recall vs slow derivation);
6. thinking does work;
7. no effect.

For each mechanism we compute every readout and its clustered MDE at n = 100, and report a confusion matrix of mechanism versus readout pattern.

### 3. Predictions

| Position | Predicted confusion matrix |
|---|---|
| Iteration-52 candidate A ("the screen separates five of six") | Near-diagonal for mechanisms 1–5 using R_LE plus the length-matched contrast |
| Iteration-52 candidate B ("only censoring vs not") | R_LE separates mechanism 1 from the rest, and nothing more |
| This proposal | D_cont separates mechanism 2 (negative) from 5 and 6 (positive) and from 1 and 7 (near zero). It does not separate 4 from 6 |

### 4. Setup, check and cost
- **Setup:** CPU only, about 1 hour.
- **Known-answer check:** mechanism 7 yields every interval covering 0 at the nominal rate (95% ± 2% over 1,000 replications).
- **Cost:** 0 GPU-h.

### 5. What each outcome changes
- Picks the primary endpoint for the Proposal 1 confirm tier.
- If the length-matched contrast fails to separate mechanisms 2 and 3, C-0121's between-attempt prediction is marked non-diagnostic and C-0121 is tested only through D_cont.
- The C-0105 fork registration stays deferred unless mechanism 4 becomes separable.

---

## Why the top proposal beats the others

Proposals 2 and 3 cost no GPU. They run first and do not compete with Proposal 1 for budget. But they only refine the *instrument*: neither produces an observation about our generator.

Proposal 1 is the only one that measures anything about gpt-oss-120b's proofs, and it does three things the iteration-52 plan did not:
1. **It removes an unresolved fatal issue.** Single-pass generation already gives exactly coupled caps, so there is no continuation instrument to validate.
2. **It replaces an associational contrast with a paired interventional one.** D_cont is defined before the fork, and its projected MDE (about 13 points, [SPEC] until the dry run) is below the 15-point effects the claims register. The between-attempt R_LE needs 115–146 late completions for that MDE.
3. **It is the only readout that maps directly onto a candidate no-check method:** forcing the proof at a thinking cap. One run therefore tells us both why tokens are wasted and whether a generation-side cap can save them. That is the CHARTER question, on the accuracy–tokens trade-off against measured single-attempt and first-finished-of-k baselines.

## Parking lot (in scope, not now)

A gpt-oss-20b arm (3.6B active parameters [FACT:arXiv:2508.10925]) on the same 100 problems would put the smaller model on the active-parameter-weighted cost frontier, as the 12-03 directive asks. It adds about 2 GPU-h [SPEC]. I defer it until the dry run shows the 120b screen is powered.

```refs-jsonl
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2508.10925","title":"gpt-oss-120b & gpt-oss-20b Model Card"}
{"id":"arXiv:2509.26522","title":"Entropy After </Think> for reasoning model early exiting"}
```

Sources:
- [s1: Simple test-time scaling (arXiv:2501.19393)](https://arxiv.org/abs/2501.19393)
- [gpt-oss-120b & gpt-oss-20b Model Card (arXiv:2508.10925)](https://arxiv.org/pdf/2508.10925)
- [Entropy After </Think> for reasoning model early exiting (arXiv:2509.26522)](https://arxiv.org/pdf/2509.26522)
- [The Open Proof Corpus (arXiv:2506.21621)](https://arxiv.org/html/2506.21621v2)