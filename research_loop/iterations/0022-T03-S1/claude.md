# S1 Diagnose: experiment proposals for thread T03 (C-0053, the "confident shortcut mode" hypothesis)

## Summary

C-0053 says some wrong attempts come from a hidden "confident shortcut" mode. In that mode the model makes fewer tool calls and writes its answer with higher confidence, so within a single problem the effort and confidence signals point the wrong way. The stored record does not support the tool-call half. E-0040 (the stored-attempt within-pair discrimination experiment) found "more calls = right" at 0.51, 0.52 and 0.44 on Euler, OR and MathConstruct, all imprecise [OBS:docs/prereg/PREREG_DIFF.md §E-0040].

The confidence half has a real anomaly that nobody has explained. Within one-right pairs, the right attempt has the higher **lowest-group confidence** (the DeepConf statistic: the lowest mean confidence over any 1,024-token window) only 0.33 of the time on both Euler seeds 14/15 (24 pairs) and MathConstruct OWN-E seeds 5/6 (42 pairs). Yet pooled over all attempts the same statistic separates right from wrong at AUROC 0.77–0.83 [OBS:PREREG_DIFF.md lines 1786, 1868]. The final-answer token log-probabilities are also anti-informative even when pooled (AUROC 0.437 / 0.378) [OBS:PREREG_DIFF.md line 1786].

I propose three diagnostics that separate C-0053 from two cheaper explanations. The first is a **length artifact**: a longer trace contains more windows, so its minimum window confidence is lower by order statistics alone. The second is **answer-level fabrication**: wrong numbers are copied fluently at the end, and the reasoning body is not involved. All three are Part A (inference-time), in the standard no-check setting (iii), and need at most about 4 GPU-hours. I am moderately confident that proposal 1 decides between the length artifact and a real within-problem effect. All three are underpowered for effects smaller than about 0.15 in within-pair rate, and I state this below.

## Competing hypotheses

| ID | Hypothesis | Mechanism |
|---|---|---|
| H-S | C-0053, shortcut mode | A latent per-attempt mode Z∈{shortcut, effortful}. P(wrong \| Z=shortcut) > P(wrong \| Z=effortful). Shortcut attempts make fewer calls and have higher *body* confidence [SPEC]. |
| H-L | Length artifact | Lowest-group confidence is the minimum of m ≈ L/1024 window means, where L is the trace length in tokens. If the windows are roughly exchangeable with spread σ_w, then E[min] ≈ μ − σ_w·√(2 ln m). The statistic then falls with length whatever the correctness [INFER]. |
| H-F | Answer-level fabrication | The confidence of the body is uninformative or positively informative. Only the final-answer tokens are anti-informative, because invented numbers such as 123456789 are copied fluently. This should concentrate in attempts whose answer was not printed by the attempt's own code [INFER from OBS:PREREG_DIFF.md line 1786]. |
| H-0 | Difficulty-only, scoped C-0044 | Every within-pair rate is 0.5. This is already rejected for "fewer tokens" on MathConstruct (C-0054: 0.661 [0.545, 0.770]) but is open for confidence [OBS:E-0040]. |

H-L makes a sign prediction that conflicts with one observation, which makes it worth testing. On MathConstruct the *shorter* attempt is right 0.66 of the time. A pure length artifact then predicts that the right member has the *higher* lowest-group confidence (rate > 0.5), yet the observed rate is 0.33 [INFER]. On Euler 14/15 the shorter attempt is right only 0.46 of the time, so H-L predicts a rate below 0.5, which matches [INFER]. A single mechanism therefore cannot explain both families unless the length–correctness relation differs in the specific LP panels. Checking that is the first step.

---

## Proposal 1 (rank 1): length-matched within-pair confidence decomposition on the stored log-probability panels (0 GPU)

1. **Target.** The confidence half of C-0053, against H-L, H-F and H-0.
2. **Measurements.** These run on every one-right pair in the stored LP-session panels: Euler seeds 14/15 (24 pairs), Euler seeds 16/17 (27 pairs), and MathConstruct OWN-E seeds 5/6 (42 pairs). Each pair is two attempts at the same problem, exactly one of them right. The panels were produced by `poc/lp_session.py` (top-5 log-probabilities per token).
   - (a) Raw within-pair rate for lowest-group, tail, mean and final-answer confidence. This reproduces the recorded numbers and serves as a sanity check.
   - (b) **Length-matched lowest-group confidence.** Compute the minimum window mean over the first L_min tokens of *both* members, where L_min is the shorter member's length. Both members then have the same number of windows. This needs per-token confidence arrays.
   - (c) **Order-statistic residual.** For each attempt, fit μ and σ_w from its own window means. Report lowest-group − (μ − σ_w·√(2 ln m)), then the within-pair rate of this residual.
   - (d) **Body versus answer split.** Compute mean confidence with the final message excluded, and separately the final-answer log-probability. Report each for pairs where the wrong member's answer was or was not printed by its own code.
   - (e) Tool-call counts per member, which gives a joint table of the calls and confidence directions.
