I checked the reviewer's code claims against `gate_nc.py`, `restart_confirm.py` and `tir_submit.py`, and the final stage document follows.

# T05 · Stage D (final, after review): a preregistered fresh attempt bank for restart cutoffs on Euler and MathConstruct

## Summary

This stage designs one pilot experiment for thread T05 (Part A, standard no-check setting, gpt-oss-120b). It targets C-0117 (the restart gain disappears against matched-cost mixtures of baselines), C-0113 (the within-problem submission hazard declines) and C-0114 (problem heterogeneity explains the pooled decline). It also covers C-0144, C-0145, C-0146 and C-0118. The design is a fresh, fully logged bank of six independent attempts per problem, generated in 2,000-token requests so that every cutoff on a 2,000-token grid is an exact request boundary. All stop-or-select policies are replayed from that bank.

The reviewer found nine major problems. I checked the code claims against `poc/gate_nc.py`, `poc/restart_confirm.py` and `poc/tir_submit.py`, and they hold:
- My draft's GATE-SHORT and ASC-2 differed from the existing implementations.
- Naive chunking would split messages, because the runner parses only the latest response.
- Tool timeouts are observations in the runner, not terminations.

The final version fixes all nine:
- It drops the impossible requirement that C-0146 beat same-cutoff capped ONE on tokens.
- It freezes baseline definitions under their existing names.
- It marks planning precision as unknown until calibration.
- It reports hazard sign and equivalence separately.
- It specifies a persistent message buffer.
- It sets every pilot status transition to "none".
- It adds a quantitative audit design.

I am confident in the identities and the replay argument. I have no confidence about effect sizes. This stage writes text only, so no dry-run artifacts exist yet. The prereg makes the dry run a hard-stop Stage 0, and I record that as an operational block rather than claiming the pilot is executable.

---

## Answers to the review

1. **C-0146 against same-cutoff capped ONE (accept).** Restart at τ pays the first attempt exactly as capped ONE does, plus a second attempt whenever the first has not submitted. So K_RESTART(τ) − K_CAPONE(τ) = E[(1−S₁τ)·K₂] ≥ 0, which makes the draft's "no more tokens than capped ONE" impossible. The claim is revised:
   - **Required comparator:** C-0146 must dominate termination-triggered RESTART with identical fallback, and must lie above the matched-cost frontier.
   - **Capped ONE:** it becomes an acquisition-value control. I report incremental accuracy, tokens and U, and "buying the second attempt pays" requires positive incremental U.
2. **Baseline definitions (accept).** I re-read the code:
   - `gate_nc.py` buys iff attempt-1 tokens exceed τ, with τ cross-fitted on a decile grid plus ∞. It selects the shorter attempt by tokens (tie → attempt 1) with no submission condition.
   - `restart_confirm.py` implements ASC-2 as: stop if attempts a and b agree, else take c and answer with the last non-empty answer in the order c, b, a.
   - My draft changed both. The prereg now freezes the existing definitions under the existing names, and labels modified variants separately.
   - PROV2 gets the same treatment. The existing flag used a 300-character output prefix, so PROV2-300 reproduces that and PROV2-FULL is a labelled variant.
   - PHP is frozen to the E-0026 code path, or reported infeasible.
3. **Planning precision (alternative).** I accept that the draft's 1.6-point, 1.15k-token and 2.1-point figures had no derivation; the 1.6 belonged to RESTART against ONE. They are removed and marked unknown. The calibration slice computes each endpoint separately.
   - **Conservative variance:** because s_D from 40 problems is itself noisy, MDE is projected with the upper 80% limit of s_D, a change on top of the counter-proposal.
   - **Cluster counts:** MathConstruct MDE uses source-problem cluster counts.
   - **Accuracy gate:** a token-only gate cannot show maintained accuracy. If the accuracy MDE exceeds 2.0 points, the pilot is descriptive on accuracy and no efficacy decision is made. A later confirm run must use a prespecified accuracy noninferiority margin of −1.0 point (the margin registered in `gate_nc.py`) together with token reduction.
   - **Matched-accuracy token gap:** it gets its own bootstrap interval, and I retract the claim that it is better powered.
4. **C-0113 mechanism (accept).** Fixed fast/slow attempt types produce the same sign, so a hazard slope cannot identify attempt-level runaway.
   - **C-0113:** its statement is narrowed to the observable restriction, a negative problem-stratified within-problem submission-hazard slope.
   - **Runaway mechanism:** it is not tracked as a claim until an identifying design exists. Iteration 64 found it does not change restart value.
   - **Competing terminations:** the primary estimand is the cause-specific hazard of submission, with competing terminations censored for that cause. Cause-specific hazards for each competing termination are secondary. Administrative censoring (the 38k cap, context exhaustion) is labelled separately.
   - **Estimator validation:** a simulation under the actual runner's stopping process (KA3b) must recover a planted slope.
