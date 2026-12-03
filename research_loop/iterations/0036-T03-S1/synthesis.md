# Synthesis for S1 (diagnose), iteration 36, thread T03: confident-shortcut signals on Project Euler

## Summary

This merges two candidate S1 proposals and two blind reviews for thread T03. T03 owns C-0053, the hypothesis that a hidden "confident shortcut" mode makes wrong attempts use fewer tool calls and sound more confident. Both candidates want the same empirical object: a fresh, fully logged set of paired Euler attempts that separates a logging artefact from a real reversal in final-message confidence. They differ on what to run first and on what the results may change in the ledger.

This version fixes every issue the faithfulness checker raised against the previous synthesis. The main fix comes from reading the logger code (`poc/lp_session.py`). Stored Euler rows keep the per-token rounded final-message log-probabilities as a list, and the code fixes where the structural tokens sit in that list. So a content-only confidence proxy can be computed from stored rows once a CPU replay with the real tokenizer confirms those positions. That makes the power gate computable before any generation.

The result is one self-contained, staged pilot preregistration:
- **Stage 0** runs on CPU: logger replay, then a stored-row variance calibration.
- **Stage 1** is a gate computed for each endpoint.
- **Stage 2** is generation, which runs only if the gate passes.

Confidence that the design is executable as written: moderate. Confidence about any hypothesis: none has experimental support.

**Notation** (used throughout):
- Y is validated correctness. N is the tool-call count.
- In a *discordant pair* (two attempts on one problem, exactly one right), W is the wrong member and R is the right member.
- L is the legacy logger statistic, computed exactly as the code does it:
  - the retained final slice is `token_logprobs[j+2:]`, where j is the position of `<|channel|>` followed by `final`;
  - missing values are dropped and the first 64 kept;
  - **each value is rounded to 3 decimals** and L is the mean of the rounded values.
- Q is the unrounded mean log-probability of the content tokens in that same retained slice. T is the whole-trace mean sampled log-probability.
- w(x,y) = 1[x>y] + ½·1[x=y]. The wrong-higher rate is r_X = E[w(X_W, X_R)], averaged within problems first and then across problems. A value above 0.5 means wrong attempts look more confident.
- The more-calls-is-right rate is s_N = E[w(N_R, N_W)].

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **C-0053 is unresolved and must compete with mundane alternatives.** The alternatives are:
   - C-0090: the logger's composition inflates legacy confidence.
   - C-0084: minimum-window confidence penalises longer traces.
   - C-0092: the finish-and-submit filter distorts the call signal.
   - C-0093: traces carry no within-problem information.
   - C-0094: grader or gold-answer errors.

   [OBS:knowledge/claims.jsonl]
2. **The right empirical object is a fresh paired Euler panel with full logging.** Each attempt keeps token identities, aligned per-token log-probabilities, top-K arrays, finish and stop reasons, tool calls and outputs, truncation flags and all request costs. Stored rows lack the token identities needed to compute content-only confidence directly. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [INFER]
3. **The primary endpoint is the paired contrast D = r_L − r_Q.** It is reported together with r_L, r_Q and r_T. A positive D alone cannot establish an artefact-only account. [INFER]
4. **The structural decomposition.** Within the retained slice, L_raw − Q = h(μ_s − Q), where h is the structural-token fraction and μ_s is the mean log-probability of the structural tokens. This is algebra, not an empirical estimate. [INFER]
5. **Baselines.** Both candidates report ONE (keep the first attempt) and CONF-TAIL (the existing tail-confidence selector) as accuracy and mean fully charged thousands of tokens (ktok). Both also report U = 100·acc − 0.5·ktok. [INFER]
6. **Results are diagnostics only.** Nothing here is a method. Everything runs in the standard no-check setting, and gold answers are used only offline. [INFER]

## 2. Divergent (one candidate only; each survived review)

