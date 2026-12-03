# S3 — Competing hypotheses for T03 (the "confident shortcut" signals on Euler)

## Summary

This round targets four open claims on the Euler problem set:
- **C-0053:** wrong attempts come partly from a latent "confident shortcut" mode.
- **C-0082:** the attempt with more tool calls is the correct one.
- **C-0083:** the stored final-message confidence is reversed, i.e. higher on the wrong attempt.
- **C-0084:** the lowest-window confidence penalises longer traces.

I propose six mechanistically distinct explanations for the same pattern. In E-0040 (the within-pair trace-signal diagnostic), the token and tool-call signals were near chance, about 0.5 [OBS:E-0040]. The logged confidence may run the wrong way [OBS:knowledge/claims.jsonl C-0083].

Three of the six explanations are "boring" ones that must be ruled out first: a logging artefact, a length artefact, and plain noise. One is a selection (collider) effect created by the eligibility filter. My confidence in any single explanation is low. No hypothesis here has audited experimental support; every claim involved is still `hypothesized`.

The single most discriminating measurement per GPU-hour is a **fresh, fully logged two-attempt panel on Euler, with no check**. It should report four quantities:
- the legacy confidence;
- content-only confidence;
- fixed-length-window confidence;
- the more-calls-is-right rate, both with and without the finish/submit filter.

That panel should be gated by a five-attempt instrument check costing under 0.5 GPU-h.

Setting: Part A (inference-time), standard no-check setting (iii). Model: frozen gpt-oss-120b. No method or architecture changes are proposed.

## Notation

- Attempts j = 1, 2 on problem i.
- Y = correctness (1 = right).
- N = number of tool calls.
- Q = confidence statistic.
- Within one-right ("discordant") pairs, define r_X = P(X_W > X_R) + ½P(tie), where W is the wrong member and R the right member. The rate is weighted by problem.
- Logger artefacts: the legacy statistic L is the mean of at most 64 retained final-message log-probabilities. It is rounded to 3 decimals and drops missing values. C is the same window restricted to content tokens. T is the whole-trace mean.

---

## H1 — A latent confident-shortcut mode (C-0053 proper)

1. **Mechanism.** Early in each attempt, a binary latent mode M is drawn: shortcut or deliberate. The shortcut mode commits to a closed-form or guessed answer with few tool calls. It writes a fluent, high-probability final message and is wrong more often. The mode is a property of the attempt, not of the problem. [SPEC]
2. **Unique prediction.**
   - The prediction is a mixture structure *within* (problem, correctness) cells. The joint distribution of (N, first-tool-call position, Q) is bimodal. The term π(1−π)δ_Nδ_Q makes Cov(N, Q | i, Y) negative.
   - The mode is **persistent from early prefixes**. If continuations are forked from the first ~2k tokens of a shortcut attempt, they keep low N and high Q at a rate above what a fresh attempt on the same problem shows.
   - No other hypothesis predicts prefix persistence of the (N, Q) *pair*.
3. **Falsified by** either of:
   - unimodal (N, Q) within cells, plus prefix forks whose (N, Q) is distributed like fresh attempts. Both need an equivalence margin fixed in advance.
   - the raw more-calls-is-right rate r_N being at or below 0.5 on a powered panel without the finish filter.
4. **Evidence.**
   - Against: E-0040 found tokens and calls near 0.5 on Euler [OBS:E-0040].
   - For: only the unaudited, logger-defined C-0083 reversal [OBS:knowledge/claims.jsonl]. Review found that a conditional calls–confidence association cannot uniquely identify M, because the residual covariance need not be zero [OBS:prev/synthesis.md].
5. **Prior: low–medium.** The story is attractive, but the only behavioural signal so far is near chance.
6. **If true:** mode detection from early prefixes becomes a pre-payment gate, which C-0046/C-0047 need. It would also give Part B (thread T01) a reward-shaping target.

## H2 — Approach heterogeneity: the sign of the signal varies by problem

