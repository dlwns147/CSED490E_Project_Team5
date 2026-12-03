I've read all the inputs. The synthesis is below.

# Synthesis for S1 (diagnose), iteration 38, thread T03: confident-shortcut signals on Project Euler

## Summary

This merges two candidate S1 proposals (A and B) and two blind reviews (R1 and R2) for thread T03. T03 owns C-0053, the hypothesis that a hidden "confident shortcut" mode makes wrong attempts use fewer tool calls and sound more confident.
- **Candidate A** proposes a zero-GPU fixture test of the legacy confidence logger. It asks whether stored summaries can identify content-only confidence rankings.
- **Candidate B** proposes a fresh, fully logged panel: 4 attempts on each of the 170 Euler problems, with an internal-pilot power gate. B adds a prefill-only "answer-swap" probe.

The reviews split. R1 prefers B and calls A uninformative, because reading the code already settles A's question. R2 prefers A and finds three fatal flaws in B:
- B's covariance discriminator lacks the assumptions it needs.
- B's gate extrapolates from a non-random block and misuses the utility identity.
- B's answer-swap contrast is confounded, and its sanity check cannot work.

Both reviews explicitly recommend the same merge: keep B's fresh recording, and use A's fixtures to validate the new logger, not to recover historical rows. This synthesis follows that merge. It makes one pilot preregistration and repairs every fatal item R2 raised:
- The internal-pilot block is drawn at random.
- The utility anchor uses the probability that a specified pair is discordant.
- The covariance between calls and confidence becomes descriptive only.
- The answer-swap probe is dropped in its current form.

Confidence that the design runs as written: moderate. Confidence about any T03 hypothesis: none has experimental support.

**Notation** (used throughout):
- **Discordant pair:** two attempts at the same problem where exactly one is right. W is the wrong member and R the right member.
- **Retained final slice:** the logger's `token_logprobs[j+2:]`, where j is the position of the `<|channel|>` token followed by `final`. Missing values are dropped and the first 64 values kept.
- **L:** the legacy statistic, the mean of the slice values after rounding each one to 3 decimals.
- **L_raw:** the same mean without rounding.
- **Q:** the unrounded mean over the slice's content (non-structural) positions. A token is structural if its id is a harmony special token.
- **T:** the whole-trace mean sampled log-probability.
- **N:** the number of tool calls in an attempt.
- **w(a,b)** = 1[a>b] + ½·1[a=b].
- **Wrong-higher rate r_X:** the mean of w(X_W, X_R) over discordant pairs. Above 0.5 means wrong attempts look more confident on score X.
- **U** = 100·acc − 0.5·ktok, where ktok is thousands of tokens with every stage charged.

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **The legacy logger loses information.** `poc/lp_session.py` slices from j+2, drops missing values, keeps the first 64, stores no token identities in `summary()`, and rounds each value to 3 decimals. So stored summaries cannot, in general, give content-only confidence. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
2. **C-0053's latent loadings cannot be identified by two-attempt mean contrasts.** C-0053 is the shared shortcut-mode hypothesis. Paired mean differences identify only loading-times-imbalance products, and neither candidate claims to recover the separate loadings. [OBS:knowledge/claims.jsonl] [INFER]
3. **Use the structural-share identity L_raw − Q = h·(μ_S − Q) as a known-answer check.** Here h is the share of structural tokens in the retained slice and μ_S their mean log-probability. A states it as a fixture check; B inherits it from the iteration-36 four-score decomposition. [INFER]
4. **No result changes a claim's status.** A treats its test as an instrument check. B labels itself PILOT tier under directive 12-03. [OBS:process/directives.md]
5. **Setting and roles.** Both work in Part A (inference-time), the standard no-check setting (iii). Gold answers are used only offline. Claude implements and runs; Codex reviews. [OBS:process/directives.md]

## 2. Divergent (one candidate only; each survived review)

