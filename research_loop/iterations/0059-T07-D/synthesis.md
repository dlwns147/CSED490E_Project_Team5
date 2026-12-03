I couldn't read the ledger claims directly because that command needed approval. The draft and review already quote the claim texts, so I'm working from those and writing the final version now.

# Iteration 59, stage D (design), thread T07: final version after the review gate

## Summary

This thread owns C-0102, which asks whether a method that changes only how gpt-oss-120b *generates* hard competition proofs can yield more valid proofs per token. Nothing is checked or judged at answer time, and validity is graded offline. The reviewer found seven problems, six of them blocking. I accept six of them, in whole or with a modification, and keep one point of my draft. The accepted points are:
- The paired fork measures the effect of a *policy* (forced termination plus a bounded write-up), not when useful reasoning happens.
- The utility identity mixed attempt weights with problem weights and left out a term.
- The 8k fallback and the "statistical equivalence" fallback are removed.
- Mixedness cannot support a ceiling claim by itself.
- One strict rubric must be used for every judge.
- The MDE and equivalence rules were invalid.
- The execution order must put every gate before the main run.

The final design computes policy accuracy, cost and utility directly per problem. It leaves attempts that are already writing at 16k untouched. It drops all claim-status transitions, because a pilot never promotes claims (CHARTER §3c). I am fairly sure the design is now a valid instrument. Effect sizes are unknown, and no proof from our own generator has been graded yet.

## Responses to the review

| # | Issue | Decision |
|---|---|---|
| 1 | The fork changes thinking duration, channel transition and write-up budget together, so it does not identify a mechanism | **accept**, with one added control |
| 2 | The "exact" utility identity mixes weights and omits writing-attempt terms | **accept** |
| 3 | The 8k fallback, replay "equivalence" and undefined cases | **accept**, with a separate-ticket alternative |
| 4 | Low recorded mixedness does not give a true-validity ceiling | **accept** |
| 5 | The strict `JUDGE`, `OPCJ` and OPC human-label rubrics differ | **accept**, with a different second judge |
| 6 | The MDE is double-scaled and equivalence is not a valid rule | **accept**, and I recompute the gate |
| 7 | Gates sit after generation in the loop, the bill is unbounded, and the baseline clocks are undefined | **accept** |

```response
- issue: "FORK16 changes thinking duration, channel transition and write-up budget together, so the continue-minus-forced validity difference does not identify when useful reasoning occurred and should not rewrite C-0107 or C-0121."
  decision: accept
  reason: "The paired contrast is the effect of forced termination plus a bounded write-up; phi and unsettled-prefix success are not separately identified by it. I restate C-0131 as a policy-effect hypothesis with no 'because' clause, leave C-0121 associational, and add one cheap control (forcing near the end of thinking on attempts whose natural proof was graded valid) that bounds write-up fidelity from below, labelled partial identification."
- issue: "The utility identity is not exact: it multiplies an equally weighted conditional effect by an attempt-weighted alive fraction and omits a writing-at-16k term."
  decision: accept
  reason: "Policy accuracy, charged tokens and U are now computed directly per problem on the same 8 attempts, with already-writing attempts left unchanged to the natural 48k cap so the extra term is exactly zero. The per-problem identity dU_i = a_i(0.5 s_i - 100 d_i) is kept only as an arithmetic check, and the fixed rule 'D_cont >= 15 kills forcing' is deleted."
- issue: "The automatic 16k-to-8k fallback changes the registered claim, failed same-seed replay is not evidence of statistical equivalence, and exceptional cases of secondary estimators are unspecified."
  decision: accept
  reason: "The fork stays at 16k; the short-cap policy is defined by stopping the logged trajectory, so no replay claim is needed and the replay test becomes informational only. If the dry run shows too few alive attempts, the ticket is recorded as insufficient support and an 8k design (FORK8) is a separately specified ticket; eligibility, restricted supports and undefined ratios are now preregistered."
- issue: "Low grader-recorded mixedness does not establish low true mixedness under correlated or heterogeneous grading errors, so it must not decide C-0109's ceiling."
  decision: accept
  reason: "Q' uses only the 8 natural 48k attempts, is reported with a clustered interval and conditional error scenarios, and 'low' requires the upper bound to be at most 0.08; neither branch changes any claim status in this pilot."
- issue: "The strict JUDGE, the lenient OPCJ and the OPC human labels use different correctness rubrics, so second-judge or human disagreement is not automatically a grading error."
  decision: alternative
  reason: "I accept freezing strict validity and treating human labels as a rubric-compatibility diagnostic, but OPC-R1-8B is trained on the OPC rubric, so it cannot share the strict one. The second automatic judge is gpt-oss-20b at high effort with the identical strict prompt on every graded proof, and Claude's blinded adjudication under the same strict rubric covers a stratified sample with known inclusion probabilities from both concordant and discordant strata; OPC-R1-8B is kept as a descriptive extra only."
- issue: "The MDE definition double-scales a bootstrap standard error, uses all 100 problems instead of eligible clusters, treats a point estimate inside a band as equivalence, and proposes pilot status transitions."
  decision: accept
  reason: "MDE is now 2.80 times the clustered standard error of the actual contrast, projected on eligible clusters separately for the policy contrast and the conditional contrast, with a floor against degenerate dry-run variance. Equivalence needs the whole 95% interval inside the band; the 10-problem dry run is inflated by 1.3 for planning, and all status transitions are removed."
- issue: "The pseudocode generates the main sample before admission, the resource bill is not bounded in aggregate, and first-finished replay lacks a clock, cancellation costs, ties and failure handling."
  decision: accept
  reason: "The entry point now has frozen stages freeze, G0, G1, dry, admit and main, with a non-zero exit code before main generation if admission fails, and a single 14 GPU-h cap with per-stage sub-caps covering grading, second judging, retries and the dry run. First-finished replay uses a token-synchronous clock with lowest-index tie-breaking, cancellation charged at the finishing token, and an all-failed fallback of no proof (V = 0); a cap-matched single attempt and a matched-cost mixture are added."
```