3. **Predictions (within-pair rate that the right member has the higher value):**

| Quantity | H-S (shortcut) | H-L (length artifact) | H-F (fabrication) | H-0 |
|---|---|---|---|---|
| Raw lowest-group | < 0.5 | < 0.5 where the right member is longer | ≈ 0.5 | 0.5 |
| Length-matched lowest-group (b) or residual (c) | **stays < 0.5** | **moves to ≈ 0.5** | ≈ 0.5 | 0.5 |
| Body mean confidence, final message excluded | < 0.5 | ≈ 0.5 | ≥ 0.5 | 0.5 |
| Final-answer log-probability | < 0.5 | ≈ 0.5 | **< 0.5, concentrated in pairs where the wrong answer was not printed by code** | 0.5 |
| Wrong member makes fewer calls *and* has higher body confidence | > 0.25, the independence baseline | ≈ 0.25 | ≈ 0.25 | 0.25 |

4. **Smallest setup.** Stored rows only, with a new loader of about 150 lines and a paired bootstrap clustered by problem (`poc/tir_score.py` conventions).
   - **Unknown:** whether the stored rows keep the per-token confidence arrays or only `summary()`. `lp_session.py:49-53` stores only scalar summaries plus at most 64 final-answer log-probabilities.
   - The cheapest check is to open one row of the dispute2 and CONF-MC output files on gpu-server under `/NAS/SJ/POSTECH/nlp/results/x44`. They are not in local `results/conf/`, which holds older `mt_*` files [OBS:results/conf listing].
   - If the arrays are absent, (b) and (c) are **infeasible** on stored rows. Measurements (a), (d) and (e) still run, and the length-matched part moves to proposal 3.
5. **Known-answer sanity check.**
   - Synthetic pairs with iid window confidences and no correctness link, with lengths drawn from the observed length distribution: the raw rate must show the artifact, and the length-matched rate must come back at 0.5 ± the bootstrap interval.
   - A planted shortcut effect, with wrong members' body confidence shifted by +1 σ_w: the length-matched rate must recover a value below 0.35.
6. **Power.**
   - There are 93 pairs across about 70 problems. With s_D ≈ 0.5 per pair and clustering, MDE ≈ 2.80·0.5/√70 ≈ 0.17. Only rates ≤ 0.33 or ≥ 0.67 are detectable.
   - The observed raw 0.33 sits right at this edge, so a pooled length-matched rate that moves to 0.45 would be **imprecise**, not falsifying.
   - Report the two families separately and pooled, and say so in the result.
   - **GPU-hours: 0.**
7. **What each outcome changes.**
   - Length-matched rate stays ≤ 0.35 with the interval excluding 0.5: the confidence half of C-0053 survives. Split C-0053 into C-0053a (calls, still imprecise) and C-0053b (body confidence anti-informative within problems), and move to S2 with a mixture model.
   - Rate moves to ≈ 0.5: record lowest-group anti-informativeness as an order-statistic artifact. This is a new fact, and it is relevant to DeepConf-style selection baselines. C-0053b goes toward the graveyard.
   - Only final-answer confidence is anti-informative: support for H-F, a new claim scoped to the answer-copying stage. It overlaps T04's provenance question, which should be told.

## Proposal 2 (rank 2): tool-call test restricted to the silent stratum, plus commitment timing, on the E-0040 rows (0 GPU)

1. **Target.** The calls half of C-0053, and specifically its untested prediction that the effect is "concentrated in the silent stratum".
2. **Measurements.**
   - The within-pair "more calls = right" rate, restricted to pairs where *both* members are silent wrong/right attempts: finished normally, an answer submitted, and the answer printed by the attempt's own code.
   - The within-pair rate of "more tokens before the first tool call" and "later final commitment", meaning the token position of the last code execution relative to L.
   - The E-0040 loader collapses finish reasons and zero-fills missing token counts (C-0080). The restriction must therefore use the C-0080 field census or a new loader. The "printed by own code" field may also be censored, which is T04's question (C-0050), so report the restriction once with and once without the printed condition.
3. **Predictions:**