5. **Overlapping hazard rules (accept).** A precise slope with its interval in (−0.20, 0) satisfies both "declining" and "negligible", so the old table could support and refute through different rows. Now two properties are reported separately: sign (upper bound < 0) and negligibility (interval inside ±0.20). Both may hold. A negative pooled slope with a negligible within-problem slope is "compatible with composition", never proof of constant hazard. The decomposition is kept, with a bootstrap interval and the excluded population stated.
6. **Chunk continuation and cancellation (accept).** The runner breaks on `finish_reason="length"` and parses `text` from the latest response only, so naive chunking leaves message suffixes. Tool timeouts and crashes are observations followed by a new session, not terminations. The prereg now specifies:
   - **Buffer and counters:** a persistent message buffer across chunks. Call and nudge counters advance only on completed messages, and the 200-call and 3-nudge rules are unchanged.
   - **Tool behaviour:** unchanged. The `error` termination class is only an exception escaping `solve()`.
   - **Fixtures:** split header, split code, split final channel, submission exactly at a cutoff, a chunk ending exactly on a stop token, and context exhaustion.
   - **Cancellation:** short-1@2 and DeepConf are charged through the next 2k boundary at or after the stop trigger. Exact-token charging is a sensitivity row.
   - **Dry-run artifacts:** this stage cannot produce them, and I say so explicitly.
7. **Pilot status transitions (accept).** Every status change in the decision table is now "none". The cutoff-irrelevance rule is also corrected. A token difference that is negative but inside the ±1k band does not refute C-0145. Refuting it needs an interval entirely outside the band. I added a simultaneous accuracy–token curve over the whole τ grid, and class-level statements need that band.
8. **C-0118 audit (accept).**
   - **Fixtures:** extraction fixtures are frozen before generation, with nested braces, equals signs, fractions and digit grouping. They are coordinated with thread T08, which owns reader-dependent policy behaviour.
   - **Sampling:** stratified audit sampling with stated inclusion probabilities, Horvitz–Thompson estimation, and uncertainty propagated by bootstrap.
   - **Replay:** a reader defect that changes agreement or provenance flags triggers a replay of the affected policies under the corrected reader, which is valid because the bank stores full text.
   - **PHP:** prompt-dependent PHP branches are regenerated.
   - **Historical attribution:** it stays unresolved.

---

## Analysis

### Estimands

**C-0117 frontier gap.** Each baseline arm b has a population point (K_b, A_b), meaning mean generated tokens and accuracy. Randomising between two policies per problem gives every point on the segment between them. The matched-cost frontier is therefore the upper concave envelope Ā(k) of {(K_b, A_b)} ∪ {(0, 0)}, and a candidate's gap is g = A_c − Ā(K_c) [INFER]. C-0117 predicts g ≤ 0. The envelope, the cross-fitted cutoff and the cross-fitted GATE-SHORT gate are all re-estimated inside every bootstrap replicate. Power for g is unknown until calibration, so g is descriptive at pilot tier and a positive g only motivates a confirm run.

**C-0113 and C-0114 hazard model.** Bins are 2,000 generated tokens, b = 1…19. Attempt j of problem i is at risk in bin b if it is still running at the bin start, and the event is a submission in that bin. The model is logit h_ijb = α_i + β·(b·2k/8k), with α_i conditioned out (stratified conditional logit) to give β_W, and a single α to give β_P. Slopes are per 8k tokens. The mixture caveat from iteration 57 applies: a declining β_W does not identify a mechanism [OBS:host/rloop/iterations/0057-T05-D/review_final.md].

**C-0114 decomposition.** On the common set E of problems with an attempt at risk at both 8k and 16k, let p_it be the submit-within-the-next-8k probability and w_it = n_it/Σ_E n_it. Then Σw_i,16·p_i,16 − Σw_i,8·p_i,8 = Σw_i,16(p_i,16 − p_i,8) [within] + Σ(w_i,16 − w_i,8)·p_i,8 [composition]. The bootstrap interval and the excluded problems are reported [INFER].

**C-0144 against C-0145.** The two-attempt model from iteration 64 gives A(τ) = F_c(τ) + (1−F_s(τ))·ã + e·G(τ) and K(τ) = E[min(H,τ)] + (1−F_s(τ))·k [INFER]. The terms are:
- H: the actual termination point.
- F_s, F_c: the probabilities of a submission and of a correct submission by τ.
- ã: a fresh attempt's success including its fallback.
- k: a fresh attempt's cost.
- e: the probability a fresh attempt leaves no answer.
- G: the attempt-1 fallback term.

C-0144 predicts ΔA16 > 0 and ΔK16 < 0. C-0145 predicts both inside narrow bands and most non-submitting first attempts ending before 16k.

### Why replay is valid

The cap enters generation only through `max_tokens = min(CAP − used, ctx − len(ids))`, and nudges and call limits depend on counts [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]. The bank caps each request at the next multiple of 2,000 generated tokens and continues from the same token IDs, with a persistent buffer for the current message. Sampling is Markov given the prefix, so chunking leaves the distribution unchanged. The chunked bank is not claimed to reproduce earlier unchunked runs, because request seeds differ [INFER]. A stop policy at τ is a function of the logged prefix, so replay equals direct execution on the same trajectories. The known-answer test checks this with a deterministic mock, since vLLM batching is not bitwise reproducible.

### Graveyard and trivial explanations

No graveyard entry covers restart cutoffs. G-0002 ("more runtime") is a different intervention. Controls for the trivial explanations:
- **Fallback alone:** RESTART-T-FB.
- **Stopping alone:** capped ONE at the same cutoff.
- **Cutoff tuned on evaluation rows:** cross-fitting inside the bootstrap.
- **Accounting:** the C-0118 contrast.

### External context