1. **Mechanism.** Euler problems admit different solution routes: brute-force enumeration with many calls, or closed-form or number-theoretic reasoning with few calls. Which route is reliable depends on the problem. So "more calls = right" holds on some problems and is reversed on others. The pooled rate is about 0.5 because opposite-signed problem effects cancel, not because there is no information. [SPEC]
2. **Unique prediction.**
   - The per-problem r_N is **overdispersed**: its between-problem variance exceeds the binomial variance expected under a common r. The sign is predictable from a pre-registered route label taken from the trace, such as whether the first tool call contains a loop bound above 10^6.
   - H1 predicts a common sign; H6 predicts binomial dispersion.
3. **Falsified by:** the between-problem variance of the per-problem r_N within the binomial expectation (a dispersion test on problems with ≥2 discordant pairs). A further falsifier is a route label that does not interact with which member is right.
4. **Evidence.** None either way. Stored rows give one pair per seed pair, too few per problem to estimate dispersion [INFER].
5. **Prior: medium.** Euler is known to split between brute-force and analytic solutions [SPEC], and a pooled 0.5 is exactly what cancelling signs would give.
6. **If true:** problem-conditional selectors, i.e. learning the sign of the signal per route, open as a modelled method.

## H3 — Logging artefact in the legacy confidence (structural tokens, rounding, dropped values)

1. **Mechanism.** L includes near-deterministic structural tokens such as `<|message|>`, `<|end|>` and `<|return|>` inside the retained window. It also drops missing values and rounds. The bias is L − c = b(a − c)/(m + b), where m and c are the count and mean of the content values, and b and a the count and mean of the structural ones. Since a ≈ 0 > c, the bias is larger when the content portion m is shorter. Wrong final messages may simply be shorter, for example "The answer is 42." So the "reversal" is a message-length effect passed through structural tokens. Content confidence itself carries no reversal. [INFER]
2. **Unique prediction.** On the same attempts, r_L > 0.5 while r_C ≈ 0.5, and r_L − r_C has the same sign as the correlation between message length and correctness. H3 is the only hypothesis that predicts **r_L ≠ r_C**.
3. **Falsified by** either of:
   - r_C > 0.5 with r_L − r_C ≈ 0, using an equivalence margin fixed in advance;
   - the five-attempt instrument check showing that no structural token enters the retained window.
4. **Evidence.**
   - For: reviewers confirmed from code that the legacy logger drops missing values, keeps at most 64 values and rounds them. `<|message|>` may open the retained slice [OBS:prev/synthesis.md].
   - Against: none. This explains only the confidence half of C-0053, not tool calls.
5. **Prior: medium–high** for explaining at least part of any legacy reversal.
6. **If true:** C-0083 is reclassified as a logger artefact. Confidence selectors (CONF-TAIL as a baseline) need re-measurement on content tokens. This also affects thread T02, whose ceiling uses CONF-TAIL.

## H4 — Order-statistic length artefact in the lowest-window confidence (C-0084)

1. **Mechanism.** The lowest-group confidence is min over k ≈ len/1024 sliding windows. For window means with spread σ, E[min] falls by roughly σ·√(2 ln k) as length grows. So the longer member of a pair scores lower whatever its correctness. Right Euler attempts are not systematically longer or shorter (tokens about 0.5 in E-0040 [OBS:E-0040]), so the sign of any min-window "signal" is set by which member is longer. [INFER]
2. **Unique prediction.** Within pairs with unequal length, r_min depends on whether the right member is the longer one. The difference between the two strata is about the predicted Φ-shift computed from the per-token σ. It **vanishes** when the statistic is replaced by the mean over a fixed number of windows, the first and last K windows of equal count.
3. **Falsified by:** a stratum difference within a pre-fixed equivalence margin when per-token arrays are available. Alternatively, the fixed-K-window statistic keeps the same r as the min-window statistic.
4. **Evidence.** For: the definition in `poc/lp_session.py` (the session confidence code) makes the length dependence mechanical [OBS:knowledge/claims.jsonl C-0084]. Its size on real traces is unknown.
5. **Prior: high** that the effect exists. Unknown whether it is large enough to matter.
6. **If true:** a length-invariant confidence functional becomes the right object for any confidence-based selector or gate.