**From A**
- **(A) Edge-case fixtures for the logger.** The fixtures cover:
  - structural-token inclusion;
  - missing structural versus missing content values;
  - per-token rounding;
  - the 64-value boundary;
  - an absent final channel;
  - `finish_reason="length"`.

  Each fixture exercises the real `LPSession.gen()`/`summary()` with the completion client mocked and network calls made to fail. Both reviews keep these: R1 as unit tests for B's new logger, R2 as bounded logger validation. [INFER]
- **(A) A complete-summary collision criterion.** A witness counts only if the *entire* `summary()` output is identical while the content ranking against a fixed reference reverses. R2 adds that the witness must also hold fixed the unrounded `mean_lp` and the confidence aggregates, not only `final_lp`. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [INFER]
- **(A) Synthetic fixtures test the logger's contract, not what the deployed server emits.** Finding no collision in finite fixtures proves nothing in general. [INFER]
- **(A) Utility is not defined for synthetic fixtures.** Accuracy and U are reported as not applicable for logger fixtures, so they are not mistaken for a method baseline. [INFER]

**From B**
- **(B) A fresh panel with a fixed four attempts per problem.**
  - The attempt count is fixed at m = 4 from the start, so the eligible population never changes. This removes the iteration-36 objection to a 2-versus-4 fallback.
  - Each attempt runs in a clean session.
  - A new logger subclass `poc/lp_session_full.py` stores token ids, all log-probabilities, top-5 arrays, finish and stop reasons, and retry counts. `lp_session.py` is not modified.

  [INFER]
- **(B) An internal pilot sets the gate from raw endpoints in the same population.** A first block of problems gives the variance, and continuation depends on a computed gate. Detection and equivalence gates are separate and use the Bonferroni z = 2.24 for two endpoints. The detection constant is 3.08 = 2.24 + 0.84 for 80% power, which R1 checked. [INFER]
- **(B) The material effect is anchored on utility.** The rate margin δ comes from the 2.0-unit utility margin through C-0087's relation: gain ≈ 100·P(discordant)·(r − 0.5) over picking a random pair member. R2 required repairing the probability used; the repaired form is in the prereg. [OBS:knowledge/claims.jsonl]
- **(B) Measured baselines on the same attempts**, each reported as accuracy, ktok and U:
  - ONE: keep the first attempt.
  - CONF-TAIL: the existing tail-confidence selector.
  - ASC-2: the agreement baseline, run with its real stopping rule.

  [INFER]
- **(B) An evaluation audit with blinded planted label flips** (C-0094: grader or gold-answer errors). R2 adds that finding planted flips tests only the audit's sensitivity. It does not bound natural label errors. [INFER]
- **(B) A stop rule based on block-1 cost that is measured, not assumed.** R2 adds that cost must also be enforced inside the run, not only checked after block 1. [INFER]
- **(B) Within-cell covariance κ between N and Q, kept descriptive only.** κ is the covariance of calls and content confidence inside problem × correctness cells. Its role as a discriminator is disputed (Conflict 2). [INFER]

## 3. Conflicts (not resolved by argument)

