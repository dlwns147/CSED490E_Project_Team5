# T05 · Stage D: a preregistered fresh attempt bank to test restart cutoffs on Euler and MathConstruct

## Summary

This stage designs one pilot experiment. It covers the three targets in Run info: C-0117 (the gain from restarting disappears against matched-cost mixtures of baselines), C-0113 (the chance of submitting declines over the course of an attempt, within a problem) and C-0114 (that decline appears only when problems are pooled, because problems differ). It also covers the focus claims C-0144, C-0145 and C-0146 (described below) and C-0118 (evaluation or accounting artefacts). The design is a fresh, fully logged bank of six independent attempts per problem on Euler (170 problems) and MathConstruct (276 instances), using gpt-oss-120b with no answer-time check. Each attempt's generation is cut into 2,000-token requests, so that every cutoff on a 2,000-token grid falls exactly at a request boundary. Every stop-or-select policy (ONE, capped ONE, RESTART at any cutoff, ASC-2, short-1@2, GATE-SHORT, PROV2, online DeepConf) is then replayed from the same bank. PHP is generated separately, because it changes the prompt.

Every endpoint is priced in the prereg:
- **Token endpoint (best powered).** Restart at 16k minus restart at 38k has a planning MDE of about 1.15k tokens. This is a derived estimate.
- **Accuracy endpoint (borderline).** Its planning MDE is about 1.6 points, against a plausible effect of 1–2 points.
- **Frontier gap (probably underpowered).** It is reported descriptively at pilot tier.

A calibration slice of 40 problems per family recomputes the MDEs before the full run. Endpoints whose MDE exceeds the plausible effect are marked untested; the threshold is never loosened. Planned cost is about 28M generated tokens, at most 14 GPU-hours. I am confident in the identities and the replay argument (reasoning checked against `poc/tir_submit.py`). I have no confidence about effect sizes.

---

## Analysis

### Target 1: C-0117 (the restart gain disappears against matched-cost mixtures of baselines)

**Why it needs a fresh bank.** The only evidence so far is C-0143, the unaudited E-0100 records: RESTART (53.3% at 14.28k tokens) sits about 1.8 points above the straight line from ONE (50.7% at 10.53k) to ASC-2 (54.1% at 27.09k) [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]. That comparison has four problems:
- the panel lacks PHP, short-1@2, DeepConf, PROV2 and GATE-SHORT;
- RESTART scored "no completion" as wrong while ONE kept fallback answers [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py];
- the costs of failed retries were overwritten rather than charged [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py];
- the six cyclic rotations reused the same six attempts per problem.

**Estimand.** Let each baseline arm b have population point (K_b, A_b): mean generated tokens and accuracy. Randomising between two policies problem by problem gives every point on the segment between them. The matched-cost baseline frontier Ā(k) is therefore the upper concave envelope of {(K_b, A_b)} ∪ {(0, 0)}. The frontier gap of a candidate c is g = A_c − Ā(K_c) [INFER]. C-0117 predicts g ≤ 0.

The envelope is re-estimated inside every bootstrap replicate. So are the cross-fitted cutoff of C-0146 and the GATE-SHORT gate. This is the selection-aware procedure the iteration-64 review asked for.

**Power.** Planning value: s_D for g is about 1.3 × s_D(RESTART − ONE). The factor 1.3 for selection variance is a guess [SPEC]. That gives an MDE of about 2.1 points at n = 170, above the plausible 1–2-point effect. By rule 11, g is therefore **not a primary endpoint**. It is reported descriptively, with its calibrated MDE, and a positive g at pilot tier can only trigger a confirm run. To give C-0117 a better-powered handle, the prereg also reports the matched-accuracy token gap: the tokens the frontier needs to reach A_c, minus K_c.

### Target 2: C-0113 (submission hazard declines within problems)

