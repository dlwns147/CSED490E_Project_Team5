I've read the project files. Below is my S1 (diagnose stage) answer.

# S1 Diagnose — Iteration 37 (main thread, Part A: inference-time methods, standard no-check setting)

**Summary.** I read the charter, the user directives, the claims on focus and the previous synthesis. The previous synthesis wanted a matched comparison on Project Euler, a hinted second attempt against a fresh one, but did not lock it. Two things were missing: a complete budget for every run branch, and a precision plan for each endpoint. I close both gaps here. Where the precision plan rests on assumed inputs, I write it as an explicit formula with those inputs named. The top proposal is a small, fully logged Euler panel that runs first and is enlarged only if needed. As side analyses on the same data, it also measures C-0059 and C-0047 for almost no extra GPU time. The second proposal is a zero-GPU audit of grading on stored discordant pairs. The third is that panel's 0-GPU design and planning step: a power calculation, an exact recount of retry costs and a throughput check. I am fairly confident in the ranking. I am not confident in the GPU-hour figures: they are speculative until a 20-problem throughput run calibrates them.

Terms used throughout:
- **ONE**: keep a single attempt.
- **PHP**: Progressive-Hint Prompting (arXiv:2304.09797). The next attempt sees earlier answers. It stops when two consecutive answers agree and falls back to an earlier answer otherwise.
- **ASC-2**: adaptive self-consistency with two samples, plus a third when they disagree.
- **U** = 100·accuracy − 0.5·(thousands of tokens), with every stage's tokens charged. It is a secondary summary next to the (accuracy, mean tokens) trade-off.
- **Discordant pair**: two attempts at the same problem where exactly one is correct.

---

## Proposal 1 — Matched hinted-vs-fresh Euler panel, two stages (top)

**1. Targets.** The panel addresses three claims:
- C-0085: an open question. It asks whether a second Euler attempt that sees the first answer differs from a fresh second attempt, and how. Candidate routes are changed termination or submission, keeping a correct first answer, or evaluation artefacts.
- C-0088: a hypothesis. The historical hinted-vs-fresh gap is said to come entirely from different execution conditions, so matching conditions would make it zero.
- C-0094: grading flips inside Euler discordant pairs. The panel measures it on complete outputs.

These are side outputs. C-0093 (no within-problem trace information on Euler) belongs to the T03 thread's family. This panel would only *supply data* to T03 and would not analyse it.

**2. What is measured.** Each problem gets m shared first attempts A1, using gpt-oss-120b, Euler's 170 problems, reset sessions and frozen sampling and tool limits. Each A1 gets one fresh second attempt F and one hinted second attempt H, which sees A1's answer. Order and seeds are randomised and frozen.

All of the following are logged:
- full tool inputs and outputs;
- per-call token usage, including retries;
- the final-channel logprobs;
- finish reasons, truncation and submission status;
- whether the H answer equals A1's answer (adoption).

The complete baselines then run their own extra branches on top: full PHP (a further hinted round with stop and fallback), full ASC-2 (a third fresh attempt when needed), PROV2 and CONF-TAIL. They are reported as (accuracy, mean charged ktok) points. This keeps "one hinted continuation" separate from "the PHP baseline", which the synthesis named as a fatal mix-up.

The primary estimand is Δa = E[Y_H − Y_F], here Y is validated correctness. It splits exactly into a rescue term and a preservation term [INFER]:

  Δa = (1−p)(r_H − r_F) + p(b_F − b_H)

Here:
- p = P(Y1 = 1), the first attempt's accuracy;
- r_T = P(Y_T = 1 | Y1 = 0), the rescue rate of arm T;
- b_T = P(Y_T = 0 | Y1 = 1), the breakage rate of arm T.

A third diagnostic is the termination channel: the difference between H and F in the rate of "no parsable submitted answer" or truncation.

**3. Predictions under each hypothesis.**

| Hypothesis | Δa (matched) | Rescue r_H − r_F | Preservation b_F − b_H | Submission-failure rate H vs F | Adoption share (H answer = A1 answer) |
|---|---|---|---|---|---|
| C-0088 pure execution confounding | 0 | 0 | 0 | equal | uninformative |
| Preservation (H keeps correct A1) | > 0 | ≈ 0 | > 0 | equal | high when A1 is right, also high when wrong |
| Rescue via changed termination | > 0 | > 0, concentrated where A1 failed to submit | ≈ 0 | H lower | low where A1 had no answer (nothing to adopt) |
| Grading artefact (C-0048 / C-0094) | recorded > 0, validated ≈ 0 | shrinks after audit | shrinks after audit | — | — |

