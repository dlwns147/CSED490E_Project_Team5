# E-0110 execution report — T08 S0: fresh no-check reader panel (text vs canonical reader) on MathConstruct

**Summary.** The question was whether reading answers as reference-free canonical objects (reader G) instead of whitespace-stripped boxed text (reader T) changes ASC-2's agreement-stop rate and tokens, and whether the extra merges are true equivalents.

The answer is that the reader is not what makes agreement rare:
- ASC-2's stop rate is 0.240 with G against 0.231 with T. The difference is +0.010, 95% interval [−0.005, +0.027], which is below the 0.05 **kill** threshold for C-0133 (the win needed +0.10).
- All 12 newly merged attempt pairs are true equivalents (0 / 12 inequivalent; Clopper–Pearson upper bound 0.26), so these merges are not an artifact (C-0135 not met).
- G still separates distinct objects: 28 of the 30 sampled residual splits are genuinely different constructions.

The data are 276 fresh gpt-oss-120b MathConstruct instances × K = 3 seeds (211–213), 828 attempts, generated on Slurm RTXPro6000 with 1.78 GPU-h of a 2.0 ceiling. The prereg's fourth seed was dropped by its own budget rule.


## Audit round 0 repairs
**1. Comparator: shortest-of-3, fully charged.** K = 3 here, so the comparator is shortest-of-3, not short-1@4. Two versions are now reported separately (`results/fix1_comparators_partition.json`):
- **Fully charged** (all three attempts run to their own end): accuracy 74.6% [67.1, 81.8], 15.64 ktok, U 66.8 [58.7, 74.5].
- **Conditional cancellation replay** (the other attempts stop when the shortest submits; an assumption, not measured): 74.6%, 9.84 ktok, U 69.7.

Corrected frontier statement. ONE (72.1%, 5.21 ktok, U 69.5) has the highest U among the measured arms at the price 0.5 U per ktok, but **no arm Pareto-dominates ASC2_G**, which has the highest accuracy (75.7%) at 14.9 ktok. The earlier "short-1@4 above both ASC-2 arms" relied on the cancellation replay; fully charged, shortest-of-3 (U 66.8) sits below ASC2_G (68.3).

**2. Mechanism of the ASC2_G − ASC2_T accuracy change (+1.45 points).** The reader changes two things: the agreement stop, and the fallback choice ("latest non-empty read among attempts 3, 2, 1"). The change partitions as:

| Mechanism | Δ accuracy (points) | Rotations with a changed graded output |
|---|---|---|
| Stop decision differs | +0.24 [0.00, +0.61] | 2 gains, 0 losses (14 others: output changed, grade unchanged) |
| Same stop decision, different chosen answer (fallback) | +1.21 [+0.24, +2.54] | 21 gains, 11 losses |

So most of the gain comes from **fallback selection**, not agreement. G's schema check rejects answers that are not valid instances of the required shape:
- non-constructions such as "impossible" or "no such matrix";
- bare arrays without the array environment;
- symbolic families with a free variable.

The fallback then lands on a valid-shaped construction. The earlier report's agreement-only explanation is withdrawn.

**Label audit of the consequential disagreements.** Claude reviewed all 34 rotations in which ASC2_G and ASC2_T output different graded results (`results/fix1_consequential.json`, one note per row). In every case the benchmark label follows the benchmark's own checker; specification validity was not independently established.
- **Gains (23):**
  - 3 non-construction texts;
  - 7 invalid shapes;
  - 1 unparseable `log_{3}{7}`, where G's output `\log_{3}7` is the same value in parseable form;
  - 1 stop on a merged equivalent answer;
  - the rest, a different valid-shaped attempt that the checker accepts.
- **Losses (11):** both outputs are valid-shaped constructions from different attempts, and the checker accepts only T's.

**Withdrawn (audit round 1):** the claim that the +1.45-point gain is artifact-free. The 34-row review checked that benchmark labels follow the benchmark's own checker, not that each output is a valid construction under the specification, and the note on unreduced fractions cited no specification requirement. The accuracy and utility differences are therefore reported only as **benchmark-label summaries**; whether they reflect true validity is not established.

**3. C-0134 (residual splits are distinct valid objects).** The residual sample was drawn among pairs that both readers parse. The audit established **identity** (28 of 30 pairs are different objects), not **validity** as constructions. The statement "C-0134 counts as met" is withdrawn: C-0134 stays **unresolved**, because the identity judgments do not show the split objects are valid constructions.

## What was run
- **Generation.** `rloop job --exp E-0110 -- bash poc/slurm/job.sh experiments/E-0110/code/e0110_lane.sh`: one Slurm RTXPro6000 GPU, 1.78 GPU-h measured. It used the unmodified solver (`tir_submit`, S0 prompt, cap 38k, standard no-check setting) with a 10-row dry run first.
  - Seed 214 was skipped by the preregistered budget rule (projected 2,058 s with 345 s left), so K = 3.
