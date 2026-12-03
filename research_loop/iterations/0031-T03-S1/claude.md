# S1 diagnosis, iteration 31, thread T03: does a confident "shortcut mode" produce wrong attempts? (C-0053)

## Summary

This plan targets C-0053, the claim that some wrong attempts come from a latent "confident shortcut" mode, with fewer tool calls and higher answer confidence. It also covers its two measurable parts: C-0082 (within a pair of attempts where one is right and one is wrong, the one with more tool calls is the right one) and C-0083 (the wrong attempt's final message is written with higher confidence). The last two S1 iterations tried to test C-0083 on stored rows and failed to lock a registration. The stored `final_lp` field has no token identities, so answer-content confidence cannot be told apart from boundary-token artefacts [OBS:prev/synthesis.md]. The stored input files were also missing at the path the writer uses [OBS:prev/synthesis.md].

The 12-03 directive says to prefer fresh generation with full logging over more stored-row diagnostics [OBS:process/directives.md]. So all three proposals generate or score fresh attempts with token-level logging. The top proposal is the only design here that tells a latent mode apart from "correctness alone drives the signals". It does this through a conditional-correlation prediction that the two explanations disagree on. Confidence that these designs are executable is moderate to high. The logging hook already exists in `poc/lp_session.py` and needs only to keep more fields. We don't know yet whether the effects are large enough to detect; the cheapest check is the zero-GPU variance step at the start of Proposal 1.

No methods are proposed here; this stage only produces observations. Setting for everything: (iii), the standard no-check setting. Part A (inference-time).

---

## Shared mathematical model (so that the predictions below are derived, not asserted)

Attempt j on problem i draws a latent mode M_ij ∈ {S (shortcut), D (deliberate)} with P(S) = π_i. Correctness is Y_ij ~ Bernoulli(a_M), with a_S < a_D. The observed signals are calls C_ij and answer confidence Q_ij (mean log-probability of the final-answer content tokens). [INFER]

- **H-mode (C-0053).** The mode shifts the signals directly: E[C | S] < E[C | D] and E[Q | S] > E[Q | D]. Correctness affects the signals only through the mode. Within-pair rates follow:
  - more-calls-is-right rate r_C = ½ + ½·Δ_C·(a_D − a_S)/(…)
  - higher-confidence-is-right rate r_Q < ½

  The key derived prediction: **among attempts with the same correctness on the same problem, C and Q are still negatively correlated**, because both depend on the mode and correct attempts are a mixture of S and D whenever a_S > 0. The size of that conditional correlation is ≈ −π(1−π)·δ_C·δ_Q / (σ_C σ_Q) within the correct stratum, where δ is the S−D shift. [INFER]
- **H-corr (no latent mode).** Correctness itself (for example, finding the right method) changes C and Q. The within-pair rates can be anything, but **the conditional correlation of C and Q given (problem, Y) is ≈ 0**, apart from length confounding. [INFER]
- **H-artefact (one reviewer's boundary-token hypothesis, and C-0084).** C-0083's reversal comes from a near-deterministic `<|message|>` token entering the retained 64-token prefix, or from length. The reversal disappears when only the answer's content tokens are used, and it tracks final-message length. [SPEC]
- **H-null.** Within problems, the signals carry no information: r_C = r_Q = ½ and the conditional correlation is 0. [INFER]

---

## Proposal 1 (top): fresh Euler panel with full token logging, and the conditional-correlation test

**1. Target.** C-0053 against the alternatives, plus C-0082, C-0083 and C-0084 as by-products.

**2. What is measured.** The panel is gpt-oss-120b at medium effort, K = 8 independent attempts per problem. Each attempt logs:
- token ids, the sampled log-probability and top-5 log-probabilities at every position;
- the position and token count of every tool call;
- finish reason;
- prefill, output and tool tokens (so every stage's tokens are charged);
- the full final message, without the 2,000-character clip.

Derived per attempt:
- C, the number of calls;
- the token position of the first call;
- Q_content, the mean log-probability over the final-answer number's own tokens;
- Q_64, which replicates the C-0083 logger statistic exactly;
- lowest-group confidence (the minimum mean confidence over 1,024-token windows, which is the C-0084 statistic);
- length.

Primary endpoint: the problem-averaged partial correlation ρ(C, Q_content | problem, Y), estimated within correct attempts and within wrong attempts separately, and controlling for log(output length).

Secondary endpoints:
- r_C, the within-pair more-calls-is-right rate on finish = "stop", submitted pairs (C-0082);
- r_Q under Q_content and under Q_64 (C-0083, and the artefact contrast);
- per-arm descriptive accuracy, mean ktok and U = 100·acc − 0.5·ktok.

**3. Predictions.**

| Quantity | H-mode (C-0053) | H-corr | H-artefact | H-null |
|---|---|---|---|---|
| ρ(C, Q_content \| problem, Y), length-adjusted | < 0 in both strata | ≈ 0 | ≈ 0 | ≈ 0 |
| r_C (C-0082) | > 0.5 | any | ≈ 0.5 | 0.5 |
| r_Q with Q_content | < 0.5 (reversal) | any | ≈ 0.5 | 0.5 |
| r_Q with Q_64 minus r_Q with Q_content | ≈ 0 | ≈ 0 | clearly ≠ 0, larger for short messages | ≈ 0 |
| Position of first call, wrong vs right attempts | later or none for wrong | any | no difference | no difference |

The conditional-correlation row is the one where H-mode and H-corr differ. The Q_64 versus Q_content row separates both from the artefact explanation. [INFER]

**4. Smallest setup.**
- **Problems.** All 170 Euler problems is the population option. To afford K = 8, use the problems that were mid-difficulty in stored ONE seeds (estimated success between 0.15 and 0.85), since discordant pairs exist only there. This subset is a selection, and results are stated for "mid-difficulty Euler" only, not for the population [OBS:CHARTER.md rule 16]. The expected size is about 60 problems [SPEC]; the exact count is fixed from stored seeds before any generation.
- **Code.** Extend `LPSession.gen` so it keeps `c.token_ids`, `token_logprobs` and `top_logprobs` per segment, compressed and written to a per-attempt `.npz` file. Run through `python -m rloop job`. Clean up GPU memory and temporary files on exit.
- **Power gate, zero GPU, before the run.** Compute s_D for r_C from the stored E-0040 Euler rows (problem-clustered, finish = "stop" and submitted). The conservative bound is MDE ≤ 2.80·0.5/√60 ≈ 0.18 on a rate. Eight attempts give up to 16 discordant pairs per problem, so the real s_D should be well below the 0.5 bound [INFER]. If the computed MDE for ρ is above 0.15, enlarge K to 12 instead of running underpowered.

**5. Known-answer check.** A synthetic two-mode generator with planted π = 0.3, a_S = 0.1, a_D = 0.7 and planted δ_C, δ_Q gives a known negative ρ. A one-mode generator where Y shifts C and Q gives ρ = 0. The analysis must recover the first within its interval and the second as containing 0. Separately, on 5 real attempts, the token log-probability of `<|message|>` after `final` is read directly. This settles the boundary-token question at the instrument level.

**6. GPU cost.** About 60 problems × 8 attempts × about 11k output tokens ≈ 5.3M tokens, plus tool turns [SPEC]. Estimated 8–12 GPU-hours on gpu-server at tensor parallelism 2–4. The cap is 14 GPU-hours, which is under the 16 GPU-hour per-experiment limit.

**7. Ledger consequences.**
- ρ < 0 in both strata, with length adjustment: C-0053 gains support from an audited experiment → S2/S3 for an early-mode gate.
- ρ ≈ 0 but r_C or r_Q ≠ 0.5: C-0053 is weakened in favour of H-corr. C-0082 or C-0083 stand alone as selector signals, and C-0060 (thread T02, the selector) should be told.
- The Q_64 versus Q_content gap is clearly nonzero: C-0083 as stated is an artefact and should be rewritten on Q_content.
- Every rate's interval contains 0.5 with MDE ≤ 0.15: C-0053 is falsified on this stratum. Graveyard it, with revive_if set to "a different family shows ρ < 0".

The infeasible, falsified and imprecise outcomes are reported apart.

---

## Proposal 2: prefix-fork commitment test (is the mode set early?)

**1. Target.** C-0053's word "latent". A mode implies commitment early in the trace. Errors that arise late, step by step, imply none.

**2. What is measured.** This reuses the Proposal 1 panel. For 30 discordant problems, take each attempt's prefix up to the first tool call, or up to 512 tokens if it makes no call. Resample 4 continuations from each prefix. The measures are:
- the intraclass correlation (ICC) of correctness among continuations from the same prefix, compared with the ICC among fresh attempts (which is 0 by construction);
- the continuation accuracy from wrong-origin prefixes versus right-origin prefixes.

**3. Predictions.**

| Quantity | Mode set early (H-mode) | Mode or errors arise late | H-null |
|---|---|---|---|
| Continuation accuracy, right-origin minus wrong-origin prefixes | Large and positive | ≈ 0 | ≈ 0 |
| Within-prefix ICC of correctness | > 0 | ≈ 0 | ≈ 0 |
| Calls in continuations from prefixes that made no call | Stay low | Revert to the problem mean | Revert |

**4. Setup.** 30 problems × 2 origin prefixes × 4 continuations = 240 continuations, each about 8k tokens.

**5. Known-answer check.** Fork from the full trace minus its final message. Continuations should then reproduce the origin's answer at a high rate, so the "right minus wrong" gap is near its maximum.

**6. GPU cost.** About 4–6 GPU-hours. It depends on Proposal 1's logged prefixes.

**7. Ledger consequences.** A large gap supports an early-commitment refinement of C-0053, which would be a new hypothesis claim proposed then. A gap ≈ 0 means a pre-payment gate on early traces has no basis.

---

## Proposal 3: cross-scored answer belief (style confidence versus answer belief)

**1. Target.** C-0083 against H-artefact. The question is whether "higher final-message confidence" reflects belief in the answer or only the writing style of the message.

**2. What is measured.** Use teacher forcing on Proposal 1's traces. After each attempt's analysis channel, prefill `<|channel|>final<|message|>` plus a fixed answer template. Then score the log-probability of its own answer and of each sibling attempt's distinct answer. The measure is the margin m = lp(own) − max lp(sibling answer), compared between wrong and right members of discordant pairs.

**3. Predictions.**

| Quantity | Wrong attempts hold confident wrong beliefs (H-mode) | Style artefact (H-artefact) | H-null |
|---|---|---|---|
| Margin m, wrong member minus right member | > 0 | ≈ 0 | ≈ 0 |
| Agreement of m with the Q_64 reversal | Same sign | Q_64 reversal without an m effect | — |

**4. Setup.** Prefill only, with no generation. About 60 × 8 traces × (1 + about 3 candidates) scoring passes.

**5. Known-answer check.** Score the gold answer and a random integer on 10 right attempts. The gold answer must win in all 10.

**6. GPU cost.** About 1–2 GPU-hours.

**7. Ledger consequences.** This changes C-0083's statement: it is either rewritten on belief margin or noted as a style artefact.

---

## Why the top proposal beats the others

Proposal 1 is the only one where H-mode and H-corr predict different outcomes. Both explanations can produce within-pair rates away from 0.5, so measuring r_C or r_Q alone, which is what every earlier iteration tried, cannot discriminate them. The conditional correlation given correctness can. Proposal 1 also settles the boundary-token question at the instrument level by reading one token's log-probability directly. It measures C-0082, C-0083 and C-0084 on the same logged panel, and it produces the traces that Proposals 2 and 3 depend on. At about 10 GPU-hours, with a zero-GPU power gate first, it gives the most information per GPU-hour and is small enough to run as written.

## Parking lot
- Repeating Proposal 1 on MathConstruct, where the shorter-attempt rule is 0.66 within pairs, would test whether the mode generalises across families. This is for later, not now.