## Analysis

### Vocabulary

- **Attempt**: one independent gpt-oss-120b generation in harmony format. It has a thinking ("analysis") channel and then a final proof channel. T is the number of generated tokens at natural completion, censored at 48k. V is offline-graded strict validity, and a missing proof gives V = 0.
- **Alive at 16k**: the attempt is still in its analysis channel at generated token 16,000. **Writing at 16k**: the attempt is already in its final channel but has not finished. a_i is the fraction of problem i's 8 attempts that are alive.
- **CONT48**: the natural continuation of an alive trajectory to the 48k cap. **FORCE16**: on the same 16k token-ID prefix, we append fixed harmony tokens that end the analysis channel and open the final channel, then generate the proof with a 6k cap.
- **Policy FORCE16**: attempts finished or writing at 16k are left unchanged to their natural end, and alive attempts are forced. **ONE@48k** is the mean single-attempt result over the 8 registered attempts at the 48k cap. **ONE@16k** truncates each logged trajectory at 16k, so an unfinished attempt submits no proof. **ONE@22k** is the same truncation at 22k tokens.
- **d_i**: for problem i, the mean of V(CONT48) − V(FORCE16) over its alive attempts. **D_cont** is the mean of d_i over problems with at least one alive attempt, with equal problem weights. It is a conditional, diagnostic contrast.
- **ΔU_i**: the per-problem utility difference U(FORCE16) − U(ONE@48k), where U = 100·accuracy − 0.5·ktok and every generated token, including discarded ones, is charged. **ΔU** is the mean over all problems, and problems with no alive attempt contribute 0.
- **R_LE**: the within-problem, precision-weighted validity of late finishers (16k < T ≤ 48k) minus early finishers (T ≤ 16k), over problems that have both groups. **Q′** is the recorded mixedness mean_i S_i(8 − S_i)/56, where S_i counts valid natural 48k attempts out of 8.
- **MDE** ≈ 2.80·SE_cluster. SE_cluster is the standard error of the estimated mean from a paired, problem-clustered bootstrap. It equals s_D/√n only when s_D is the problem-level standard deviation of the per-problem differences.

### What the fork identifies

For an alive trajectory on problem i, let c_i be the probability of completing by 48k, p_L,i the validity of completed continuations, and κ_i the validity of a forced proof. Then E[V(CONT48)] = c_i·p_L,i and E[V(FORCE16)] = κ_i, so d_i = c_i·p_L,i − κ_i [INFER].

I introduced a latent "settle" token and a write-up fidelity φ to give κ_i a mechanism. The review is right that d_i cannot separate φ from the success rate of unsettled prefixes. A simulation that recovers a planted d_i checks the estimator, not that identification assumption. So the experiment is registered as a test of the policy effect "forced termination at 16k plus a bounded write-up". It is not registered as a test of when useful reasoning occurs [INFER].

**Partial-identification control (new, cheap).** Take up to 200 attempts that finished by 16k naturally and whose natural proof the frozen grader marked valid, balanced over problems. Cut each trajectory 1,000 tokens before its analysis channel ended, then force the proof exactly as in FORCE16. The valid fraction φ̂_near is a lower-bound-style readout of write-up fidelity from a prefix that was nearly settled. It costs at most 200 × 6k = 1.2M generated tokens. It does not identify the mechanism. It only shows whether a low forced-proof yield could be a write-up artifact (φ̂_near well below 1) rather than unsettled reasoning [INFER].

Hypotheses and their predicted ranges are listed below. These are predictions about the contrast, not mechanism claims.

| Hypothesis | Predicted D_cont | Policy contrast |
|---|---|---|
| C-0107, long thinking wastes tokens on proof attempts | inside ±10 points, with full 95% interval inside | FORCE16 has a higher valid-per-ktok yield, and ΔU > 0 is possible |
| C-0131, forced termination at 16k loses validity (restated below) | at least +15 points, interval excluding 0 | ΔU < 0 whenever the accuracy loss exceeds the saved tokens in U terms |
| C-0121, extra thinking degrades validity at matched proof length (associational in the ledger) | at most −8 points, interval excluding 0 | accuracy and U both rise |

A forced-proof loss of 15 points does **not** automatically kill the policy. Viability depends on the measured tokens saved, so the decision uses the measured frontier comparison below.

### Direct policy accounting

For problem i, let a_i be the alive fraction, d_i the mean continued-minus-forced validity over alive attempts, and s_i the mean continuation-minus-forcing charged cost over alive attempts, in thousands of tokens. Writing attempts are unchanged, so the cost and validity change is exactly zero for them. The per-problem identity is

