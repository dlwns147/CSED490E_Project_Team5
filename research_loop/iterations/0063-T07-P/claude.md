Literature checked. Writing the stage-P result now: the restart, forcing, effort and cascade candidates, a renewal-reward model that most of them share, and the vote.

# Iteration 63, stage P (propose), thread T07: proof-generation budget policies, re-proposed after the FORK16 rejection

## Summary

The FORK16 design was never queued: the reviewer rejected it twice. The fork compares forcing a proof at 16k tokens with continuing the same trajectory; in that design, all attempts run to a 48k-token cap and each one still thinking at 16k is forked. The rejection had three main reasons. The design tied a policy comparison to mechanism claims that do not entail it. It had no executable entry point. Its precision floor could fall to zero. I looked again at what the thread actually needs, and one fact makes most of that machinery unnecessary.

**The key fact:** every candidate no-check budget policy except forcing can be replayed exactly from independent, naturally completed attempts. These are:
- a fixed cap;
- restarting at a cap;
- first-finished among k parallel attempts;
- a lower reasoning-effort setting;
- a 20b→120b cascade gated on completion.

Only forcing needs a new instrument. I therefore propose:
- three policy (solution) claims with one shared renewal-reward model;
- one new mechanism hypothesis that, together with C-0107, decides between restarting and forcing from natural attempts alone;
- one deliberately boring baseline hypothesis (lower reasoning effort already dominates).

All claims are `hypothesized`. My confidence that the model is mathematically correct is high. My confidence about any effect size is nil, because no proof from our own generator has been graded yet.

## Analysis

### Setting and notation

**Setting.** Part P, standard no-check setting (iii). The generator is gpt-oss-120b in harmony format (thinking channel, then proof channel). Validity V is graded offline with a frozen strict rubric, and a missing proof counts as V = 0.

**Per problem i, for one attempt:**
- T is the generated tokens until the proof message ends naturally.
- B = 48k is the hard cap.
- G_i(b) = P(T ≤ b, V = 1) is the valid-completion probability by b.
- F_i(b) = P(T ≤ b) is the completion probability by b.
- M_i(b) = E[min(T, b)] is the expected tokens spent by an attempt stopped at b.
- q_i(b) = G_i(b)/F_i(b) is the validity among completions by b.
- h_V(b) = g_i(b)/(1 − F_i(b)) is the valid-completion hazard, where g_i is the density of G_i.

**U** = 100·accuracy − 0.5·(charged thousands of tokens) [OBS:CHARTER.md §4].

### A. One model for all replayable policies (renewal reward)

**RESTART(b, K):** run attempts one after another, each stopped at b generated tokens. Submit the first one that completes; submit nothing if none of K completes. Attempt k runs with probability s^(k−1), where s = 1 − F_i(b). The expected number of runs is N_i = (1 − s^K)/F_i(b). Then

- A_i(b, K) = N_i · G_i(b)
- C_i(b, K) = N_i · M_i(b)
- U_i(b, K) = N_i · u_i(b), with per-run utility u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000 [INFER].

ONE@B is RESTART(B, 1). Three consequences are exact under independent fresh attempts, which the design guarantees by using distinct seeds and fresh sessions [INFER]:

1. **Yield is independent of K.** Valid proofs per token, A/C = G(b)/M(b), is the renewal-reward ratio. This is the same quantity whose optimum Luby, Sinclair and Zuckerman characterise for Las Vegas algorithms: with a known runtime distribution, a fixed cutoff is optimal [FACT:doi:10.1016/0020-0190(93)90029-9].
2. **First-order condition.** d/db [G/M] has the sign of h_V(b) − G(b)/M(b), because dM/db = 1 − F(b). An interior optimal cutoff b\* < B exists only where the valid-completion hazard falls below the running average yield [INFER].
3. **Restarts can help or hurt U.** U(RESTART) = N·u(b), so restarts raise U on problems with positive per-run utility and lower it on problems where valid completions within b are rare (u(b) < 0). A single population-wide (b, K) trades these off. That is the method's real risk on hard proofs [INFER].

**Reading under the existing hypotheses:**
- **C-0104 (pure censoring, validity independent of completion time):** G = p_i·F, so A_i = p_i(1 − s^K). The accuracy gain over ONE@48k is p_i[(1 − s_b^K) − F_i(B)]. It comes only from attempts that the 48k cap truncates [INFER].
- **C-0120 (late finishers less valid):** q(b) > q(B), so restarting at a small b can raise accuracy even when nothing is truncated at 48k [INFER].