**Model.** Use discrete-time bins of 2,000 generated tokens, b = 1…19. Attempt j of problem i is at risk in bin b if it is still running at the bin's start. The event is a submission in that bin. Other terminations count as censoring for the submission-specific hazard (unsubmitted stop after more than three nudges, the 200-call limit, error, the 38k cap). The model is

  logit h_ijb = α_i + β_W · (b·2k / 8k), with α_i conditioned out (stratified conditional logit),

and the pooled model replaces α_i with a single α, giving β_P. C-0113 predicts that the 95% upper bound of β_W is below 0. Both slopes are per 8k tokens.

**Limit.** A declining β_W is compatible with attempt-level runaway, but it does not prove that mechanism. A fixed mixture of fast and slow attempt types produces the same sign. The review at iteration 57 established this, and the C-0113 note records it [OBS:host/rloop/iterations/0057-T05-D/review_final.md]. The prereg therefore lets this result support only "within-problem hazard declines", never the runaway mechanism.

### Target 3: C-0114 (problem heterogeneity explains the pooled decline)

**Prediction.** C-0114 predicts β_P < 0 while β_W lies inside an equivalence band of ±0.20 log-odds per 8k tokens. The band is a stated design choice [SPEC].

**Decomposition**, following the iteration-57 counter-proposal. Take the common set E of problems with at least one attempt running at both 8k and 16k. Let p_it be the empirical probability of submitting within the next 8k tokens given running at t, and w_it = n_it / Σ_E n_it the at-risk weights. Then

  Σ w_i,16 p_i,16 − Σ w_i,8 p_i,8 = Σ w_i,16 (p_i,16 − p_i,8)  [within]  +  Σ (w_i,16 − w_i,8) p_i,8  [composition].

Problems outside E are reported separately. An equivalent β_W is described as "compatible with C-0114", not as support for every problem having a constant hazard, because opposing changes can cancel [INFER].

### Focus claims tested by the same bank

**C-0144 (late Euler submissions less precise than restarts) against C-0145 (early unsubmitted stops make cutoffs irrelevant).** The corrected two-attempt model from iteration 64 still holds [INFER]:
- A(τ) = F_c(τ) + (1 − F_s(τ))·ã + e·G(τ)
- K(τ) = E[min(H, τ)] + (1 − F_s(τ))·k

so A′(τ) = f_s(τ)(q(τ) − ã) + e·G′(τ) and K′(τ) = R(τ) − f_s(τ)·k. Here H is the actual termination point, F_s and F_c are the probabilities of a submission and a correct submission by τ, q(τ) is precision given submission at τ, ã is a fresh attempt's success including its fallback, k is its cost, e is the probability it leaves no answer, G is the attempt-1 fallback term, and R(τ) = P(H > τ).

The two hypotheses predict opposite results on primary endpoint P1, ΔA16 = A(16k) − A(38k) and ΔK16 = K(16k) − K(38k):
- C-0144 predicts ΔA16 > 0 and ΔK16 < 0.
- C-0145 predicts both within a narrow band of zero, and a termination table in which unsubmitted first attempts mostly end before 16k.

**C-0146 (cross-fitted cutoff restart with answer fallback).** This is the method candidate. Its comparators are fixed: capped ONE at the same cutoff, which isolates the value of stopping, and termination-triggered RESTART with the identical fallback, which isolates the fallback.

**C-0118 (evaluation or accounting artefacts).** The fresh runner logs every request, including failed infrastructure runs. The utility gap can therefore be computed twice: under full accounting, and under a "legacy" accounting that copies the old overwrite-on-retry rule. Their difference is the differential correction C-0118 is about. Before any gain is attributed, Claude audits a stratified sample of rows where the two policies disagree (rule 14).

### Why replay is valid, stated without overclaiming

In the runner, the cap enters generation only through `max_tokens = min(CAP − used, ctx − len(ids))`. The prompt never mentions a budget. The nudges and the call limit depend only on counts [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py].

The bank runner adds one change: each request's `max_tokens` is capped at the distance to the next multiple of 2,000 cumulative generated tokens. When a request stops on that boundary, generation continues from the same token IDs with nothing appended. Sampling at temperature 1 is Markov given the prefix, so this chunking changes nothing in distribution. Every 2k-grid cutoff then becomes an exact request boundary with zero overshoot [INFER].