| # | Conflict | Position A or B | Reviewer positions | Cheapest resolving action and cost |
|---|---|---|---|---|
| 1 | Run a stand-alone logger fixture experiment or a fresh panel next | A: the fixture test first, as a "decisive prerequisite". B: the fresh panel. | R1: A's outcome is decided analytically and tests no scientific claim, so it is fatal. R2: A is sound but narrow; historical recoverability is not a prerequisite for fresh collection. | Write the complete-summary collision witness by hand and run it once through the real `summary()`. It becomes part of the prereg's Stage 0 (CPU, minutes). Both reviews accept A's fixtures as validation for the new logger, so the stand-alone experiment is not queued. |
| 2 | Whether κ < 0 separates C-0053 (shared mode) from C-0089 (separate call and confidence signals) | B: yes. Under N = n − αM + ε_N and Q = q + βM + ε_Q, the within-cell covariance is −αβ·Var(M \| problem, Y). | R2: the full expression adds the terms −α·Cov(M, ε_Q \| Z), β·Cov(ε_N, M \| Z) and Cov(ε_N, ε_Q \| Z), where Z is (problem, Y). A mode that determines correctness leaves no within-cell variance. C-0093 does not imply κ = 0. R1: κ has no power gate, and solution route or message length could produce κ < 0 without a shared state. | An analytic and simulation check of the sign of κ under correlated residuals and route mixtures (CPU, under 1 h, zero GPU), before any design treats κ as a discriminator. Until then, κ is descriptive in this pilot. |
| 3 | Whether the internal-pilot gate will pass | B: the stop rule limits the waste to block 1. | R1: with Euler accuracy near 51.5% and 20–30% of problems discordant, detection needs a per-problem SD of about 0.14–0.2. That is R1's own estimate, not a measurement, and the gate will probably fail. | An advisory projection from the stored discordance rate (CPU, minutes; Stage 0 of the prereg). The binding gate is still block 1, about 3.8 GPU-h as an allocation. |
| 4 | Whether B's answer-swap probe can be repaired | B: wrong traces commit more strongly to their own answer. | R1: fixable by normalising per token and fixing the sanity check. R2: fatal, because symmetric own-answer commitment c gives a contrast of 2c > 0, and editing a suffix cannot change the probability of its first token given the same prefix. | Derive an own-minus-other orientation on both traces with per-token normalisation and a scoring fixture of known conditional probabilities (analytic, zero cost). Parked until that is done and reviewed. |

## 4. Dropped

- **A's fixture test as a stand-alone experiment.**
  - Why: R1 judged its outcome decided analytically, because a map that rounds and discards identities is not one-to-one. It also tests no T03 scientific claim, which A concedes.
  - What survives: its fixtures and collision criterion, as Stage 0 of the panel.
- **B's "κ separates C-0053 from C-0089" and the κ column of B's prediction table, including "C-0093 predicts κ ≈ 0".**
  - Why: R2 judged this fatal (residual covariance terms omitted; independence of correctness does not imply independence of calls and confidence). R1 also found no power gate and a route or length confound.
- **B's gate block made of "the first 40 problems sorted by id".**
  - Why: R2, fatal: a fixed prefix is not a probability sample of the panel.
  - Replaced by a seeded random block.
- **B's δ = 2.0/(100·π_disc), where π_disc is the share of problems with any discordant pair.**
  - Why: R2, fatal: C-0087 needs the probability that a *specified* pair is discordant.
  - Replaced by the pair-level probability π_pair and a discordant-pair-weighted rate.
- **B's P2 answer-swap probe as written.**
  - Why: R2, fatal: the contrast is confounded by symmetric commitment. Both reviews found its known-answer check invalid, and R1 found a length confound.
  - Moved to the parking lot pending repair.
- **B's statement that all four iteration-36 objections came from stored rows.**
  - Why: R2 says it is inaccurate. The multiplicity and the detection-versus-equivalence objections are separate and are fixed in the prereg itself.
- **B's outcome "everything equivalent → tell T01 that confidence-based label-free rewards lack within-problem signal".**
  - Why: R2: pooled equivalence cannot establish absence, because opposite problem effects can cancel.
- **A's "decisive prerequisite" framing.**
  - Why: R2: a fresh panel stores aligned token identities directly, so historical recoverability does not block it.
- **A's opening phrase saying the logger "drops token identities … before retaining its final slice".**
  - Why: R2 found this imprecise. The code uses the token strings to locate the slice; identities are only missing from the stored summary.
- **No fabricated citations were found.** Neither candidate cites a paper.

## 5. Ranked shortlist

1. **T03-FRESH4, a repaired pilot.** It runs a CPU logger validation using A's fixtures, then a seeded random internal-pilot block of 40 problems × 4 attempts, a computed gate, and the full 170-problem panel. It is the only executable design that can contradict the artefact-only account (C-0090) and the no-information account (C-0093) against a real reversal (C-0083), using content-only confidence on identical attempts. Cap: 16 GPU-h.
2. **Deferred: an analytic and simulation check of κ** (Conflict 2; CPU, under 1 h). It must come before any design that uses calls-versus-confidence covariance to separate C-0053 from C-0089.
3. **Parked: a repaired answer-swap probe** (Conflict 4). It runs on T03-FRESH4's traces at under about 1 GPU-h, which is an estimate rather than a measurement.