- **CPU phases** (`code/e0110_analyze.py`; Slurm CPU, `--gpus 0`):
  - **kat:** E-0104 frozen-hash and fixture checks, a planted pair, a synthetic planted dA = 0.15, and the frozen manifest_276. The first two attempts failed on an environment issue (rc 1) and were rerun; both passing rows are in `jobs.jsonl`.
  - **labelfree:** reads, stop indicators, dA and dTok, the MDE, and the frozen audit samples. No correctness label was loaded.
  - **dossier**, then **labels:** accuracy, tokens and U, both audits, and `metrics.json`.
- **Readers.** T is P03's boxed-text read with whitespace removed. G is the balanced last box, read by E-0104's frozen validating reader with the instance's public contract-S type and depth, then sorted-key JSON. ASC-2 (P03's rule) stops when the reads of attempts 1 and 2 are equal and non-empty; it is evaluated on the K cyclic rotations.

## Results (95% intervals: problem-source cluster bootstrap, 20,000 resamples)
| Quantity | Prediction | Observed |
|---|---|---|
| C-0133: stop rate, ASC2_G − ASC2_T | win ≥ +0.10; kill < +0.05 | +0.010 [−0.005, +0.027] (rotation dA 0.0097, −0.0049, +0.0273); MDE 0.018 → **kill met** |
| Stop rate, ASC2_G (C-0134) | < 0.35 if agreement stays rare under a sound reader | 0.240 (rotations 0.225 / 0.254 / 0.243): the measured threshold condition holds, but C-0134's second condition (the split objects are valid constructions) is not established, so **C-0134 is unresolved**. The engine's prediction chart for this row shows only the threshold. |
| C-0135: inequivalent share of new merges | > 0.10 would be an artifact | 0 / 12 [CP95 0, 0.26] |
| Accuracy, ASC2_G − ASC2_T | — | +1.45 points [+0.36, +2.87] |
| ΔU, ASC2_G − ASC2_T | — | +1.47 [+0.38, +2.90] |
| Tokens, ASC2_G − ASC2_T | — | −0.045k per problem |

**Arms** (U = 100·acc − 0.5·ktok, generated tokens):

| Arm | Accuracy | ktok | U |
|---|---|---|---|
| ONE | 72.1% [65.1, 78.7] | 5.21 | 69.5 [62.3, 76.4] |
| ASC2_T | 74.3% [67.3, 81.0] | 14.97 | 66.8 [59.0, 74.3] |
| ASC2_G | 75.7% [68.7, 82.4] | 14.93 | 68.3 [60.6, 75.6] |
| shortest-of-3, fully charged (all 3 attempts to their end) | 74.6% [67.1, 81.8] | 15.64 | 66.8 [58.7, 74.5] |
| shortest-of-3 with cancellation (conditional replay, assumption) | 74.6% | 9.84 | 69.7 [61.8, 77.2] |

At the price 0.5 U per ktok, ONE has the highest U. No arm Pareto-dominates ASC2_G, which has the highest accuracy; fully charged, shortest-of-3 (U 66.8) is below ASC2_G (68.3).

**Traces.**
- Attempt endings: 808 submitted, 12 stopped unsubmitted, 8 hit the cap.
- Read kinds over 828 attempts:
  - both readers read the answer: 687;
  - T reads but G rejects: 99;
  - both fail with a box: 32;
  - both fail with no box: 9;
  - T empty but G reads: 1.

  So G rejects 99 answers whose text T accepts. These are invalid shapes under the public schema, which feeds the accuracy gain mainly through the fallback choice (see the mechanism partition).
- Pairs that G separates but T merges: 4. Order-only residuals: 52 of 441 residual split pairs.

**Audits** (Claude, against the public problem specification; `results/adjudication.json` with a note per pair):
- **Merge audit, all 12 new merges, all equivalent.** The differences are:
  - an extra outer pair of parentheses (2);
  - unreduced vs reduced fractions (5/8735 vs 1/1747);
  - LaTeX spacing (3);
  - log identities: log₆11 = ln11/ln6 (×2), (2/3)·log₂3 = log₈9 (×2), and log₃7 written with and without braces;
  - 3/2 vs 1.5.

  None of the merged pairs had discordant benchmark labels.
- **Residual-split audit, 30 sampled pairs: 28 inequivalent, 2 equivalent.**
  - The 2 equivalent pairs are imo-shortlist-2012-c2 g5 (the same unordered set of pairs in another order) and konhauser-2013-1 g4 (decimals that are 6-digit roundings of the same exact radicals). The benchmark grader marked the exact-radical form wrong and the rounded form right, which is a grading inconsistency to note for T08.
  - Order-only pairs on ordered objects (seating orders, sequences) are inequivalent.
  - imo-2016-a5 has two different fractions with equal leading digits, so it is inequivalent.

## Deviations
1. **K = 3.** One seed fewer than the 4 planned: the preregistered budget rule skipped seed 214.
2. **Hardware.** The run used Slurm RTXPro6000 (the same GPU type as gpu-server), per the user's instruction of 12-03, not gpu-server.
3. **Executor hand-over.** The original executor agent stopped on a usage limit after generation and the label-free phase. The dossier, adjudication, labels phase and this report were finished by the main Claude session from the stored files, with the code unchanged.
4. **Failed kat attempts.** Two kat attempts failed on the environment (rc 1) before the passing reruns.