A stop policy at τ is a deterministic function of the logged prefix up to τ. Replaying it on the bank therefore equals running that policy directly on the same trajectories.

The known-answer test checks this with a deterministic mock LLM. It does not use the real server, because vLLM batching is not bitwise reproducible. Token identity on the real server is reported descriptively. The previous synthesis's promise that a direct seeded run would reproduce the bank token for token is withdrawn [INFER].

### Checks against the graveyard and against trivial explanations

- No graveyard entry covers restart cutoffs. The closest entry is G-0002 ("more runtime"), a different intervention.
- **Trivial explanation 1: the answer fallback alone.** Controlled by termination-triggered RESTART with the identical fallback.
- **Trivial explanation 2: stopping alone.** Controlled by capped ONE.
- **Trivial explanation 3: tuning the cutoff on the evaluation rows.** Prevented by cross-fitting the cutoff inside the bootstrap.
- **Trivial explanation 4: accounting.** Covered by the C-0118 contrast.

### External context (verified this session)

- short-m@k cancels parallel generations after the first m complete [FACT:arXiv:2505.17813].
- Online DeepConf stops traces whose group confidence falls below a threshold set during a warm-up [FACT:arXiv:2508.15260].
- PHP feeds earlier answers back as hints [FACT:arXiv:2304.09797].
- ESC stops sampling when a window of answers agrees [FACT:arXiv:2401.10480].
- On a selected small-model MATH cohort without tools, continuing an attempt beat restarting at a matched budget [FACT:arXiv:2609.03436]. This lowers the prior for C-0144 but is not a direct test.
- Trial-answer early exit [FACT:arXiv:2504.15895] is not in the panel. It would need forced-answer requests, which change the prompt.

---

## Open questions

- **Is the queue gate satisfiable?** The reviewer has twice required dry-run artifacts before admission. This stage can only write text, so the dry run is Stage 0 of the experiment, with a hard stop. I escalate this, non-blocking, so the PI can confirm it is acceptable (thread T07 raised the same issue).
- **Is the accuracy endpoint powered?** We don't know yet. The calibration slice (40 problems per family, about 2.5 GPU-hours) answers it before the full run.
- **PHP implementation path.** It must be the same code as the E-0026 PHP row. Its path and commit are frozen in the dry-run manifest. If it cannot be located, PHP is reported as infeasible rather than re-implemented ad hoc.
- **Online DeepConf at a budget of six traces** is a scaled-down variant of the published setting (two warm-up traces instead of 16). It is labelled as such.
- **RESTART with a PHP hint** on the restart (C-0116) is deferred. It changes the prompt and would need its own arm.

## Ranked shortlist

