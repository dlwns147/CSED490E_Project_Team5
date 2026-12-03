# S1 Diagnose — Thread T04 (C-0050: stored provenance may be censored by output truncation)

## Summary

This proposal is about C-0050. That claim says the stored "provenance" flag (whether the answer value appears in the output of the attempt's own code) may be a censored measurement. I checked `poc/tir_submit.py:190`. The stored outputs are cut to their **first 300 characters** (`z["outs"] = [o[:300] ...]`), and the stored code is cut to its first 3,000 characters. So an answer printed after character 300 of a tool output is recorded as unsupported [OBS:poc/tir_submit.py:190].

Whether this censoring is common enough to matter is unknown. Because the code is stored, we can find out on CPU with no new model generation. The top proposal replays the stored code to recover the full output. It needs 0 GPU-h, and it decides C-0050 directly. It also bounds how much the earlier provenance findings were biased: E-0017 found that execution support adds predictive value only on Euler, and E-0018 measured that increment at +0.016 nats over agreement.

This is Part A, standard no-check setting (iii). Provenance needs no external checker: it only reads the attempt's own execution trace.

## Competing hypotheses

- **H0 (no censoring):** a recorded "unsupported" (P=0) almost always means the answer never appeared in the code output. Replay finds missed support in fewer than about 2% of P=0 attempts.
- **H1 (C-0050, random censoring):** recorded P = S·B. Here S is latent support and B ~ Bernoulli(q) is retention, independent of correctness Y within a family. Then Cov(P,Y) = q·Cov(S,Y). Two predictions follow: the recovered S separates correct from wrong attempts more strongly than P, and the ratio of the two log-odds-ratios tracks q [INFER].
- **H2 (informative censoring):** whether support is retained depends on Y. Example: correct solutions print a short answer early, while wrong or brute-force solutions print long logs first. Then the attenuation is not a constant factor q. The provenance effect could be inflated rather than attenuated, and the sign of the bias depends on how 1−q differs between correct and wrong attempts [SPEC].

## Proposal 1 (top): Replay stored code to recover the uncensored support S

1. **Target:** C-0050, plus a quantitative revision of C-0017 and C-0018 (the descriptive provenance increments on Euler).
2. **What is measured:**
   - For every stored attempt with P=0 and at least one stored code block: rerun the code blocks in order, in a fresh sandbox with a time limit equal to the original tool timeout, and capture the full stdout.
   - Define Ŝ = 1 if the submitted answer appears as a token in the full output. Use the same matching function that produced P.
   - Per family (Euler 170×6 seeds, MathConstruct OWN-EF, OR), report:
     - the recovery rate R = P(Ŝ=1 | P=0, replay faithful);
     - estimated retention q̂ = P(P=1) / P(Ŝ=1);
     - the within-problem discordant-pair accuracy of P versus Ŝ (E-0040's metric; for P on Euler it was 0.62);
     - q̂ separately for Y=1 and Y=0 attempts, which is the test that separates H1 from H2.
   - Read each case through the traces: output length distribution, the character offset of the answer's first occurrence, finish reason, and failure kind of the replay (timeout, missing import, nondeterminism).
3. **Faithfulness gate.** A replay counts only if its first 300 characters equal the stored 300-character prefix. This proves the replay is faithful on the part we can observe. Attempts that fail the gate are reported as **infeasible**, not as negatives. The faithful fraction is reported per family. If it is below 50%, the experiment is recorded as infeasible for that family.
4. **Predicted outcomes:**

| Quantity | H0 | H1 (C-0050) | H2 |
|---|---|---|---|
| R among faithful P=0 replays | < 2% | ≥ 5% | ≥ 5% |
| q̂(Y=1) vs q̂(Y=0) | ≈ 1, both | equal within CI | differ; CI of the difference excludes 0 |
| Pair accuracy of Ŝ vs P | equal | Ŝ > P | Ŝ ≶ P (either direction) |
| Answer-offset histogram for recovered cases | — | mass at >300 chars, independent of Y | offset distribution differs by Y |

5. **Smallest setup:** stored rows only, on a Slurm CPU array with a sandboxed Python subprocess. Run Euler first, since it is the only family where provenance had signal.
6. **Known-answer sanity check:**
   - Synthetic code that prints 400 characters of padding and then the answer must give P=0 under the 300-character cut and Ŝ=1 under replay.
   - The reverse control, with the answer printed first, must give P=1=Ŝ.
   - Also replay 50 attempts that were recorded P=1. All 50 must pass the gate and give Ŝ=1. This catches matcher drift.
7. **Cost:** 0 GPU-h, and roughly tens of CPU-hours at most. Unknown until the per-call timeout distribution is read; the cheapest check is to sum the stored call durations, if they exist.
8. **Power:** if Euler has n ≈ 400 P=0 attempts with code, a binomial 95% CI on R has half-width about 2–5 points. That separates the 2% and 5% thresholds when the true R is ≥ 8% [INFER]. For the H1 vs H2 contrast, the MDE on q̂(Y=1) − q̂(Y=0) comes from a problem-clustered bootstrap and must be computed before the run. If it exceeds about 0.15, that contrast is reported as **imprecise by design**, and only R is decisive.
9. **What each outcome changes:**
   - **H0:** C-0050 is falsified and goes to the graveyard (revive only if outputs are later stored in full). C-0017 and C-0018 stand as recorded.
   - **H1:** C-0050 becomes supported. C-0017 and C-0018 are re-estimated with Ŝ, and their notes are updated to say the recorded increments were attenuated by about q̂. The stored outputs are flagged as unfit for any provenance-based selector. Next stage: S2, the gap of whether uncensored support becomes a usable no-check selector.
   - **H2:** C-0050 is supported in a stronger form, with a new claim C-0082 that retention depends on correctness. Every provenance result (E-0017, E-0018, E-0040) is marked "possibly biased in unknown direction" until it is redone with Ŝ. This also affects T02 and T03, because their signals use the same stored outputs.
   - Infeasible (gate fails): C-0050 stays hypothesized, and only Proposal 2 can resolve it.

## Proposal 2: Fresh small re-run with full output logging

1. **Target:** C-0050, for the attempts where replay is not faithful (nondeterministic or stateful code).
2. **What is measured:** regenerate about 60 Euler problems × 2 seeds with gpt-oss-120b, logging every tool output in full and also applying the 300-character cut. Then P and S are both observed exactly, from the same attempts.
3. **Predicted outcomes:** the same table as Proposal 1. One difference: here 1−q is measured exactly rather than estimated.
4. **Limitation:** these are new attempts, not the stored population. They identify the censoring mechanism, but they do not license a correction of the stored-row numbers on their own (rule 16).
5. **Sanity check:** the same synthetic padding test as Proposal 1, run through the live tool harness.
6. **Cost:** about 3–5 GPU-h on gpu-server (estimated from E-0047-scale per-attempt tokens of about 10.5k on Euler, i.e. ONE's tokens per attempt). It must run through `python -m rloop job`.
7. **Next step:** run only if Proposal 1 is infeasible on more than half of the Euler attempts.

## Proposal 3: Within-row offset audit (zero compute, partial)

1. **What is measured:**
   - Among stored P=1 attempts, the position of the answer in the 300-character prefix.
   - Among P=0 attempts, the fraction whose stored output is exactly 300 characters long. Exactly 300 means it was truncated; shorter means the output is complete, and so is a true negative.
2. **Why it helps:**
   - Attempts with complete output are certified true negatives. So the share of truncated P=0 rows is an **upper bound** on 1−q among P=0 rows.
   - If that share is below 2%, H0 holds without any replay.
3. **Predicted outcomes:**
   - H0 predicts few truncated P=0 rows.
   - H1 and H2 predict many truncated P=0 rows, and P=1 answer offsets piled near the end of the prefix. That pile-up would be the observable sign of hidden mass beyond character 300.
4. **Cost:** minutes on CPU. It cannot separate H1 from H2 on its own.

## Why the top proposal beats the others

Proposal 3 should run first, as a free pre-filter. If fewer than 2% of P=0 rows are truncated, C-0050 is falsified immediately and nothing else is needed.

Otherwise Proposal 1 is the only design that measures the latent S on the **same stored attempts** that produced the existing provenance claims (E-0017, E-0018 and E-0040's 0.62 pair accuracy). It costs 0 GPU-h. It separates H0 from H1 and H2 through the recovery rate R, and it separates H1 from H2 through retention conditioned on correctness. Its faithfulness gate keeps "infeasible" apart from "falsified" (rule 15).

Proposal 2 costs GPU time and only describes new attempts, so it is the fallback for when replay fails.

## Parking lot

If H1 or H2 holds, the fix is to change the logging in `tir_submit.py`: store the full outputs, or at least the last 300 characters as well as the first 300. That is an engineering change for whoever runs future experiments, not a research result.