**From A**
- **(A) The logger's exact behaviour, verified in code by both reviewers:**
  - The slice starts at `j+2`, so whether a structural token is included depends on the returned token sequence.
  - Each value is rounded separately, which is a different statistic from rounding the mean.
  - Window confidence uses top-K probabilities over 1,024-token windows with stride 128, which is not the sampled-token probability.

  [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- **(A) An exact CPU replay of the logger** on synthetic responses with planted token identities, separating structural-inclusion effects from rounding effects. Both reviews accept it as a prerequisite. One review says it yields no observation about the model and needs a bounded handoff; it gets one in the preregistration. [INFER]
- **(A) The restricted shortcut-mixture algebra.** With latent state M, N = n − αM + ε_N and Q = q + βM + ε_Q. This gives E[N_W − N_R] = −αd and E[Q_W − Q_R] = βd, where d = P(M=1|Y=0) − P(M=1|Y=1). Mean contrasts identify the **products** αd and βd, not α, β or the mode-overlap bounds. [INFER]
- **(A) ASC-2 keeps its actual stopping rule.** ASC-2 is the project's agreement baseline. It may buy an extra attempt, and two attempts cannot stand in for it. [OBS:knowledge/claims.jsonl]
- **(A) Filtered and unfiltered call rates are different estimands** over different populations. Their difference is not a causal selection effect. [INFER]

**From B**
- **(B) A full prediction table across C-0090, C-0084, C-0092 and C-0093**, so the experiment can discriminate between them. It is kept below with the review repairs. [INFER]
- **(B) A zero-GPU discordance count from stored seeds as the launch gate, with a 2-versus-4 attempt decision.** It is kept, but the gate is now computed for each endpoint, and the gain from four attempts is corrected. The ratio of eligibility rates is 2 − p(1−p) ≤ 2, not 2–3×. [INFER]
- **(B) A grader and gold-answer audit with blinded planted errors** (C-0094). It moves onto the fresh panel's complete outputs, because stored rows lack full outputs. [OBS:process/directives.md]
- **(B) A four-or-more-attempt covariance test of C-0053 against C-0089 and C-0091 on a selected subset.**
  - C-0089: separate call and confidence signals with no shared state.
  - C-0091: problem-dependent route reversal.

  It is **deferred**. One review says it needs independently justified lower bounds on α, β and π_y(1−π_y), and that the first panel's mean contrasts cannot supply them. Selection by stored success rate also restricts its population. [INFER]

## 3. Conflicts

| Conflict | Position A | Position B | Cheapest resolving action and cost |
|---|---|---|---|
| What runs first | CPU replay first; the panel is conditional on precision evidence | The panel first, gated by a stored discordance count | Resolved by design rather than argument: one staged prereg in which replay (CPU, under 1 h) validates the stored-row proxy that makes the panel's gate computable (CPU, under 1 h) |
| Whether near-chance pooled rates license retiring C-0053 | No pilot result moves a claim | Within the margin, C-0093 is supported and C-0053 moves toward the graveyard | Directive 12-03 says pilots never promote claims, so no transition is made. Pooled near-chance rates also do not establish conditional independence, because heterogeneous effects can cancel. Deciding the question needs an identifiable repeated-attempt design with a stated dependence model (at least 4 attempts per problem and a problem random-effects model). No such design is specified yet; it costs about 14 GPU-h as an allocation. |
| Whether the heterogeneity test is wasted unless the null is rejected | Not addressed | Wasted unless the panel rejects C-0093 | Unresolved. The two-attempt panel cannot test it, because each eligible problem gives only one discordant pair, so dispersion is not identified. The resolver is the same repeated-attempt design. |

## 4. Dropped

- **B's illustrative power numbers** (n_disc ≈ 40 problems, s_D ≤ 0.5). They were unsupported, and D lies in [−1, 1]. Replaced by a stored-row calibration.
- **B's "2–3× more discordant problems" with four attempts.** It is algebraically wrong (the ratio is at most 2).
- **B's pilot-driven ledger transitions:**
  - "C-0093 falsified";
  - "C-0090 supported at pilot tier";
  - "C-0053 toward the graveyard".

  These break directive 12-03 and confuse non-rejection with equivalence.
- **B's P2(a) question "is the slice content-only by construction?".** The code answers it: it is not, because the slice starts at `j+2`. The remaining question, which token sits at `j+2`, moves into the replay.
- **B's definition of L as a rounded mean.** It does not reproduce the logger.
- **The previous synthesis's claim that two-attempt per-problem dispersion resolves heterogeneity.** It is not identifiable (checker).
- **The previous decision rule "the structural term accounts for D within its interval".** It compared a log-probability shift with a rate difference. Replaced by a score-level reconstruction.
- **B's C-0084 prediction "≈ 0.5 at equal window counts".** Equal counts do not remove content differences or dependence between overlapping windows. Minimum-window results stay descriptive.
- **Prefix-fork persistence.** It is not runnable (parking lot, B).

## 5. Ranked shortlist

1. **T03-PANEL, one staged pilot.** Stage 0a (replay, CPU) and Stage 0b (stored-row calibration, CPU) lead to Stage 1 (two computed gates), which leads to Stage 2 (fresh panel, at most 16 GPU-h including the timing run). It is the only design that can contradict the artefact-only and no-information accounts on identical trajectories, and every launch input is now computable.
2. **Deferred: the at-least-4-attempt covariance and heterogeneity design** for C-0053, C-0089 and C-0091. It waits for independently justified strength bounds and a dependence model.

---

~~~prereg
# Preregistration — T03-PANEL: legacy versus content-only final-message confidence on Euler (staged pilot)

Tier: PILOT (directive 12-03). Results never promote, refute or retire ledger claims. They report rates, intervals, traces and trade-off numbers only. Part A, standard no-check setting (iii). Gold answers are used only offline. Claude writes all code and labels; Codex pre-flights and audits only.

## Targets
C-0083 (wrong-higher final-message confidence), C-0090 (logger composition), C-0093 (no within-problem information); secondary C-0082 (more calls is right), C-0084 (window length), C-0092 (finish filter), C-0094 (evaluation errors). C-0053 is not identifiable from this design.

## Mathematical model
For an attempt, the retained slice holds values v_1..v_k (k ≤ 64) at positions after j+1. Let S be the set of structural positions and C the content positions, with h = |S|/k.
L = mean(round3(v_t)), L_raw = mean(v_t), Q = mean_{t∈C} v_t, L_raw − Q = h(μ_s − Q).
Four per-attempt scores separate the two transformations:
- S_Q = Q (content, raw);
- S_QR = mean_{t∈C} round3(v_t) (content, rounded: the rounding-only effect);
- S_LR = L_raw (structure included, raw: the structure-only effect);
- S_L = L (both).
For each score X, r_X = problem-averaged E[w(X_W, X_R)]. Exact pair-level decomposition: D = r_L − r_Q = (r_L − r_LR) [rounding given structure] + (r_LR − r_Q) [structure]. Each term is computed by recomputing pair rankings from the individual scores, never by comparing a log-probability shift with a rate.
Predictions:
- artefact-only (C-0090 strong): r_Q inside the margin around 0.5, and r_LR − r_Q > 0;
- genuine reversal (C-0083): r_Q > 0.5;
- no information (C-0093): r_L, r_Q, r_T inside the margin.

## Stage 0a — logger replay (CPU, stop limit 1 h)
Entry: `python -m rloop job -- python3 poc/t03_replay.py` (new file).
- Imports the unmodified `LPSession` from `poc/lp_session.py`, monkeypatches `llm.client.completions.create` with fixtures, and calls `gen()` and `summary()`.
- (i) Uses the gpt-oss-120b harmony tokenizer to tokenize a real final segment `...<|channel|>final<|message|>ANSWER<|return|>`. It records which token is at j+2, and whether a terminal `<|return|>`/`<|end|>` appears in `token_logprobs` when the message has fewer than 64 tokens. vLLM's stop-token inclusion is checked on 5 real completions (CPU tokenizer plus one existing gpu-server vLLM endpoint call each; negligible GPU).
- (ii) Synthetic fixtures. Values are multiples of 0.001, so rounding is the identity. Identical content with h ∈ {0, 1/10, 1/3} must give L_raw − Q = h(μ_s − Q) to 1e-9, and S_LR = S_L.
- (iii) Separate rounding fixtures: raw values that tie only after rounding must show S_QR ties where S_Q does not.
- (iv) Missing-value, 64-boundary, `finish_reason=length` and no-final-channel cases must match the code's order (drop None, then slice to 64).

Output: the structural-position map P (for example "index 0 is `<|message|>`; the last index is `<|return|>` iff k < 64"). Fail: any mismatch leaves Stage 0b infeasible. Repair the map and rerun once; if it still fails, stop (infeasible) and record it.

## Stage 0b — stored-row calibration (CPU, stop limit 1 h)
Manifest (fixed now, before any row is read): `/NAS/SJ/POSTECH/nlp/results/x44/tirdis2_{euler,eulert}_medium_s14_15.jsonl` and `..._s16_17.jsonl`, using the initial attempts A and B only. These are gpt-oss-120b, medium effort, native python tool, LPSession; the same files as `poc/e0052_selector_ceiling.py`. Correctness uses `ma_effort.ans` plus `run_compute.norm` against `run_compute.problems` gold, as in `poc/tir_conf_auroc.py`.
Entry: `python -m rloop job -- python3 poc/t03_calib.py` (new file).
Content proxy: Q̃ = mean of the stored rounded `final_lp` with the positions in P removed. This equals S_QR exactly when P is right. L is computed from the stored list exactly as the code does.
Computed:
- π_disc: the fraction of problems with a discordant A/B pair, averaged over the two blocks.
- n2 = 170·π_disc.
- n4 = the number of problems whose 4 stored attempts (A, B × 2 blocks) are not all equal in correctness. This directly estimates eligibility under four attempts.
- ŝ_D: the SD over eligible problems of D̃_i = w(L_W,L_R) − w(Q̃_W,Q̃_R), averaged within problem over its pairs.
- ŝ_Q: the same for w(Q̃_W,Q̃_R).
- Upper bounds s_D⁺ and s_Q⁺: the 90th percentile of a 2,000-replicate problem-clustered bootstrap of each SD.
Known-answer test: on a planted stored-format panel with r_Q = 0.65 and known h, the script recovers r_Q and D̃ inside their 95% intervals.

## Stage 1 — gates (computed; no generation unless the gates pass)
Material effect, justified independently of the MDE: C-0087 maps a selector's within-pair rate r to a utility gain of 100·π_disc·(r − 0.5). With the project's prespecified δ_U = 2.0 utility units (directive 12-02, C-0033 rule), δ = 2.0/(100·π_disc) in rate units, capped at 0.15.
Both gates must pass for the design used:
- G_D: MDE_D = 2.80·s_D⁺/√n ≤ δ
- G_Q: MDE_Q = 2.80·s_Q⁺/√n ≤ δ

Order:
1. Evaluate both gates with n = n2 (two attempts).
2. If either fails, re-evaluate with n = n4 (four attempts). This uses s⁺ from 0b unchanged, which is conservative: the variance of a mean of dependent pair scores is no larger than the largest single-pair variance.
3. If neither design passes both gates, Stage 2 is NOT RUN. Record "underpowered, not run" with the computed numbers; Stage 0 stands as descriptive output.

Budget gate: a timing run of 10 manifest problems × 1 attempt (counted in the budget) projects the full cost. If the projection plus the timing run exceeds 16 GPU-h, step down from 4 to 2 attempts only if the 2-attempt design passed both gates; otherwise do not run.

## Stage 2 — fresh panel (gpu-server GPUs 0–7 via the rloop job wrapper)
Generation:
- Problems: the 170 Euler problems (`run_compute.problems("euler")` ∪ `("eulert")`), in a fixed order sorted by id.
- Model and effort: gpt-oss-120b, medium effort, the `poc/tir_dispute2.py` initial-attempt prompt, temperature 1.0, top_p 0.95, logprobs K=5, TIR_CTX 64000, T.MAXCALLS unchanged.
- Seeds: attempt a ∈ {0..m−1} uses session seed (40+a)·1000 + h, the same scheme as tir_dispute2 with new blocks 40–43. Each attempt runs in a clean session.
- Logger: a new `poc/lp_session_full.py` (a subclass; `lp_session.py` is untouched) also stores, per completion, token ids, token strings, all sampled log-probabilities, top-K dicts, raw finish and stop reasons, and the retry count, plus the legacy `summary()` unchanged.
- Retries: an HTTP or server error is retried up to 3 times with the same seed, and every retry's tokens are charged. After that the attempt is recorded as `failed_infra` and excluded with a count.
- Structural classification: a token is structural iff its id is in the harmony special-token set (`<|message|>`, `<|return|>`, `<|end|>`, `<|start|>`, `<|channel|>`, `<|call|>`), checked by id, not string.

Analysis (`poc/t03_panel_analysis.py`):
- Eligible problems have at least one discordant pair among finished, submitted attempts. Pair scores are averaged within problem, then across problems.
- Statistics are reported with 2,000-replicate problem-clustered bootstrap intervals.
- Primary endpoints are r_Q and D. They use Bonferroni 97.5% intervals, which is Holm-conservative for 2 endpoints.

Decision rule for each primary endpoint (equivalence margin ±δ from Stage 1):
- the interval excludes 0.5 (r_Q) or 0 (D): "differs";
- the interval lies inside 0.5±δ or 0±δ: "equivalent within margin";
- otherwise: "imprecise".

Inconclusive results falsify nothing.

Secondary, descriptive only, with no conclusions:
- r_T, r_QR, r_LR, the decomposition terms;
- the minimum-window rate split by whether R is longer;
- s_N with the finish-and-submit filter, and s_N over all attempts with non-finishers counted wrong (a different population, reported separately).

Evaluation audit (C-0094), before interpreting any rate:
- Sample: a simple random sample of 30 eligible discordant pairs (seed 36), plus 3 planted label flips that the auditor does not know about.
- Procedure: Claude checks the complete outputs, the extracted answers, the gold answers and the problem statements. Unresolved labels stay unresolved and are reported.
- The audit passes if all 3 planted flips are found.

Baselines on the same attempts: ONE (attempt 0), and CONF-TAIL as implemented in `poc/tir_dispute2.py`. Each is reported as accuracy, mean ktok and U. ASC-2 is reported only if its real stopping rule can be run (one extra attempt is generated and charged with seed block 44); otherwise it is recorded as not comparable.

## Known-answer checks
Stage 0a fixtures; the Stage 0b planted panel; a Stage 2 dry run on 3 problems in which the full logger's recomputed L equals the legacy `summary()` L exactly.

## Outcomes (three kept apart)
- infeasible: Stage 0a mismatch, or logger failure in Stage 2;
- not run: a gate failed;
- imprecise: interval outside both regions;
- descriptive "differs" or "equivalent": pilot results that can trigger a CONFIRM-tier prereg but change no claim status.

## Compute
Stage 0: CPU, under 2 h. Stage 2 plus the timing run: at most 16 GPU-h. The previous figures (about 8 GPU-h for 2 attempts, about 14 for 4) are allocations, not measurements.

```predictions
- id: P1
  endpoint: r_Q
  hypothesis: C-0083
  predicts: "97.5% problem-clustered interval of r_Q lies above 0.5"
  contradicted_by: "interval lies inside 0.5±delta"
- id: P2
  endpoint: D
  hypothesis: C-0090
  predicts: "97.5% interval of D = r_L - r_Q lies above 0 and r_LR - r_Q > 0"
  contradicted_by: "interval of D lies inside 0±delta"
- id: P3
  endpoint: [r_L, r_Q, r_T]
  hypothesis: C-0093
  predicts: "all three intervals inside 0.5±delta"
  contradicted_by: "any primary interval excludes 0.5"
- tier: pilot
  claim_changes: none
```
~~~

```concept
flowchart LR
  P[170 Euler problems] --> G["gpt-oss-120b, 2 or 4 fresh attempts"]
  G --> F["full logger: token ids + logprobs (changed)"]
  F --> S[retained final slice ≤64]
  S --> L["L: structure + per-token rounding"]
  S --> Q["Q: content only, raw (changed)"]
  L --> D["D = r_L − r_Q"]
  Q --> D
  C[stored seeds 14–17] --> K[gate: MDE ≤ δ]
  K --> G
```

```claims-jsonl
{"op":"add","id":"C-0095","kind":"observation","title":"Legacy final-slice logger includes structural positions","statement":"The legacy Euler logger in poc/lp_session.py keeps the sampled log-probabilities starting two tokens after the '<|channel|>' token that precedes 'final' (so the '<|message|>' token can be included), drops missing values, keeps the first 64, and rounds each value to three decimals before storage, while its lowest-group confidence uses negative mean top-5 log-probabilities over 1,024-token windows with stride 128.","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/lp_session.py"}],"parents":["C-0090"],"predictions":[],"falsified_by":"","source":"both"}
{"op":"update","id":"C-0053","notes":"Iteration 36: the T03-PANEL pilot measures mean paired contrasts, which identify only products of the shortcut loadings with the outcome-linked mode imbalance (alpha times d, beta times d), not the loadings alpha and beta or the mode-overlap terms. The covariance falsifier for the latent confident-shortcut hypothesis therefore still requires independently justified lower bounds that this panel cannot supply, and a negative conditional covariance would not uniquely identify a binary shortcut state."}
{"op":"update","id":"C-0090","notes":"Iteration 36: the code confirms that structural inclusion is possible and that rounding is per token. The pilot decomposes the legacy-minus-content ranking-rate contrast into a rounding term and a structure term by recomputing pair rankings from four per-attempt scores, never by comparing a log-probability shift with a rate. Pilot results do not change status."}
{"op":"update","id":"C-0093","notes":"Iteration 36: pooled ranking rates inside an equivalence margin would not establish conditional independence, because problem-dependent effects can cancel. With two attempts per problem, between-problem dispersion is not identifiable, since each eligible problem contributes a single discordant pair."}
{"op":"update","id":"C-0094","notes":"Iteration 36: the evaluation audit moves to the fresh panel's complete outputs (30 random discordant pairs plus 3 blinded planted flips), because stored rows lack full outputs; an interval whose upper bound reaches a threshold shows compatibility, not a material contribution."}
```

~~~brief
**What changed.** The confidence-reversal question now has a power check that can actually be computed before any GPU is used, because the logger's stored per-token values allow a content-only proxy once the token positions are confirmed.
**Question.** On Project Euler, do wrong attempts really sound more confident in their final message, or is that an artefact of how the logger built its statistic?
**Result.** Both models propose one staged pilot, which is not yet queued:
1. A one-hour CPU replay of the logger confirms which stored positions are formatting tokens rather than answer text.
2. The stored paired attempts (seeds 14 to 17) give the variance and the number of usable problems.
3. A minimum detectable effect (the smallest difference the panel would reliably notice) is computed and compared with a material effect. The material effect is the rate change worth 2 utility points.
4. Only if both checks pass is a fresh, fully logged panel of 2 or 4 attempts per problem generated. Its cap is 16 GPU-hours of compute including a timing run, not wall-clock hours.
**Why we think so.** The logger facts are read from the code. Everything else is reasoning only.
**What would prove it wrong.** If wrong answers' content-only confidence is clearly higher than right answers', the artefact story is wrong. An inconclusive result refutes nothing.
**Disagreements.** The models differed on whether near-chance results could retire the shortcut hypothesis. The answer is no: pilots change no claims, and opposite effects can cancel. Whether power suffices is still unknown; step 2 answers it.
**Next.** Steps 1 and 2 (about two CPU-hours), then the gate.
~~~

## Parking lot
- Covariance and route-heterogeneity design with at least 4 attempts, for C-0053, C-0089 and C-0091. It needs strength bounds and a dependence model first.
- A second token-cap arm to test the cap-length dependence in C-0092.