- short-m@k cancels parallel generations after the first m finish, under a stated speed convention [FACT:arXiv:2505.17813].
- Online DeepConf stops traces by group confidence against a warm-up threshold [FACT:arXiv:2508.15260].
- PHP feeds earlier answers back as hints [FACT:arXiv:2304.09797].
- ESC stops when a window of answers agrees [FACT:arXiv:2401.10480].
- On a selected small-model MATH cohort without tools, continuing beat restarting at matched budget [FACT:arXiv:2609.03436]. This lowers the prior for C-0144 but is not a direct test.
- Trial-answer early exit [FACT:arXiv:2504.15895] changes the prompt, so it is outside this panel.

---

## Open questions

- **Dry run.** We don't know yet whether the runner passes the fixtures. The cheapest check is Stage 0 (under 1 GPU-hour). Because this stage is text-only, the queue must run Stage 0 first. I escalate this, non-blocking.
- **Accuracy endpoint power.** We don't know yet. The 40-problem-per-family calibration slice (about 2.5 GPU-hours) answers it.
- **MathConstruct cluster count.** It is read from the manifest and fixes MC power.
- **PHP code path.** If the E-0026 code cannot be located, PHP is reported infeasible.
- **Scaled-down DeepConf.** Six traces with two warm-up traces, against 16 in the published setting. It is labelled as such.
- **RESTART with a PHP hint (C-0116)** is deferred, because it changes the prompt.

## Ranked shortlist

1. **P1 (ΔA16 and ΔK16 on Euler)** separates C-0144 from C-0145 and shows whether any cutoff variant is worth pursuing.
2. **Hazard sign and equivalence plus the decomposition** separate C-0113 from C-0114 at no extra generation cost.
3. **C-0146 against identical-fallback RESTART**, with capped ONE as the acquisition-value control.
4. **Frontier gap against the frozen panel (C-0117)**, descriptive at pilot tier.
5. **C-0118 audit and differential accounting**, done before any gain is attributed.

