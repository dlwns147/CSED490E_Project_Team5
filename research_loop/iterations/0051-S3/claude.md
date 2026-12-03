# S3: Competing hypotheses for the hinted-versus-fresh Euler contrast (main thread, iteration 51)

## Summary

The target is one historical number. On 170 Project Euler problems with gpt-oss-120b, Progressive-Hint Prompting (PHP) scored 59.4% at 23.5k generated tokens per problem. The single attempt it started from (ONE) scored 51.8% at 10.0k tokens. Only one PHP run exists and it has not been audited. Three focus claims bear on this gap:
- **C-0085:** an open question asking how hinted second attempts differ from fresh ones.
- **C-0088:** the hypothesis that the gap comes from different execution conditions, not from the hint.
- **C-0048:** the hypothesis that grading or cost-accounting errors inflate the gap.

I propose six mechanistically distinct hypotheses:
- **H1:** the gain comes from PHP's control flow (extra attempts, stop on agreement, fallback), not from the hint.
- **H2:** the hint makes the model keep correct answers more often than wrong ones (selective preservation).
- **H3:** any hint, whatever its content, makes the model finish and submit more often (termination).
- **H4:** the hint hands back an answer the first attempt wrote but never submitted (commitment relay).
- **H5:** PHP's rounds ran under different execution conditions (C-0088).
- **H6:** grading and cost accounting are biased (C-0048).

Reading `poc/php_eul.py` turned up something the earlier records did not state. PHP's first attempt and its fallback get credit for a final answer that was never submitted, but its hinted rounds count only submitted answers. That asymmetry gives H4 and H6 specific, testable predictions.

The measurement with the most discrimination per GPU-hour costs zero GPU-hours. It replays, from the six stored seeds, a hint-free copy of PHP's exact control flow, split by how the first attempt ended. I am moderately confident in this ranking. I am not confident in any single mechanism yet: the existing evidence is a single PHP seed. No architecture or method change is proposed.

**Setting and part:** Part A (inference-time answering), standard no-check setting. Gold answers are used offline only.

## What the target actually is (from the code and records)

**The historical PHP procedure** (`~/SJ/POSTECH/nlp/poc/php_eul.py:13-46`) [OBS:poc/php_eul.py]:
- **First attempt:** the stored seed-5 attempt. Its parsed `final` becomes the first hint even when the attempt never called `submit` (line 35).
- **Rounds:** up to two rounds with the hint sentence "(Hint: The answer is near to {h}.)". The hint lists every previous non-empty answer, or `unknown` if there is none.
- **What counts:** a round's answer counts only if its finish status is `submitted` (line 39).
- **Stopping:** stop when a round's answer equals the previous answer.
- **Final answer:** the last submitted round answer. If no round submitted, PHP falls back to the first attempt's parsed final, again credited without submission (line 46).
- **Tokens:** the first attempt plus all rounds. Failed retries are not included.

**Recorded numbers** (from the stored E-0049 report, which is a recorded-label, recorded-cost descriptive panel only) [OBS:experiment/results/report.json]:

| Arm | Accuracy | Generated tokens per problem | Runs |
|---|---:|---:|---|
| ONE, six seed rotations | 51.47% | 10.50k | 6 rotations |
| ASC-2 (two samples; a third only on disagreement) | 54.80% | 27.20k | 6 rotations |
| PHP | 59.41% | 23.54k | one run (round seed 73, first attempt = seed 5) |
| ONE on seed 5 (PHP's comparator) | 51.76% | 9.99k | one run |

- **Utility gap:** PHP minus seed-5 ONE is +7.65 accuracy points for +13.56k tokens. That gives U = 7.65 − 6.78 = +0.87 utility units, where U = 100·acc − 0.5·ktok [INFER].
- **How stored first attempts ended:** of 1,020 stored first attempts (170 × 6), 783 submitted, 233 stopped without submitting, and 4 hit the length cap. The failure tally lists 237 as `not_submitted`. So roughly 23% of first attempts have no submitted answer [OBS:experiment/results/inventory.json].
- **Fresh data from E-0100:** this is T05's fresh Euler run with fully logged seeds 21–26. ONE scored 50.7% at 10.53k tokens. RESTART (a fresh second attempt only when the first did not submit; every attempt is capped at 38k tokens) scored 53.3% at 14.28k tokens. The paired gain is +2.65 points [1.57, 3.82] over 170 problems with overlapping rotations; it has not been independently audited [OBS:RESEARCH.md] [OBS:host/rloop/iterations/0049-T05-S1/claude.md].
- **Earlier hint experiments:** the recorded summary of E-0013/E-0014 says PHP's Euler gain came through "fallback copying of the hint plus adoption". It also says a wrong hint helps through "any number", not through closeness [OBS:CHARTER.md §6].

**Status of the zero-GPU admission diagnostic registered last iteration:** it was "rejected twice, applied anyway" and has no results on record [OBS:STATE.yaml]. Nothing below depends on it.

## Hypotheses

Notation used throughout:
- For problem *i*, write a fresh attempt's outcome probabilities as:
  - c_i: submits a correct answer;
  - w_i: submits a wrong answer;
  - n_i = 1 − c_i − w_i: submits nothing;
  - u_i: submits nothing, but its parsed final is correct (u_i ≤ n_i).
- Strata of the first attempt:
  - **C:** submitted and correct;
  - **W:** submitted and wrong;
  - **N_f:** not submitted, with a non-empty parsed final;
  - **N_0:** not submitted, with an empty final.

### H1 — The gain comes from PHP's control flow, not the hint (the "boring" comparator-imbalance hypothesis)

1. **Mechanism.** PHP spends about 2.35 attempts per problem against ONE's 1 [INFER from the token ratio]. Its stop-on-agreement rule works as a weak agreement selector. Its last-submitted rule plus fallback turns non-submissions into submissions. A hint-free copy with the same control flow (call it CLONE) would earn the same gain.
   - Model, assuming independent attempts, no collisions between wrong answers, and u = 0 (derived by enumerating the cases of `php_eul.py`'s rules):

     Δ_i = A_CLONE,i − A_ONE,i = c_i[(1 − c_i)(1 − w_i) + n_i²] ≥ 0

   - Example values (arithmetic only): (c, w, n) = (0.5, 0.3, 0.2) gives Δ = 0.195; (0.9, 0.05, 0.05) gives 0.088; (0.1, 0.5, 0.4) gives 0.061.
   - Collisions between wrong answers and parsed-final credit u_i lower Δ_i.
   - Expected CLONE cost is 1 + (2 − P(stop after round 1)) attempts. P(stop after round 1) is about E[c_i(c_i + u_i)] plus wrong-answer collisions [INFER].
2. **Unique prediction.** A stored-seed replay of CLONE gets within the replay's error of PHP's 59.4%. CLONE − ONE is about +7.6 points and PHP − CLONE is about 0, in every stratum. CLONE's token cost is close to ASC-2's (about 26–27k), not below it. Every other hypothesis predicts CLONE < PHP.
3. **Falsified by.** A replay in which CLONE − ONE has an upper confidence bound clearly below PHP − ONE. The comparison is limited by PHP's own single-seed noise (see M1).
4. **Evidence.**
   - For: the arithmetic shows positive gain for any problem with 0 < c_i < 1 [INFER]. PHP uses 2.35× ONE's tokens [OBS:report.json]. RESTART's +2.65 points comes from resampling unsubmitted first attempts alone [OBS:RESEARCH.md].
   - Against: ASC-2 has a similar three-attempt, agreement-stopped structure. Its rule should match or beat CLONE when the first two submitted answers disagree. Yet it reaches only 54.8% at 27.2k tokens, below PHP's 59.4% at 23.5k [OBS:report.json] [INFER]. Two things can still separate CLONE from ASC-2: its fallback and last-submitted handling of non-submissions, and how ASC-2 treats empty answers (not checked).
5. **Prior: medium-low.** The structure explains part of the gain for certain. Explaining all of it requires CLONE to beat ASC-2 by about 4.6 points through its handling of non-submissions alone.
6. **If true.** The hint carries nothing. PHP is a compute allocation, and the target becomes the cheapest control flow (budget and stopping) on the accuracy–tokens frontier.

### H2 — The hint triggers selective preservation

1. **Mechanism.** With the first attempt's submitted answer as a hint, the model re-derives the problem. It keeps the hinted answer with probability α_C when that answer is correct and α_W when it is wrong, with α_C > α_W, and otherwise recomputes as a fresh attempt would.
   - Model for a single hinted round on a submitted first attempt (S = C ∪ W), with f_z the fresh-attempt accuracy in stratum z:

     E[(Y_H − Y_1)·1_S] = P(W)(1 − α_W)f_W − P(C)(1 − α_C)(1 − f_C)

2. **Unique prediction.** A single hinted round beats keeping the submitted first attempt: E[(Y_H − Y_1)·1_S] > 0.
   - This is impossible under any blind (non-discriminating) mixture or any fresh resample with a common attempt law. Those satisfy E[(Y_H − Y_1)·1_S] = −(1 − α)E[p(1 − p)(1 − s)] ≤ 0, a bound carried over from last iteration's synthesis [INFER].
   - A content-free hint (a random number of matched magnitude) gives no such gain on S.
3. **Falsified by.** A precise single-round contrast E[(Y_H − Y_1)·1_S] ≤ 0, or true-hint and content-free-hint breakage rates on C that are equal.
4. **Evidence.**
   - Against the general prior: *Large Language Models Cannot Self-Correct Reasoning Yet* (arXiv:2310.01798) reports that intrinsic self-correction without external feedback often fails and can degrade reasoning [FACT:arXiv:2310.01798].
   - No Euler-specific evidence either way [INFER].
5. **Prior: low.** It needs answer-level discrimination without a checker, which is what the cited paper finds lacking.
6. **If true.** Hinted re-derivation becomes a no-check discriminative signal that could be allocated by budget.

### H3 — Any hint improves termination (overlaps C-0116, owned by T05)

1. **Mechanism.** Any hint text, `unknown` or a number, multiplies the hinted attempt's hazard of calling `submit` by κ > 1. Correctness given submission, q, does not change.
   - Model on not-submitted first attempts: P(submit_H) = 1 − (1 − σ_F)^κ, where σ_F is the fresh attempt's submission probability.
   - Accuracy gain over fresh = q·[P(submit_H) − σ_F].
   - Under a roughly constant hazard, time to submission shrinks by a factor of about 1/κ [INFER].
2. **Unique prediction.** A content-free hint raises submission on N first attempts as much as the true hint does. The gain sits in N_0 as well as N_f. Hinted attempts submit earlier, in tokens, while q is unchanged.
3. **Falsified by.** A precise hinted-minus-fresh submission contrast ≤ 0 on N first attempts. Or a submission gain that appears only with the true answer as the hint, which points to H4.
4. **Evidence.**
   - For: the recorded "any number" result from E-0013/E-0014 [OBS:CHARTER.md §6].
   - For: about 23% of stored first attempts never submit [OBS:inventory.json].
5. **Prior: medium.**
6. **If true.** Generation-side termination control (restart or hint injection when an attempt runs away) becomes the lever, which ties into T05's RESTART line.

**Cross-thread note:** C-0116 ("hints improve restart submission probability") is T05's claim. A measurement here would update T05's picture, and I do not register a duplicate claim.

### H4 — The hint relays an answer the first attempt computed but never committed

1. **Mechanism.** When the first attempt wrote an answer but did not submit it (stratum N_f), PHP's hint feeds that exact answer back (`php_eul.py:35`). The hinted round then submits it with probability β, a commitment rescue.
   - Model on N_f: gain over fresh = β(π_B − f_N), where π_B is the probability that the uncommitted answer is correct.
   - The gain over ONE depends on ONE's reader. If ONE already credits parsed finals, this channel adds about 0 over ONE and can only beat a fresh second attempt [INFER].
2. **Unique prediction.** PHP's rescue concentrates in N_f first attempts whose parsed final is correct, and the round's submitted answer equals that parsed final. N_0 shows no gain. The true hint beats a content-free hint on N_f, and the two are equal on N_0. This last point is the contrast that separates H4 from H3.
3. **Falsified by.** Rescue rates in N_f and N_0 that are equal, or round answers on rescued N_f problems that do not match the parsed final.
4. **Evidence.**
   - For: "fallback copying of the hint" in the record [OBS:CHARTER.md §6].
   - For: the code's hint construction shown above [OBS:poc/php_eul.py].
   - T05's S3 named a related "commitment failure" mechanism for RESTART [OBS:host/rloop/iterations/0043-T05-S3/claude.md].
5. **Prior: medium.**
6. **If true.** A no-check "commit-what-you-found" generation intervention could get PHP's gain at a fraction of the tokens.

### H5 — The rounds ran under different execution conditions (= C-0088)

1. **Mechanism.** PHP's rounds were generated later than the stored seeds, under different serving, sandbox and tool conditions. Every round attempt has success p_i + δ_era whatever the hint.
   - Model: PHP − CLONE(stored-era) ≈ δ_era × (expected number of deciding rounds, about 1), spread evenly across C/W/N.
   - Model: hinted − CLONE, both generated in the same era, = 0.
2. **Unique prediction.** The PHP − stored-era CLONE gap is about the same in every stratum. Fresh unhinted attempts generated in PHP's code path and era beat the stored seeds' attempt law on the same problems by about δ_era. The matched in-era hint contrast is about 0.
3. **Falsified by.** A precise matched in-era hint contrast that is nonzero, or a per-attempt accuracy and submission law for fresh in-era unhinted attempts equal to the stored seeds'.
4. **Evidence.**
   - Weakly against: E-0100's fresh ONE, from a later era, is 50.7% against stored 51.47%, which is −0.8 points, not a positive shift [OBS:RESEARCH.md] [OBS:report.json]. But E-0100 used a newer solver path than the stored S0 arm, so this does not pin down PHP's own era.
5. **Prior: low.**
6. **If true.** The historical PHP gap is an artefact, and any method comparison must be same-era by construction (already required by the merged plan's fresh-data rule).

### H6 — Evaluation and accounting artefacts (= C-0048, the instance relevant here)

1. **Mechanism.** Recorded correctness and cost differ from specification-valid correctness and full cost, and they differ between PHP and ONE. Three channels:
   - (a) a reader asymmetry: PHP's first attempt and fallback credit unsubmitted finals, its rounds do not, and ONE's seed-5 reader is unverified;
   - (b) gold or normalization defects concentrated in the problems where PHP and ONE disagree;
   - (c) uncharged costs (failed retries, which E-0049 found were never logged) that scale with the number of attempts.
   - Model (exact identity): ΔU_recorded − ΔU_valid = 100·E[e_PHP − e_ONE] + 0.5·E[m_PHP − m_ONE], where e is recorded-minus-valid correctness and m is omitted cost in thousands of tokens.
2. **Unique predictions.**
   - With PHP and ONE rescored under one common submission-required reader and validated gold, the PHP − ONE accuracy gap moves by at least 2 points.
   - Problems where PHP and ONE disagree show a higher rate of gold or normalization flags than problems where they agree.
   - The +0.87 utility-unit advantage disappears once PHP carries at least 1.74k more uncharged tokens per problem than ONE [INFER: 0.87 / 0.5].
   - Only H6 predicts that changing the reader alone moves the gap.
3. **Falsified by.** A contribution-weighted audit with reconciled accounting that bounds the correction below the margin.
4. **Evidence.**
   - For: evaluation defects carried much of the apparent signal elsewhere in the project. 20 of 40 sampled wrong answers on the OR word problems were gold or grader defects (E-0005/E-0006) [OBS:CHARTER.md §6].
   - Retries were never logged [OBS:experiment/exec_stdout.md].
   - The reader asymmetry is visible in the code [OBS:poc/php_eul.py].
5. **Prior:** medium-high that the utility gap is affected (uncharged costs scale with attempts). Low-medium that the accuracy gap is.
6. **If true.** The comparison must be redone with one reader and full costs; no mechanism work is warranted until then.

**Chance (not a mechanism; checked within M1).** The +7.65-point gap is one draw. For example, if 20% of problems were discordant, the paired 95% interval would be about ±6.7 points (arithmetic, not measured). The real paired interval comes out of M1 at no extra cost.

**Not re-proposed.** Blind, adoption-only and closeness-based hint mixtures stay closed. They are graveyard entry G-0006 (hint adoption as a closeness-based or adoption-only mixture mechanism). Its revive condition, a two-component model predicting held-out perturbed-hint (PERT) outcomes within 8 points, is not met. H2 differs because it requires *discriminative* preservation, α_C > α_W. Its test is the sign bound, not mixture calibration.

## Candidate measurements

- **M1 — stratified hint-free CLONE replay (0 GPU-h, CPU minutes).**
  - Inputs: the stored seed-5 first attempt, with rounds drawn exhaustively from seeds {1, 2, 3, 4, 6} (all ordered draws).
  - Procedure: apply `php_eul.py`'s exact stopping, fallback and reader rules.
  - Outputs: CLONE's accuracy and tokens, and PHP − CLONE and PHP − ONE with a paired, problem-clustered bootstrap, all split by C/W/N_f/N_0. The same pass also gives:
    - PHP round 1's single-round E[(Y_R1 − Y_B)·1_S], against the same quantity from the stored-seed replay;
    - round answers that equal the parsed final on N_f.
  - Precision limits:
    - PHP − CLONE rests on PHP's single seed, so its MDE is probably several points (if s_D ≈ 0.35, MDE ≈ 2.80 × 0.35 / √170 ≈ 7.5 points; to be computed, not assumed).
    - CLONE − ONE itself is much more precise.
    - About 39 N first attempts (if seed 5 matches the 23% rate) can detect only within-stratum effects of roughly 20 points [INFER].
  - Validity condition: seeds must be exchangeable (C-0038, not yet verified).
- **M2 — common-reader, full-cost rescoring plus a blinded audit of discordant problems (0 GPU-h, about 2–4 labelling hours, estimated).** Claude produces the labels; Codex reviews them.
- **M3 — fresh single-round three-arm panel on E-0100's fully logged fresh first attempts.**
  - Arms: true-answer hint; content-free hint (`unknown`, or a random number of matched magnitude); fresh attempt with no hint.
  - Everything else matched: same era, session reset, finish reasons, token timelines.
  - Cost: about 3 GPU-h per 170-problem block. This is an estimate from E-0100's rate of about 6 GPU-h for 10.7M tokens [OBS:host/rloop/iterations/0049-T05-S1/claude.md] [INFER]; a 10-row dry run must measure it.
  - Precision: the population accuracy contrast is probably underpowered at one block, as the arithmetic last iteration showed. The submission and stratum contrasts are the realistic endpoints.
- **M4 — era calibration.** Compare the per-problem attempt law (submission, accuracy) of fresh in-era unhinted attempts against the stored seeds. Using E-0100's existing rows costs 0 GPU-h but uses a different code path. Regenerating in PHP's code path costs about 1–2 GPU-h (estimate).

## Discrimination table

Cells give each hypothesis's predicted outcome. A dash means no distinctive prediction.

| | M1: CLONE replay, by stratum (0 GPU-h) | M2: common reader + full cost (0 GPU-h) | M3: fresh three-arm single round (~3 GPU-h per block) | M4: era calibration (0–2 GPU-h) |
|---|---|---|---|---|
| H1 control flow | CLONE ≈ PHP in all strata; CLONE tokens ≈ ASC-2's | — | true hint ≈ content-free ≈ fresh | no shift |
| H2 selective preservation | PHP > CLONE, concentrated in **C/W**; PHP round 1 has E[(Y_R1 − Y_B)·1_S] **> 0** while the replay is ≤ 0 | — | true hint beats keep-first-attempt on S; content-free ≈ fresh | no shift |
| H3 termination | PHP > CLONE in **N_0 and N_f** equally; earlier submission | — | **content-free ≈ true > fresh** in N submission; q unchanged | no shift |
| H4 commitment relay | PHP > CLONE only in **N_f**, where round answer = parsed final | gap vs ONE shrinks if ONE credits parsed finals | **true > content-free** on N_f; equal on N_0 | no shift |
| H5 era | PHP > CLONE **uniformly** across strata | — | all arms equal | **in-era law beats stored by δ_era** |
| H6 evaluation/accounting | — | **gap moves ≥ 2 points or U advantage vanishes**; discordant problems enriched for flags | — | — |

## The single most discriminative measurement per GPU-hour: M1

M1 is the stratified hint-free CLONE replay:
- **Cost:** zero GPU-hours.
- **Coverage:** it is the only measurement whose prediction differs across all five generation hypotheses, through where the PHP − CLONE gap sits by stratum and whether it exists at all.
- **Extra outputs from the same pass:** the paired interval for PHP − ONE (the chance check) and the single-round sign test for H2.

Its limitations need stating up front:
- PHP is one seed, so PHP − CLONE is imprecise. Intermediate results (CLONE − ONE between about +2 and +6 points) will be imprecise rather than decisive.
- It cannot separate H5 from the hint channels on its own, except through the "uniform across strata" signature.
- It assumes seed exchangeability (C-0038).

**Run M2 alongside.** M2 is also zero-GPU, and it alone addresses H6. Without it, any M1 result could be a reader artefact.

**What decides the GPU step.** If M1 shows PHP − CLONE concentrated in N strata or in C/W, the decisive measurement is the fresh three-arm panel M3: it separates H2, H3 and H4 in a single era, which also controls H5. If M1 shows CLONE ≈ PHP, M3 is unnecessary for this target and the question moves to control-flow efficiency.

## Mapping to the ledger (no status changes proposed)

- **H5** is C-0088, and **H6** is C-0048, scoped here to PHP against ONE. Both stay "hypothesized".
- **H3** is T05's C-0116. This thread should record the M3 submission contrast as evidence for T05 rather than a duplicate claim.
- **H1, H2 and H4** are new. If registered, they take the next free ids (from C-0121).
- C-0085 stays open. G-0006 stays closed.

## Parking lot

- A "commit-the-uncommitted-answer" generation intervention, relevant only if H4 holds. It belongs to T05's frontier work, not here.

## Verified this session

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
```

Sources:
- [Progressive-Hint Prompting Improves Reasoning in Large Language Models (arXiv:2304.09797)](https://arxiv.org/abs/2304.09797v6)
- [Large Language Models Cannot Self-Correct Reasoning Yet (arXiv:2310.01798)](https://arxiv.org/abs/2310.01798)