## H5 — Collider bias from the eligibility filter (boring: a selection artefact)

1. **Mechanism.** On hard problems, effort (many tool calls) raises the chance of being right but also the chance of truncation or no parsable answer. C-0082 conditions on "both members finished with `stop` and submitted". This keeps only correct attempts with high effort that happened not to truncate, and wrong attempts with low effort. Conditioning on this collider pushes r_N toward or below 0.5 even if effort helps in the population. [INFER]
2. **Unique prediction.** r_N measured **without** the finish/submit filter, counting truncated or unsubmitted members as wrong, is greater than the filtered r_N. The gap grows as the token cap tightens. Raising the generation cap, for example from 16k to 32k tokens, raises the filtered r_N. No other hypothesis predicts that r_N depends on the cap.
3. **Falsified by:** filtered and unfiltered r_N equal within the margin, and no change in r_N across two caps.
4. **Evidence.** Indirect: "finished normally" is itself 0.66 right on Euler [OBS:E-0040], so finishing correlates with correctness. That is the precondition for a collider. Untested.
5. **Prior: medium.**
6. **If true:** effort signals should be read jointly with censoring. This feeds C-0050 (thread T04, censored provenance) and selector designs that model truncation explicitly.

## H6 — No within-problem information; a reversal from small samples (boring: variance and evaluation)

1. **Mechanism.** Given the problem, attempts are exchangeable in N and Q. The reversal in C-0083 comes from a few discordant pairs on Euler seeds 14–17, and possibly from grader or gold defects in that set. [INFER]
2. **Unique prediction.** All of r_N, r_C, r_T and fixed-window r equal 0.5 within the MDE. Per-problem dispersion is binomial, which separates H6 from H2. A grader audit of discordant pairs finds no label flips.
3. **Falsified by:** any primary r with a clustered interval excluding 0.5, or overdispersion.
4. **Evidence.**
   - For: E-0040 has Euler tokens and calls at about 0.5 [OBS:E-0040], and C-0083 has never had a power gate [OBS:knowledge/claims.jsonl].
   - Grader defects drove earlier apparent signals on other families (E-0005/6, E-0004, E-0011 [OBS:CHARTER.md §6]). Euler's exact-integer gold makes this less likely but still unchecked.
5. **Prior: medium–high.**
6. **If true:** close T03 and route its budget to threads with measured headroom (T01, T02).

---

## Discrimination table

The table compares five candidate measurements, numbered M1–M5. "≈" means within an equivalence margin set in advance; "—" means the hypothesis makes no specific prediction.

| Hypothesis | M1: r_L − r_C (legacy vs content confidence, same attempts) | M2: r_min by "right member longer?" stratum, and the fixed-K-window r | M3: r_N with vs without the finish/submit filter | M4: per-problem dispersion of r_N (≥4 attempts/problem) | M5: prefix-fork persistence of (N, Q) |
|---|---|---|---|---|---|
| H1 shortcut mode | ≈ 0, r_C > 0.5 | fixed-K r > 0.5 | both > 0.5 | binomial, common sign | **persistent** |
| H2 route heterogeneity | — | — | both ≈ 0.5 pooled | **overdispersed, sign follows route label** | weak (route persists, no Q link) |
| H3 logger artefact | **> 0, r_C ≈ 0.5** | — | — | — | — |
| H4 length artefact | — | **strata differ; fixed-K r ≈ 0.5** | — | — | — |
| H5 collider | — | — | **unfiltered > filtered** | — | — |
| H6 null/noise | ≈ 0, r_C ≈ 0.5 | strata equal, r ≈ 0.5 | both ≈ 0.5 | binomial | not persistent |