---

~~~prereg
# Preregistration — T03-FRESH4: content-only versus legacy final-message confidence on a fresh 4-attempt Euler panel (pilot)

- Type: discriminative
- Target claims: C-0083, C-0090, C-0093 (primary); C-0053, C-0089, C-0091, C-0092, C-0094 (descriptive only)
- Question (one sentence): On fresh, fully logged gpt-oss-120b attempts at the 170 Euler problems in the standard no-check setting, is the wrong member of a discordant pair more confident in its final message on content tokens alone (C-0083), is any legacy wrong-higher rate only a product of message composition and rounding (C-0090), or is there no within-problem confidence information at all (C-0093)?

Tier: PILOT (directive 12-03). Results never promote, refute or retire ledger claims. They report rates, intervals, traces and accuracy–token trade-off numbers only. Part A, setting (iii) no check. Gold answers are used only offline. Claude writes all code, runs every job and does all labelling. Codex pre-flights and audits only.

## Mathematical model
For one attempt, the retained final slice holds values v_1..v_k (k ≤ 64). These are exactly the positions the legacy logger keeps: `token_logprobs[j+2:]`, missing values dropped, first 64. S is the set of structural positions in the slice (token id in the harmony special-token set `<|message|>`, `<|return|>`, `<|end|>`, `<|start|>`, `<|channel|>`, `<|call|>`, checked by id). C is the set of content positions, and h = |S|/k. Four per-attempt scores:
- S_Q = Q = mean_{t∈C} v_t (content, raw);
- S_QR = mean_{t∈C} round3(v_t) (content, rounded);
- S_LR = L_raw = mean_t v_t (structure included, raw);
- S_L = L = mean_t round3(v_t) (the legacy statistic).

Identity: L_raw − Q = h(μ_S − Q). Q is undefined when C is empty.

Rates. Within each problem, take every pair of the 4 attempts (6 pairs). A pair is usable for score X if it is discordant and X is defined for both members. The primary rate is **discordant-pair-weighted**: r_X = Σ_usable w(X_W, X_R) / #usable. Let π_pair be the share of all within-problem pairs that are discordant and usable, averaged over the 170 problems. Under exchangeable attempts this gives exactly the C-0087 identity: a selector that keeps the higher-scored member of a random pair gains 100·π_pair·(r − 0.5) utility units over a random member at equal acquisition cost. This is a margin anchor only. It is not a claim of advantage over baselines with different acquisition costs. The problem-averaged rate is reported as a secondary result.

Primary endpoints:
- r_Q;
- D = r_L − r_Q, split exactly into a rounding term (r_L − r_LR) and a structure term (r_LR − r_Q) by recomputing pair rankings from the four scores.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0083 (real final-message confidence reversal, absent in whole-trace confidence) | 97.5% problem-clustered interval of r_Q lies above 0.5; r_T not above 0.5 | interval of r_Q lies inside 0.5 ± δ |
| C-0090, artefact-only version (logger composition and rounding create the legacy reversal) | r_Q inside 0.5 ± δ, while D > 0 and the structure term r_LR − r_Q > 0 | r_Q above 0.5 outside the margin, or D inside 0 ± δ |
| C-0093 (no within-problem information) | r_L, r_Q and r_T inside 0.5 ± δ | any of the three intervals excludes 0.5 |

Pooled rates inside the margin would not establish conditional independence, because problem-dependent effects can cancel (C-0093 note).

## Design
- Manipulated variable: none in the model. The comparison is between scores computed on the same attempts: legacy versus content-only, raw versus rounded.
- Controlled variables:
  - gpt-oss-120b, medium effort, the `poc/tir_dispute2.py` initial-attempt prompt;
  - temperature 1.0, top_p 0.95, logprobs K = 5, TIR_CTX 64000, T.MAXCALLS unchanged, native python tool;
  - a clean session per attempt.