ΔU_i = a_i·(0.5·s_i − 100·d_i),

and ΔU = (1/n)·Σ_i ΔU_i with n all problems. The identity is only an arithmetic check on the replay code, which computes accuracy, charged tokens and U directly from rows [INFER].

The planning break-even in accuracy points for the whole policy is B* = 0.5·Δktok, where Δktok is the mean charged ktok saved per problem by FORCE16 against ONE@48k. A policy accuracy loss of exactly B* costs zero U. The gate below requires that a loss of that size be detectable.

### C-0104, generation cap censors valid proof completions

The same 48k trajectories give the 16k and 48k outcomes of one generation, so the short-cap policy is defined by stopping the logged trajectory at its 16k token. This is exact by construction and needs no continuation instrument. A same-seed replay with `max_tokens` = 16k is run on 20 attempts for information only. A mismatch (batch non-determinism) is reported as such, with no claim of distributional equivalence, because the policy comparison never depends on it [INFER].

- **Registered target for this ticket**: the cap stays at 16k, and the 8k variant is not a fallback. If the dry run shows too few alive attempts or late finishers, the contrast is recorded as "insufficient support" (imprecise). A 8k design (FORK8) would then be a new ticket with its own preregistration.
- **R_LE**: it is computed over the restricted set of problems that have at least one early and one late finisher. The number of such problems and the number of late completions are reported, and precision comes from that actual support. R_LE is an association among observed completion groups. It cannot show independence of completion time and validity beyond the observed horizon.
- **Gain ratio** (observed 16k→48k accuracy gain over the gain predicted as late fraction × early validity, per problem): it is undefined for problems whose predicted gain is zero, and the pooled ratio uses only defined problems.
- **Reading**: an interval for R_LE entirely inside ±10 points makes pure censoring *consistent with these observations*. It does not establish the whole mechanism. The planning illustration of 115–146 late completions needed for MDE 15 points (per-proof variance 0.21, no clustering) is a ceiling on support, so R_LE is secondary [OBS:knowledge/claims.jsonl C-0120 notes].

### C-0109, few mixed problems

S_i is computed from the 8 natural 48k attempts only, since forked branches come from a different generation distribution. Q′ is reported with a problem-clustered interval and with explicitly conditional error scenarios: independent homogeneous error rates f and g from the grader audit, and a scenario with problem-specific error. Under independent homogeneous errors, E[p′(1−p′)] = Δ²Q + f(1−f) + (g−f)·Δ·E[p], which is only valid in that scenario [INFER]. Correlated, heterogeneous or transferred error can make low recorded mixedness coexist with high true mixedness [INFER].