Approximate GPU cost:
- **M1–M3:** one fresh panel, 2 attempts/problem on Euler 170, full logging, at most about 8 GPU-h (the candidate allocation from iteration 31; not measured).
- **M4:** at least 4 attempts per problem, about 2× more.
- **M5:** state restoration for forks is not yet runnable. About 4–6 GPU-h estimated.

## Highest discriminative power per GPU-hour

**The fresh two-attempt fully-logged Euler panel computing M1, M2 and M3 together.** One generation run separates four of the six hypotheses:
- H3 shows up through r_L ≠ r_C.
- H4 shows up through the stratum split and the fixed-K collapse.
- H5 shows up through the filtered vs unfiltered gap.
- H6 is the all-null pattern.

It also stores the traces that M4 and M5 would later reuse.

Gate it with the **five-attempt instrument check** (under 0.5 GPU-h). It checks whether structural tokens enter the retained window and what their log-probabilities are. If none enter, H3 is dead before the panel is run.

The panel is underpowered for small effects, and I am stating that plainly. The worst-case MDE for a bounded rate at about 40 discordant problems is 2.80·0.5/√40 ≈ 0.22, i.e. 22 percentage points [INFER]. The real s_D must come from a clustered bootstrap on the panel's first problems, or the panel must be pre-declared as able to detect only large effects (r ≥ 0.72). That matches the sizes that would matter for a selector gain under C-0046's 100·p(1−p)(2r−1) model.

H1 and H2 cannot be distinguished without M4 or M5. That is the second step, and only if the panel shows a non-null r_C or r_N.

Every arm is reported as an (accuracy, mean ktok) point next to ONE (keep the first attempt), CONF-TAIL (the existing tail-confidence selector) and ASC-2, with U = 100·acc − 0.5·ktok as a secondary summary.

## Effect on other threads

- **T02** (C-0060 selector ceiling): if H3 or H4 holds, T02's CONF-TAIL ceiling uses a contaminated or length-biased statistic.
- **T04** (C-0050 provenance censoring): if H5 holds, it is the same censoring structure that T04 studies for provenance.

~~~brief
**What we looked at.** Why, on Project Euler problems, tool-call counts and confidence scores do not pick the correct of two attempts (about 50%, i.e. chance, in the earlier E-0040 diagnostic), and why the stored final-message confidence may even favour the wrong attempt (C-0083, never tested with adequate power).

**Six competing explanations.**
1. A real "confident shortcut" mode inside some attempts (C-0053). Reasoning only.
2. Different problems reward different solution routes, so the signal flips sign across problems and averages to 50%. Reasoning only.
3. A logging artefact: the old confidence logger includes near-certain formatting tokens and rounds values, which can make short wrong messages look confident. Code inspection makes this plausible; its size is unknown.
4. A length artefact: "lowest-window confidence" is a minimum over windows, so longer attempts score lower whatever their correctness (C-0084). Follows from the definition; size unknown.
5. A selection effect: keeping only attempts that finished and submitted an answer removes hard, high-effort correct attempts that ran out of tokens. Reasoning only.
6. Nothing is there: the signals carry no information within a problem, and the reversal is small-sample noise. Consistent with E-0040.

**How sure.** No explanation is supported by an audited experiment. We don't know yet which holds.

**Cheapest next step.** First, a five-attempt instrument check (under 0.5 GPU-hours) to see whether formatting tokens enter the old confidence window. Then one fresh Euler run with two attempts per problem and full token logging (up to about 8 GPU-hours). It compares old versus content-only confidence, minimum-window versus fixed-window confidence, and the tool-call rate with versus without the "finished" filter. This one run separates explanations 3, 4, 5 and 6. Separating 1 from 2 needs more attempts per problem later. The run can only detect large effects (around 22 percentage points worst case), and it reports accuracy and tokens next to ONE (keep the first attempt), CONF-TAIL (the tail-confidence selector) and ASC-2.

**Other threads.** If explanation 3 or 4 holds, the selector thread T02's confidence-based ceiling needs re-measurement. If explanation 5 holds, it shares the censoring structure studied in the provenance thread T04.
~~~