- Seeds: 4 attempts per problem (≥ 3). Attempt a ∈ {0,1,2,3} uses session seed (40+a)·1000 + problem index, the tir_dispute2 scheme with new blocks 40–43. Stage 0 checks by grep that blocks 40–43 do not appear in any existing results directory, including those of the running E-0050/E-0051/E-0052. Blocks 44–47 are the fallback.
- Problems: the 170 Euler problems (`run_compute.problems("euler")` ∪ `("eulert")`). **Block 1** is the first 40 problems of a random permutation drawn with numpy seed 38, so it is a simple random sample. Block 2 is the remaining 130.
- Logger: `poc/lp_session_full.py`, a subclass that stores, per completion, token ids, token strings, all sampled log-probabilities, top-5 dicts, raw finish and stop reasons, and the retry count, plus the unchanged legacy `summary()`.
- Retries: an HTTP or server error is retried up to 3 times with the same seed, and every retry's tokens are charged. After that the attempt is `failed_infra` and excluded with a count.
- Runs: through `python -m rloop job` on gpu-server GPUs 0–7, so jobs.jsonl rows and logs are kept under results/.
- Strongest simple baselines on the same attempts, each as (accuracy, mean fully charged ktok) with paired differences, a Pareto view and U:
  - ONE: attempt 0.
  - CONF-TAIL as coded in `poc/tir_dispute2.py`, applied to attempts 0/1. If their answers disagree, keep the attempt with the higher `tail_conf` (mean DeepConf token confidence over the last 2,048 tokens). Otherwise keep the agreed answer. Both attempts are charged.
  - ASC-2: attempts 0/1. If their final answers agree, stop. Otherwise buy attempt 2 and return the majority answer, falling back to attempt 2 when all three differ. Charged for the attempts actually bought.
- Known-answer / sanity tests:
  1. **Stage 0 logger fixtures (from candidate A).** CPU only, run against both the legacy `LPSession` and the new subclass, with the completion client mocked and network calls made to fail. Fixtures cover:
     - no structural tokens and values that are exact multiples of 0.001, where L = Q is required;
     - structural fixtures with h ∈ {1/10, 1/3}, where L_raw − Q = h(μ_S − Q) must hold to 1e-9;
     - missing structural versus missing content values;
     - the 64-value boundary;
     - no final channel;
     - `finish_reason="length"`;
     - inconsistent token and log-probability array lengths, which must be rejected.

     It also includes one hand-built complete-summary collision: two fixtures with an identical full `summary()` dict (including `mean_lp`, `mean_conf`, `lowest_group_conf`, `tail_conf`, `final_lp`) whose Q ranking against a fixed reference reverses. All inputs, expected and actual values, the index maps, the source revision and the command are retained.
  2. **Dry run on 3 problems.** The new logger's recomputed L must equal the legacy `summary()` L exactly.
  3. **Planted synthetic panel.** The analysis script recovers a planted discordant-pair-weighted r_Q = 0.65 and planted κ = −0.3 inside their intervals.
  4. **Evaluation audit (C-0094).** Before any rate is read: a simple random sample of 30 discordant pairs (seed 38), plus 3 planted label flips unknown to the auditor. Claude checks the complete outputs, the extracted answers, the gold answers and the problem statements.
     - The audit procedure passes only if all 3 flips are found.
     - Natural label errors found in the 30 pairs are reported with an exact binomial interval. That interval applies to the audited sample, not the panel.

## Stage 0 — CPU (stop limit 2 h)
- Logger fixtures (known-answer test 1). Any failure means the run is infeasible as designed. Fix once and rerun; if it fails again, stop and record "infeasible".
- Seed-block check (Design, Seeds).
- **Advisory projection, not binding.** From the stored Euler initial attempts A and B in `/NAS/SJ/POSTECH/nlp/results/x44/tirdis2_{euler,eulert}_medium_s14_15.jsonl` and `..._s16_17.jsonl`, take only the share of discordant pairs, π̃_pair. Report the implied δ and the per-problem SD that the detection gate would require. No variance is taken from stored rows.