These rows make different predictions, so the experiment discriminates. Some cells can co-occur, for example preservation plus termination rescue. The decomposition measures each term separately rather than forcing a single winner [INFER].

**4. Smallest setup and precision plan.**

For one first attempt per problem, the per-problem difference D = Y_H − Y_F takes values in {−1, 0, 1}. So s_D² ≈ q, the H/F discordance rate, minus a small squared mean [INFER]. With m first attempts per problem and an intra-problem correlation ρ of D, the problem-level variance is s_D²·(1 + (m−1)ρ)/m. That gives:

  MDE ≈ 2.80 · sqrt(q·(1 + (m−1)ρ)/m) / sqrt(170).

Neither q nor ρ is known for this hinted contrast. Illustrative values (assumed inputs, not measurements) [SPEC]:

| q | ρ | m = 1 | m = 2 | m = 4 |
|---|---|---|---|---|
| 0.30 | 0.3 | 11.8 pts | 9.5 pts | 8.1 pts |
| 0.20 | 0.3 | 9.6 pts | 7.8 pts | 6.6 pts |

These MDEs are large. Precision is the real risk of this experiment. So it runs in two stages:
- **Stage 1, calibration:** 40 random problems × m = 2. This measures q, ρ and throughput. Stage 1 outputs are a pilot: they change no claims, and their sole purpose is planning.
- **Stage 2:** the 170-problem panel runs only if the recomputed MDE for Δa is ≤ 6 points. That threshold is below the historical whole-PHP-vs-ONE gap of +7.6 points. The historical gap is not a prior for Δa, so 6 points is a stated practical target, not a derived effect. If the MDE stays above 6, the panel is not run. It is reported as infeasible-at-budget, and the C-0085 question is parked with the measured q and ρ.

**5. Known-answer checks.**
- Deterministic prompt-construction fixtures: the H prompt contains exactly A1's parsed answer, and the F prompt is byte-identical to the A1 prompt.
- A planted analysis fixture: a synthetic panel with Δa = 0, one with rescue only (+8 points) and one with preservation only (+8 points). The analysis code must recover each within its interval.
- Token reconciliation: on 20 attempts, summed call-level tokens equal the vLLM usage counters, retries included.
- Prerequisite guards: a failed stage-1 job must block stage 2 even when stale passing artefacts exist (this was the E-0049 audit failure).

**6. GPU-hours.**
- Stage 1: about 40 × 2 × (A1 + F + H + PHP/ASC extra branches ≈ 4.5 attempts) × ~11k tokens ≈ 4M tokens.
- Stage 2: about 170 × 2 × 4.5 × 11k ≈ 17M tokens.
- Wall-clock at an assumed 1–2k generated tok/s per GPU under batching: about 1–2 GPU-h for stage 1 and about 5–10 GPU-h for stage 2 [SPEC].

Both stages together fit under the charter cap of 16 GPU-h per experiment. Stage 1 itself replaces these guesses with measured numbers.

**7. Effect on the ledger, and next stage.**
- A precise Δa ≈ 0 after validation supports C-0088. In that case the Euler PHP gain is an artefact of how it was run, and Part A drops hint conditioning as a mechanism.
- A precise Δa > 0 with r_H > r_F concentrated in first attempts that submitted nothing falsifies C-0088. It also points to a termination mechanism that a mathematically modelled no-check method can target. Next stage: S2 (observation and gap) to design that method.
- A precise Δa > 0 from preservation alone means PHP is mostly a "keep A1" filter. A cheaper selector could probably copy that.
- An imprecise result falls under rule 15 ("imprecise"), not "falsified".

## Proposal 2 — Failure-kind rescue and information timing, analysed on Proposal 1's fresh attempts (≈ 0 extra GPU)

**1. Targets.**
- C-0059: fresh second attempts rescue first attempts that ended in an observable process failure at least 10 percentage points more often than first attempts that submitted a wrong answer.
- C-0047: the information that decides whether a second attempt pays arrives mostly after buying it. In symbols, A_early < 2 < A_late, in utility units.

E-0049, the stored-row version, was infeasible: outputs were truncated to 300 characters and retry costs were never logged. Proposal 1's logs remove both defects.