---

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0113","status":"hypothesized","statement":"On fresh Euler attempts with gpt-oss-120b, the problem-stratified cause-specific discrete-time hazard of submitting a final answer per 2,000-generated-token bin, estimated from several independent attempts per problem with competing terminations censored for that cause, has a negative slope in elapsed generated tokens.","predictions":["The problem-stratified conditional-logit slope per 8,000 generated tokens has a 95% upper bound below zero on the fresh fully logged Euler bank."],"falsified_by":"A 95% lower bound at or above zero for the stratified slope rejects a declining within-problem hazard; an interval spanning zero is imprecise; the slope sign alone does not identify attempt-level runaway versus a fixed mixture of fast and slow attempt types.","notes":"Iteration 68 (final, after review): statement narrowed to the observable hazard restriction because a declining within-problem hazard cannot distinguish attempt-level runaway from fixed fast and slow attempt types; the runaway mechanism is not tracked as a claim until an identifying design exists. Tested in the fresh chunked bank with sign and equivalence reported separately, an estimator check under the runner's actual stopping process, and no status change at pilot tier."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"Iteration 68 (final, after review): tested in the same bank by the pooled slope, the problem-stratified slope and a within-versus-composition decomposition with a bootstrap interval on the common set of problems with attempts at risk at both 8,000 and 16,000 tokens (excluded problems listed). A negligible within-problem slope (interval inside plus or minus 0.20 log-odds per 8,000 tokens) with a negative pooled slope is described only as compatible with composition dominating, not as exact constant hazard; sign and negligibility are separate properties and both can hold. No status change at pilot tier."}
{"op":"update","id":"C-0117","status":"hypothesized","notes":"Iteration 68 (final, after review): the frontier gap is candidate accuracy minus the upper concave envelope of the frozen measured panel (ONE, existing-definition RESTART, identical-fallback RESTART, ASC-2, GATE-SHORT, PROV2-300, short-1@2, online DeepConf, PHP) at the candidate's mean generated tokens, with cutoff, gate and envelope re-estimated inside each problem-clustered bootstrap replicate. Its precision is unknown until the 40-problem calibration slice per family; the earlier 1.6-point figure belongs to RESTART versus ONE. Descriptive at pilot tier; a positive gap only motivates a confirm-tier run."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 68 (final, after review): the fresh runner logs and charges every request including infrastructure-failed runs, so the differential accounting correction is the utility gap under full accounting minus the gap under an emulated legacy overwrite-on-retry rule. Grading is audited on a stratified sample with stated inclusion probabilities and Horvitz-Thompson estimation with bootstrap uncertainty; extraction fixtures are frozen before generation with thread T08, and a reader defect that changes agreement or provenance decisions triggers replay of the affected policies (regeneration for PHP), not rescoring alone."}
{"op":"update","id":"C-0144","status":"hypothesized","notes":"Iteration 68 (final, after review): primary pilot endpoint P1 (16,000- versus 38,000-token restart cutoff) in the fresh chunked bank. Planning precision for accuracy and tokens is unknown until the 40-problem calibration slice; if the accuracy MDE exceeds 2.0 points the accuracy side is descriptive and a later confirm run needs an accuracy noninferiority margin of 1.0 point alongside token reduction. No status change at pilot tier."}
{"op":"update","id":"C-0145","status":"hypothesized","falsified_by":"A 95% interval for the 16,000-versus-38,000 restart accuracy difference or token difference that lies entirely outside the plus or minus 0.5-point or plus or minus 1-thousand-token band rejects it for that contrast only; a negative token difference inside the band does not reject it; intervals overlapping the band edges are imprecise.","notes":"Iteration 68 (final, after review): decided by the P1 contrast plus a termination-cause table by 2,000-token bin for first attempts; the conclusion is restricted to the evaluated contrast unless a simultaneous band over the whole cutoff grid (8, 12, 16, 24, 38 thousand) covers the class. No status change at pilot tier."}
{"op":"update","id":"C-0146","status":"hypothesized","statement":"On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, a two-attempt policy that restarts at a completed-request cutoff chosen by cross-fitting over problem folds from 8,000 to 38,000 generated tokens, or immediately after an unsubmitted termination, and answers with attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's last non-empty answer, reaches higher accuracy at no more fully charged tokens than termination-triggered RESTART with the identical fallback and lies above the matched-cost mixture frontier of the frozen measured panel, while its increment over capped ONE at the same cutoff is reported as the value of buying the second attempt in accuracy, tokens and utility.","predictions":["On a fresh fully logged bank replayed at completed-request boundaries, with cutoff and frontier selection repeated inside a problem-clustered paired bootstrap, the held-out accuracy difference against identical-fallback RESTART has a 95% lower bound above zero with a token-difference upper bound at or below zero, and the frontier gap has a 95% lower bound above zero, in each family separately."],"falsified_by":"A 95% upper bound at or below zero for the accuracy difference against identical-fallback RESTART, or for the frontier gap, rejects it in that family; intervals spanning zero, or endpoints whose computed MDE exceeds the plausible 1-2 point effect, are imprecise or untested; capped ONE at the same cutoff is not a token-dominance comparator because restart adds a nonnegative second-attempt cost to the same first attempt.","notes":"Iteration 68 (final, after review): the requirement to use no more tokens than same-cutoff capped ONE was removed because it is impossible by construction; capped ONE is the acquisition-value control reported with incremental accuracy, tokens and utility."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2401.10480","title":"Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning"}
{"id":"arXiv:2609.03436","title":"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories"}
{"id":"arXiv:2504.15895","title":"Dynamic Early Exit in Reasoning Models"}
```

```concept
flowchart LR
  P[Euler 170 / MathConstruct] --> G["gpt-oss-120b S0, 6 seeds, 2k-token chunks with message buffer (changed)"]
  G --> L[full log: token ids, top-5 logprobs, full tool outputs, terminations]
  L --> R["replay policies at 2k boundaries (changed)"]
  R --> C["RESTART(tau), cross-fitted CF-RESTART (changed)"]
  R --> B[frozen baselines: ONE, ASC-2, GATE-SHORT, PROV2-300, short-1@2, DeepConf]
  G --> H[PHP rounds, E-0026 code, generated separately]
  C --> F[accuracy, tokens, U, active-param tokens, frontier gap]
  B --> F
  H --> F
  L --> Z[hazard: sign and equivalence, decomposition]
```

~~~prereg
# Preregistration — Fresh chunked restart bank: cutoff, hazard and frontier on Euler and MathConstruct

- Type: discriminative (pilot tier; Part A; standard no-check setting iii)
- Target claims: C-0144 / C-0145 (primary P1), C-0113 / C-0114 (hazard), C-0146 and C-0117 (method and frontier, descriptive at pilot tier), C-0118 (accounting and grading)
- Question: in fresh gpt-oss-120b attempts with no answer-time check, does stopping attempt 1 at 16,000 generated tokens and restarting change accuracy and tokens relative to the 38,000-token cap, and is the within-problem submission hazard declining, negligible, or imprecise?
- Execution: Claude implements, runs and measures. Codex reviews the Stage-0 artifacts and audits the result, and never measures. Runs go through `python -m rloop job` or the gpu-server wrapper, which writes jobs.jsonl rows (t, cmd, rc, secs, GPUs, log).
- Operational block, stated plainly: this design was written by a text-only stage. No dry-run artifacts exist yet. Stage 1 and later must not start until the Stage-0 artifacts exist and Codex's pre-flight passes. Pilots never promote claims.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0144: late submissions less precise than a fresh attempt with fallback | Euler ΔA16 = A_RESTART(16k) − A_RESTART(38k) has a 95% lower bound > 0 and ΔK16 an upper bound < 0 | ΔA16 upper bound ≤ 0 at an accuracy MDE ≤ 2.0 points |
| C-0145: early unsubmitted stops make the 16k-vs-38k cutoff irrelevant | Both 95% intervals inside ±0.5 points and ±1.0k tokens, and more than 50% of unsubmitted first attempts end before 16k | Either interval lies entirely outside its band |
| C-0113: within-problem submission hazard declines | Stratified slope β_W has a 95% upper bound < 0 (per 8k tokens) | β_W lower bound ≥ 0 |
| C-0114: heterogeneity explains the pooled decline | β_P upper bound < 0 and β_W interval inside ±0.20 (compatible only) | β_W interval excludes the ±0.20 band |
| C-0146: cross-fitted cutoff restart | Held-out accuracy minus RESTART-T-FB: lower bound > 0 and token-difference upper bound ≤ 0, per family | Upper bound ≤ 0 (rejected); spans 0 (imprecise) |
| C-0117: baseline mixtures explain the gain | Frontier gap g upper bound ≤ 0 | g lower bound > 0, which only motivates a confirm run |
| C-0118: artefacts explain the gain | Full-minus-legacy accounting correction plus audited errors remove the C-0146 − RESTART-T-FB utility gap | The corrected gap keeps its sign and interval |

```predictions
setting: no_check
tier: pilot
model: gpt-oss-120b (reasoning medium, S0 prompt, poc/tir_submit.py semantics)
families: [euler_170, mathconstruct_source_clusters]
attempts_per_problem: 6
seeds: [41, 42, 43, 44, 45, 46]
primary_endpoint: P1_euler  # dA16 = A_RESTART(16k)-A_RESTART(38k), dK16 = K_RESTART(16k)-K_RESTART(38k)
planning_MDE: unknown_until_calibration  # computed on the 40-problem calibration slice with the upper 80% limit of s_D; MDE = 2.80*s_D/sqrt(n_clusters)
plausible_effect:
  P1_accuracy_points: [1.0, 2.0]
  P1_tokens_k: [1.0, 3.0]
C-0144: {dA16_lower_gt: 0, dK16_upper_lt: 0}
C-0145: {dA16_interval_inside: [-0.5, 0.5], dK16_interval_inside_k: [-1.0, 1.0], early_unsubmitted_share_gt: 0.5}
C-0113: {beta_within_per8k_upper_lt: 0}
C-0114: {beta_pooled_per8k_upper_lt: 0, beta_within_per8k_interval_inside: [-0.20, 0.20], status: compatible_only}
C-0146: {acc_minus_restartTFB_lower_gt: 0, tokens_minus_restartTFB_upper_le_k: 0}
C-0117: {frontier_gap_upper_le: 0, status: descriptive_at_pilot}
power_stop: "On the 40-problem calibration slice per family, recompute s_D (upper 80% limit) and project MDE = 2.80*s_D/sqrt(n_clusters) for P1 accuracy, P1 tokens, U and the frontier gap. Continue a family only if its P1 token MDE <= 1.5k (a design choice). If the P1 accuracy MDE > 2.0 points, report accuracy descriptively with no efficacy decision; a later confirm run needs an accuracy noninferiority margin of 1.0 point plus token reduction. Never loosen a threshold."
claim_promotion: "none at pilot tier; every status transition is none"
```

## Design

### Population
- Euler: all 170 problems (euler + eulert), gold from `run_compute.problems`.
- MathConstruct: the 276-instance panel of E-0047 with the fixed grader of E-0004. The unit of inference is the source problem, and the cluster count is read from the manifest.
- Order: fixed by SHA-256 of `T05-68|<id>`. The first 40 problems (clusters) per family form the calibration slice, which is part of the final panel.

### Generation (the only manipulation is how requests are cut)
- `poc/tir_submit.py`, arm S0, effort medium, 38,000-token cap. Tool behaviour is unchanged: a timeout or crash returns an observation and a new session, and nudges (3) and the call limit (200) depend only on counts.
- **Chunking.** Each request has `max_tokens = min(room, 2000·ceil((used+1)/2000) − used)`.
  - A chunk that ends with `finish_reason="length"` on the boundary is not parsed. Its ids and text are appended to a persistent message buffer for the current assistant message, and generation continues from `ids + g` with nothing appended.
  - The buffer is parsed only when the message ends (call or return stop token, final text, or an absolute cap or context exit).
  - If a length-finished chunk's last token is the call or return token, it is treated as a stop.
  - Call, nudge and used-token counters advance on completed messages and tokens, not on chunks.
  - Request seed = 1000·s + crc(id)%997 + request index.
- **Failures.** The only `error` termination is an exception escaping `solve()`. Infrastructure failures (HTTP, server) are re-run with the next seed offset. Every failed run is logged and charged under full accounting. If more than 1% of attempts remain unrunnable, the experiment is infeasible as designed.
- **Logging.** Each request logs input-id hash, generated ids, top-5 logprobs, finish reason, usage, full tool outputs (not cut at 300 characters), submission events and the latest non-empty answer state.
- **Seeds.** 41–46 per problem. A check confirms these are unused in `results/`.

### Answer and fallback rule
The answer is the submission. If none, it is the last `\boxed{}` in the final channel, else the last non-final `submit` value, else empty. For two-attempt policies the order is attempt 2's submission, attempt 2's fallback, attempt 1's fallback.

### Frozen policy specification (existing definitions keep their names; new or modified variants are labelled)
| Name | Acquisition | Selection / answer | Fallback and ties | Tuning | Source |
|---|---|---|---|---|---|
| ONE | attempt 1 only | its answer | its fallback | none | existing |
| RESTART-E0100 | at most 2 attempts; stop at the first attempt that submitted within 38k | that submission; no completion scored wrong | none | none | `poc/restart_confirm.py` |
| RESTART-T-FB | as RESTART-E0100 | attempt 2 submission, else its fallback, else attempt 1's fallback | stated order | none | new, labelled |
| CAP-ONE(τ) | attempt 1 stopped at τ | its answer at τ | its fallback | none | new, labelled |
| CF-RESTART | restart on unsubmitted termination or at τ* | as RESTART-T-FB | stated order | τ* from {8,12,16,24,38}k by 5-fold problem cross-fitting, maximising training-fold U | new (C-0146) |
| ASC-2 | attempts a, b; stop if their normalised non-empty answers agree, else take c | agreement: b's answer; else the last non-empty answer in the order c, b, a, else a's | as stated | none | `poc/restart_confirm.py` (`asc`) |
| GATE-SHORT | buy attempt 2 iff attempt-1 tokens > τ | the shorter attempt by tokens, tie → attempt 1 | none | τ from the decile grid of pooled attempt tokens plus +inf, 5-fold cross-fit, maximising U | `poc/gate_nc.py` |
| GATE-SHORT-S | as GATE-SHORT plus buy if attempt 1 did not submit | shorter submitted answer | stated order | as above | new, labelled secondary |
| PROV2-300 | buy attempt 2 if attempt 1's flag is set, computed from the 300-character output prefix | attempt 2 unless also flagged, else attempt 1 | none | none | `poc/tir_prov.py` |
| PROV2-FULL | as PROV2-300 with the flag from full tool outputs | as above | none | none | new, labelled secondary |
| short-1@2 | two attempts in parallel; first submission wins | the winner's answer | if neither submits, both charged and attempt 1's fallback used | none | new, replay-defined |
| Online DeepConf (scaled-down) | 6 traces, 2 warm-up; stop below the 10th percentile of warm-up lowest-group confidence (2,048-token window); consensus stop at 0.95; confidence-weighted vote | vote | none | none | new, replay-defined |
| PHP | round 1 is bank attempt j; hint rounds until two consecutive equal answers or 4 rounds | last answer | none | none | E-0026 code, path and commit frozen in the manifest; if absent, infeasible |

- **Cancellation convention.** For short-1@2 and DeepConf the primary charge runs through the next 2k boundary at or after the winner's termination or the stop trigger. The exact-token charge is a sensitivity row. Tool latency is ignored; this is stated as a convention.
- **Replay averaging.** Each policy is averaged over all ordered attempt pairs or triples within a problem, and the cluster is the problem.
- **Reader.** The existing reader (`ma_effort.ans`, `run_compute.norm`) is primary, frozen with fixtures. A corrected reader is a sensitivity row, coordinated with thread T08 (reader-dependent policy behaviour).
- **Controlled variables.** Model, prompt, sampling (T = 1.0, top-p 0.95), tools, cap, grader, normaliser.

### Known-answer and sanity tests (Stage 0; all must pass)
- **KA1 replay exactness.**
  - A deterministic mock LLM plants submissions, nudges, call-limit and error terminations at known token positions, including at chunk boundaries.
  - For every τ on the grid, replay(τ) must equal direct execution of the modified runner with cap τ in answer, correctness, tokens and fallback state, on 100 synthetic attempts.
  - Parser fixtures: split header, split code, split final channel, submission exactly at a cutoff, a chunk ending on a stop token, and context exhaustion.
  - On 10 real Euler problems, a direct 8k-capped rerun is compared with the bank prefixes. Token identity is descriptive and not a gate.
- **KA2 planted cutoff effect.** A synthetic bank (170 × 6) with post-16k submission precision 0.2 and fresh success 0.5 must recover the analytic ΔA16 and ΔK16 inside the interval. A planted null must cover 0.
- **KA3 hazard.** Constant within-problem hazard with heterogeneous problem rates: β_W covers 0 and β_P < 0. A planted β_W = −0.5 per 8k is recovered.
- **KA3b estimator under the real stopping process.** Simulate the runner's competing terminations (nudge stop after 3, 200-call limit, error, 38k cap) with a planted slope. The cause-specific estimator must recover it.
- **KA4 frontier.** A candidate built as an exact mixture of two panel arms must give a g interval covering 0.
- **KA5 accounting.** Server usage must equal logged generated-id counts (zero mismatches), and infrastructure-failed runs must be present and charged.
- **KA6 reader fixtures.** Frozen strings (nested braces, equals signs, fractions, digit grouping) must parse as specified.

### Hazard analysis
- **Primary:** cause-specific hazard of submission per 2,000-token bin. Competing terminations (unsubmitted stop, error) are censored for that cause. The 38k cap and context exhaustion are administrative censoring, labelled separately.
- **Secondary:** hazard of any termination, and each competing cause-specific hazard, with a cumulative-incidence table by bin.
- **Reported separately:** sign (95% upper bound of β_W < 0) and negligibility (95% interval inside ±0.20, a design choice). Both may hold.
- **Decomposition:** within and composition terms on the common set E, with bootstrap intervals and the excluded problems listed.

### Statistics
- Six independent generation seeds. Rows are not replications; the unit is the problem (MathConstruct: source problem).
- Paired problem-clustered bootstrap, B = 20,000, seed 20261268. Cross-fitting, gates and the envelope are recomputed in every replicate.
- MDE = 2.80·s_D/√n_clusters, using the calibration slice's upper 80% limit of s_D.
- Holm correction across families for P1. Everything is exploratory at pilot tier.
- Simultaneous band: the accuracy–token curve of RESTART(τ) over the grid {8, 12, 16, 24, 38}k with a max-τ bootstrap band. Class-level statements use this band.

## Metrics
- **Primary (P1, Euler):** ΔA16 in accuracy points and ΔK16 in thousands of generated tokens, reported separately. MathConstruct P1 is reported with Holm correction.
- **Secondary:**
  - termination-cause table by 2k bin for first attempts;
  - precision given submission, q(t), by bin;
  - β_W and β_P, sign and equivalence, and the decomposition;
  - CF-RESTART minus capped ONE (incremental accuracy, tokens, U);
  - CF-RESTART minus RESTART-T-FB;
  - frontier gap g, and the matched-accuracy token gap with its own bootstrap interval;
  - C-0118 full-minus-legacy correction.
- **Every arm:** accuracy, mean generated tokens, U = 100·acc − 0.5·ktok, active-parameter tokens (5.1B × generated tokens), prefill and tool tokens reported separately, a Pareto plot with all baselines, and finish-reason, truncation and error counts.

### Grading audit (rule 14; Claude does it)
- **Strata:** per family, four strata:
  - CF-RESTART right and RESTART-T-FB wrong;
  - the reverse;
  - both right;
  - both wrong.
- **Sampling:** draw 30, 30, 10 and 20 rows respectively, with known inclusion probabilities π_h = n_h/N_h.
- **Estimation:** estimate the differential error rate by Horvitz–Thompson and propagate its uncertainty into the C-0146 − RESTART-T-FB utility gap by bootstrap, resampling audit rows within strata.
- **Reader defects:** if the audit or fixtures find a defect that changes agreement or provenance decisions, replay the affected policies under the corrected reader. PHP branches are regenerated, and rescoring final answers alone is insufficient.
- **Attribution:** an unresolved defect blocks attribution, and historical artefact attribution stays unresolved.

## Decision rule (outcome → next action; every claim-status change is none at pilot tier)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0 KA or accounting fails, or projected cost > 14 GPU-h, or Codex pre-flight fails | Infeasible as designed | none | P (instrument repair) |
| Calibration P1 token MDE > 1.5k in a family | Underpowered for tokens | none; that family stops | P (redesign) |
| P1 accuracy MDE > 2.0 | Accuracy untested | none; accuracy is descriptive, no efficacy decision | A, then confirm only with a 1.0-point noninferiority margin |
| ΔA16 > 0 and ΔK16 < 0, both resolved, audit clean | Late answers look worse than restarts on this contrast | none | D: confirm tier on new seeds |
| Both intervals inside the C-0145 bands and share > 50% | Cutoff irrelevant for 16k versus 38k only | none | P: other mechanism; other cutoffs stay open unless the simultaneous band covers them |
| ΔK16 < 0 resolved but inside the ±1k band | Not decisive | none | report only |
| ΔK16 interval entirely below −1k, ΔA16 imprecise or about 0 | Cutoff buys tokens | none | D: confirm on the token frontier with a noninferiority margin |
| β_W sign and negligibility | Both properties are reported; a negative pooled slope with a negligible β_W is compatible with composition only | none | — |
| β_W interval wide | Imprecise | none | — |
| g lower bound > 0 | Candidate above the frontier at pilot tier | none | D: confirm run |
| g upper bound ≤ 0 | Mixtures explain the gain on this panel | none | P |
| C-0118 correction flips or removes the gap | Artefact is a live explanation | none | P |

Infeasible, falsified and imprecise outcomes are reported as separate categories (rule 15).

## Budget
- **Planned:** about 28M generated tokens (Euler about 10.7M, MathConstruct about 8.8M, PHP hint rounds about 8.7M), 8–12 GPU-hours on gpu-server with 4 lanes. Chunked re-prefill is reported separately.
- **Hard ceilings:** 14 GPU-hours and 6 wall-clock hours, including Stage 0 and calibration. On reaching either ceiling: stop, save partial artifacts, release GPUs, clean temporary files and GPU memory (written into the job script).
- **Stage 0:** under 1 GPU-hour. **Calibration:** about 2.5 GPU-hours.

## Pseudocode
```text
freeze manifest: problem order (sha256 'T05-68|id'), seeds 41-46, runner diff, grader + reader revisions,
  policy spec table with revisions, PHP code path, extraction fixtures (agreed with T08)
verify seeds unused in results/; run KA1-KA4, KA3b, KA6 on mock/synthetic data; abort on failure
Stage 0: 10 Euler + 5 MathConstruct single attempts with full logging; KA5; direct 8k-capped rerun (descriptive);
   project GPU-h from measured throughput; abort if > 14
Codex pre-flight on Stage-0 artifacts (runner diff, command, fixtures, request accounting, throughput projection); stop if not passed
for fam in [euler, mathconstruct]:
    generate 6 attempts for the first 40 clusters (calibration)
    compute s_D (upper 80% limit) for dA16, dK16, U, g; project MDE at full n_clusters
    if token MDE > 1.5k: stop fam; continue
    if accuracy MDE > 2.0: mark accuracy descriptive for fam
    generate remaining problems x 6 seeds; generate PHP hint rounds on attempts j=1,2
replay all arms at 2k boundaries; per-problem averages over ordered tuples
bootstrap (B=20000, problem clusters): P1, simultaneous tau band, C-0146 contrasts, g (envelope, gates, tau* re-fit),
  hazard slopes, decomposition, C-0118 correction
stratified grading audit with inclusion probabilities; replay affected policies under a corrected reader if needed
report accuracy, tokens, U, active-param tokens, Pareto plot, termination tables
release GPUs; clean temporary files
```
~~~

~~~brief
**What changed.** The Part A restart question now has one concrete, reviewed experiment design, after the reviewer found nine major problems in the first draft.

**Question.** On Euler and MathConstruct, with gpt-oss-120b and no answer-time check, does giving up on a first attempt that has passed 16,000 tokens and starting over beat letting it run to the 38,000-token cap? And does the chance of submitting really fall during an attempt, or only appear to fall when problems are pooled?

**Result.** The design generates six fresh, fully logged attempts per problem in 2,000-token pieces, so any stopping point on that grid can be replayed exactly. From these it builds restart policies and the measured baselines: one attempt, agreement-stopping (ASC-2), GATE-SHORT, the provenance-gated second attempt, short-1@2 and confidence-based early stopping. Progressive-Hint Prompting (PHP) is generated separately. The baselines now use their existing definitions. The restart method is compared with restart under the same fallback, not against a same-cutoff single attempt, which it cannot beat on tokens by construction. It costs about 28 million tokens and at most 14 GPU-hours. Planning precision is unknown until a 40-problem calibration slice.

**Why we think so.** The policy formulas and replay argument are reasoning checked against the runner code. Effect sizes are speculation. The only earlier numbers come from an unaudited run.

**What would prove it wrong.** For "late answers are worse": a 16,000-token restart that is no more accurate than at 38,000. For "the cutoff doesn't matter": accuracy or token differences outside half a point or 1,000 tokens.

**Disagreements.** The reviewer's checks held. I changed the precision approach by adding a conservative variance limit.

**Next.** Run Stage 0, a dry run under 1 GPU-hour, and have Codex review it before any large generation. Then a power check on 40 problems per family.
~~~

```response
- issue: "C-0146 requires token dominance over same-cutoff capped ONE, although restart adds a nonnegative second-attempt cost to the identical first attempt."
  decision: accept
  reason: "K_RESTART(τ) − K_CAPONE(τ) = E[(1−S₁τ)K₂] ≥ 0, so the requirement is impossible by construction; C-0146 now requires dominance over identical-fallback RESTART and a positive frontier gap, with capped ONE reported as an acquisition-value control (incremental accuracy, tokens, U)."
- issue: "The draft changes GATE-SHORT and ASC-2 behavior while naming the existing implementations, leaving the baseline frontier ambiguous."
  decision: accept
  reason: "I read poc/gate_nc.py (buy iff attempt-1 tokens > τ, shorter by tokens, no submission condition) and poc/restart_confirm.py (last non-empty answer in order c, b, a) and my draft differed; existing definitions are frozen under existing names, variants (GATE-SHORT-S, PROV2-FULL, RESTART-T-FB) are labelled, and PHP is frozen to the E-0026 code or reported infeasible."
- issue: "The proposed accuracy and token MDEs lack endpoint-specific evidence, and a token-only gate cannot establish maintained accuracy."
  decision: alternative
  reason: "I mark all planning MDEs unknown and compute each endpoint from the fresh calibration slice using source-problem clusters, but because s_D from 40 problems is itself noisy I project MDE with its upper 80% limit; if the accuracy MDE exceeds 2.0 points the accuracy side is descriptive and a confirm run needs a 1.0-point noninferiority margin plus token reduction, and the matched-accuracy token gap gets its own interval without any power claim."
- issue: "A declining submission hazard cannot establish the attempt-level runaway mechanism retained in C-0113's statement."
  decision: accept
  reason: "A fixed fast/slow mixture gives the same sign, so C-0113's statement is narrowed to the observable stratified cause-specific hazard slope, competing terminations are separated from administrative censoring, and KA3b validates the estimator under the runner's actual stopping process; the runaway mechanism is not tracked until an identifying design exists."
- issue: "The hazard decision rules can classify a small negative slope as both declining and equivalent to zero, producing contradictory support and refutation."
  decision: accept
  reason: "A confidence interval inside (−0.20, 0) satisfies both rules, so sign and negligibility are reported as separate properties, a negative pooled slope with a negligible within slope is called compatible with composition only, and the decomposition keeps its interval and excluded population."
- issue: "Chunk continuation lacks parser-state semantics, tool-error behavior changes the target process, exact cancellation costs are not tied to an implemented controller, and no dry-run evidence is supplied."
  decision: accept
  reason: "tir_submit.py breaks on length and parses only the latest response, and tool timeouts return observations, so I specify a persistent message buffer, unchanged tool and counter behavior with fixtures, charging of short-1@2 and DeepConf through the next 2k boundary (exact-token as sensitivity), and a hard-stop Stage 0 with Codex pre-flight; this text-only stage cannot produce the artifacts, which I record as an operational block."
- issue: "The pilot decision table permits claim promotions and refutations, and a single cutoff contrast is used to dismiss a broader policy class."
  decision: accept
  reason: "Pilots never promote claims, so every status transition is now none; a negative token difference inside the ±1k band no longer refutes C-0145, and class-level statements require a simultaneous band over the whole cutoff grid."
- issue: "The grading audit does not identify a population-level differential correction, and reader errors can change policy actions as well as scores."
  decision: accept
  reason: "The audit now uses four strata with stated inclusion probabilities, Horvitz-Thompson estimation and bootstrap uncertainty; extraction fixtures are frozen with thread T08 before generation, and a reader defect that changes agreement or provenance triggers replay of affected policies (regeneration for PHP) rather than rescoring alone."
```

## Vote

The queue gate needs Stage 0 artifacts, which this text-only stage cannot produce. The next stage is A, once the pilot's results arrive. Priority stays high because P1 can keep or drop C-0144, C-0145 and C-0146 together. I escalate, non-blocking, so the PI can confirm that a gated Stage 0 satisfies the dry-run-before-review rule.

```vote
next: A
focus: [C-0144, C-0145, C-0113, C-0114, C-0117, C-0146, C-0118]
reason: "Run the fresh chunked restart bank (six logged attempts per problem on Euler and MathConstruct, at most 14 GPU-hours) after a gated dry run, then analyse whether restarting at 16,000 tokens beats the 38,000-token cap and whether the within-problem submission hazard declines."
est_cost_gpu_h: 12
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The reviewer requires dry-run artifacts before queue admission, but this design stage can only write text; the prereg makes the dry run a hard-stop Stage 0 with a Codex pre-flight before any large generation. Please confirm that this satisfies the dry-run-before-review rule, as thread T07 also asked."
```