## Stage 1 — internal pilot and computed gate
- Generate block 1 (40 problems × 4 attempts).
- The gate script outputs only nuisance quantities. It computes no effect estimate or interval for r_Q or D until the full panel is finished:
  - π̂_pair;
  - the eligible and usable counts;
  - the per-problem SD ŝ of the delta-method linearised contributions to r_Q and to D over the 40 problems (problems with no usable pair contribute zero weight);
  - ŝ⁺, the 80th percentile of a 2,000-replicate problem-clustered bootstrap of each SD;
  - measured GPU-h.
- Material effect: δ = 2.0/(100·π̂_pair), capped at 0.15. Here 2.0 utility units is the prespecified margin from directive 12-02 and the C-0033 rule.
- Gates, each required for both r_Q and D, with n = 170:
  - Detection: MDE = 3.08·ŝ⁺/√170 ≤ δ, where 3.08 = 2.24 + 0.84 (two-sided α = 0.05 Bonferroni over 2 endpoints, 80% power). The rule-11 form 2.80·s/√n is also reported for reference.
  - Equivalence precision: 2.24·ŝ⁺/√170 ≤ δ/2.
- Cost gate: if measured block-1 GPU-h × 170/40 > 16, stop.
- If any gate fails, block 2 is not run. Block 1 is reported descriptively, labelled "underpowered, not continued", with all computed numbers.
- Block 1 enters the final analysis. Continuation depends only on nuisance quantities (SDs, π_pair, cost), not on effect estimates, and this is stated in the report.

## Stage 2 — block 2 and analysis
- Generate the remaining 130 problems × 4 attempts. A hard cap is enforced by the job wrapper: generation stops when cumulative GPU-h for this experiment, including Stage 1, reaches 16. The partial panel is then reported as infeasible-as-designed if fewer than 170 problems are complete.
- Analysis script: `poc/t03_fresh4_analysis.py`.
  - Clustering: 2,000-replicate bootstrap that resamples problems.
  - Primary intervals: Bonferroni 97.5% for r_Q and D.
  - Missing Q: pairs with an undefined Q are excluded from Q-based endpoints, and the excluded count is reported. As a sensitivity analysis, undefined Q counts as the lowest confidence.
- Decision rule per primary endpoint:
  - the interval excludes 0.5 (r_Q) or 0 (D): "differs";
  - the interval lies inside 0.5 ± δ or 0 ± δ: "equivalent within margin";
  - otherwise: "imprecise".
- Secondary, descriptive only, with no conclusions:
  - r_T, r_QR, r_LR and the two decomposition terms;
  - problem-averaged versions of all rates;
  - the more-calls-is-right rate, with and without the finish-and-submit filter (C-0092);
  - **κ**: pooled within problem × correctness cell covariance of N and Q over cells with ≥ 2 attempts, reported overall, within tertiles of content-token count, and after residualising on content-token count. No inference about C-0053 versus C-0089 is drawn; see the iteration-38 notes on both claims.
  - per-problem dispersion of the more-calls-is-right rate (input for C-0091).
- Trace reading (rule 13): finish reasons, truncation, retry counts, missing final channels, the distribution of h, token totals including retries, and execution provenance per attempt.

## Metrics
- Primary (diagnostic, hypothesis-specific): discordant-pair-weighted r_Q; D = r_L − r_Q with its rounding and structure terms.
- Secondary: r_L, r_T, r_QR, r_LR; problem-averaged rates; κ (descriptive); more-calls-is-right rates; baselines ONE, CONF-TAIL, ASC-2 as (accuracy, ktok), paired differences, Pareto view, and U = 100·acc − 0.5·ktok with every stage charged.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0 fixture failure after one fix | infeasible as designed | none | S1: redesign the logger |
| Gate fails (power or cost) | underpowered; block 1 descriptive | none | S1: size a larger-m or multi-family design from block-1 numbers |
| r_Q "differs" (above 0.5) | descriptive support for a real reversal | none (pilot) | S6: CONFIRM-tier prereg for C-0083 |
| r_Q "equivalent" and D "differs" (> 0) with structure term > 0 | descriptive support for the artefact-only account | none (pilot) | S8: note for C-0090; the PI may lower T03's priority |
| r_Q, r_L, r_T all "equivalent" | no pooled signal; cancellation not excluded | none (pilot) | S8: recommend the PI consider parking T03 as a resource decision, not a refutation |
| any endpoint "imprecise" | falsifies nothing | none | S8: record it |