### B. Restart versus forcing hinges on one measurable quantity

**FORCE-b:** an attempt still thinking at b has its thinking channel closed, and a proof is written from the same prefix with at most w tokens. Let κ_b be the validity of a forced proof. Compare it with RESTART(b, 2), which gives the same alive attempt one fresh run instead. Forcing has the higher U iff

100·κ_b − 0.5·w̄ > u(b) = 100·G(b) − 0.5·M(b)

[INFER]. That is, a forced proof from a 16k prefix must beat a fresh attempt's chance of a valid completion within 16k, after the token difference is accounted for.

Two competing mechanisms predict opposite signs:
- **C-0107 (long thinking is waste):** h_V falls with thinking length, so an interior b\* exists and a fresh restart beats continuing a long-running attempt.
- **C-0136 (new, prefix carries progress):** h_V(b) ≥ G(b)/M(b) on [0, B], so the yield G/M rises up to the cap and no restart cutoff helps.

The closest verified evidence favours C-0136. On MATH with two small open models, continuing the model's own prefix beat restarting in all 9 cells where the matched budget fell inside the restart grid [FACT:arXiv:2609.03436]. That was final-answer math, not proofs, and not gpt-oss-120b, so the result does not transfer automatically [INFER].

**Why this matters for the design.** The C-0107 versus C-0136 contrast, h_V(b) against G(b)/M(b), is computable from natural 48k attempts alone, with no fork. This removes the instrument the reviewer could not admit, for everything except κ_b [INFER].

### C. Competing hypotheses

Only C-0136 and C-0134 are new. The rest are restated so this section stands alone.

| ID | Mechanism | Unique prediction | Falsified by | Prior plausibility |
|---|---|---|---|---|
| C-0104, pure censoring | Validity is independent of completion time within a problem | q_i(b) is flat in b, and RESTART gains accuracy only through 48k truncation | late-minus-early validity interval excludes 0 (exact restriction, reported separately from practical similarity) | moderate: the simplest model [INFER] |
| C-0120, late finishers less valid | Long attempts are on worse routes | q(b) falls in b, and RESTART at 16k gains accuracy with no truncation at 48k | late-minus-early interval inside ±8 points with MDE ≤ 15 | moderate: shorter chains are more often correct on final-answer tasks [FACT:arXiv:2505.17813] |
| C-0107, waste | Valid-completion hazard decreases | interior b\* with h_V(b\*) = G/M, and yield at b\* above 48k yield | G/M non-decreasing on [0, 48k] (pooled, problem-weighted, clustered interval) | moderate [INFER] |
| **C-0136, prefix carries progress (new)** | Long thinking makes progress that a fresh attempt must redo | G/M rises up to the cap, no restart cutoff helps, and κ_16k exceeds G(16k) | an interior restart optimum with clustered yield gain excluding 0 | moderate-high on the verified MATH evidence [FACT:arXiv:2609.03436]; unknown for proofs |
| **C-0134, effort dominance (boring tuning baseline, new)** | Medium reasoning effort shortens thinking more cheaply than any cap policy at high effort | the medium-effort single attempt lies on or above every replayed high-effort policy on the accuracy–tokens frontier | some replayed high-effort policy beats medium-effort ONE on U at no more tokens, with CI excluding 0 | high: it is the cheapest knob and the project already runs gpt-oss at low and medium effort [OBS:host/PROOF.md] |
| C-0109, few mixed problems | Per-problem validity piles at 0 and 1 | bounds first-finished and multi-attempt reselection gains by 100·E[p(1−p)]·(2r−1) | recorded mixedness lower bound ≥ 0.08 | unknown; o4-mini on the OPC split had 28 of 60 problems mixed [OBS:host/PROOF.md] |
| C-0110 / C-0111, grading or accounting artifact (boring) | The strict judge errs differently by proof length, or costs are omitted | apparent gains of short-cap policies vanish under blinded strict adjudication stratified by length | gain survives adjudication with uncertainty propagated | real risk: judge agreement with human labels was 85.6% at medium effort [OBS:host/PROOF.md] |

### Discrimination table

Measurements:
- **M1:** natural 8×48k high-effort screen.
- **M2:** medium-effort arm of 4 attempts on the same problems.
- **M3:** gpt-oss-20b arm.
- **M4:** 16k fork.
- **M5:** blinded strict adjudication, length-stratified.