- Recorded mixedness is called **low** only if its upper 95% bound is at most 0.08. It is called **high** only if its lower bound is above 0.04. Between these, the result is indeterminate.
- Neither branch changes C-0109's status, and the true-validity ceiling stays unresolved.
- Years are used as descriptive strata (before and after the model's June 2024 data cutoff, verified in the model card) and never as proof of memorization [FACT:arXiv:2508.10925].

### Grading: one strict rubric

The stored `JUDGE` prompt in `host/proof/opc_sel.py` requires complete, rigorous correctness, while the `OPCJ` prompt in the same file allows slips and omissions at a "5 of 7" level. The Open Proof Corpus human labels use a competition-score criterion that also allows limited defects [OBS:host/proof/opc_sel.py] [FACT:arXiv:2506.21621]. Therefore:
- The primary target is **strict proof validity** and results are labelled "grader-recorded strict validity".
- The first judge is gpt-oss-120b at medium effort with the strict `JUDGE` prompt. The second automatic judge is gpt-oss-20b at high effort with the **identical** strict prompt, run on all graded proofs.
- OPC human labels are used only as a rubric-compatibility diagnostic (G0), not as strict ground truth. OPC-R1-8B is a descriptive extra because it is trained on the OPC rubric.
- Claude's blinded adjudication under the strict rubric covers a stratified sample drawn with known inclusion probabilities from both concordant and discordant first-judge/second-judge strata for each arm. Estimates use inverse-probability weights and report the adjudication uncertainty. Claude's reading is model evidence, not independent ground truth.
- A second judge or adjudicator changing the decision row shows **grading sensitivity**. It does not prove C-0110 (grading or accounting artifacts explain the gain).

### Precision rule

Define MDE ≈ 2.80·SE_cluster separately for (a) the policy contrast (paired accuracy difference and ΔU, over all eligible problems) and (b) the conditional contrast D_cont (over problems with at least one alive attempt). For planning, the dry run's s_D is inflated by 1.3, which is about the 80% upper bound of an SD estimated on 10 problems (9 degrees of freedom). It is floored by a Bernoulli term sqrt((v_C(1−v_C) + v_F(1−v_F))/m̄), where v_C and v_F are the continued and forced valid fractions and m̄ is the mean number of alive attempts per problem. A degenerate dry run cannot declare perfect precision. An equivalence conclusion needs the whole 95% interval inside ±10 points. Otherwise the result is directional or imprecise. No claim promotion or refutation happens in this pilot.

### Baselines and replay clocks

All policies are replayed offline from the logged trajectories, with no tuning:
- **ONE@16k, ONE@22k, ONE@48k**: single attempts as defined above, averaged over the 8 registered attempts.
- **Matched-cost mixture**: per problem, a hashed problem-id coin chooses ONE@16k with probability λ and ONE@48k otherwise, with λ set so expected charged tokens equal FORCE16's. This tests whether FORCE16 beats simply interpolating two caps.
- **FF3-proof**: three attempts run token-synchronously. The first attempt whose final message completes is submitted and the other two are cancelled, charged for exactly the tokens generated until that token. Ties go to the lowest attempt index. If none completes by 48k, no proof is submitted (V = 0) and 3 × 48k is charged.
- **FF3-think**: the same clock, but the winner is the first attempt to end its analysis channel. Its proof is then generated to completion while the others are cancelled at that moment. This is the closer match to the thinking-completion rule of [arXiv:2505.17813]; Claude checks the paper's exact rule in G0 and labels any difference.
- **RESTART**: up to three sequential 16k attempts, submitting the first that completes and charging every discarded token. If none completes, no proof is submitted.
- **FORCE16** as defined.

Closest work: budget forcing, ending or extending thinking, was introduced for final-answer tasks, so novelty for full proofs is unestablished [FACT:arXiv:2501.19393]. Shorter chains are more often correct within a question on final-answer tasks [FACT:arXiv:2505.17813]. Neither grades full natural-language proofs. No entry in `knowledge/graveyard.jsonl` covers thinking caps or forced proofs; G-0011 concerns the Lean prover and its `revive_if` is about Lean hints [OBS:knowledge/graveyard.jsonl].

## Open questions

- **How much write-up fidelity φ do forced proofs have?** The cheapest check is the near-end forcing control plus the dry run's forced-proof format rate.
- **What is the alive fraction a at 16k for gpt-oss-120b at high effort on OPC proofs?** It is unknown, and the dry run measures it. If it is too small, the ticket is recorded as insufficient support and FORK8 would be a separate ticket.
- **Does the strict `JUDGE` rubric agree with the OPC human labels?** Gate G0 measures it on stored rows at zero GPU.
- **Throughput is unknown.** The dry run measures tokens per GPU-hour, and the projected total cost, including every measurement stage, decides admission.

## Ranked shortlist (experiments)

1. **FORK16 (revised)**: a fresh 48k screen with a paired forced-proof fork at 16k, direct per-problem policy accounting, and a strict-rubric grading chain. It is the only design here that tests the forced-termination policy interventionally against measured baselines, and it supplies C-0104 and C-0109 readouts from the same rows.
2. **G0 inside FORK16, zero GPU**: grader and rubric audit on stored OPC rows (rule 14, evaluation first).
3. **G1 inside FORK16, zero GPU**: a planted-effect simulation that checks the estimators and also shows which mechanisms are observationally indistinguishable (the identification gap the review raised).

Deferred: forking at several positions for C-0105 (lock-in) and C-0106 (constant hazard), and FORK8, until the dry run shows whether 16k has enough alive attempts.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0131","kind":"hypothesis","title":"Forcing the proof at 16k loses validity","statement":"For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, among attempts still in their thinking channel at 16k generated tokens, closing the thinking channel at 16k and forcing a proof of at most 6k tokens from the identical token prefix yields a strictly valid proof at least 15 percentage points less often than letting the same trajectory continue to a 48k cap.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2501.19393"}],"parents":["C-0102","C-0107"],"predictions":["In the paired fork pilot, the problem-averaged difference V(continue to 48k) minus V(forced proof at 16k) on the same prefix is at least +15 points with a problem-clustered 95% interval excluding 0, measured with a clustered minimum detectable effect of at most 15 points."],"falsified_by":"With a problem-clustered minimum detectable effect of at most 15 points, the whole 95% interval of the paired continue-minus-forced validity difference lies inside plus or minus 10 points; a wider interval is imprecise, not a falsification, and this contrast measures the effect of forced termination plus a bounded write-up rather than when useful reasoning occurs.","source":"A"}
{"op":"update","id":"C-0107","notes":"Iteration 59 D (final): tested as a policy effect by a paired fork at 16k on the same token prefix. Waste predicts the continue-minus-forced validity difference lies inside plus or minus 10 points with the whole 95% interval inside and forced-proof yield per thousand tokens exceeds 48k yield. Method viability is decided from directly computed per-problem accuracy, charged tokens and utility of the forced-proof policy against measured baselines, not from a fixed validity threshold; the fork does not separate write-up fidelity from unsettled-prefix success. No status change from a pilot."}
{"op":"update","id":"C-0104","notes":"Iteration 59 D (final): the short-cap policy is defined by stopping the logged 48k trajectory at its 16k token, so no continuation instrument is needed; same-seed replay is informational only and a mismatch is not evidence of equivalence. The cap stays at 16k for this ticket and insufficient late finishers is reported as imprecise; an 8k design would be a separate ticket. Late-minus-early validity is computed over problems with both groups and interpreted as association only; pure censoring is consistent with observations only if the whole 95% interval is inside plus or minus 10 points."}
{"op":"update","id":"C-0109","notes":"Iteration 59 D (final): recorded mixedness mean S(8-S)/56 uses only the 8 natural 48k attempts per problem, with a problem-clustered interval and conditional grader-error scenarios. It is called low only if its upper 95% bound is at most 0.08 and high only if its lower bound exceeds 0.04. Neither outcome changes the status of this claim in the pilot and the true-validity ceiling stays unresolved."}
```

```refs-jsonl
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2508.10925","title":"gpt-oss-120b & gpt-oss-20b Model Card"}
```

```matrix-csv
arXiv:2501.19393,"s1: Simple test-time scaling","final-answer math (MATH, AIME24) with a fine-tuned 32B model","answer correctness is checkable; ending thinking early forces an answer","budget forcing: capping or extending thinking controls test-time compute and accuracy","benchmark accuracy curves","not studied for full-proof validity or for gpt-oss harmony channels","we apply forced termination of thinking to natural-language proofs and measure strict validity on the same prefix (paired policy effect)"
arXiv:2505.17813,"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning","final-answer math with several reasoning models","answers are comparable across samples; selection uses thinking length","stop parallel thinking when the first thinking processes finish and prefer shorter chains","benchmark accuracy versus tokens","not studied for full-proof validity; whole-proof first-finished selection is a different adaptation","closest baseline family; replayed as FF3-think and FF3-proof"
```

```concept
flowchart LR
  P[OPC proof problem] --> G[gpt-oss-120b, 8 attempts, one 48k pass]
  G --> E[finished or writing at 16k: unchanged]
  G --> A[still thinking at 16k]
  A --> C[CONT48: natural continuation]
  A --> F["FORCE16: close thinking, write proof (changed)"]
  E --> J[offline strict grader, frozen]
  C --> J
  F --> J
  J --> M["per-problem accuracy, tokens, U vs baselines; D_cont, R_LE, Q'"]
```

~~~prereg
# Preregistration — FORK16: paired forced-proof fork at 16k on fresh gpt-oss-120b proof attempts

- Type: discriminative (pilot tier; no claim promotion or refutation from this ticket)
- Part: P. Setting: standard no-check (iii). Grading is offline measurement only and is never part of any policy.
- Target claims: C-0107 (primary), C-0131, C-0104, C-0109; secondary readouts C-0120, C-0121, C-0110
- Question (one sentence): For gpt-oss-120b on hard natural-language proofs, how does the policy "force the proof at 16k tokens when still thinking" compare with single-attempt, cap-matched, mixture, first-finished and restart baselines on strict validity and charged tokens, and what does the paired continue-versus-force contrast say about the effect of forced termination plus a bounded write-up?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0107 long thinking is waste | D_cont whole 95% CI inside ±10 points; Y(FORCE16) > Y(ONE@48k) (valid proofs per charged ktok); ΔU(FORCE16 − ONE@48k) CI above 0 | D_cont CI excludes values inside ±10, or ΔU CI at or below 0 |
| C-0131 forcing at 16k loses validity | D_cont ≥ +15 points, clustered 95% CI excluding 0 | D_cont CI inside ±10 points (needs MDE ≤ 15) |
| C-0121 more thinking degrades the same prefix (associational) | D_cont ≤ −8 points, CI excluding 0 | D_cont CI above −8 |
| C-0104 pure censoring | R_LE whole CI inside ±10 points; pooled 16k→48k gain ratio CI contains 1 | R_LE CI excludes 0, or gain-ratio CI excludes 1 |
| C-0120 late finishers less valid | R_LE ≤ −15 points, CI excluding 0 | R_LE whole CI inside ±10 points |
| C-0109 few mixed problems | Q̂′ upper 95% bound ≤ 0.08 | Q̂′ lower 95% bound > 0.04 |
| C-0110 grading artifact on this contrast | per-arm grader-minus-adjudicator accept rate differs by ≥ 10 points between FORCE16 and CONT48 proofs, or the second judge changes the decision row | difference < 10 points and the same decision row under both judges |

Mathematical model (planning only): for an alive trajectory on problem i, E[V(CONT48)] = c_i·p_L,i and E[V(FORCE16)] = κ_i, so d_i = c_i·p_L,i − κ_i. The fork does not separate write-up fidelity from unsettled-prefix success; the near-end forcing control bounds write-up fidelity from below only. Policy utility is computed directly per problem; the check identity is ΔU_i = a_i·(0.5·s_i − 100·d_i), with attempts already writing at 16k unchanged (term exactly 0). The break-even in policy accuracy points is B* = 0.5·Δktok (mean charged ktok saved per problem).

## Design
- Manipulated variable: at the 16k fork, continue (CONT48) versus close thinking and force the proof (FORCE16), on the same token-ID prefix. The injected sequence is fixed in code before the dry run: the harmony end-of-message token, then `<|start|>assistant<|channel|>final<|message|>`. No wording search.
- Controlled variables: checkpoint and tokenizer hashes; vLLM version and serving config; reasoning effort high; temperature 1.0, top_p 1.0; the same generation prompt (problem text plus a fixed one-line instruction to write a complete rigorous proof, frozen in the manifest); seeds = hash(problem_id, attempt index); forced-proof cap 6k; grader prompt, models and seeds frozen after G0.
- Population: two disjoint manifests drawn with numpy seed 20261203 from OPC problems (`nlp_data/proof/opc/opc.jsonl`) with at least 2 human-labelled proofs: a 10-problem dry run and a 100-problem main set. The draw does not condition on labels or other models' success. PR-SEL S1 problems are excluded (used for judge development). Manifests (problem_id, year, competition) and their sha256 are written before any generation. Results describe this sample of OPC problems only.
- Grading (frozen): strict validity is the primary target. First judge: gpt-oss-120b, medium effort, stored strict `JUDGE` prompt. Second automatic judge: gpt-oss-20b, high effort, identical strict prompt, on every graded proof. OPC human labels are a rubric-compatibility diagnostic only. OPC-R1-8B is a descriptive extra. Reported as grader-recorded strict validity.
- Baselines (measured on the same logged trajectories; replay is exact and untuned; the 8 registered attempts are averaged for single-attempt policies; attempt order for sequential policies is fixed by attempt index):
  - ONE@16k, ONE@22k (cap matched to the forced policy's 16k + 6k budget), ONE@48k;
  - matched-cost mixture: per problem a hashed coin picks ONE@16k with probability λ else ONE@48k, with λ set so expected charged tokens equal FORCE16's;
  - FF3-proof: 3 attempts, token-synchronous clock, first complete final message submitted, the other two cancelled and charged to that token, ties to the lowest index, none finished by 48k gives no proof (V = 0) and 3 × 48k charged;
  - FF3-think: same clock, winner is the first to end its analysis channel, its proof is generated to completion, the others are cancelled at that moment (the closer analogue of the rule in arXiv:2505.17813; Claude verifies the paper's exact rule in G0 and labels any difference);
  - RESTART: up to three sequential 16k attempts, first that completes submitted, every discarded token charged, none completing gives no proof;
  - FORCE16 (the method candidate): attempts finished or writing at 16k unchanged to their natural end; alive attempts forced with a 6k cap.
- Secondary cost baseline (runs only if the projected total leaves at least 3 GPU-h under the cap): gpt-oss-20b ONE@16k and ONE@48k, 4 attempts per problem, same prompt, on the active-parameter-weighted frontier (5.13B active for gpt-oss-120b and 3.61B for gpt-oss-20b, arXiv:2508.10925).
- Write-up fidelity control (partial identification, secondary): up to 200 attempts that finished by 16k naturally with a first-judge-valid proof, balanced over problems; each is cut 1,000 tokens before its analysis channel ended and forced exactly as FORCE16; φ̂_near is the strict-valid fraction.
- Seeds: 8 independent attempts per problem (distinct sampling seeds, fresh sessions, not continuations); 1 fork per alive attempt. Inference uses a paired, problem-clustered bootstrap (10,000 resamples of problems, all attempts of a resampled problem kept).
- Cap: the fork and the short-cap policies stay at 16k for this ticket. If the dry run shows too few alive attempts or late finishers, the contrast is recorded as insufficient support (imprecise). An 8k design is a separate ticket (FORK8) with its own preregistration.
- Stages of one entry point (to be written by Claude before queue admission, e.g. `host/proof/fork16.py`; `python -m rloop job` runs each stage and writes jobs.jsonl rows). The main stage refuses to start unless `admit` exited 0:
  1. `freeze`: write manifests, sha256, grader config, FORCE_TOKENS, seeds. No generation.
  2. `g0` (zero GPU, rule 14): on stored PR-SEL OPC rows (human labels plus stored first-reading verdicts): (a) rubric compatibility of strict `JUDGE` versus the human-label standard on 30 labelled proofs read by Claude, with the mismatch rate; (b) false-accept rate by within-problem length tercile (C-0111 criterion); (c) false-accept intraclass correlation (C-0119); (d) overall false-accept f and false-reject g for the Q′ scenarios. If |d_f| ≥ 10 points, the second judge and the adjudication sample cover all FORCE16 and CONT48 proofs.
  3. `g1` (zero GPU, known-answer): planted-effect simulation with dry-run-calibrated completion times; D_cont must recover 0, +15 and −10 inside its 95% interval at ≥ 93% coverage over 1,000 replications and the no-effect case must show nominal coverage. The simulation also includes observationally indistinguishable cases (different write-up fidelity and unsettled-prefix success with the same d_i) and reports that d_i does not separate them. Failure to recover declares the primary readout non-diagnostic and stops at the dry run.
  4. `dry` (G2): 10 problems × 8 attempts, excluded from inference. It exercises all logging, forking, grading and accounting, measures a, post-16k tokens, forced-proof tokens, tokens per GPU-hour, and the dry-run s_D values.
  5. `admit`: compute, on the actual eligible clusters, the projected MDE separately for (a) the policy accuracy contrast and ΔU and (b) D_cont, using planning s_D = max(1.3 × dry-run s_D, Bernoulli floor sqrt((v_C(1−v_C) + v_F(1−v_F))/m̄)). Admit the main run only if projected MDE(policy accuracy difference) ≤ B*, projected MDE(D_cont) ≤ 15 points, and the projected aggregate GPU-hours of all stages ≤ 14. Otherwise run the largest n that satisfies both and fits; if none, exit non-zero and record infeasible as designed (the dry-run rows stay as data).
  6. `main`, then `replay` and `report`.
- Known-answer / sanity tests:
  1. Prefix identity: for 20 random forks, the 16k prefix token IDs sent equal the logged IDs byte for byte, and re-scored prompt log-probabilities match the logged sampled log-probabilities to within 1e-3. Any mismatch stops the run.
  2. Replay check (informational): 20 attempts regenerated with `max_tokens` = 16k and the same seed. Exact reproduction is reported; a mismatch is reported as non-reproducible batching, with no equivalence claim, because policies use logged-prefix stopping.
  3. Forced-proof format: at least 90% of FORCE16 outputs contain a non-empty final-channel proof that terminates by 6k. Otherwise the force instrument fails, the outcome is infeasible, and the injection is not tuned.
  4. Planted analysis effect: on a copy of the dry-run rows, flip labels to plant D_cont = +15 and R_LE = −15; the estimators recover both inside their 95% intervals.
  5. Accounting: on synthetic rows with truncated, empty, refused, errored, tied and all-failed attempts, every policy's denominators and charged tokens equal hand-computed values, and ΔU equals the mean of per-problem a_i·(0.5·s_i − 100·d_i).

## Metrics
- Primary policy contrast (decision-relevant): paired problem-clustered difference in accuracy and charged ktok, and ΔU, of FORCE16 versus ONE@48k, ONE@22k, the matched-cost mixture, FF3-proof, FF3-think and RESTART, with computed MDE and Pareto plot on (accuracy, mean charged tokens) and on active-parameter-weighted tokens. U = 100·acc − 0.5·ktok is a secondary summary.
- Primary diagnostic: D_cont over alive attempts, equal problem weights over problems with at least one alive attempt, paired problem-clustered 95% CI, MDE = 2.80·SE_cluster.
- Secondary: R_LE over problems with both groups (with the number of eligible problems and late completions; MDE on actual support); the 16k→48k gain ratio (undefined where predicted gain is 0); Q̂′ from natural 48k attempts only, with CI and conditional error scenarios; φ̂_near; Y (valid proofs per charged ktok) for every policy; per-arm grader-minus-adjudicator accept rate; year stratum before and after the June 2024 cutoff (descriptive only).
- Traces logged for every generation: full token IDs, sampled-token logprob and top-5 logprobs, channel boundaries (thinking versus proof token counts), finish reason, truncation flag, request ID, seed, timestamps, retries and errors. Failure kinds: truncated, empty final, refusal, malformed channel, server error. Errored requests are retried once with the same seed; both are charged and logged.
- Cost accounting: deployment cost per policy (generated tokens only) is reported separately from the measurement bill (first and second judge, adjudication, dry run, replay), and both are recorded completely.
- Adjudication (C-0110 control): Claude, blinded to arm and with arm markers stripped, adjudicates a stratified sample of 40 FORCE16 and 40 CONT48 proofs under the strict rubric, drawn from both concordant and discordant first-judge/second-judge strata with known inclusion probabilities. Estimates are inverse-probability weighted with adjudication uncertainty propagated. Claude is not independent ground truth.

## Decision rule (outcome → next action)
No claim status changes are proposed by this ticket (pilot tier); statuses move only through a later confirm-tier ticket and an audited analysis.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Admission fails, a gate fails, or the force instrument fails | infeasible as designed (not falsified) | none | P: repair the named instrument, or specify FORK8 if alive support is the problem |
| FORCE16 beats ONE@48k, ONE@22k and the matched-cost mixture on ΔU with CI above 0, and its accuracy loss is within B* | FORCE16 is a no-check method candidate on this pilot | none | P: propose budget-forced proof generation as a solution; confirm tier on a fresh problem draw against ONE@48k, FF3 and RESTART |
| FORCE16 beats ONE@48k on U but not the matched-cost mixture or ONE@22k | the saving is explained by simply capping tokens | none | P: methods that allocate across attempts (restart, first-finished) |
| ΔU CI at or below 0 against ONE@48k | forced termination at 16k is not worth its saved tokens on this sample | none | P: allocation across attempts |
| D_cont CI inside ±10 and MDE ≤ 15 | no validity loss from forcing at the ±10 level | none | read with the policy rows; add φ̂_near |
| D_cont ≥ +15 with CI excluding 0 | forced termination at 16k loses validity here; mechanism not identified | none | P: read φ̂_near; if φ̂_near is low, test a write-up repair before dropping forcing |
| D_cont between +10 and +15 or interval wider than the band | partial or imprecise | none | A: decide on expansion from measured variance |
| D_cont ≤ −8 with CI excluding 0 | extra thinking lowers validity on the same prefix | none (associational C-0121 not altered) | P: as in the second row, with stronger motivation |
| R_LE whole CI inside ±10 | pure censoring consistent with these observations | none | none |
| R_LE ≤ −15 with CI excluding 0 | late finishers less valid (association only) | none | joint reading with D_cont |
| Q̂′ upper bound ≤ 0.08 or lower bound > 0.04 | recorded mixedness low or high; ceiling of true validity unresolved | none | P: two-attempt reselection decided from scenario bounds |
| Arm bias ≥ 10 points or the second judge changes the decision row | grading sensitivity on this contrast | none | P: grader repair before any method claim |
| Any CI wider than the registered band | imprecise | none | A: decide on expansion from measured variance |

## Budget
- Aggregate cap: 14 GPU-h (inside CHARTER's 16 per experiment), enforced by the entry point, which aborts on exceeding the running total. Sub-caps: dry run 1.0; main generation including forks and retries ≤ 8.5; near-end forcing control ≤ 0.5; first-judge and second-judge grading ≤ 2.5; secondary gpt-oss-20b baseline ≤ 1.5 and only from the remainder. Replay and bootstrap run on CPU.
- Planning (replaced by the dry-run measurement): ≤ 800 attempts × ≤ 48k tokens = ≤ 38.4M generated tokens; forks ≤ 800 × 6k = ≤ 4.8M; grading about 1,600 proofs on the first judge plus the same on the second.
- Max wall-clock: 24 h. GPU memory and temporary files on gpu-server are cleaned in the job wrapper on exit.

## Pseudocode
```
stage freeze: manifests(dry10, main100 disjoint; seed=20261203; exclude PRSEL_S1); sha256; grader cfg; FORCE_TOKENS
stage g0: stored_audit(prsel_rows) -> rubric_mismatch, d_f, icc_f, f, g ; if |d_f|>=10: second_judge_all=True
stage g1: simulate(mechanisms incl. indistinguishable cases) -> coverage; abort if D_cont coverage < 0.93
stage dry: for prob in dry10, k in 0..7:
    traj = generate(prob, max_tokens=48000, seed=h(prob,k), temp=1.0, effort=high, logprobs=5); log(traj)
    if state_at(traj,16000)=="analysis": assert prefix_ids==logged; force=generate(prefix+FORCE_TOKENS,max_tokens=6000,seed=h(prob,k,'F')); log(force)
  grade(first judge, second judge) ; measure a, Lpost, Fbar, tok_per_gpuh, s_D
stage admit: planning s_D = max(1.3*s_D_dry, bernoulli_floor); MDE=2.80*SE_cluster for policy contrast and D_cont on eligible clusters
    exit 1 unless MDE_policy_acc<=B* and MDE_Dcont<=15 and projected_GPU_h<=14 (else largest feasible n, else infeasible)
stage main (only if admit==0): same loop on main100; near-end forcing control on <=200 valid early finishers; grade all; adjudicate stratified sample
stage replay: for policy in [ONE16, ONE22, ONE48, MIX(lambda), FF3_proof, FF3_think, RESTART3x16, FORCE16, (20b ONE16, ONE48)]:
    per problem: accuracy, charged_tok, active_param_tok, U ; paired differences vs ONE48 and the others by problem bootstrap
  D_cont, R_LE (restricted support), gain ratio (defined only), Q' (natural attempts only), Y(policy), phi_near
stage report: apply decision table; write results.json + traces under results/ ; cleanup gpu-server
```
~~~

~~~brief
**What changed.** The first proof-generation experiment for Part P is fully designed again after a review. It now compares a "force the proof at 16,000 tokens" policy against measured baselines directly, instead of claiming to show when useful thinking happens.
**Question.** For gpt-oss-120b on hard competition proofs, with no checking at answer time, does forcing the proof once an attempt has thought for 16,000 tokens beat plain single attempts, token-matched caps, first-finished and restart policies on accuracy and tokens?
**Result.** One planned run: 100 Open Proof Corpus problems × 8 fresh attempts to 48,000 tokens, with each attempt still thinking at 16,000 tokens forked once into a forced proof. Cost, accuracy and utility are computed per problem for every policy. The review's seven findings were accepted: the utility formula is now exact, the cap stays at 16,000, one strict grading rubric is used for both automatic judges, and all checks run before the main generation.
**Why we think so.** Reasoning only, plus verified papers on forcing answers early for final-answer math. No proof from our own model has been graded yet.
**What would prove it wrong.** If the forced policy loses more accuracy than the tokens it saves are worth in utility, or a simple token cap does as well, the forced-proof idea is dropped as a method. The run does not decide the mechanism either way.
**Disagreements.** None remaining on the design. The reviewer found the mechanism reading, the accounting and the grading chain unsound, and those points were accepted. We differ only on the second judge: we use a second model with the same strict rubric instead of the Open Proof Corpus judge.
**Next.** A zero-GPU grader audit and a simulation check, then a 10-problem dry run, and the main run only if the computed detectable effect passes. At most 14 GPU-hours.
~~~

## Vote

Once this ticket is queued, an experiment exists for this thread, so A is the valid next stage. A will analyse the gate results and the dry run first, then the main results. Idea work pauses while the experiment waits, which is acceptable because nothing else in T07 is worth designing before the first graded proofs from our own generator exist. Priority stays high because the run can open or close the forced-proof method cheaply.

```vote
next: A
focus: [C-0107, C-0131, C-0104, C-0109]
reason: "Run and then analyse the revised FORK16 pilot: 100 proof problems x 8 gpt-oss-120b attempts with a forced proof at 16k tokens versus continuing to 48k, judged by direct per-problem accuracy, tokens and utility against single-attempt, cap-matched, first-finished and restart baselines (C-0107, C-0131), plus the cap-censoring readout (C-0104) and recorded mixedness (C-0109)."
est_cost_gpu_h: 14
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```

Sources:
- [s1: Simple test-time scaling (arXiv:2501.19393)](https://arxiv.org/abs/2501.19393)
- [Don't Overthink it (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813v2)
- [The Open Proof Corpus (arXiv:2506.21621)](https://arxiv.org/html/2506.21621v2)
- [gpt-oss-120b & gpt-oss-20b Model Card (arXiv:2508.10925)](https://arxiv.org/pdf/2508.10925)