## Budget
- Max GPU-hours: 16 in total (block 1 about 3.8 as an allocation, not a measurement), enforced by the job wrapper. Stage 0: CPU, under 2 h.
- Max wall-clock: 48 h.

## Pseudocode
```
stage0: run fixtures on LPSession and LPSessionFull -> assert; grep seed blocks; advisory pi_pair from stored A/B pairs
perm = rng(38).permutation(170); B1 = perm[:40]; B2 = perm[40:]
for p in B1: for a in 0..3: run clean session seed (40+a)*1000+idx(p) with LPSessionFull via rloop job
gate: pi_pair, s_plus(rQ), s_plus(D), gpu_h  -> if any gate fails or gpu_h*170/40>16: report block1, stop
for p in B2: same, abort if cumulative gpu_h >= 16
audit: 30 random discordant pairs + 3 planted flips (Claude), before reading rates
for each problem: score S_Q,S_QR,S_LR,S_L,T,N per attempt; all 6 pairs; usable discordant pairs
r_X = sum w / #usable; D = r_L - r_Q = (r_L - r_LR) + (r_LR - r_Q)
bootstrap problems x2000 -> Bonferroni 97.5% CIs; classify differs/equivalent/imprecise
baselines ONE, CONF-TAIL(att 0/1), ASC-2(att 0/1[,2]) -> acc, ktok, U, paired diffs
descriptive: kappa (overall, length tertiles, residualised), call rates, traces
```

```predictions
- id: P1
  endpoint: r_Q
  hypothesis: C-0083
  predicts: "Bonferroni 97.5% problem-clustered interval of the discordant-pair-weighted content-only wrong-higher rate r_Q lies above 0.5"
  contradicted_by: "interval of r_Q lies inside 0.5 +/- delta"
- id: P2
  endpoint: D
  hypothesis: C-0090
  predicts: "97.5% interval of D = r_L - r_Q lies above 0, structure term r_LR - r_Q > 0, and r_Q inside 0.5 +/- delta"
  contradicted_by: "interval of D lies inside 0 +/- delta, or r_Q interval lies above 0.5 +/- delta"
- id: P3
  endpoint: [r_L, r_Q, r_T]
  hypothesis: C-0093
  predicts: "all three intervals inside 0.5 +/- delta"
  contradicted_by: "any of the three intervals excludes 0.5"
- tier: pilot
  claim_changes: none
```
~~~