1. **P1: ΔA16 and ΔK16 on Euler.** Separates C-0144 from C-0145. The token side is well powered. It decides whether any cutoff variant is worth pursuing.
2. **Hazard slopes β_W and β_P, plus the decomposition.** Separates C-0113 from C-0114. It comes free from the same bank.
3. **C-0146 against capped ONE and identical-fallback RESTART.** The method contrast. Its accuracy side is borderline.
4. **Frontier gap g against the full panel (C-0117).** Descriptive at pilot tier. A positive result triggers a confirm run.
5. **C-0118 differential accounting and the grading audit.** Must be done before any gain is attributed.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0113","status":"hypothesized","notes":"Iteration 68 (design): tested in the fresh restart bank (6 independent chunked attempts per problem, Euler and MathConstruct) by a problem-stratified conditional-logit discrete-time submission hazard in 2,000-token bins with competing terminations censored; supported only if the within-problem slope per 8,000 tokens has a 95% upper bound below zero, and even then only the declining within-problem hazard, not the attempt-level runaway mechanism, which a fixed fast/slow attempt-type mixture also explains."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"Iteration 68 (design): tested in the same bank by comparing the pooled and the problem-stratified hazard slopes and by an explicit within-versus-composition decomposition on the common set of problems with attempts at risk at both 8,000 and 16,000 tokens; a within-problem slope inside plus or minus 0.20 log-odds per 8,000 tokens with a negative pooled slope is reported as compatible with, not proof of, constant within-problem hazards."}
{"op":"update","id":"C-0117","status":"hypothesized","notes":"Iteration 68 (design): the frontier gap is defined as candidate accuracy minus the upper concave envelope of the measured baseline panel (ONE, capped ONE, termination RESTART with identical fallback, ASC-2, short-1@2, GATE-SHORT, PROV2, online DeepConf, PHP) at the candidate's mean generated tokens, with cutoff, gate and envelope re-estimated inside each problem-clustered bootstrap replicate; its planning MDE of about 2.1 accuracy points exceeds the plausible 1-2 point effect, so at pilot tier it is descriptive and a positive gap only triggers a confirm-tier run."}
{"op":"update","id":"C-0144","status":"hypothesized","notes":"Iteration 68 (design): primary pilot endpoint P1 in the fresh restart bank; planning MDE about 1.6 accuracy points and 1.15 thousand tokens at 170 Euler problems, recomputed on a 40-problem calibration slice before the full run."}
{"op":"update","id":"C-0145","status":"hypothesized","notes":"Iteration 68 (design): decided by the same P1 contrast plus a termination-cause table by 2,000-token bin for first attempts; equivalence requires both 95% intervals inside plus or minus 0.5 points and plus or minus 1 thousand tokens."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 68 (design): the fresh runner logs every request including infrastructure-failed runs, so the differential correction is computed as the policy-minus-comparator utility gap under full accounting minus the gap under an emulated legacy overwrite-on-retry accounting, together with a stratified grading audit of rows where the policies disagree."}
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
  P[Euler 170 / MathConstruct 276] --> G["gpt-oss-120b S0, 6 seeds, 2k-token chunked requests (changed)"]
  G --> L[full request log: token ids, top-5 logprobs, tool outputs, terminations]
  L --> R["replay stop/select policies at 2k grid (changed)"]
  R --> C["RESTART(tau), cross-fitted tau* (changed)"]
  R --> B[baselines: ONE, capped ONE, ASC-2, short-1@2, GATE-SHORT, PROV2, DeepConf]
  G --> H[PHP hint rounds, generated separately]
  C --> F[accuracy, tokens, U, active-param tokens, frontier gap]
  B --> F
  H --> F
  L --> Z[hazard: within vs pooled slopes]
```

~~~prereg
# Preregistration — Fresh chunked restart bank: cutoff, hazard and frontier on Euler and MathConstruct

- Type: discriminative (pilot tier; Part A; standard no-check setting iii)
- Target claims: C-0144 / C-0145 (primary P1), C-0113 / C-0114 (hazard), C-0146 and C-0117 (method and frontier, descriptive at pilot tier), C-0118 (accounting and grading)
- Question: in fresh gpt-oss-120b attempts with no answer-time check, does stopping attempt 1 at 16,000 generated tokens and restarting change accuracy and tokens relative to the 38,000-token cap, and is the within-problem submission hazard flat or declining?
- Execution: Claude implements, runs and measures. Codex reviews the Stage-0 artifacts and audits the result. Runs go through `python -m rloop job` or the gpu-server wrapper, which writes jobs.jsonl rows (t, cmd, rc, secs, GPUs, log).

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0144: late submissions less precise than a fresh attempt with fallback | Euler ΔA16 = A_RESTART(16k) − A_RESTART(38k) has a 95% lower bound > 0, and ΔK16 has an upper bound < 0; q(t) for t > 16k is below ã | ΔA16 upper bound ≤ 0 at an accuracy MDE ≤ 2.0 points |
| C-0145: early unsubmitted stops make the cutoff irrelevant | Both 95% intervals inside ±0.5 points and ±1.0k tokens; more than 50% of unsubmitted first attempts end before 16k by nudge stop, call limit or error | Either interval lies entirely outside its band |
| C-0113: within-problem hazard declines | Stratified slope β_W has a 95% upper bound < 0 (per 8k tokens) | β_W lower bound ≥ 0, or β_W inside ±0.20 |
| C-0114: heterogeneity explains the pooled decline | β_P upper bound < 0 and β_W 95% interval inside ±0.20; the composition term carries the pooled change | β_W interval excludes the ±0.20 band |
| C-0146: cross-fitted cutoff restart | Held-out accuracy minus RESTART-T (identical fallback): lower bound > 0, with token-difference upper bound ≤ 0, per family | Upper bound ≤ 0 (rejected); spans 0 (imprecise) |
| C-0117: baseline mixtures explain the gain | Frontier gap g ≤ 0 (descriptive at pilot tier) | g lower bound > 0, which only triggers a confirm run |
| C-0118: artefacts explain the gain | The full-minus-legacy accounting correction, plus audited grading errors, removes the C-0146 − RESTART-T utility gap | The corrected gap keeps its sign and interval |

```predictions
setting: no_check
tier: pilot
model: gpt-oss-120b (reasoning medium, S0 prompt, poc/tir_submit.py semantics)
families: [euler_170, mathconstruct_276]
attempts_per_problem: 6
seeds: [41, 42, 43, 44, 45, 46]
primary_endpoint: P1_euler  # dA16 = A_RESTART(16k)-A_RESTART(38k), dK16 = K_RESTART(16k)-K_RESTART(38k)
planning_MDE:
  P1_accuracy_points: 1.6
  P1_tokens_k: 1.15
  frontier_gap_points: 2.1
plausible_effect:
  P1_accuracy_points: [1.0, 2.0]
  P1_tokens_k: [1.0, 3.0]
C-0144: {dA16_lower_gt: 0, dK16_upper_lt: 0}
C-0145: {dA16_interval_inside: [-0.5, 0.5], dK16_interval_inside_k: [-1.0, 1.0], early_unsubmitted_share_gt: 0.5}
C-0113: {beta_within_per8k_upper_lt: 0}
C-0114: {beta_pooled_per8k_upper_lt: 0, beta_within_per8k_interval_inside: [-0.20, 0.20]}
C-0146: {acc_minus_restartT_lower_gt: 0, tokens_minus_restartT_upper_le_k: 0}
C-0117: {frontier_gap_upper_le: 0, status: descriptive_at_pilot}
power_stop: "On the 40-problem calibration slice per family, recompute s_D and project MDE = 2.80*s_D/sqrt(n). Continue that family only if the P1 token MDE <= 1.5k. If the P1 accuracy MDE > 2.0 points, the P1 accuracy side is declared untested before the remaining rows are generated."
claim_promotion: "method claims never promoted at pilot tier"
```

## Design

### Population
- Euler: all 170 problems (euler + eulert), gold from `run_compute.problems`.
- MathConstruct: the 276-instance panel used in E-0047. It uses the fixed grader from E-0004, and clusters are source problems.
- The order is fixed by SHA-256 of `T05-68|<id>`. The first 40 problems per family form the calibration slice, which is included in the final panel, not added to it.

### Generation (the only manipulation is in how requests are cut)
- `poc/tir_submit.py`, arm S0, effort medium, 38,000-token cap, nudge and call-limit rules unchanged. One change: each request's `max_tokens = min(room, 2000·ceil((used+1)/2000) − used)`. A request that stops on that chunk boundary is continued from `ids + g` with nothing appended.
- No retry wrapper. Model-side exceptions (tool crash or timeout) are terminations of type "error", with all tokens charged. Infrastructure failures (HTTP or server) are re-run with the next seed offset. The failed run is logged and charged under full accounting.
- Each request logs: input IDs hash, generated token IDs, top-5 logprobs, finish reason, usage, full tool outputs (not cut at 300 characters), submission events, and the latest non-empty answer state.
- Seeds 41–46 per problem, with request seed = 1000·s + crc(id)%997 + request index. Before generation, a check confirms these seeds are unused in `results/`.

### Answer and fallback rule
The answer is the submission. If there is none, it is the last `\boxed{}` in the final channel, else the last non-final `submit` value, else empty. For two-attempt policies the order is: attempt 2's submission, attempt 2's fallback, attempt 1's fallback.

### Arms (replayed over all ordered attempt pairs or triples within a problem, averaged per problem)
- **ONE:** one attempt to 38k.
- **CAP-ONE(τ):** one attempt stopped at τ.
- **RESTART(τ), τ ∈ {8, 12, 16, 24, 38}k:** restart on an unsubmitted termination or at τ. RESTART-T is RESTART(38k).
- **C-0146 CF-RESTART:** τ* chosen from that grid by 5-fold problem cross-fitting to maximise training-fold U, then applied to the held-out fold.
- **ASC-2:** the E-0100 definition (stop when attempts a and b agree, else take c and answer by plurality with first non-empty).
- **short-1@2:** two attempts run in parallel. The first to terminate with a submission, by generated-token count, wins. The other is cancelled at the same count. Cost is the sum of both attempts' generated tokens up to the stop. If neither submits, both are charged in full and attempt 1's fallback is used. Tool latency is ignored; this is stated as a convention.
- **GATE-SHORT:** buy attempt 2 if attempt 1 did not submit or exceeded a cross-fitted token gate; keep the shorter submitted answer (the E-0047 definition).
- **PROV2:** buy attempt 2 if attempt 1's submitted value never appears in its own full tool outputs; answer attempt 2 unless it is also flagged, else attempt 1.
- **Online DeepConf:** budget of 6 traces, 2 warm-up traces, threshold at the 10th percentile of warm-up lowest-group confidence (2,048-token window), consensus stop at 0.95, confidence-weighted vote. A stopped trace is charged up to its stop token. This is labelled a scaled-down variant.
- **PHP (generated):** round 1 is bank attempt j (j = 1, 2). Hint rounds are then generated until two consecutive answers are equal, or 4 rounds, using the E-0026 PHP code frozen in the manifest. Both families.
- **Controlled variables:** model, prompt, sampling (T = 1.0, top-p 0.95), tool environment, cap, grader, answer normaliser. ASC and plurality use the same text-equality reader as E-0047 on MathConstruct.
- **Strongest simple baselines:** capped ONE for stopping alone, RESTART-T with identical fallback for the fallback alone, and the frontier envelope of the panel. All use the same bank, so they are matched in compute and tuning (cross-fitted gates for both GATE-SHORT and CF-RESTART).

### Known-answer / sanity tests (Stage 0; all must pass)
- **KA1 replay exactness.** A deterministic mock LLM plants submissions, nudges, call-limit and error terminations at known token positions. For every τ on the grid, replay(τ) must equal direct execution of the modified runner with cap τ in answer, correctness, generated tokens and fallback state, on 100 synthetic attempts. On 10 real Euler problems, a direct run capped at 8k is compared with the bank prefixes. Token identity rate is reported descriptively, since vLLM batching is not bitwise reproducible; this part is not a gate.
- **KA2 planted cutoff effect.** In a synthetic bank (170 problems × 6 attempts) where submissions after 16k have precision 0.2 and fresh attempts succeed at 0.5, the estimator must recover the analytic ΔA16 and ΔK16 inside its 95% interval. In a planted null bank, the interval must cover 0.
- **KA3 hazard.** In a synthetic bank with a constant within-problem hazard and heterogeneous problem rates, β_W must cover 0 and β_P must be < 0. With a planted β_W = −0.5 per 8k, the planted value must be recovered.
- **KA4 frontier.** A candidate built as an exact mixture of two panel arms must give a g interval covering 0.
- **KA5 accounting.** On the dry-run rows, server usage must equal the logged generated-ID counts (zero mismatches), and infrastructure-failed runs must be present and charged.

### Seeds and statistics
- Six independent generation seeds. Rows are not replications; the unit of inference is the problem (MathConstruct: source problem).
- Paired, problem-clustered bootstrap with B = 20,000 resamples and seed 20261268. Cross-fitting, gate and envelope are recomputed in every replicate.
- MDE = 2.80·s_D/√n.
- Holm correction across the two families for P1.
- Everything is exploratory at pilot tier, because the variance-only calibration gate is ancillary but not formally accounted for.

## Metrics
- **Primary (P1, Euler):** ΔA16 in accuracy points and ΔK16 in thousands of generated tokens, with separate intervals. MathConstruct P1 is reported with Holm correction.
- **Secondary:**
  - termination-cause table by 2k bin for first attempts;
  - q(t), precision given submission, by bin;
  - β_W and β_P, and the within and composition terms;
  - C-0146 minus capped ONE, and minus RESTART-T;
  - frontier gap g and the matched-accuracy token gap;
  - C-0118 full-minus-legacy correction.
- **Every arm:** accuracy, mean generated tokens, U = 100·acc − 0.5·ktok, active-parameter tokens (5.1B × generated tokens), prefill and tool tokens reported separately, an accuracy–tokens Pareto plot with all baselines, and finish-reason, truncation and error counts.
- **Grading audit (rule 14):** Claude audits 30 rows per family where CF-RESTART and RESTART-T disagree in correctness, plus 10 accepted rows, for gold, grader and specification defects. Any unresolved defect blocks attribution.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change (proposed at A, reviewer-endorsed only) | Next stage |
|---|---|---|---|
| Stage 0 KA or accounting fails, or projected cost > 14 GPU-h | Infeasible as designed | None | P (instrument repair) |
| Calibration P1 token MDE > 1.5k in a family | Underpowered | None; that family stops | P (redesign) |
| ΔA16 > 0 and ΔK16 < 0 resolved, audit clean | Late answers are worse than restarts; the cutoff wins on both axes | C-0144 → supported candidate; C-0145 → refuted | D: confirm-tier CF-RESTART on new seeds |
| Both intervals inside the C-0145 bands and the termination share is > 50% | The cutoff is irrelevant; failures stop early | C-0145 → supported; C-0144 → refuted; C-0146 → park | P: new mechanism for the C-0100 gap |
| ΔK16 < 0 resolved and ΔA16 imprecise or ≈ 0 | The cutoff buys tokens only | None on C-0144; C-0145 → refuted on tokens | D: confirm on the token frontier |
| β_W upper bound < 0 | Within-problem decline | C-0113 → supported (hazard only); C-0114 → refuted | — |
| β_W inside ±0.20 and β_P < 0 | Heterogeneity is enough | C-0114 → supported as compatible only; C-0113 → refuted | — |
| β_W interval wide | Imprecise | None | — |
| g lower bound > 0 | Candidate above the frontier at pilot tier | None (C-0117 needs confirm tier) | D: confirm run |
| g upper bound ≤ 0 | Mixtures explain the gain | C-0117 → supported; C-0146 → park | P |
| The C-0118 correction flips or removes the gap | Artefact | C-0118 → supported | P |

Infeasible, falsified and imprecise outcomes are reported as separate categories (rule 15).

## Budget
- **Planned:** about 28M generated tokens (Euler 10.7M, MathConstruct 8.8M, PHP hint rounds about 8.7M). Planning estimate: 8–12 GPU-hours on gpu-server with 4 lanes.
- **Hard ceilings:** 14 GPU-hours and 6 wall-clock hours, including Stage 0 and calibration. On reaching either ceiling: stop, save partial artifacts, release the GPUs, and clean up temporary files and GPU memory (written into the job script).
- **Stage 0:** under 1 GPU-hour. **Calibration:** about 2.5 GPU-hours.

## Pseudocode
```text
freeze manifest: problem order (sha256 'T05-68|id'), seeds 41-46, runner diff, grader + normaliser revisions, PHP code path
verify seeds unused in results/; run KA1-KA4 on synthetic/mock data; abort on failure
Stage 0: 10 Euler + 5 MathConstruct single attempts with full logging; KA5 accounting; direct 8k-capped rerun of the 10 Euler (descriptive)
   project GPU-h from measured throughput; abort if > 14
Codex pre-flight on Stage-0 artifacts
for fam in [euler, mathconstruct]:
    generate 6 attempts for the first 40 problems (calibration)
    compute s_D for dA16, dK16, U; project MDE at full n
    if token MDE > 1.5k: stop fam (underpowered); continue
    if accuracy MDE > 2.0: mark P1-accuracy untested for fam
    generate the remaining problems x 6 seeds
    generate PHP hint rounds on attempts j=1,2
replay all arms on 2k-grid boundaries; per-problem averages over ordered tuples
bootstrap (B=20000, problem clusters): P1, C-0146 contrasts, g (envelope, gates, tau* re-fit per replicate), hazard slopes, decomposition, C-0118 correction
grading audit (30 disagreements + 10 accepted per family)
report accuracy, tokens, U, active-param tokens, Pareto plot, termination tables
release GPUs; clean temporary files
```
~~~

~~~brief
**What changed.** The Part A restart question now has one locked-in, executable experiment design. Earlier rounds were rejected without one.

**Question.** On Euler and MathConstruct, with gpt-oss-120b and no answer-time check, the question is whether giving up on a first attempt that has passed 16,000 tokens and starting over gives better accuracy and fewer tokens than letting it run to the 38,000-token cap. A second question is whether the chance of submitting really falls during an attempt, or only appears to fall when problems are pooled.

**Result.** The design generates six fresh, fully logged attempts per problem. Each attempt is produced in 2,000-token pieces, so any stopping point on that grid can be replayed exactly. From the same attempts it builds the restart policies and the measured baselines: one attempt, a capped single attempt, the existing restart rule, agreement-stopping (ASC-2), short-1@2, GATE-SHORT, the provenance-gated second attempt (PROV2) and confidence-based early stopping (DeepConf). Progressive-Hint Prompting (PHP) is generated separately. It costs about 28 million tokens and at most 14 GPU-hours.

**Why we think so.** The policy formulas and the replay argument are reasoning checked against the runner code. Effect sizes are speculation. The only earlier numbers come from an unaudited run.

**What would prove it wrong.** For the "late answers are worse" idea: a restart at 16,000 tokens that is no more accurate than at 38,000. For "the cutoff doesn't matter": accuracy or token differences outside half a point or 1,000 tokens.

**Disagreements.** None yet. The reviewer has not seen this design.

**Next.** Queue the pilot. A dry run under 1 GPU-hour and a power check on 40 problems per family come first.
~~~

## Vote

This stage's output is one queued experiment for this thread. The engine pauses idea work while it waits, and nothing else in T05 is worth designing until P1 is known: if the cutoff is irrelevant (C-0145), every successor variant goes. So the next stage is A, once results arrive. Priority stays high, because P1 can kill or keep C-0144, C-0145 and C-0146 together. I escalate, non-blocking, because the reviewer has twice asked for dry-run artifacts before queueing, and this text-only stage can only make the dry run Stage 0 of the experiment.

```vote
next: A
focus: [C-0144, C-0145, C-0113, C-0114, C-0117, C-0146, C-0118]
reason: "Run the fresh chunked restart bank (six logged attempts per problem on Euler and MathConstruct, at most 14 GPU-hours) and analyse whether restarting at 16,000 tokens beats the 38,000-token cap, and whether the submission hazard falls within problems."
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
escalate_reason: "The reviewer requires dry-run artifacts before queue admission, but the design stage can only write text; this prereg makes the dry run a gated Stage 0 inside the experiment (under 1 GPU-hour, hard stop on failure). Please confirm this satisfies the dry-run-before-review rule, as thread T07 also asked."
review_request: true
```