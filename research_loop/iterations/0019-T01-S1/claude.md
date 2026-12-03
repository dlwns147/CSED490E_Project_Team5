# S1 Diagnose — Iteration 19, Thread T01 (Part B: reinforcement learning with a label-free reward)

## Summary

I read the charter, the directives, the claims ledger (C-0046 to C-0081), the graveyard, and the iteration-18 synthesis and decision. Iteration 18 had one problem: the preregistration for E-0049 failed twice, because its inference was rejected and the design was too large. E-0049 is the zero-GPU test of whether shorter attempts are still more often correct once attempts are matched on how they ended. Nothing in thread T01 has been measured yet.

I propose three diagnostics. Each is smaller than its iteration-18 version, and each fixes the specific fatal objections the checker raised.

Top proposal: a two-phase, zero-GPU test on stored rows. It starts with a field census, and its matched-pair test uses only a problem-clustered bootstrap with fixed worst-case label bounds. It does not use median imputation or permutation gates, which were the inference the checker rejected.

Confidence that any of these yields a usable effect is low. This session I confirmed that the raw MathConstruct OWN-EF rows are not in the local `results/` tree; they exist only on gpu-server (`/NAS/.../results/x44`) [OBS:~/SJ/POSTECH/nlp/results]. So feasibility depends on the Phase 0 census.

All three proposals belong to **Part B** and the **standard no-check setting (iii)**. Gold labels are used only to evaluate a reward, never to build one. No graveyard entry is revived, and no new citations are used.

---

## Proposal 1 (rank 1): E-0049-min — field census, then a termination-matched shorter-attempt rate on MathConstruct OWN-EF

**1. Targets.**
- C-0080: do the stored rows contain the fields needed for matching?
- C-0073: once attempts are matched on how they ended, length carries no information about correctness.
- C-0071, premise only: a trace reward keeps its correctness information after the termination controls.
- C-0075: recorded-label artifacts.

The shorter-attempt signal C-0054 is the empirical basis for a "prefer shorter" reward in Part B. That signal is a 0.661 within-pair rate against a chance level of 0.5, from E-0040 (stored-attempt trace discrimination) [OBS:E-0040]. If termination fully explains the signal, then a shortness reward reduces to a termination reward, and training it risks teaching the model to stop early rather than to compute [INFER].

**2. What is measured.**
- **Phase 0 (C-0080).** A new loader, not `poc/discord.py`, reads all 12 `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` files on gpu-server. The old loader overwrites duplicate rows, sets missing token counts to zero and reduces `finish` to a Boolean [OBS:~/SJ/POSTECH/nlp/poc/discord.py]. For each field below, the census reports the share of the 3,312 rows where it is present and distinct, and the number of duplicate (instance, seed) keys that conflict:
  - `out_tokens`
  - the exact `finish` string
  - truncation status
  - tool-call count
  - session or seed lineage
  - model and checkpoint metadata, which settles whether the rows came from gpt-oss-20b or gpt-oss-120b
- **Phase 1 (only if Phase 0 passes).**
  - **Matched pairs.** Take every pair of seeds on the same instance with the same exact termination stratum Z. Z is (finish string, truncation flag). Keep pairs with exactly one recorded-correct attempt and unequal lengths.
  - **Estimator.** r_matched is the problem-weighted mean, over eligible instances, of the per-instance share of those pairs in which the shorter attempt is the correct one.
  - **Inference.** A bootstrap that resamples source problems, the instance-ID prefix before `__`. Eligibility is recomputed inside every replicate, and replicates with no eligible pairs are dropped and counted.
  - **Same-sample comparison.** The unmatched rate r_unmatched on the same eligible instances.
- **Label audit (C-0075), simplified.** Claude validates labels on a uniform random sample of 60 attempts from eligible instances, drawn using eligibility only. Instead of imputing medians, the report gives r_matched under the two extreme assignments of unresolved labels: all favouring shorter and all favouring longer. This answers the objection that median assignments are not extrema of the estimator.
- **Trace read-out (project rule 13).** For both members of each matched pair, report the token difference, the finish string and the tool-call count. This shows whether "shorter" means fewer tool calls, which would point to the shortcut mode C-0053 belongs to thread T03.