| Hypothesis | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| C-0104 vs C-0120 | **decides** via q(b) by completion group | – | – | – | needed for C-0111 |
| C-0107 vs C-0136 | **decides** via h_V versus G/M | – | – | adds κ_b | – |
| C-0134 | half | **decides** | – | – | – |
| C-0109 | **decides** (recorded mixedness only) | – | – | – | needed for the true-mixedness ceiling |
| C-0110 / C-0111 | – | – | – | – | **decides** for any winning contrast |
| C-0131 (forced loses ≥ 15 points) | – | – | – | **decides** | – |

**Highest discriminative power per GPU-hour: M1, with M2 added cheaply.** One generation instrument with no forking decides four of the six rows. It also yields every replayable policy and baseline: ONE@b, RESTART(b, K), first-finished (FF-k), and the matched-cost mixtures. These are computed as unbiased U-statistics over ordered tuples of distinct logged attempts, for K ≤ 8 [INFER].

### D. Solutions (policy claims)

**1. C-0132: RESTART-b with the renewal-reward cutoff.** Rank 1.
- **Mechanism.** It acts on C-0107 or C-0120. It cuts runaway attempts and re-spends their tokens on fresh draws.
- **Minimal form.** Choose (b, K) on a development half of problems by maximising mean U(b, K) over the closed form above. Freeze them, then evaluate on the held-out half.
- **Strongest simple baselines.**
  - ONE@48k;
  - the expected matched-cost interpolation of ONE@16k and ONE@48k, recomputed inside each problem-bootstrap replicate (reviewer's form);
  - FF3, the first-finished rule of short-m@k [FACT:arXiv:2505.17813];
  - medium-effort ONE (C-0134).
- **Trivial explanations that could fake the gain.** It may only remove attempts that would never have produced a proof, which the matched-cost mixture catches. A length-dependent false-accept rate in the judge could also favour short proofs, which M5 catches.
- **Closest prior work.**
  - Luby et al.'s fixed-cutoff restarts. The math is the same, but their "success" is observable. Ours submits the first *completion* without knowing validity, so the accuracy term q(b) is the new object [FACT:doi:10.1016/0020-0190(93)90029-9].
  - Reset-and-Discard (ReD) applies restart ideas to LLM queries. It needs a verifier to define coverage, and it targets final-answer and coding tasks [FACT:arXiv:2601.21522].
  - Prefix continuation beat restarting on MATH, which is direct counter-evidence [FACT:arXiv:2609.03436].
  - **Delta:** no-check restarts on full natural-language proofs, judged on strict validity and charged tokens.
- **Cheapest kill.** M1 shows G/M non-decreasing up to 48k (C-0136 holds), which leaves no restart optimum.
- **Diagnostic.** Valid proofs per charged thousand tokens.
- **PoC cost.** It is M1 itself. The earlier sizing was at most 8.5 GPU-h for 800 attempts at a 48k cap [OBS:prev/synthesis.md]. This is a planning figure; the dry run replaces it.

**2. C-0135: completion-gated cascade, gpt-oss-20b → gpt-oss-120b.** Rank 2; qualitatively different.
- **Rule.** Run 20b with cap b₂₀. If it completes a proof, submit it. Otherwise run one 120b attempt at 48k. No judge is involved: completion is a generation-side signal, which the 12-03 directive allows [OBS:process/directives.md].
- **Model.**
  - A = G₂₀(b₂₀) + (1 − F₂₀(b₂₀))·G₁₂₀(B).
  - Active-parameter cost = a₂₀·M₂₀(b₂₀) + a₁₂₀·(1 − F₂₀(b₂₀))·M₁₂₀(B), with active parameters a₁₂₀ ≈ 5.1B (from the directives) and a₂₀ ≈ 3.6B (from the previous design's model-card reading, to be re-checked in D).
- **Gain condition.** The cascade gains only if 20b's quick completions are concentrated on problems where 20b is valid. The prediction is q₂₀(b₂₀) on the completed set ≥ the 120b validity on the same problems, minus the cost saved in U terms.
- **Closest work.** FrugalGPT learns which combinations of LLMs to use per query [FACT:arXiv:2305.05176]. My unverified recollection is that it uses a learned answer scorer, which our setting would count as a check. The delta is a check-free completion gate.
- **Small-model reference.** QED-Nano is a 4B proof model reported to beat gpt-oss-120b on proofs at a fraction of the cost [FACT:arXiv:2604.04898]. It is a candidate cost baseline if its weights are public (parking lot).
- **Cheapest kill.** On the M1 and M3 rows, 20b's completions within b₂₀ are no more valid than 120b's on the same problems.
- **Cost.** M3 at 4 attempts per problem, at most 1.5 GPU-h (planning).

**3. C-0133: FORCE-b policy.** Rank 3; depends on M1.
- **Status.** This is the reviewer's counter-proposal: a separate policy endpoint, no longer attached to C-0107 or C-0121. It is the budget forcing of s1 applied to proofs [FACT:arXiv:2501.19393].
- **When it beats RESTART.** Only if 100·κ_b − 0.5·w̄ > u(b), as derived in section B. This only makes sense once M1 has measured u(b) and the alive fraction at 16k.
- **Rule.** Queued with `Depends on` the M1 ticket.

### Candidates I killed or parked myself (no ledger entries)

- **First-finished selection (FF-k) as a headline method.** It is short-m@k with m = 1, which is prior work [FACT:arXiv:2505.17813]. It is kept as a baseline only.
- **A learned stopping rule from token statistics** (C-0102's "trained offline" candidate). It needs the logged signals that M1 will produce. It is deferred until M1 exists; proposing it now would be ungrounded.
- **Per-problem effort routing.** It needs a pre-generation difficulty signal. The verified difficulty-confound result shows such signals are mostly difficulty proxies [FACT:arXiv:2609.03436]. Dropped.

### Repairs carried from the iteration-59 review into the ledger notes

- **C-0104:** report exact-zero exclusion and practical similarity as two separate outputs.
- **C-0109:** recorded mixedness is "low" only if its upper bound is ≤ 0.04 and "high" only if its lower bound is ≥ 0.08; anything else is intermediate.
- **C-0121:** removed from any forcing ticket; it is an associational readout from M1 only.
- **C-0131:** restated as a policy endpoint.
- **Grading:** strict-reference error rates are estimated only on the blinded strict-rubric adjudicated subset. Comparisons with the Open Proof Corpus human labels are reported as rubric disagreement [FACT:arXiv:2506.21621].

## Open questions

- **What fraction of attempts are still thinking at 16k, or truncated at 48k?** Unknown. The cheapest check is a 10-problem dry run of M1, under 1 GPU-h. Every effect size above scales with it.
- **Is the D gate satisfiable?** The reviewer requires an implemented entry point and dry-run artifacts before admission, but P and D only produce text. The cheapest resolution is for the operator to let Claude implement and dry-run the natural-attempt screen (at most 1 GPU-h, pilot tier, CHARTER §3c) before the D gate. This is escalated below.
- **What are the strict judge's error rates on our own generator's proofs?** Unknown. It needs M5. Rubric disagreement with the Open Proof Corpus labels is not an error rate.
- **Are QED-Nano weights public?** A model-hub lookup would answer it. If so, it is the right small-model cost baseline.

## Ranked shortlist

1. **C-0132, RESTART-b:** derived closed-form accuracy, cost and U, exactly replayable, and killable by M1 alone.
2. **C-0136 vs C-0107:** the single quantity h_V against G/M decides restart versus continue or force, with no fork.
3. **C-0134, effort baseline:** the cheapest way a budget method could be made pointless; it must sit in the same screen.
4. **C-0135, 20b→120b cascade:** qualitatively different, judged on the active-parameter frontier, about 1.5 GPU-h extra.
5. **C-0133, FORCE-b:** only after M1, because it needs the forcing instrument.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0132","kind":"solution","title":"Renewal-reward restart cutoff for proof generation","statement":"For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, the policy that runs fresh attempts sequentially, stops each at b generated tokens, submits the first attempt whose proof message completes and gives up after K attempts, with (b, K) frozen on a development half of problems by maximising mean utility under the renewal-reward identity U_i = N_i*(100*G_i(b) - 0.5*M_i(b)/1000) where N_i = (1-(1-F_i(b))^K)/F_i(b), achieves higher utility than a single attempt at a 48k cap and than the expected matched-cost interpolation of 16k-capped and 48k-capped single attempts on held-out problems.","status":"hypothesized","evidence":[{"type":"citation","ref":"doi:10.1016/0020-0190(93)90029-9"},{"type":"reasoning","ref":"renewal-reward identity, iteration 63 P"}],"parents":["C-0102","C-0107","C-0120"],"predictions":["On held-out problems of a fresh 8-attempt natural 48k screen, the paired problem-clustered utility difference of RESTART(b*,K*) minus the single 48k attempt has a 95% interval above 0 and exceeds the matched-cost interpolation, with accuracy difference reported separately as maintained (interval above a margin fixed in the design) or utility-positive accuracy loss.","Replayed accuracy and cost of RESTART(b,K) agree with the closed-form N_i*G_i(b) and N_i*M_i(b) computed from per-problem empirical G, F and M, within bootstrap error."],"falsified_by":"On the held-out half, the problem-clustered 95% interval of the utility difference between RESTART(b*,K*) and the single 48k attempt lies at or below 0, or RESTART does not exceed the matched-cost interpolation of 16k and 48k single attempts; an interval spanning 0 with MDE above the registered plausible effect is imprecise.","source":"A"}
{"op":"add","id":"C-0133","kind":"solution","title":"Forced proof at a thinking cap (policy)","statement":"For gpt-oss-120b on hard natural-language proofs in the no-check setting, closing the thinking channel of any attempt still thinking at b = 16k generated tokens and writing the proof from the same prefix with at most 6k tokens raises utility over a single 48k attempt and over RESTART at the same cutoff exactly when 100*kappa_b - 0.5*w_bar exceeds the per-run restart utility 100*G(b) - 0.5*M(b)/1000, where kappa_b is forced-proof validity and w_bar the mean forced write-up thousands of tokens; this is a policy claim and does not test when useful reasoning occurs.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2501.19393"}],"parents":["C-0102","C-0131"],"predictions":["In a 16k fork run on problems from the natural screen, the problem-clustered utility difference of the forced policy minus RESTART(16k,2) has the sign of 100*kappa_16k - 0.5*w_bar - u(16k) computed from the same rows."],"falsified_by":"The forced policy's paired utility difference against both the single 48k attempt and RESTART at 16k has a problem-clustered 95% interval at or below 0 when the computed MDE is at most the registered plausible effect.","source":"A"}
{"op":"add","id":"C-0134","kind":"hypothesis","title":"Medium reasoning effort dominates cap policies","statement":"For gpt-oss-120b on hard natural-language proofs in the no-check setting, a single attempt at medium reasoning effort lies on or above the accuracy-tokens frontier of every replayable high-effort budget policy (fixed caps, restarts, first-finished and their matched-cost mixtures), because lowering effort shortens thinking at a smaller validity cost than truncating or restarting high-effort attempts.","status":"hypothesized","evidence":[{"type":"log","ref":"host/PROOF.md (gpt-oss-120b used at low and medium effort in earlier proof work)"}],"parents":["C-0102"],"predictions":["On the same problems, the paired utility of the medium-effort single attempt minus the best replayed high-effort policy (chosen on the development half) has a problem-clustered 95% interval that includes or exceeds 0, at no more mean charged tokens."],"falsified_by":"Some replayed high-effort policy, chosen on the development half, beats the medium-effort single attempt on held-out utility with a problem-clustered 95% interval above 0 at no more mean charged tokens.","source":"A"}
{"op":"add","id":"C-0135","kind":"solution","title":"Completion-gated 20b-to-120b proof cascade","statement":"For hard natural-language proofs in the no-check setting, running one gpt-oss-20b attempt capped at b20 tokens, submitting its proof if it completes and otherwise running one gpt-oss-120b attempt at a 48k cap, gives accuracy G20(b20) + (1-F20(b20))*G120(48k) at active-parameter cost a20*M20(b20) + a120*(1-F20(b20))*M120(48k), and beats the 120b single attempt on the active-parameter-weighted accuracy-cost frontier because 20b completes quickly mainly on problems where its proof is valid.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2305.05176"}],"parents":["C-0102"],"predictions":["On the same problems, validity of 20b proofs completed within b20 is at least the 120b single-attempt validity on those problems, and the replayed cascade has a paired problem-clustered 95% interval of active-parameter-weighted utility above the 120b single attempt with accuracy reported separately."],"falsified_by":"20b proofs completed within b20 are less valid than 120b single attempts on the same problems by an interval excluding 0, or the cascade's active-parameter-weighted utility interval against the 120b single attempt lies at or below 0.","source":"A"}
{"op":"add","id":"C-0136","kind":"hypothesis","title":"Long proof thinking makes progress, not waste","statement":"For gpt-oss-120b at high effort on hard natural-language proofs in the no-check setting, an attempt still thinking at b tokens has made progress that a fresh attempt must redo, so the valid-completion hazard h_V(b) stays at or above the running valid yield G(b)/M(b) for all b up to the 48k cap, valid proofs per token G(b)/M(b) rises up to the cap, no restart cutoff below 48k raises valid-proof yield, and a forced proof from a 16k prefix is valid more often than a fresh attempt completes a valid proof within 16k (kappa_16k > G(16k)).","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2609.03436"}],"parents":["C-0102","C-0107"],"predictions":["On a fresh natural 8-attempt 48k screen, the problem-weighted ratio G(b)/M(b) is non-decreasing in b over a grid from 8k to 48k, with the clustered 95% interval of the yield difference between the best b below 48k and 48k including or below 0."],"falsified_by":"On the natural screen, some cutoff b below 48k has a valid-proof yield G(b)/M(b) above the 48k yield with a problem-clustered 95% interval excluding 0, which is the interior restart optimum predicted by the long-thinking-waste hypothesis.","source":"A"}
{"op":"update","id":"C-0107","notes":"Iteration 63 P: the decisive readout needs no fork. Under submit-first-completed restarts the renewal-reward yield G(b)/M(b) has an interior optimum below 48k only where the valid-completion hazard h_V(b) falls below G(b)/M(b); this hypothesis predicts such an optimum and the competing C-0136 predicts none. Its original hazard-and-yield predictions are kept as descriptive readouts of a natural 48k screen; the forced-versus-continued contrast is a separate policy endpoint (C-0133) and does not test this claim."}
{"op":"update","id":"C-0131","notes":"Iteration 63 P (after the iteration-59 review): this claim is a policy endpoint about forced termination at 16k plus a bounded write-up, not a test of C-0107 or C-0121. It is measured only in a 16k fork ticket that depends on the natural screen, because the alive fraction at 16k is unknown."}
{"op":"update","id":"C-0104","notes":"Iteration 63 P: report two separate outputs from the natural screen: exact restriction (whether the late-minus-early validity interval excludes 0) and practical similarity (whether the whole interval is inside the registered band); no omnibus pass or fail label, and no conclusion beyond the observed completion groups and the 48k horizon. Under this hypothesis RESTART(b,K) gains accuracy p_i*((1-(1-F_i(b))^K) - F_i(48k)) only through truncated attempts."}
{"op":"update","id":"C-0109","notes":"Iteration 63 P: recorded mixedness from natural 48k attempts is called low only if its upper 95% bound is at most 0.04, high only if its lower bound is at least 0.08, and intermediate or imprecise otherwise; no true-mixedness ceiling or status change follows from these categories."}
{"op":"update","id":"C-0121","notes":"Iteration 63 P: removed from any forcing ticket; read only as an associational, length-adjusted late-minus-early validity readout of the natural screen."}
{"op":"update","id":"C-0102","notes":"Iteration 63 P: every candidate no-check budget policy except forcing (fixed caps, restarts, first-finished, lower effort, a 20b-to-120b completion-gated cascade) is exactly replayable from independent natural attempts, so the first measurement is one natural, fully logged 8-attempt 48k screen of gpt-oss-120b at high effort plus medium-effort and gpt-oss-20b arms, graded offline under a frozen strict rubric with a blinded length-stratified adjudication subset; the forcing fork depends on it. Policy claims C-0132, C-0133, C-0135; mechanism contrast C-0107 versus C-0136; baseline hypothesis C-0134."}
```

```refs-jsonl
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
{"id":"arXiv:2601.21522","title":"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)"}
{"id":"arXiv:2609.03436","title":"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories"}
{"id":"arXiv:2604.04898","title":"QED-Nano: Teaching a Tiny Model to Prove Hard Theorems"}
{"id":"arXiv:2305.05176","title":"FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
```

```matrix-csv
doi:10.1016/0020-0190(93)90029-9,"Optimal speedup of Las Vegas algorithms","randomized algorithms with random runtime and observable success","success is observable; runs are independent","a fixed restart cutoff is optimal when the runtime distribution is known; a universal sequence is within a log factor otherwise","theorem","success unobservable at run time (our no-check case) changes the objective: validity among completions q(b) enters accuracy","same renewal-reward math as C-0132; delta is submit-first-completed without knowing validity"
arXiv:2601.21522,"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)","coding, GSM8K, MMLU-Pro, SWE-bench Lite","verifiable tasks; coverage needs a verifier","reset-and-discard querying raises coverage per cost given pass@k power laws","benchmark coverage curves","needs a verifier; not proofs","closest LLM restart work; ours is no-check and scored on strict proof validity"
arXiv:2609.03436,"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories","MATH, two small open models; DeepSeek-R1 generations","matched total-token budgets; restart-controlled truncation probe","continuing the own prefix beats restarting at matched budget (9 of 9 cells); early signals mostly proxy difficulty","controlled experiment","final-answer, small models, few cells","direct counter-evidence to restarts; basis of C-0136"
arXiv:2604.04898,"QED-Nano: Teaching a Tiny Model to Prove Hard Theorems","olympiad natural-language proofs, 4B model","SFT distillation plus rubric-reward RL; test-time summarize-and-refine scaffolds","small trained prover reaches large-model proof quality at lower cost","benchmark scores (details unread)","weights availability and scaffold checks unverified","candidate small-model cost baseline for Part P"
arXiv:2305.05176,"FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance","LLM API cascades on QA and classification","per-query model combinations are learned","cascade small-to-large to cut cost","benchmark cost-accuracy","acceptance decision details unverified here","closest cascade work; C-0135 gates on completion only, with no scorer"
```

~~~brief
**What changed.** The proof thread no longer needs the rejected forking instrument for its first measurement. One model of restart policies shows that almost every no-check budget policy can be replayed exactly from ordinary independent attempts.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, which generation-side budget policy gives more valid proofs per token than a single long attempt?

**Result.** Four ideas compete:
- restarting attempts that run past a token cutoff (C-0132);
- forcing the proof at 16,000 tokens (C-0133);
- a cascade that tries gpt-oss-20b first and falls back to gpt-oss-120b only if the small model does not finish (C-0135);
- the boring rival that simply lowering reasoning effort beats all of them (C-0134).

A new hypothesis, C-0136 (long thinking is progress, not waste), predicts that no restart cutoff helps. One measured quantity decides between C-0136 and the older waste hypothesis, C-0107.

**Why we think so.** The formulas are exact consequences of independent attempts, so this is reasoning only. A verified paper on school-level math found that continuing beats restarting, which favours C-0136. No proof from our own models has been graded yet.

**What would prove it wrong.** Valid proofs per token rising steadily up to the 48,000-token cap kills restarting. Medium effort matching the best policy kills the budget methods as a contribution.

**Disagreements.** Not yet reviewed.

**Next.** Design one fresh screen:
- 100 proof problems × 8 attempts at high effort;
- a medium-effort arm and a gpt-oss-20b arm;
- graded offline with a blinded check of the grader.

Planned cost is at most about 12 GPU-hours, after a dry run of under 1 GPU-hour.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts:
- **Part A:** inference-time answering.
- **Part B:** reinforcement-learning training.
- **Part P:** hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens (active parameters times tokens) and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- **C-0042 (stored hindsight opportunity).** The audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct, under recorded labels and tokens. It is an opportunity, not an implementable policy.
- **C-0054 (the shorter attempt tends to be the correct one).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time against 50% chance (276 problems, 12 stored seeds).
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct in the audited E-0047. It reverts to one attempt on Euler and word problems and does not beat Progressive-Hint Prompting on Euler.
- **C-0031 (corrected word-problem evaluation).** The audited E-0026 showed no utility advantage of hint prompting over agreement sampling.
- **C-0002 (stored Lean proof baseline).** 17 of 120 G1 statements and 0 of 116 G2 statements were solved with eight attempts at a 16,000-token cap.
- **Verified papers.** They establish shorter-chain preference for final-answer math (arXiv:2505.17813) and that, on school-level math with small models, continuing a model's own reasoning beats restarting at a matched budget (arXiv:2609.03436).

## Current hypotheses
**Part A (thread T05, C-0100: inference-time frontier).** Do restart-style policies beat measured baselines and their matched-cost mixtures on Euler and MathConstruct? A fresh comparison, E-0100, recorded 53.3% accuracy at 14.28 thousand tokens, against one attempt at 50.7% and 10.53 thousand tokens. These are descriptive records, not an audited result.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** E-0102, the fresh untrained capability and reward screen, is running. Six competing hypotheses (C-0124 to C-0129, reasoning only) cover finish-only and shortness rewards, early forced answering, a frozen-policy performance null, shuffled-reward controls and continuation of capped attempts.

**Part P (thread T07, C-0102: no-check proof generation).** The earlier fork design was rejected at review and never ran. The thread now rests on one model: for "restart at b tokens, submit the first finished proof", accuracy and tokens both scale with the expected number of runs, so valid proofs per token is G(b)/M(b), the valid-completion probability by b over the expected tokens. Four policy candidates and one baseline rival compete:
- C-0132: restart at a frozen cutoff;
- C-0133: force the proof at 16,000 tokens, only after the screen;
- C-0135: gpt-oss-20b first, gpt-oss-120b if it does not finish;
- C-0134: lowering reasoning effort beats all of them.

The mechanism contrast is C-0107 (long thinking is waste, so an interior cutoff helps) against C-0136 (long thinking is progress, so no cutoff helps). Other live hypotheses:
- C-0104: pure censoring by the cap;
- C-0120: late finishers less valid;
- C-0109: few mixed problems;
- C-0110 and C-0111: grading artifacts.

All of these are reasoning only. No proof from our own generator has been graded.

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Stored-row diagnostics in threads T01, T02 and T04 were stopped because the stored data lack the needed metadata. In Part P, first-finished selection is kept only as a baseline because it is prior work. Per-problem effort routing was dropped because early signals mostly reflect difficulty.

## Open questions and next step
- **Part P.** We don't know yet how often gpt-oss-120b proof attempts are still thinking at 16,000 tokens or truncated at 48,000. The cheapest check is a dry run under 1 GPU-hour. Then comes one natural screen: about 100 problems × 8 attempts, a medium-effort arm and a gpt-oss-20b arm, a frozen strict grader and a blinded, length-stratified adjudication. It decides the restart, effort and cascade ideas without any fork. Planning cost is at most about 12 GPU-hours.
- **Part B.** The frozen policy-class frontier comes first, then one matched training experiment. Detectable effects come from E-0102's measured clustering.
- **Part A** continues against measured baselines on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0136
    key_solution: C-0132
    why: "Whether long proof thinking is progress (C-0136) or waste decides if restarting at a token cutoff (C-0132) can save tokens on proofs, and both are readable from one natural screen without forking."
```

## Parking lot
- Check whether QED-Nano (arXiv:2604.04898) weights are public. If they are, it is the natural small-model cost baseline for Part P, and possibly a Part B target.
- A learned no-check stopping rule from logged token statistics, once the natural screen exists.

## Vote

- The next useful step is D: one natural-attempt screen with medium-effort and gpt-oss-20b arms. Forcing is a dependent ticket.
- This design is far smaller than FORK16 because every policy is an exact replay.
- The reviewer's standing blocker was the missing executable entry point and dry run. A P or D stage cannot produce code, so I escalate non-blocking: under the pilot tier (CHARTER §3c), Claude should implement and dry-run the screen (10 problems, under 1 GPU-hour) before the D gate.
- Priority stays high because the screen can kill restarting (C-0132) or the whole budget-method line (via C-0134) cheaply.
- No split: one experiment discriminates all the focus claims.

```vote
next: D
focus: [C-0132, C-0136, C-0107, C-0134, C-0135, C-0133]
reason: "Design one fresh natural-attempt proof screen (gpt-oss-120b at high and medium effort plus gpt-oss-20b, graded offline) that decides the restart policy (C-0132), long-thinking progress versus waste (C-0136 vs C-0107), the effort baseline (C-0134) and the 20b-to-120b cascade (C-0135) without any forking; forcing (C-0133) waits for it."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The proof thread's design gate has twice required an implemented entry point and dry-run artifacts before queueing, but the propose and design stages can only write text. Please allow Claude to implement and dry-run the natural-attempt proof screen (10 problems, under 1 GPU-hour, pilot tier) before the next design review, otherwise the thread cannot pass the gate."
```

Sources:
- [Optimal speedup of Las Vegas algorithms (Luby, Sinclair, Zuckerman, 1993)](https://cs.utexas.edu/~diz/Sub%20Websites/Research/optimal_speedup_of_las_vegas_algorithms.pdf)
- [ReD: Reset and Discard (arXiv:2601.21522)](https://arxiv.org/abs/2601.21522)
- [It's the Problem, Not the Path (arXiv:2609.03436)](https://arxiv.org/abs/2609.03436)
- [QED-Nano (arXiv:2604.04898)](https://arxiv.org/abs/2604.04898)
- [FrugalGPT (arXiv:2305.05176)](https://arxiv.org/abs/2305.05176)
- [gpt-oss model card (arXiv:2508.10925)](https://arxiv.org/abs/2508.10925)
- [Search results: restarts and truncated thinking](https://arxiv.org/pdf/2602.10004.pdf), [Search results: proof test-time compute](https://arxiv.org/html/2511.13027v1)