# Synthesis for S1 (Diagnose), iteration 38, thread T03: confident-shortcut signals on Project Euler

## Summary

This merges two candidate S1 proposals and two blind reviews for thread T03. T03 owns C-0053, the hypothesis that a hidden "confident shortcut" mode makes wrong attempts use fewer tool calls and sound more confident in their final answer.

- **Candidate A** proposes a zero-GPU instrument test on CPU fixtures. It asks whether the legacy logger's stored summaries can recover content-only confidence.
- **Candidate B** proposes a fresh, fully logged Euler panel with four attempts per problem. Its first block of problems is an internal pilot that sets the power gate. It adds a prefill-only "answer-swap" probe.

The reviews split. One preferred B: it found A uninformative because the code already settles A's question, and found no fatal flaw in B. The other preferred A and found three fatal flaws in B, all repairable:
- B's covariance discriminator needs unstated residual assumptions.
- B's gate extrapolates from a non-random problem block and uses the wrong discordance probability.
- B's answer-swap contrast is mis-oriented.

The merged result is one staged pilot preregistration, T03-FRESH4. A's fixtures become its logger-validation stage. B's panel carries the repairs both reviews asked for. The covariance and the answer-swap probe are demoted to descriptive endpoints. This version also fixes every issue in `check_feedback.md`:
- selector orientation in the utility identity;
- a common pair population;
- mutually exclusive outcome categories;
- consistent handling of secondary endpoints;
- C-0089's actual definition;
- the brief's wording.

Confidence that the design runs as written: moderate. Whether its power gate passes is unknown. A derived planning calculation below shows the feasible region is narrow. No hypothesis has experimental support.

**Notation** (used throughout):
- **Discordant pair:** two attempts at the same problem where exactly one is right. **W** is the wrong member and **R** the right member. **Y** is validated correctness and **N** is the number of tool calls.
- **Retained slice:** what the legacy logger keeps of the final message. It takes `token_logprobs[j+2:]`, where j is the position of the `<|channel|>` token followed by `final`. It then drops missing values, keeps the first 64 values (k ≤ 64), and rounds each one to 3 decimals in `summary()`. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- **Four per-attempt scores** on the retained slice. Structural positions S are harmony special-token ids; content positions C are all others; h = |S|/k.
  - S_L = L = mean of the rounded values (the legacy statistic);
  - S_LR = L_raw = mean of the raw values;
  - S_QR = mean of the rounded values at content positions;
  - S_Q = Q = mean of the raw values at content positions.
- **T** is the whole-trace mean sampled log-probability (`mean_lp` in the logger).
- **w(a,b)** = 1[a>b] + ½·1[a=b].
- **Wrong-higher rate:** r_X = E[w(X_W, X_R)], averaged over discordant pairs within a problem, then over problems. Above 0.5 means wrong attempts look more confident on score X.
- **D** = r_L − r_Q, the legacy-minus-content contrast.

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **The logger's behaviour.** The logger keeps `token_logprobs[j+2:]`, drops missing values, keeps the first 64 and rounds each value separately in `summary()`. It stores no token identities, so structural tokens such as `<|message|>` can sit inside the retained slice unmarked. Both candidates read this from the code, and both reviewers confirmed it. One reviewer added two precisions. First, rounding happens in `summary()`, not when `final_lp` is retained. Second, token strings are used to find the slice but are not stored. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
2. **Stored summaries cannot generally give content-only confidence.** Content-only endpoints therefore need fresh generation that saves aligned token ids and raw log-probabilities. A makes this the hand-off after its test; B makes it the main design. [INFER]
3. **Neither design can recover C-0053's latent loadings.** Under the shortcut-mixture model, mean paired contrasts identify only the products of each loading with the mode imbalance between wrong and right attempts. [INFER]
4. **Pilot tier, standard no-check setting (iii).** Gold answers are used offline only, and no claim changes status (directive 12-03). [OBS:process/directives.md]

## 2. Divergent (one candidate only; each survived review, with repairs noted)

**From A**
- **(A) The structural-share identity, used as a known-answer check:** L_raw − Q = h·(μ_S − Q), where μ_S is the mean structural log-probability. Both reviewers want it kept as a check on the new logger. [INFER]
- **(A) Fixture coverage for the real `LPSession.gen()`/`summary()` with a mocked client.** The fixtures cover:
  - structural-token inclusion;
  - missing structural versus missing content values;
  - per-token rounding and the 64-value boundary;
  - an absent final channel and `finish_reason="length"`;
  - rejection of inconsistent array lengths.

  [INFER]
