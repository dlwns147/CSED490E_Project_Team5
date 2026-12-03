# S1 (Diagnose), iteration 38, thread T03: two proposals on the "confident shortcut" signals in Project Euler

## Summary

I re-read the T03 claims and the iteration-36 synthesis, which was rejected twice. I also re-read the logger code (`poc/lp_session.py`, 53 lines). All four of Codex's fatal objections from iteration 36 come from one choice: the design tried to compute its power gate from **stored** rows. Stored rows keep only rounded per-token values and no token identities, and they come from a different population. The fix is to drop the stored-row route. Both proposals below collect a fresh, fully logged panel with a **fixed** four attempts per problem. Its first block of problems is an internal pilot that sets the gate, using the same raw endpoints and the same population as the rest of the panel.

The top proposal (P1) can also test C-0053's covariance prediction, which only needs a non-zero within-cell covariance. It cannot recover C-0053's individual loadings. I am moderately confident P1 can run as written. No hypothesis here has experimental support yet.

**Setting:** Part A (inference-time), standard no-check setting (iii). Gold answers are used offline only. **Tier:** PILOT, so no claim changes status (directive 12-03).

**Terms used throughout:**
- **Discordant pair:** two attempts at the same problem where exactly one is right. W is the wrong member and R the right member.
- **L, the legacy statistic:** the logger's retained final slice. It takes `token_logprobs[j+2:]` (j is the position of `<|channel|>` followed by `final`), drops missing values, keeps the first 64 and rounds each value to 3 decimals. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- **Q:** the unrounded mean log-probability over content tokens only. A token counts as structural (not content) if its id is a harmony special-token id.
- **N:** the number of tool calls in an attempt.
- **Wrong-higher rate:** r_X = problem-averaged E[w(X_W, X_R)], where w(a,b) = 1[a>b] + ½·1[a=b]. Above 0.5 means wrong attempts look more confident on score X.

## How the iteration-36 objections are resolved

| Codex fatal (iteration 36) | Resolution in P1 |
|---|---|
| The power gate used rounded-score variances for raw-score endpoints | The variance comes from raw Q, measured on the fresh panel's pilot block. No rounded proxy is used. |
| The four-attempt fallback changed the eligible population | The attempt count is fixed at m = 4 from the start, so there is no fallback and the population never changes. |
| Stored rows cannot be aligned to token positions | No stored row is used. The new logger saves token ids for every attempt. [INFER] |
| Precision did not match the multiplicity-adjusted intervals or separate detection from equivalence | Two separate gates are computed at the Bonferroni level z = 2.24 (97.5%, two endpoints): one for detection and one for equivalence. |

---

## P1 (top): T03-FRESH4, a fresh fully logged Euler panel with an internal-pilot gate