```concept
flowchart LR
  P["170 Euler problems (random block of 40 first)"] --> G["gpt-oss-120b, 4 fresh attempts each"]
  G --> F["full logger: token ids + raw logprobs (changed)"]
  X["CPU fixtures validate logger"] --> F
  F --> S["retained final slice ≤64"]
  S --> L["L: structure + per-token rounding"]
  S --> Q["Q: content only, raw (changed)"]
  L --> D["D = r_L − r_Q"]
  Q --> D
  F --> K["gate on block 1: MDE ≤ δ"]
  K --> G
```

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0053","notes":"Iteration 38: in the model N = n − alpha·M + eps_N and Q = q + beta·M + eps_Q, the within problem-and-correctness covariance of tool calls and content confidence equals −alpha·beta·Var(M | problem, correctness) plus residual terms −alpha·Cov(M, eps_Q), beta·Cov(eps_N, M) and Cov(eps_N, eps_Q), all conditional on problem and correctness. A mode that fully determines correctness leaves no within-cell variance. A negative covariance therefore does not identify the shared shortcut mode, and a zero covariance does not exclude it, unless conditional residual assumptions are justified. The iteration-38 fresh four-attempt pilot (T03-FRESH4) reports that covariance descriptively only."}
{"op":"update","id":"C-0089","notes":"Iteration 38: the prediction that tool calls and content confidence are uncorrelated within problem-and-correctness cells holds only if the residuals of calls and confidence are conditionally independent given problem and correctness. Solution-route mixtures or final-message length can create a within-cell covariance with no shared latent state, so the covariance cannot separate this hypothesis from the shared-shortcut hypothesis until those assumptions are checked analytically or by simulation."}
{"op":"update","id":"C-0093","notes":"Iteration 38: independence of traces from correctness given the problem does not imply that tool calls and confidence are uncorrelated with each other, so a within-cell calls-confidence covariance is not a test of the no-information hypothesis; the hypothesis is tested through legacy, content-only and whole-trace wrong-higher rates."}
{"op":"update","id":"C-0087","notes":"Iteration 38: the utility identity 100·P(discordant)·(r − 0.5) requires the probability that a specified attempt pair is discordant, not the share of problems containing any discordant pair; on a panel with several attempts per problem the matching rate is weighted by discordant pairs, and the identity compares with a random pair member at equal acquisition cost, not with baselines that buy different numbers of attempts."}
{"op":"update","id":"C-0083","notes":"Iteration 38: the T03-FRESH4 pilot measures this claim on fresh four-attempt Euler attempts with a discordant-pair-weighted content-only rate on the legacy retained positions, alongside legacy and whole-trace rates; as a pilot it cannot change this claim's status."}
{"op":"update","id":"C-0095","notes":"Iteration 38: because the stored summary keeps per-token rounded final-slice values without token identities, content-only confidence rankings cannot in general be recovered from stored Euler rows; the project stops reconstructing historical rows and validates a new full logger with fixtures instead."}
```

~~~brief
**What changed.** The confidence question on Project Euler has a repaired, runnable pilot. Old stored records are dropped as a data source. Logger checks now only validate the new full logger.
**Question.** Are wrong attempts more confident in their final answer than right ones once formatting tokens and rounding are removed, or is the earlier signal a logger quirk, or noise?
**Result.** Both models now back one pilot:
1. A CPU check of the logger on hand-built inputs (under 2 hours).
2. Fresh runs of 4 attempts on each of 170 Euler problems, logging every token. A random block of 40 problems comes first and decides, by a computed power check, whether the run continues.
3. The run is compared with keep-the-first-attempt, the tail-confidence selector and the agreement baseline. Each is reported as accuracy, tokens and utility, where utility = 100 × accuracy − 0.5 × thousands of tokens.
**Why we think so.** The logger facts come from reading the code. Everything else is reasoning only.
**What would prove it wrong.** If wrong and right attempts have matching content-only confidence within the margin worth 2 utility points, a real reversal is ruled out for this pilot. An inconclusive result rules out nothing.
**Disagreements.** One model claimed that the link between tool calls and confidence inside problems could separate a shared "shortcut" mode from two independent signals. The other showed that this needs unchecked assumptions. It is reported only as a description, and a short simulation (under 1 CPU-hour) would settle it. The models also differed on whether the logger check is worth running alone. It now runs only as a validation step.
**Next.** Lock and run the pilot: at most 16 GPU-hours, stopping after about 4 GPU-hours if power or cost fails.
~~~

## Parking lot
- **A repaired answer-swap probe.** Score own-answer-minus-other-answer log-likelihood on both traces, normalised per token, with a scoring fixture of known conditional probabilities. It would run on T03-FRESH4's traces at under about 1 GPU-h (an estimate) and needs review first.
- **An analytic and simulation check of the sign of the calls-versus-confidence covariance** under correlated residuals and route mixtures (CPU, under 1 h). It must come before any covariance-based test of C-0053 against C-0089.
- **A design with eight or more attempts per problem for C-0091** (whether more tool calls marks the right attempt flips sign by solution route). It should be sized from T03-FRESH4's block-1 numbers.