| Quantity in the silent stratum | H-S | H-0 / difficulty-only | Visible-failure-only (C-0049, parked) |
|---|---|---|---|
| More calls = right | **> 0.5, larger than the unrestricted 0.44–0.52** | 0.5 | ≈ 0.5 (signal lives only in visible failures) |
| Fewer tokens before the first call means wrong | > 0.5 | 0.5 | 0.5 |

4. **Setup.** The E-0040 stored rows: Euler 387 discordant pairs over 59 problems, OR 448 over 224, MathConstruct 2,436 over 110. Same 12-cell simultaneous-interval procedure as E-0040.
5. **Known-answer check.** Rerun E-0040's 200/200 planted-signal test on the restricted subset, and plant a calls effect only in silent pairs so that it is recovered there and diluted in the full set.
6. **Power and GPU-hours.** About 0 GPU. The silent restriction may leave about half the pairs. On Euler, MDE ≈ 2.8·0.5/√45 ≈ 0.21, which is weak. MathConstruct (about 100 problems) gives MDE ≈ 0.14.
7. **What each outcome changes.** A silent-stratum rate whose interval excludes 0.5 upward would be the first positive evidence for C-0053's calls half. A rate at or below 0.5 on MathConstruct, with the interval excluding 0.55, meets C-0053's own falsifier for the calls component, and the calls half goes to the graveyard. Either way the next stage is S2 or retirement, not a method.

## Proposal 3 (rank 3): fresh full-trace log-probability panel on Euler mid-difficulty problems (about 4 GPU-hours)

1. **Target.** Both halves of C-0053, as a latent-class test. Run this only if proposal 1 finds no per-token arrays, or comes back imprecise.
2. **Measurements.** gpt-oss-120b with the S0 harness unchanged, 4 new attempt seeds, on the 59 Euler problems that already show discordance. Store per-token top-5 log-probabilities, tool-call positions and finish reasons. Fit a two-class mixture over (log calls, length-matched body confidence) with problem fixed effects. The fixed effects remove difficulty, so a class that predicts error beyond them is the shortcut mode.
3. **Predictions:**

| Quantity | H-S | H-L | H-0 |
|---|---|---|---|
| BIC prefers 2 classes over 1 after problem fixed effects | yes | no | no |
| Error-rate gap between classes, Δ | ≥ 0.15 | ≈ 0 | ≈ 0 |
| Length-matched within-pair confidence rate | < 0.5 | ≈ 0.5 | 0.5 |

4. **Setup.** 59 problems × 4 attempts = 236 attempts at about 10k tokens each, roughly 2.4M generated tokens, on gpu-server through `python -m rloop job`.
5. **Known-answer check.** Fit the mixture to a simulated panel with a planted 2-class structure (Δ = 0.2) and with none, and require correct BIC selection in both cases.
6. **Power and GPU-hours.** With 4 attempts per problem there are 6 pairs per problem, and about 40% of problems give one-right pairs, so roughly 140 pairs over 25–35 clusters. MDE ≈ 0.25, which is underpowered for Δ < 0.2. Under rule 11 this should be redesigned rather than run (for example 8 seeds, about 8 GPU-h) unless proposal 1 shows an effect of 0.17 or more. About 4 GPU-h, or 8 if redesigned. Both are under the 16 GPU-h cap.
7. **What each outcome changes.** A 2-class solution with Δ ≥ 0.15 and its interval excluding 0 supports C-0053 and moves it to S2/S3, where it could feed a mode-aware gate in Part A. A 1-class result with a tight interval falsifies C-0053 for Euler.

## Ledger notes

- C-0053's falsifier mixes "or" and "and" (already flagged by R2). I recommend splitting it into C-0082 (calls half) and C-0083 (confidence half) at the next synthesis, so that proposals 1 and 2 can each decide one of them.
- No graveyard entry is re-proposed. These are diagnostics, not methods.

## Why the top proposal beats the others

The most surprising measurement anywhere in T03 is that lowest-group confidence is anti-informative within pairs on two independent families (0.33 and 0.33) while being strongly informative pooled. The pooled number reflects which problems are easy; the within-pair number decides selection.

Proposal 1 is the only one that separates the three explanations for this. A real shortcut mode predicts that the effect survives length matching. A length artifact predicts that it vanishes. Fabrication predicts that it lives only in the final-answer tokens. Proposal 1 does this at zero GPU cost on rows that already exist.

Its one risk is that the per-token arrays may not be stored. Checking takes a single file read on gpu-server, and if they are missing, proposal 3 is the fallback. Proposal 2 is equally cheap but tests the half of C-0053 that E-0040 already found flat, so its expected information gain is lower.