**1. Targets.** C-0083 (the wrong member's final message is more confident), C-0090 (the legacy statistic is inflated by its own token composition), C-0093 (traces carry no within-problem information), and C-0053/C-0089 through a covariance contrast:
- C-0053: a shared latent shortcut mode.
- C-0089: separate call and confidence signals with no shared state.

The tool-call side (C-0092, finish filter) is reported descriptively only.

**2. What is measured.**
- **Primary endpoints:** r_Q, and the paired contrast D = r_L − r_Q. D is split exactly into a rounding term and a structure term by recomputing the pair rankings from four per-attempt scores (S_Q, S_QR, S_LR, S_L), as defined in the iteration-36 model.
- **C-0053 versus C-0089:** κ = the pooled covariance of (N, Q) inside problem × correctness cells. With four attempts, a cell can hold two or more attempts, so κ is identified. [INFER]
  - Under a binary latent mode M with N = n − αM + ε and Q = q + βM + ε, the cell covariance is −αβ·Var(M | problem, Y).
  - So C-0053 predicts κ < 0, and C-0089 predicts κ ≈ 0.
  - κ < 0 does not uniquely identify a binary mode, and κ ≈ 0 does not rule out a small αβ. P1 reports κ against its interval and does not claim to recover the loadings. [INFER]
- **Trace reading (rule 13):** finish reasons, truncation flags, retry counts, submit status, token totals and top-5 arrays are logged for every attempt.

**3. Predictions.**

| Hypothesis | r_Q | D (L minus Q) | κ (calls vs content confidence, within cells) |
|---|---|---|---|
| C-0083, a real confidence reversal | > 0.5 | any | any |
| C-0090, logger artefact only | inside 0.5 ± δ | > 0, with the structure term > 0 | any |
| C-0093, no information | inside 0.5 ± δ | inside 0 ± δ | ≈ 0 |
| C-0053, shared shortcut mode | > 0.5 | any | < 0 |
| C-0089, separate signals | > 0.5 | any | ≈ 0 |

The κ column separates C-0053 from C-0089. These two make the same prediction about r_Q, which is why the panel needs four attempts rather than two. [INFER]

**4. Smallest setup.**
- **Problems:** the 170 Euler problems, sorted by id. gpt-oss-120b, medium effort, the `poc/tir_dispute2.py` initial-attempt prompt, temperature 1.0, top_p 0.95, logprobs K = 5, TIR_CTX 64000.
- **Seeds:** blocks 40–43, with one clean session per attempt.
- **Logger:** a new subclass `poc/lp_session_full.py` that stores token ids, every log-probability and the finish and stop reasons. `lp_session.py` is not modified.
- **Order of work:**
  1. **Block 1 (internal pilot):** the first 40 problems by id × 4 attempts.
  2. **Gate:** compute ŝ for D and for r_Q (problem-level SDs on eligible problems) and the number of eligible problems in the block, then project the full-panel eligible count n̂.
  3. **Detection gate:** 3.08·ŝ/√n̂ ≤ δ, where 3.08 = 2.24 + 0.84 (two-sided at 97.5%, 80% power).
  4. **Equivalence gate:** 2.24·ŝ/√n̂ ≤ δ/2.
  5. **Material effect:** δ = 2.0 / (100·π̂_disc), capped at 0.15. Here 2.0 is the prespecified utility margin from directive 12-02, π̂_disc is the share of problems with a discordant pair, and the formula uses C-0087's relation gain ≈ 100·π_disc·(r − 0.5).
- **If a gate fails:** stop. Block 1 is reported as descriptive data, labelled "underpowered, not continued".
- **Analysis:** a 2,000-replicate bootstrap that resamples problems (clustered by problem).
- **Baselines on the same attempts**, each reported as accuracy, mean fully charged thousands of tokens and U = 100·acc − 0.5·ktok:
  - ONE (keep the first attempt);
  - CONF-TAIL (the existing tail-confidence selector);
  - ASC-2 (the agreement baseline), only with its real stopping rule.

**5. Known-answer checks.**
- On a dry run of 3 problems, the new logger's recomputed L must equal the legacy `summary()` value exactly.
- A synthetic panel with planted r_Q = 0.65 and planted κ = −0.3 must be recovered inside its intervals.
- Evaluation audit: 30 random discordant pairs plus 3 blinded, planted label flips. The audit passes only if all 3 flips are found (covers C-0094, evaluation errors).

**6. Cost.** At most 16 GPU-h, which is the per-experiment cap. The cost of block 1 is measured during the run, not assumed. If block 1's measured cost projects the full panel above 16 GPU-h, the run stops after block 1.

**7. What the outcomes would do.** No claim changes status, because this is a pilot.
- r_Q "differs" together with κ < 0: write a CONFIRM-tier prereg for C-0053, then go to S3.
- r_Q "equivalent" together with D > 0: the evidence favours C-0090. T03 moves toward parking, and the PI is notified.
- Everything "equivalent": recommend parking T03. The T01 thread (Part B, label-free RL) should know that confidence-based label-free rewards lack within-problem signal on Euler.
- "Imprecise": record it. That falsifies nothing.

## P2 (add-on to P1): answer-swap likelihood probe, prefill only

**1. Target.** C-0083 versus C-0093, measured on content alone and with no message-composition confound.

**2. What is measured.** For each discordant pair, keep W's trace up to `<|channel|>final<|message|>` and teacher-force two strings: W's own answer a_W and R's answer a_R. The score is Δ = log p(a_W | trace_W) − log p(a_R | trace_W). The same is done with R's trace. This uses vLLM `prompt_logprobs`, which needs a prefill and no sampling. The statistic asks whether wrong traces commit more strongly to their own answer than right traces do. Both answers are short numeric strings, so the structural tokens cancel by construction. [INFER]

**3. Predictions.**

| Hypothesis | E[Δ on W's trace] − E[Δ on R's trace] |
|---|---|
| C-0083 / C-0053, confident shortcut | > 0 |
| C-0093, no information | ≈ 0 |
| C-0090, artefact only | ≈ 0, because the composition confound is gone |

**4. Setup.** It runs on P1's stored traces after P1 finishes. There is no new sampling.

**5. Known-answer check.** On a trace whose final answer was edited to a planted value, the planted answer's log-probability must rise to near 0, confirming that forced scoring reads the right positions.

**6. Cost.** Under 1 GPU-h (an estimate: prefill only over about 2 × the number of discordant pairs).

**7. What the outcomes would do.** Same mapping as P1. P2 is the cleanest content-only check, but it only exists if P1 runs.

---

## Why the top proposal beats the others

P1 is the only design that answers every one of Codex's four iteration-36 objections. It does so by removing their cause, the stored-row gate, rather than adding more patches. It is also the only design that can tell C-0053 apart from C-0089, through the within-cell covariance κ that four fixed attempts make identifiable. Its built-in stop rule caps what it can waste at block 1: about a quarter of the panel, at a cost measured rather than guessed. This also follows the 12-03 directive to prefer fresh, fully logged generation over more stored-row diagnostics.

P2 costs almost nothing but depends on P1's traces. The deferred design with eight or more attempts per problem (for C-0091, route-dependent sign) would cost several times more, and P1's block-1 variance is the input it needs before it can be sized.

~~~brief
**What changed.** The confidence question on Project Euler failed preregistration again in iteration 36. The cause was trying to set the power check from old stored records, which keep only rounded values, lack token identities, and come from a different set of attempts. This proposal stops relying on them.
**Question.** On Project Euler, do wrong attempts sound more confident in their final answer than right ones? If so, is that because of real content, a quirk of how the logger built the number, or a shared "shortcut" mode that also makes wrong attempts use fewer tool calls?
**Proposal.**
1. Generate a fresh panel: 4 attempts at each of 170 problems, logging every token, its log-probability and the finish reason.
2. Run the first 40 problems as an internal pilot. Use them to compute the smallest detectable effect and compare it with the effect worth 2 utility points (U = 100 × accuracy − 0.5 × thousands of tokens). Continue only if the comparison passes.
3. Because each problem gets 4 attempts, we can test whether tool calls and confidence move together within problems. A shared shortcut mode predicts they do; two separate signals predict they do not. The two-attempt design could not tell these apart.
4. An add-on uses under 1 GPU-hour (estimated). It forces each trace to "say" both the wrong and the right answer and compares the model's probabilities, which removes the logger's formatting tokens from the question entirely.
**Strength of support.** The logger facts are read directly from the code. Everything else is reasoning only; no experiment has tested it yet.
**What would prove it wrong.** Content-only confidence that matches between right and wrong attempts (within the margin) would rule out a real reversal. An inconclusive result rules out nothing.
**Cost and limits.** At most 16 GPU-hours. The run stops after the first 40 problems if power or projected cost fails. This is a pilot, so it changes no claim's status.
**Next.** Lock this pilot. If it shows nothing on every measure, park the confident-shortcut thread.
~~~

## Parking lot
- A design with eight or more attempts per problem for C-0091 (whether more tool calls marks the right attempt flips sign by problem route). It should be sized from P1's block-1 variance.