**3. Predictions.**

| Outcome | C-0073 (termination explains shortness) | C-0071 premise (residual information) | C-0075 (artifact) |
|---|---|---|---|
| Phase 0: `finish` or truncation missing in some eligible rows, or conflicting duplicates | Infeasible: C-0073 is untestable on this panel | Infeasible | — |
| r_matched 95% interval wholly above 0.5, and the label bounds also above 0.5 | Falsified | Supported, on this panel only | Not supported |
| r_matched interval contains 0.5 | Imprecise; not support, because there is no equivalence margin | Imprecise | — |
| Recorded-label interval above 0.5 but a validated extreme bound reaches 0.5 or below | Undecided | Undecided | Plausible; triggers the Cov(R, e) audit |

The hypotheses predict different cells, so the experiment can discriminate.

**4. Smallest setup.**
- Rows: 3,312 stored rows, CPU only. Phase 0 is a single script of about 50 lines. The job is run through `python -m rloop job` on gpu-server.
- **Power gate (G1).** From Phase 1's bootstrap, MDE = 2.80 × (the clustered bootstrap standard error of r_matched). The plausible effect is set before any matched number is read, at 0.66 − 0.5 = 0.16, the unmatched C-0054 effect.
- **Gate rule.** If the MDE is greater than 0.16, the endpoint is declared underpowered and its rate is reported as descriptive only. Nothing is read as a test.
- **What is dropped from iteration 18:** the permutation null gate, median assignments and the Cov(R, Y) census.

**5. Known-answer check.** A synthetic panel with the same instance and seed structure, under two plants:
- Plant A: shorter-is-correct rate 0.66 within strata, plus planted defects (duplicate rows, missing tokens, a relabel that creates discordance). The new loader must flag each defect, and the interval must cover 0.66.
- Plant B: the rate depends only on Z, with no residual. r_matched must cover 0.5 while r_unmatched does not.

**6. Cost.** 0 GPU-h, under 1 CPU-hour, plus Claude's labelling of 60 attempts.

**7. Ledger and next stage.**

| Outcome | Ledger change | Next stage |
|---|---|---|
| Infeasible | C-0080 answered "no". C-0073 is marked untestable on OWN-EF. | Proposal 2 (Euler) becomes primary |
| Falsified (shortness survives matching) | C-0073 falsified on this panel; C-0071's information premise supported on this panel | Proposal 3 (gradient alignment) |
| Imprecise | Recorded as imprecise. A shortness reward is not promoted. | Proposal 2 |

---

## Proposal 2 (rank 2): frozen modal-target reward–correctness covariance on Euler