**2. What is measured.**
- On (A1, F) pairs: the rescue rate P(Y_F = 1 | Y1 = 0, z), with z ∈ {process failure, submitted wrong}. Failure takes precedence, and unknown metadata stays unknown.
- The partition ceiling A(P) = Σ_z P(z)·max(E[D | z], 0), where D = 100·S·(Y_F − Y1) − 0.5·K_F. Here S selects F under the frozen shorter-attempt rule, and K_F is F's fully charged cost in thousands of tokens.
- A(P) is computed for an early partition (A1's failure kind × A1 tail-confidence tercile) and for a late partition refined by F's own failure kind.

**3. Predictions.**

| Hypothesis | Rescue gap (failure − submitted-wrong) | A_early | A_late |
|---|---|---|---|
| C-0059 true | ≥ +10 points | could exceed 2 | — |
| C-0047 true | any | < 2 | > 2 |
| Neither: no observable signal | ≈ 0 | < 2 | < 2 |
| Early signal suffices, which falsifies C-0047 | > 0 | ≥ 2 | ≥ 2 |

**4. Setup.** The same data as Proposal 1, with no new generation. The precision of the rescue gap depends on the number of process failures among wrong first attempts, which is unknown. An empty cell is reported as undefined, not as infeasible.

**5. Known-answer check.** A synthetic panel with a planted 15-point rescue gap and a planted ceiling of A = 3.0 U must be recovered inside its bootstrap interval, resampled by problem.

**6. GPU-hours.** 0 marginal.

**7. Effect.**
- The C-0059 result settles whether the failure-kind partition is a basis for an S2 acquisition-gate method.
- A precise A_early < 2 supports C-0047: no pre-purchase gate is worth building on Euler from these features.

## Proposal 3 — Conditional grading audit on stored discordant pairs (0 GPU; labelling by Claude only)

**1. Target.** C-0048: grading or gold defects are concentrated in discordant pairs, which inflates the hindsight headroom of 2.9–14.3 U measured by E-0035, the stored hindsight-headroom analysis. Rule 14 puts this audit first.

**2. What is measured.**
- On Euler, compare 30 recorded-discordant and 30 concordant pairs from E-0035. Sampling is contribution-weighted with recorded inclusion probabilities.
- Each pair is checked blind against the gold answer, the problem specification and the final submitted answer. Final answers are stored even though full traces are truncated.
- The quantity reported is the defect rate in discordant minus the rate in concordant pairs, plus the corrected accuracy part of the headroom.
- The cost part cannot be recovered, because retries were never logged. So only the accuracy half of C-0048 is testable.

**3. Predictions.**

| Hypothesis | Defect rate discordant vs concordant | Corrected accuracy headroom |
|---|---|---|
| C-0048 true | discordant > concordant | falls below 2 U |
| C-0048 false | equal | stays ≥ 2 U |

**4. Known-answer check.** Five planted pairs with swapped labels must be flagged by the blind procedure. They are excluded from the estimates.

**5. Cost.** 0 GPU-h, a few hours of labelling.

**6. Effect.** This audit protects every Part A attribution. Its weakness is the size of what it can change. Euler's grader is an exact-integer match, and the earlier large defect findings were on OR (E-0005/6) and MathConstruct (E-0004). So the expected change on Euler is smaller [INFER]. Proposal 1's own audit of 30 random discordant pairs on complete outputs partly overlaps with this one.

---

## Why the top proposal beats the others

Proposal 1 is the only one that produces new observations under matched, fully logged conditions. Four iterations of stored-row work, E-0049 included, failed because stored rows lack full outputs and retry costs. The latest user directive (12-03) prefers fresh, fully logged generation over more stored-row diagnostics.

The two-stage design caps the risk. Stage 1 costs about 1–2 GPU-h and either confirms the panel is powered or stops it. This avoids repeating the failure mode of locking a design whose power was assumed.

Proposal 2 does not compete with it: it is almost free once Proposal 1 exists. Proposal 3 costs no GPU but can change less on Euler's exact-integer grading, and it cannot touch the cost half of C-0048. It should run alongside the panel, not instead of it.

**Parking lot.** The same fresh panel could feed T01's reward-accuracy estimate (r in p(1−p)(2r−1)) and T04's censoring check, because full outputs are kept. Those analyses belong to their threads.