- **(A) The complete-summary collision criterion.** A collision means two token-level records with identical complete `summary()` output (all of n, mean_lp, mean_conf, lowest_group_conf, tail_conf and final_lp) but different content-only rankings against a fixed reference. One reviewer notes that a witness must hold the unrounded `mean_lp` and the confidence aggregates fixed, not only `final_lp`. Synthetic fixtures show only what the logger contract allows, not what the deployed server emits. Failing to find a collision proves nothing in general. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [INFER]

**From B**
- **(B) A fresh panel with a fixed four attempts per problem and clean sessions.** Fixing the count removes the iteration-36 population change caused by a two-to-four-attempt fallback. The power gate comes from the panel's own first block, on raw endpoints. [INFER]
- **(B) An exact decomposition of D into a rounding term and a structure term** using the four per-attempt scores: D = (r_L − r_LR) + (r_LR − r_Q). [INFER]
- **(B) A utility-anchored material margin δ through C-0087's relation.** C-0087 is the selection-utility identity. **Repaired** below: the selector orientation is now stated, and the discordance probability is the pair-level one on the common population. [INFER]
- **(B) A within-cell covariance κ of (N, Q) inside problem × correctness cells.** Cells can hold repeated attempts only when there are four attempts. **Repaired:** κ is now descriptive (section 3, conflict 2). [INFER]
- **(B) The answer-swap probe.** It teacher-forces both answers after each trace using prefill only. **Repaired:**
  - an own-minus-other orientation on both traces;
  - per-token normalisation;
  - a valid known-answer check;
  - demotion to descriptive. [INFER]
- **(B) A blinded evaluation audit with planted label flips (C-0094, evaluation errors).** **Restated:** the planted flips test the audit's sensitivity only. They do not bound natural label errors. [INFER]
- **(B) Measured baselines on the same attempts.** Each is reported as accuracy, mean fully charged thousands of tokens (ktok) and U = 100·acc − 0.5·ktok:
  - ONE: keep the first attempt.
  - CONF-TAIL: the existing tail-confidence selector.
  - ASC-2: the agreement baseline with its real stopping rule. It stops when attempts 1 and 2 agree and are non-empty; otherwise it draws attempt 3. That needs at most 3 attempts, so it is computable exactly from the panel. [OBS:~/SJ/POSTECH/nlp/poc/headroom.py]
- **(B) A stop rule based on measured cost.** **Repaired:** the cap is now enforced during generation, not only after block 1. [INFER]

**Repairs added from the reviews** (not in either candidate):
- The pilot block is a seeded random draw of 40 problems, not the first 40 by id.
- A zero-GPU pre-check of feasibility runs before block 1.
- Final-message length is controlled in the descriptive κ.
- Whole-trace confidence r_T is reported.
- The gate is checked on the pilot block's variance only. The effect estimates stay hidden until the gate decision, and block 1 is included in the final analysis.

[OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 3. Conflicts (not resolved by argument)

| # | Conflict | Position(s) | Cheapest resolving action and cost |
|---|---|---|---|
| 1 | Should A's instrument test run first, as a prerequisite? | A and one review: yes, it is a bounded exact test. The other review: no, the code shows the summary map is non-injective, so the outcome is known. Both reviews agree that historical recoverability does not block a fresh panel. | Build the complete-summary collision fixture as Stage 0a(iv) of the merged prereg, at under 1 CPU-hour. Either result is recorded, and neither blocks Stage 1. |
| 2 | Does a negative within-cell covariance κ separate C-0053 (shared mode) from C-0089 (separate signals)? | B: yes, C-0053 predicts κ < 0 and C-0089 predicts κ ≈ 0. One review: the full model gives Cov(N,Q\|Z) = −αβ·Var(M\|Z) − α·Cov(M,ε_Q\|Z) + β·Cov(ε_N,M\|Z) + Cov(ε_N,ε_Q\|Z), where Z = (problem, correctness). The residual terms need assumptions, and a mode that fully determines correctness leaves Var(M\|Z) = 0. Also, C-0093 does not imply κ = 0. The other review: κ < 0 also arises from solution routes (C-0091) that change both call count and final-message length. | First, a CPU simulation (under 1 CPU-hour) can show how large the residual and route terms must be to mask or mimic the −αβ·Var(M\|Z) term. It can show non-identification under specified models, but it cannot say which mechanism generated the real attempts. Second, a non-zero κ at CONFIRM tier would contradict C-0089's explicit zero-covariance statement. It would not by itself establish a shared shortcut mode. No design that identifies M is known yet. Meanwhile κ is descriptive here, and its block-1 detection limit is reported to size a later design. |
| 3 | Will the power gate pass? | B assumes it can. One review estimates it will probably fail (about 35–50 eligible problems; the reviewer's own unmeasured estimate). | Stage 0b pre-check: zero GPU, CPU minutes, using stored correctness on the same model and prompt (seeds 14–17). The planning calculation below makes the risk concrete. |

**Derived planning calculation** [INFER]. Assume attempts are exchangeable within a problem and Q has no ties. Under no effect, the per-problem score for a problem with a 2-right / 2-wrong split is a Mann–Whitney U/4. Its SD is √(5/48) ≈ 0.32. For a 1/3 split the SD is √(5/36) ≈ 0.37, for 1/2 it is ≈ 0.41, and for 1/1 it is 0.50.

The detection gate is 3.08·s/√n ≤ δ, where δ ≤ 0.15 because of the cap. With the most favourable SD of 0.32, it needs about (3.08·0.32/0.15)² ≈ 44 or more eligible problems. That holds only if the common-population pair-discordance probability is at most about 0.133; otherwise δ < 0.15 and even more problems are needed. The equivalence precision target, 2.24·s/√n ≤ δ/2, needs about 91 or more eligible problems even at δ = 0.15.

These are planning values under no effect, not measurements. They are why the prereg continues on the detection gate alone (see the repair note in the prereg).

## 4. Dropped

- **A as a standalone preregistration.** It discriminates none of the thread's hypotheses (A says so itself), and S1 requires each prereg to discriminate. One review called it fatally uninformative; the other saw limited information gain. Its fixtures and collision criterion are kept as Stage 0a.
- **B's statement that "all four" iteration-36 objections came from stored rows.** It is inaccurate: the multiplicity and equivalence-precision objections were separate, and the prereg now handles them directly (R2, against `prev/decision.yaml`).
- **B's inferential use of κ, including "C-0093 predicts κ ≈ 0".** The residual assumptions are missing, there is no κ gate, and C-0093 does not imply zero covariance between calls and confidence. Both reviews.
- **B's pilot block of the first 40 problems by id.** It is not a probability sample, so it cannot project the full panel (R2). It is replaced by a seeded random draw.
- **B's π_disc** (the probability that a four-attempt panel contains a discordant pair) in the utility margin. C-0087 needs the probability that a specified pair is discordant (R2). It is replaced by π_pair on the common population.
- **B's answer-swap contrast and sanity check as written.** Symmetric own-answer commitment produces a positive contrast; summed log-probabilities are confounded by answer length; and editing a suffix cannot change the probabilities of a fixed prefix. Both reviews.
- **B's message to T01** that confidence-based label-free rewards "lack within-problem signal on Euler". Pooled near-chance rates do not establish absence of signal, because effects of opposite sign across problems can cancel (R2).
- **B's undefined "differs / equivalent / ≈ 0".** They are replaced by mutually exclusive categories (R2 and `check_feedback.md`).

## 5. Ranked shortlist

1. **T03-FRESH4, one staged pilot.**
   - Stage 0a: logger validation and collision fixture, CPU.
   - Stage 0b: zero-GPU feasibility pre-check.
   - Stage 1: random 40-problem block plus a computed gate.
   - Stage 2: the remaining 130 problems.
   - Stage 3: answer-swap prefill probe, descriptive.

   At most 16 GPU-h in total. It is the only design that can contradict the artefact-only account (C-0090) and the content-reversal account (C-0083) on identical attempts with raw, aligned content scores.
2. **Deferred:** a κ-powered design with eight or more attempts per problem for C-0053 versus C-0089 and for C-0091 (route-dependent sign). It is sized from T03-FRESH4's block-1 κ variance and needs a stated residual-dependence model first.
3. **Not queued separately:** A's collision test, now folded into Stage 0a.

---

~~~prereg
# Preregistration — T03-FRESH4: content-only versus legacy final-message confidence on a fresh four-attempt Euler panel (staged pilot)

- Type: discriminative (pilot tier, directive 12-03: no claim status changes; results trigger at most a CONFIRM-tier prereg)
- Target claims: C-0083 (wrong member's final message more confident; content part only), C-0090 (logger composition inflates legacy confidence), C-0093 (no within-problem trace information; pooled implication only). Descriptive only: C-0053 (shared shortcut mode), C-0089 (separate call and confidence signals, conditionally uncorrelated), C-0091 (route-dependent call sign), C-0092 (finish filter), C-0094 (evaluation errors).
- Setting: Part A, standard no-check setting (iii). Gold answers are used only offline for labels. Claude writes all code and labels; Codex pre-flights and audits only.
- Question: On fresh gpt-oss-120b Euler attempts, is the wrong member of a discordant pair more confident in its final message once structural tokens and rounding are removed, and how much of the legacy contrast is logger composition?

## Mathematical model
Retained slice values v_1..v_k (k ≤ 64), structural set S (harmony special-token ids: `<|message|>`, `<|return|>`, `<|end|>`, `<|start|>`, `<|channel|>`, `<|call|>`, checked by id), content set C, h = |S|/k.
S_L = mean round3(v_t); S_LR = mean v_t; S_QR = mean_{t∈C} round3(v_t); S_Q = mean_{t∈C} v_t; identity S_LR − S_Q = h(μ_S − S_Q).
Common pair population P: discordant pairs whose BOTH members (i) finished with raw finish reason "stop", (ii) submitted a parsable final answer, (iii) have k ≥ 1 and |C| ≥ 1, so all four scores exist. All primary endpoints and both decomposition terms use exactly P.
Per problem i: w̄_i(X) = mean over pairs in P of w(X_W, X_R); r_X = mean over eligible problems (≥1 pair in P) of w̄_i(X). D = r_L − r_Q = (r_L − r_LR) [rounding given structure] + (r_LR − r_Q) [structure], computed from per-pair rankings, exact.
Utility orientation (C-0087): r_X is the WRONG-higher rate, so the selector "keep the LOWER-confidence member" has within-pair accuracy r_X and gains 100·π_pair·(r_X − 0.5) over a random pair member at equal cost; "keep the HIGHER" gains 100·π_pair·(0.5 − r_X). π_pair = problem-averaged fraction of the 6 attempt pairs per problem that belong to P. The identity is exact for the pair-weighted rate; the primary problem-weighted rate matches it only if r_i is unrelated to π_i, so the pair-weighted rate is reported as a secondary check. Material margin δ = min(0.15, 2.0/(100·π̂_pair)), computed on block 1 and then frozen; δ is a relevance margin against a random pair member at equal cost, not a method's utility. When the cap binds, δ corresponds to 100·π̂_pair·0.15 < 2.0 utility units.
Latent-mode model (descriptive only): N = n_i − αM + ε_N, Q = q_i + βM + ε_Q gives Cov(N,Q|Z) = −αβVar(M|Z) − αCov(M,ε_Q|Z) + βCov(ε_N,M|Z) + Cov(ε_N,ε_Q|Z), Z = (problem, Y). κ is not interpreted as evidence for or against C-0053 in this pilot.

## Hypotheses under test & predictions
Categories for each primary endpoint E ∈ {r_Q (null 0.5), D (null 0)}, using its Bonferroni 97.5% problem-clustered interval [lo, hi] and margin δ — mutually exclusive and exhaustive:
- EQ (practically equivalent): null−δ < lo and hi < null+δ. Sub-flag "nonzero-immaterial" if the interval also excludes the null.
- POS: lo > null and hi ≥ null+δ.
- NEG: hi < null and lo ≤ null−δ.
- IMP (imprecise): any other interval.

| Hypothesis (claim id) | Predicted if true | Contradicted at pilot level by |
|---|---|---|
| C-0083, content part (wrong-higher content confidence) | r_Q POS | r_Q EQ or NEG |
| C-0090, artefact-only version | r_Q EQ and D POS | r_Q POS, or D EQ or NEG |
| C-0090, material legacy contribution | D POS | D EQ or NEG |
| C-0093, pooled implication only | r_Q EQ and D EQ | r_Q or D in POS or NEG |
| C-0053 / C-0089 confidence components (necessary, not sufficient) | r_Q POS | r_Q EQ or NEG |
IMP contradicts nothing. C-0083's whole-trace part, C-0093's full conditional-independence statement (opposite-signed problem effects can cancel in a pooled rate) and C-0089's zero-covariance restriction are NOT tested here.

## Design
- Manipulated variable: none in generation; the scoring instrument (legacy L versus content-only Q, raw versus rounded) is varied on identical attempts.
- Problems and order: the 170 Euler problems (`run_compute.problems("euler")` ∪ `("eulert")`), permuted once with numpy `default_rng(38)` over ids sorted ascending; this order is fixed now. Block 1 = the first 40 problems in this random order; Stage 2 = the remaining 130 in the same order.
- Generation: gpt-oss-120b, medium effort, the `poc/tir_dispute2.py` initial-attempt prompt, temperature 1.0, top_p 0.95, logprobs K=5, TIR_CTX 64000, T.MAXCALLS unchanged. m = 4 attempts per problem, fixed; attempt a ∈ {0,1,2,3} uses session seed (40+a)·1000 + h (h = problem index, the tir_dispute2 scheme), one clean session each. Infra errors are retried up to 3 times with the same seed, every retry charged; then recorded `failed_infra` and counted.
- Logger: new subclass `poc/lp_session_full.py` (`lp_session.py` untouched) storing per completion token ids, token strings, all sampled log-probabilities, top-5 dicts, raw finish and stop reasons, retries, tool calls and outputs, token totals, plus the legacy `summary()` unchanged.
- Controlled: model, prompt, sampling, context cap, server build, gpu-server lane.
- Baselines on the same attempts (accuracy, mean ktok fully charged, U): ONE (attempt 0); CONF-TAIL as implemented in `poc/tir_dispute2.py` on attempts 0 and 1; ASC-2 with its real stopping rule on attempts 0–2 (attempt 2 charged only when drawn).
- Seeds: 4 independent seed blocks (40–43); attempts are fresh sessions, not continuations.
- Trace reading (rule 13): finish reasons, truncation, retry counts, submit status, failure kinds and token totals per attempt and per eligibility outcome.

### Stage 0a — logger validation (CPU, stop limit 1 h; `python -m rloop job -- python3 poc/t03_fresh4_stage0.py`)
Runs the real `LPSession` and the new subclass with a mocked completion client (network disabled):
(i) fixtures for structural inclusion, missing structural versus content values, the 64-value boundary, absent final channel, `finish_reason="length"`, and rejection of inconsistent array lengths;
(ii) identity S_LR − S_Q = h(μ_S − S_Q) to 1e-9 on fixtures with h ∈ {0, 1/10, 1/3};
(iii) the subclass's recomputed S_L equals legacy `summary()["final_lp"]` mean exactly;
(iv) complete-summary collision witness: search (≤ 1 CPU-h) for two fixtures with identical complete `summary()` output and reversed S_Q ranking against a fixed reference; result recorded as found / not found (not found proves nothing generally; synthetic admissibility is not deployed-server behaviour).
Fail of (i)–(iii) → INFEASIBLE, stop. (iv) never blocks.

### Stage 0b — feasibility pre-check (CPU, zero GPU; `poc/t03_fresh4_precheck.py`)
Manifest fixed now: `results/x44/tirdis2_{euler,eulert}_medium_s14_15.jsonl` and `..._s16_17.jsonl` (initial attempts A and B of both blocks: 4 stored attempts per problem, same model and prompt), correctness by `ma_effort.ans` + `run_compute.norm` against gold as in `poc/tir_conf_auroc.py`. Computes n̂_0 = 170 × (fraction of problems whose 4 attempts are not all equal in correctness), π̂_0 = problem-averaged fraction of discordant attempt pairs, δ_0, and the planning SD s_plan = sqrt of the split-weighted mixture of exact no-effect variances (1/1: 1/4; 1/2: 1/6; 1/3: 5/36; 2/2: 5/48). Rule: if 3.08·s_plan/√n̂_0 > δ_0, Stage 1 is NOT RUN ("underpowered at planning values") and recorded. This is optimistic (the eligibility filter only lowers n), so passing it does not guarantee the Stage 1 gate. If the manifest cannot be opened, record that and proceed to Stage 1 (Stage 1 is the binding gate).

### Stage 1 — block 1 and the gate (GPU)
Generate block 1 (40 problems × 4). The gate script computes ONLY nuisance quantities, never r_Q or D: eligible count e_1, π̂_pair, δ, per-problem SDs ŝ_Q of w̄_i(Q) and ŝ_D of w̄_i(L) − w̄_i(Q), their upper bounds s⁺ (80th percentile of a 2,000-replicate problem-clustered bootstrap), n̂ = 170·e_1/40, and measured GPU-h per problem.
- Detection gate (required to continue, rule 11): 3.08·s⁺/√n̂ ≤ δ for BOTH r_Q and D (3.08 = 2.24 + 0.84: two-sided 97.5% for 2 endpoints, 80% power).
- Equivalence precision (computed and reported, not required): 2.24·s⁺/√n̂ ≤ δ/2. If it fails, EQ outcomes are improbable and a non-detection will most likely be IMP; this is declared now. (Repair note: B required both gates; the planning calculation shows the equivalence target needs about 91 or more eligible problems, so requiring it would stop the pilot by construction.)
- Cost gate: projected Stage 1 + Stage 2 GPU-h ≤ 15.
Gate fail → NOT RUN beyond block 1; block 1 reported descriptively as "underpowered, not continued".
Block 1 enters the final analysis; continuation depends only on nuisance parameters, not on effect estimates.

### Stage 2 — remaining 130 problems (GPU, gpu-server GPUs 0–7 via the rloop job wrapper)
Hard cap enforced during the run: the wrapper stops generation when cumulative Stage 1+2 GPU-h reaches 15. Problems run in the fixed random order and are analysed only if all 4 attempts completed, so a budget stop leaves a random subsample (reported with its n), not a selected one.

### Stage 3 — answer-swap prefill probe (GPU ≤ 1 h; descriptive only)
For each pair in P with answers a_W ≠ a_R: for member X's trace t_X, prefix = trace through its own final message up to and including `\boxed{`; ℓ(a|t_X) = mean per-token teacher-forced log-probability of the answer string a (vLLM `prompt_logprobs`). Own-minus-other margin m(t_X) = ℓ(a_X|t_X) − ℓ(a_other|t_X). Contrast Δ = problem-weighted mean of m(t_W) − m(t_R). Symmetric own-answer commitment gives Δ = 0; a wrong-side commitment excess gives Δ > 0. Sensitivity: the subset with equal answer token length, using summed log-probabilities. If the prefix lacks `\boxed{`, the pair is excluded and counted.
Known-answer checks: (a) for each member's own answer, the prefill ℓ(a_X|t_X) reproduces the logged sampled log-probabilities of the same tokens within 0.01 per token on 20 traces, otherwise Stage 3 is INFEASIBLE; (b) on 5 traces whose last tool output prints a value v, ℓ(v|t) exceeds ℓ(v′|t) for 20 random same-length v′ in ≥ 95% of comparisons.

## Known-answer / sanity tests
Stage 0a fixtures (i)–(iii); a synthetic panel in the exact analysis format with planted r_Q = 0.65, planted D = 0.10 and planted within-cell κ = −0.3 must be recovered inside the 97.5% (r_Q, D) and 95% (κ) intervals; a 3-problem dry run where the subclass's recomputed S_L equals legacy `summary()` exactly; Stage 3 checks (a)–(b).
Evaluation audit (C-0094), before any rate is interpreted: Claude audits a simple random sample (seed 38) of 30 pairs in P plus 3 blinded planted label flips, checking complete outputs, extracted and gold answers and statements. Passing (all 3 flips found) shows audit sensitivity to planted flips only. Natural label disagreements found are reported as a count out of 30 with an exact binomial interval. Unresolved labels stay unresolved.

## Metrics
- Primary (inferential, Bonferroni 97.5% problem-clustered bootstrap, 2,000 replicates): r_Q and D on population P.
- Secondary (descriptive only: 95% intervals, NO conclusions, no decision rule uses them): r_L and r_LR on P; the two decomposition terms; pair-weighted r_Q; r_T (whole-trace) on P; r_L on the broader population of pairs where L exists (including pairs lost because |C| = 0), with counts of pairs lost per reason; κ = pooled within-cell covariance of (N, Q) over problem × correctness cells with ≥ 2 eligible attempts, its within-cell correlation, and a length-adjusted version (N and Q demeaned within cell, then residualised on within-cell-demeaned log content-token count); the block-1 detection limit for κ (for sizing a later design); the more-calls-is-right rate with and without the finish-and-submit filter (non-finishers counted wrong; a different population); Stage 3 Δ.
- Baselines: ONE, CONF-TAIL and ASC-2 as (accuracy, mean ktok) points with paired accuracy differences and U.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0a (i)–(iii) fails, or the logger fails in generation | infeasible as designed | none | S1: repair the logger |
| Stage 0b or Stage 1 gate fails | not run (underpowered); not falsified | none | S8 with a recommendation to the PI: park T03 or pay for more attempts or problems |
| r_Q POS | pilot signal of content-level wrong-higher confidence | none | CONFIRM-tier prereg for C-0083's content part; size a κ design for C-0053 versus C-0089 from the block-1 κ variance |
| r_Q EQ and D POS | pattern expected under the artefact-only account | none | S8: recommend considering parking C-0083 at CONFIRM tier; notify the PI |
| r_Q EQ and D EQ | no pooled content or logger effect beyond the margin (cancellation is not excluded) | none | S8: recommend parking T03; tell T01 only that pooled final-message content confidence did not separate right from wrong Euler attempts within the margin |
| r_Q NEG | right attempts more confident at content level | none | S8: C-0083's direction contradicted at pilot level |
| any IMP primary endpoint | imprecise | none | record; falsifies nothing |

## Budget
- Max GPU-hours: 16 in total (Stages 1+2 hard-capped at 15, Stage 3 at 1). An earlier figure of about 14 GPU-h for 4 attempts × 170 problems is an allocation, not a measurement. Stages 0a and 0b: CPU, under 2 h together.
- Max wall-clock: 48 h.

## Pseudocode
```
stage0a(): run fixtures on LPSession + LPSessionFull; assert (i)-(iii); record (iv)
stage0b(): n0, pi0, delta0, s_plan from stored correctness; stop if 3.08*s_plan/sqrt(n0) > delta0
order = default_rng(38).permutation(sorted(euler_ids)); B1 = order[:40]; B2 = order[40:]
gen(B1, attempts=4, seeds=(40+a)*1000+h)            # wrapper enforces 15 GPU-h
nuis = gate_stats(B1)                                # e1, pi_pair, delta, s_plus_Q, s_plus_D, gpu_per_problem; no r_Q/D
if not detection_gate(nuis) or projected_cost(nuis) > 15: report_descriptive(B1); stop
gen(B2, ...); panel = complete_problems(B1 + B2)
audit(panel, n=30, planted=3)
P = common_pairs(panel)                              # stop, submitted, k>=1, |C|>=1 for both members
rQ, D = clustered_boot(P, scores=[S_Q, S_QR, S_LR, S_L], level=0.975)
category = classify(interval, null, nuis.delta)      # EQ / POS / NEG / IMP
secondary = descriptive(P, panel)                    # r_T, r_L broad, decomposition, kappa, calls rates, baselines
stage3_answer_swap(P)                                # if budget remains; known-answer checks first
```

```predictions
- id: P1
  endpoint: r_Q
  hypothesis: C-0083
  predicts: "category POS: 97.5% problem-clustered interval of r_Q has lo > 0.5 and hi >= 0.5+delta, on the common pair population"
  contradicted_by: "category EQ or NEG for r_Q"
- id: P2
  endpoint: D
  hypothesis: C-0090
  predicts: "category POS for D = r_L - r_Q on the common pair population (material legacy contribution); artefact-only version additionally requires r_Q in EQ"
  contradicted_by: "category EQ or NEG for D; for the artefact-only version also r_Q in POS"
- id: P3
  endpoint: [r_Q, D]
  hypothesis: C-0093
  predicts: "both primary endpoints in category EQ (pooled implication only)"
  contradicted_by: "r_Q or D in category POS or NEG"
- tier: pilot
  claim_changes: none
```
~~~

```concept
flowchart LR
  P["170 Euler problems, random order"] --> G["gpt-oss-120b, 4 fresh attempts each"]
  G --> F["full logger: token ids + raw logprobs (changed)"]
  F --> S["retained final slice ≤64"]
  S --> L["L: structure + rounding (legacy)"]
  S --> Q["Q: content only, raw (changed)"]
  L --> D["D = r_L − r_Q"]
  Q --> R["r_Q: wrong-higher rate"]
  B1["block 1: 40 random problems"] --> K["gate: 3.08·s/√n ≤ δ"]
  K --> G
  F --> X["answer-swap prefill probe (descriptive)"]
```

```claims-jsonl
{"op":"update","id":"C-0053","notes":"Iteration 38: with N = n - alpha*M + eps_N and Q = q + beta*M + eps_Q, the covariance of tool calls and content confidence within problem-and-correctness cells equals -alpha*beta*Var(M|cell) plus three residual terms (-alpha*Cov(M,eps_Q), beta*Cov(eps_N,M), Cov(eps_N,eps_Q)), and Var(M|cell) is zero if the mode fully determines correctness, so a negative within-cell covariance neither follows from nor identifies a latent shortcut mode without residual assumptions; the T03-FRESH4 pilot reports that covariance descriptively only."}
{"op":"update","id":"C-0083","notes":"Iteration 38: the T03-FRESH4 pilot tests only the content part of this claim (content-only wrong-higher rate on pairs where all four scores exist, with mutually exclusive equivalent / positive / negative / imprecise categories); the whole-trace contrast in the statement is reported descriptively and is not tested."}
{"op":"update","id":"C-0087","notes":"Iteration 38: orientation made explicit: if r is the rate at which the wrong pair member has higher confidence, keeping the lower-confidence member gains about 100*P(pair discordant)*(r-0.5) over a random member at equal cost and keeping the higher-confidence member gains 100*P(pair discordant)*(0.5-r); the discordance probability must be that of a specified attempt pair in the same population as r, not the probability that a multi-attempt panel contains a discordant pair."}
{"op":"update","id":"C-0089","notes":"Iteration 38: the statement's explicit restriction is zero covariance of tool calls and content confidence within problem-and-correctness cells; a reproducible non-zero covariance would contradict that restriction without by itself establishing a shared latent shortcut state, because solution routes or final-message length can also create residual covariance; the T03-FRESH4 pilot reports the covariance descriptively and does not test the restriction."}
{"op":"update","id":"C-0090","notes":"Iteration 38: the T03-FRESH4 pilot computes the legacy-minus-content contrast and its rounding and structure terms on one common pair population in which all four per-attempt scores exist, reporting the broader legacy rate and the pairs lost when the retained slice has no content tokens separately."}
{"op":"update","id":"C-0093","notes":"Iteration 38: this hypothesis does not imply zero covariance between tool calls and confidence within problem-and-correctness cells, and pooled equivalence of the content-only and legacy-minus-content contrasts would test only its pooled implication, since opposite-signed problem effects can cancel."}
{"op":"update","id":"C-0094","notes":"Iteration 38: in the T03-FRESH4 pilot, detecting all three blinded planted label flips shows the audit's sensitivity to planted flips only; natural label disagreements in 30 random audited pairs are reported as a count with an exact binomial interval and do not bound errors in the rest of the panel."}
```

~~~brief
**What changed.** The confidence question on Project Euler now has a single runnable design: a fresh, fully logged four-attempt panel that checks its own statistical power. Old stored records are no longer needed for that check, and both models' ideas are merged into it.
**Question.** Are wrong Euler attempts more confident in the actual content of their final answer, or does the old logger only make them look that way by mixing in formatting tokens and rounding?
**Result.** One staged pilot, not yet queued:
1. A CPU check of a new logger against the old one.
2. A no-GPU feasibility check from stored correctness data.
3. A random block of 40 problems × 4 attempts, which sets the minimum detectable effect against a margin of about 2 utility points (U = 100 × accuracy − 0.5 × thousands of tokens). The panel continues only if the check passes.
4. The rest of the 170 problems, then a small probe that forces each trace to state both answers.

The pilot uses at most 16 GPU-hours.
**Why we think so.** The logger facts come from reading the code. Everything else is reasoning only; no experiment has tested it yet.
**What would prove it wrong.** Content-only confidence that is clearly no higher for wrong answers would contradict the reversal, at pilot level only. A margin-sized result cannot rule out smaller or cancelling effects, and an imprecise result rules out nothing.
**Disagreements.** One model sees the four-attempt covariance as separating a shared shortcut mode from separate signals. A reviewer showed it needs extra assumptions, so it is descriptive only. The reviews also split on whether the old-logger test is worth running at all; it is folded in as a one-hour CPU step.
**Next.** The CPU steps, then the gate. Whether the gate passes is unknown. Reasoning suggests it passes only if about 44 or more problems have usable right/wrong pairs.
~~~

## Parking lot
- A κ-powered design with eight or more attempts per problem for C-0053 versus C-0089, and C-0091's route-dependent sign. It needs a stated residual-dependence model and is sized from T03-FRESH4's block-1 κ variance.
- The CPU simulation from conflict 2, showing how residual and route terms can mask or mimic the shared-mode covariance term.

Note for other threads: T01 (Part B, label-free RL) should read T03-FRESH4's result only as a pooled statement about final-message content confidence on Euler, not as evidence that confidence-based rewards lack within-problem signal in general.

**Verification note:** I couldn't open the Stage 0b stored-row files (`results/x44/tirdis2_euler*_s14_15/s16_17.jsonl`) from this machine. Their paths come from `poc/e0052_selector_ceiling.py`. The prereg says that if the files can't be opened, the pre-check is recorded as skipped and block 1 becomes the binding gate.