**1. Targets.**
- C-0081: covariance screens rewards. Under one step of replicator dynamics (reweighting each problem's answers by the reward), the change in accuracy is Cov(R, Y).
- C-0072: agreement rewards can reinforce a wrong answer mode.
- C-0075: label artifacts.

This is the only route to a measured screen of the TTRL-style majority-vote reward (MAJ), which is a required Part B baseline, before any training.

**2. What is measured.**
- **Rewards compared:**
  - The frozen modal answer m_i comes from seeds 1–3. On seeds 4–6, the reward is R = 1[answer = m_i].
  - S(R) = the mean over problems of Cov_i(R, Y). It is compared with S(GOLD) = the mean of p_i(1 − p_i), and with S(SHORT), the shorter-attempt rank reward.
- **Cell split.** Problems are split by whether the frozen mode is correct (y_m = 1) or wrong (y_m = 0). Seeds 1–3 build the mode and seeds 4–6 score it, so the mode is never scored on the attempts that built it.
- **Token covariance.** Cov(R, tokens) is reported, since it predicts how the reward would move output length.

**3. Predictions.**

| Outcome | C-0072 (wrong-mode reinforcement) | C-0081 holds, and MAJ is a usable reward | Neither hypothesis |
|---|---|---|---|
| Wrong-mode cell | Cov ≈ −p·q_m < 0, with an interval below 0 | Negative too, but small mass | — |
| S(MAJ)/S(GOLD) | Below 1, possibly near 0 | Clearly above 0 | ≈ 0 with a wide interval: imprecise |

Here q_m is the modal answer's probability mass and p is the probability that one attempt is correct.

The covariance identity Cov = q_m(y_m − p) is algebra, so checking it alone is worthless. The informative quantities are two empirical magnitudes:
- the share of Euler problems whose frozen mode is wrong;
- S(MAJ)/S(GOLD).

These decide whether MAJ is even a reasonable baseline reward on this pool [INFER].

**4. Setup.** Stored Euler rows: 170 problems × seeds 1–6, CPU only. Answers are normalized as integers; Euler answers are numbers, so a mode is well-defined there. The MDE is computed from the problem-clustered bootstrap before the cells are read.

**5. Known-answer check.** On a synthetic panel with planted q_m, y_m and p, the computed covariance matches q_m(y_m − p) within its bootstrap interval.

**6. Cost.** 0 GPU-h.

**7. Ledger and next stage.**
- A wrong-mode share with a non-trivial lower bound gives C-0072 its first observation.
- S(MAJ)/S(GOLD) near 0 makes the MAJ baseline expected to fail before any training.
- Either way, the next step is Proposal 3, with the reward set chosen from this result.

---

## Proposal 3 (rank 3): per-problem first-order gradient alignment in gpt-oss-20b

**1. Targets.** The test discriminates three models of how one training step changes accuracy:
- C-0071's calibrated logit model, in which the change scales as [p(1 − p)]²(2ρ − 1);
- C-0081's replicator model, in which the change equals Cov(R, Y);
- C-0074's interference model, in which the gradient contributions across problems are negative.

**2. What is measured.**
- For about 80 Euler problems, using each problem's own reward gradient, compute the local alignment a_i = g_Y,iᵀ g_R,i.
- Also compute the cross-problem sum Σ_{i≠j} g_Y,iᵀ g_R,j, using LoRA-parameter gradients. LoRA (low-rank adaptation) restricts the gradients to small adapter matrices.
- Rewards: GOLD and the winner of Proposal 2.

**3. Predictions.**

| Model | How a_i varies across problems | Cross-problem sum |
|---|---|---|
| Replicator (C-0081) | Proportional to Cov_i(R, Y), linear in p(1 − p) | — |
| Logit (C-0071) | Proportional to [p(1 − p)]², more peaked at mid difficulty | — |
| Interference (C-0074) | — | Negative while the diagonal sum is positive |

The replicator and logit models predict different curvature in p, so the slope of log a_i against log p(1 − p) separates them: about 1 under replicator, about 2 under logit [INFER].

**4. Setup.** gpt-oss-20b, 8 sampled attempts per problem with p_i estimated from them, and a single LoRA gradient pass. Throughput is unmeasured. The cheapest check is a 5-problem timing run.

**5. Known-answer check.** Under the GOLD reward, a_i must equal ‖g_Y,i‖² ≥ 0 exactly. This is an identity check of the implementation, not a check of any hypothesis.

**6. Cost.** About 6 GPU-h, which is under the 16 GPU-h per-experiment cap. The figure is unverified until the timing run.

**7. Ledger and next stage.** The slope decides between C-0071's and C-0081's functional forms. A negative cross-problem sum moves C-0074 from parked to active. A clear result unblocks the training power calculation for C-0078, the possible underpower of a training comparison.

---

## Why the top proposal beats the others

- **Information gain.** Proposal 1 costs zero GPU-hours and tests the one empirical premise Part B currently rests on, the shortness signal. Its Phase 0 resolves feasibility in minutes.
- **Smaller than iteration 18.** It drops exactly the pieces the checker rejected: median label assignment, the permutation power gate, and reading an interval that contains 0.5 as "termination explains shortness".
- **Order between the others.** Proposal 2 is equally cheap, but it mostly informs which baseline reward is sensible, not whether the leading candidate reward has any real signal. Proposal 3 costs GPU time and needs the reward set that Proposals 1 and 2 choose.
- **Fallback.** If Phase 0 shows the needed MathConstruct fields are missing, Proposal 2 becomes primary at no lost cost.

## Parking lot
- Variance between independent training runs (C-0078) cannot be estimated until Proposal 3's throughput is known.