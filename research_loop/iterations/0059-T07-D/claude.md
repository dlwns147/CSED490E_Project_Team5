# Iteration 59, stage D (design), thread T07 — Part P: no-check generation for natural-language proofs

## Summary

Thread T07 owns C-0102. C-0102 asks whether a method that only changes how gpt-oss-120b *generates* hard competition proofs can produce more valid proofs per token. There is no checking or judging at answer time, and validity is graded offline. The three targets are:
- C-0107 (long thinking wastes tokens on proof attempts);
- C-0104 (the generation cap censors valid completions);
- C-0109 (few problems have mixed outcomes, which limits two-attempt reselection).

One fresh, fully logged run can test all three. Each attempt is generated once to a 48k-token cap. Every attempt still thinking at 16k is then forked once: we close its thinking channel and force it to write the proof. This yields:
- a paired, interventional contrast on the same 16k prefix, "continue to 48k" versus "force the proof at 16k";
- exactly coupled 16k/48k caps for the censoring test;
- 8 independent attempts per problem for mixedness.

The forced-proof policy is also the obvious no-check method candidate, which is budget-forced proof writing. Its utility against measured baselines follows from one derived break-even formula. Confidence is high that the design is valid as an instrument. Effect sizes are unknown, so the run is gated on a zero-GPU grader audit, a 10-problem dry run and a computed MDE (minimum detectable effect).

Provenance note: no prereg exists for T07 yet. Iteration 55 (S1) produced two candidate designs but no approved synthesis, and iteration 52's synthesis was recorded `approved: false` [OBS:prev/decision.yaml]. I build on the ledger claim texts and on the iteration-55 candidates, treated as data. I take the paired-fork idea from the Claude candidate. From the Codex candidate I take four requirements: a strict-rubric check, the full failure taxonomy, separate accounting of deployment cost and measurement cost, and "infeasible as designed" as an explicit outcome [OBS:host/rloop/iterations/0055-T07-S1/{claude,codex}.md].

---

## Analysis

### Vocabulary
- **Attempt**: one independent gpt-oss-120b generation in harmony format. It has a thinking ("analysis") channel, then a final proof channel. **T** is the number of generated tokens at natural completion, censored at 48k. **V** is offline-graded proof validity; no proof means V = 0.
- **Alive at 16k**: the attempt is still in its analysis channel at generated token 16,000. **Writing at 16k**: the attempt is already in its final channel at 16k but has not finished. **a** is the alive fraction.
- **CONT48**: the natural continuation of an alive trajectory up to 48k. **FORCE16**: on the same exact 16k token-ID prefix, we append the fixed harmony tokens that end the analysis channel and open the final channel, then generate the proof with a 6k cap.
- **D_cont** (primary): V(CONT48) − V(FORCE16) on the same trajectory, averaged within problem, then across problems with equal problem weight.
- **R_LE**: the between-attempt, within-problem, precision-weighted validity of late finishers (16k < T ≤ 48k) minus early finishers (T ≤ 16k). Weights are m_E·m_L/(m_E+m_L).
- **Q′**: recorded mixedness, mean_i S_i(8−S_i)/56, where S_i is the number of graded-valid attempts out of 8.
- **Y(policy)**: valid submitted proofs per thousand charged generated tokens.
- **U** = 100·accuracy − 0.5·ktok, with every generated token charged, including discarded ones. **Active-parameter tokens** = tokens × 5.13B for gpt-oss-120b or 3.61B for gpt-oss-20b [FACT:arXiv:2508.10925].
- **MDE** ≈ 2.80·s_D/√n, with s_D from a paired, problem-clustered bootstrap.

### Mathematical model (shared by all three targets)

For an alive trajectory on problem i:
- c_i is the probability of completing by 48k.
- p_L,i is the validity of completed continuations.
- κ_i is the validity of a forced proof.

So E[V(CONT48)] = c_i·p_L,i and E[V(FORCE16)] = κ_i [INFER].

Introduce a latent "settle" token S, the point at which the attempt's reasoning already contains the route of its eventual proof. A forced proof is valid only if S ≤ 16k, and then with write-up fidelity φ:

κ_i = φ·P(S ≤ 16k, eventual V = 1 | alive) + (residual valid forced proofs from unsettled prefixes, ≈ 0 by assumption) [SPEC on the residual term].

This gives two derived limits:
- **Waste (C-0107)**: valid alive attempts have mostly settled by 16k and spend the rest re-checking, so P(S ≤ 16k | V=1, alive) ≈ 1 and D_cont ≈ c·p_L·(1−φ). With φ near 1, D_cont ≈ 0 [INFER].
- **Work (new C-0122)**: the route is found after 16k, so κ ≈ 0 and D_cont ≈ c·p_L, the whole late yield [INFER].

The normalised **work fraction** ω = D_cont / E[V(CONT48)] runs from about 1−φ (waste) to 1 (work). It is reported next to D_cont.

**Utility of the FORCE16 policy against ONE@48k.** FORCE16 here means: let every attempt run to 16k; force the proof if it is alive; let a writing attempt continue to 22k total. This is exact on the same trajectories:

ΔU = a·[0.5·(L̄_post − F̄) − 100·D_cont] − (small term from writing attempts truncated at 22k, measured exactly)

- L̄_post: mean post-16k tokens of alive attempts under CONT48, in thousands.
- F̄: mean forced-proof tokens, in thousands.

So FORCE16 beats single-attempt 48k generation on U if and only if **D_cont (in points) < 0.5·(L̄_post − F̄)** [INFER]. For example, 20k saved tokens give a break-even of 10 points. This break-even D* is the **decision-relevant effect** that sets the power gate. It is computed from completion statistics only, before any label is read.

### Target 1 (most promising): C-0107, long thinking wastes tokens

The paired fork is the first interventional test of C-0107. Before the fork, C-0107 could only be read off natural completion times, which is associational. Population membership ("alive at 16k") is observed before the intervention, and both arms are single draws given the same prefix. D_cont is therefore the causal effect of continuing versus forcing for that prefix population, with no post-treatment conditioning [INFER].

Predictions:

| Hypothesis | D_cont | Yield | FORCE16 − ONE@48k on U |
|---|---|---|---|
| C-0107 waste | inside ±8 points | Y(FORCE16) > Y(ONE@48k) | ≈ +0.5·a·(L̄_post − F̄) > 0 |
| C-0122 work | ≥ +15 points | Y(FORCE16) can be lower | negative whenever D_cont > D* |
| C-0121 causal core (degradation) | ≤ −8 points | Y(FORCE16) > Y(ONE@48k) | positive, and accuracy also rises |

The three hypotheses predict different D_cont ranges, so the experiment discriminates.

Graveyard check: no graveyard entry covers thinking caps or forced proofs. G-0011 (NUMHINT) recorded high truncation at 16k for the *Lean* prover Goedel-Prover-V2-8B, and its `revive_if` concerns Lean hints, so it does not apply [OBS:knowledge/graveyard.jsonl].

Closest work:
- Budget forcing (ending or extending thinking) was introduced for final-answer tasks [FACT:arXiv:2501.19393].
- Shorter chains are more often correct within a question on final-answer tasks [FACT:arXiv:2505.17813].

Neither grades the validity of full natural-language proofs. Whether forced proof write-ups lose rigour (low φ) is exactly what is unknown for proofs [INFER].

**Cheapest trivial explanation and its control.** Forced proofs could be graded differently because of their style: shorter, more hedged write-ups. That is the C-0110 artifact for this contrast. Control: blinded adjudication of a probability sample of both arms, plus a second, independent judge on all discordant pairs (see the prereg).

### Target 2: C-0104, pure cap censoring

The same 48k trajectories truncated offline at 16k give exactly coupled caps. A `max_tokens` stop does not alter sampling before the stop, so no continuation instrument is needed. This removes the unresolved "validated continuation instrument" issue from iteration 52. A replay-equivalence test checks it [INFER].

- **C-0104 prediction**: R_LE is inside ±8 points, and the per-problem accuracy gain from 16k to 48k equals ℓ_i·p_E,i.
- **C-0120 prediction** (late finishers less valid): R_LE ≤ −15 points.

The planning illustration (per-proof variance 0.21, no clustering) needs 115–146 late completions for MDE 15 points on R_LE [OBS:knowledge/claims.jsonl C-0120 notes]. If the dry run projects fewer, R_LE is reported as imprecise by design, and only D_cont carries the decision. R_LE is secondary for that reason.

### Target 3: C-0109, few mixed problems

From the same 8 attempts per problem, Q̂′ = mean S(8−S)/56 with a clustered bootstrap.
- **C-0109 prediction**: Q̂′ ≤ 0.04.
- **Falsified** if Q̂′ ≥ 0.08 with a lower bound above 0.04.

At 100 problems the worst-case MDE is about 0.040 [OBS:prev/synthesis.md]. Recorded Q′ includes grader noise: under independent homogeneous errors, E[p′(1−p′)] = Δ²Q + f(1−f) + (g−f)·Δ·E[p]. So a low Q̂′ supports the ceiling, while a high Q̂′ is reported with the sensitivity band from the grader audit's f and g [INFER]. Contamination check, zero GPU: stratify by OPC's `year` field against the model's knowledge cutoff (June 2024 is an unverified recollection; it must be confirmed from the model card before use).

---

## Open questions

- **φ, the fidelity of forced proof write-ups, is unknown.** The cheapest check is the dry run's forced-proof format rate and its adjudicated sample.
- **The alive fraction a at 16k for gpt-oss-120b (high effort) on OPC problems is unknown.** If it is under 25%, the fork moves to 8k. This rule reads completion statistics only.
- **Whether the strict `JUDGE` prompt matches OPC's human labelling standard is open.** The `OPCJ` prompt in the same script uses a lenient "at least 5 of 7" rule [OBS:host/proof/opc_sel.py]. This is settled by gate G0, at zero GPU.
- **Throughput is unknown.** The 10-problem dry run measures it, and the projected cost decides admission.

---

## Ranked shortlist (experiments)

1. **E-new "FORK16"**: a fresh 48k screen with a paired forced-proof fork at 16k (prereg below). It is the only design that tests C-0107 interventionally, tests C-0104 with exact coupling and C-0109 from the same rows, and directly prices a no-check method candidate against measured baselines.
2. **Gate G0, inside FORK16, zero GPU**: an audit of the stored grader verdicts against OPC human labels (C-0111, C-0119). This is a prerequisite under rule 14, not a separate ticket.
3. **Gate G1, inside FORK16, zero GPU**: a planted-mechanism simulation used as the known-answer test. It also settles whether R_LE or length-matched readouts identify anything (the iteration-52 conflicts).

Deferred: prefix forking at multiple positions for C-0105 (lock-in) and C-0106 (constant hazard), until G1 shows separation.

---

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0122","kind":"hypothesis","title":"Thinking past 16k does real proof work","statement":"For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, among attempts still in their thinking channel at 16k generated tokens, letting the same trajectory continue to a 48k cap yields a valid proof at least 15 percentage points more often than closing the thinking channel at 16k and forcing the proof from the identical token prefix, because the route of the eventual valid proof is mostly found after 16k tokens.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2501.19393"}],"parents":["C-0102","C-0107"],"predictions":["In the paired fork experiment, the problem-averaged difference V(continue to 48k) minus V(forced proof at 16k) on the same prefix is at least +15 points with a problem-clustered 95% interval excluding 0, and the work fraction (that difference divided by continued validity) is at least 0.7."],"falsified_by":"With a problem-clustered MDE of at most 15 points (and at most the utility break-even of 0.5 times the mean post-16k tokens saved in thousands), the 95% interval of the paired continue-minus-forced validity difference lies inside plus or minus 8 points; a wider interval is imprecise, not a falsification.","source":"A"}
{"op":"update","id":"C-0107","notes":"Iteration 59 D: tested interventionally by the paired fork at 16k: waste predicts the continue-minus-forced validity difference on the same 16k prefix lies inside plus or minus 8 points and forced-proof yield exceeds 48k yield; the forced-proof policy beats one 48k attempt on U exactly when that difference in points is below 0.5 times (mean post-16k tokens minus mean forced-proof tokens) in thousands, for the alive fraction of attempts."}
{"op":"update","id":"C-0104","notes":"Iteration 59 D: coupled caps are obtained by one 48k generation per attempt truncated offline at 16k, so no continuation instrument is needed; a replay-equivalence check on 20 attempts confirms it. Censoring predicts late-minus-early validity inside plus or minus 8 points and a 16k-to-48k accuracy gain equal to late fraction times early validity per problem; this readout is secondary and reported as imprecise if the dry run projects fewer than about 115 late completions."}
{"op":"update","id":"C-0109","notes":"Iteration 59 D: recorded mixedness mean S(8-S)/56 is read from the same 100-problem by 8-attempt fork screen, with a sensitivity band from the grader audit's false-accept and false-reject rates; problems are stratified by OPC year against the model knowledge cutoff to check the recall-mixture alternative."}
```

```refs-jsonl
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2508.10925","title":"gpt-oss-120b & gpt-oss-20b Model Card"}
```

```matrix-csv
arXiv:2501.19393,"s1: Simple test-time scaling","final-answer math (MATH, AIME24) with a fine-tuned 32B model","answer correctness is checkable; ending thinking early forces an answer","budget forcing: capping or extending thinking controls test-time compute and accuracy","benchmark accuracy curves","not studied for full-proof validity or for gpt-oss harmony channels","we apply forced termination of thinking to natural-language proofs and measure validity on the same prefix (paired)"
```

```concept
flowchart LR
  P[OPC proof problem] --> G[gpt-oss-120b, 8 attempts, one 48k pass]
  G --> E[finished by 16k]
  G --> A[still thinking at 16k]
  A --> C[CONT48: natural continuation]
  A --> F["FORCE16: close thinking, write proof (changed)"]
  E --> J[offline grader, frozen]
  C --> J
  F --> J
  J --> M["D_cont, R_LE, Q', policy accuracy and tokens"]
```

~~~prereg
# Preregistration — FORK16: paired forced-proof fork at 16k on fresh gpt-oss-120b proof attempts

- Type: discriminative (pilot tier; no claim promotion without confirm tier)
- Part: P. Setting: standard no-check (iii). Grading is offline measurement only and is never part of any policy.
- Target claims: C-0107 (primary), C-0122, C-0104, C-0109; secondary readouts C-0120, C-0121, C-0110
- Question (one sentence): For gpt-oss-120b on hard natural-language proofs, does thinking past 16k tokens produce valid proofs that forcing the proof at 16k from the identical prefix would not, and does the forced-proof policy beat single-attempt and first-finished baselines on accuracy and charged tokens?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0107 long thinking is waste | D_cont inside ±8 points; Y(FORCE16) > Y(ONE@48k); ΔU(FORCE16 − ONE@48k) ≈ +0.5·a·(L̄_post − F̄) > 0 | D_cont ≥ +15 points (C-0122) |
| C-0122 thinking past 16k does work | D_cont ≥ +15 points, CI excludes 0; ω ≥ 0.7 | D_cont inside ±8 points |
| C-0121 causal core (more thinking degrades the same prefix) | D_cont ≤ −8 points, CI excludes 0 | D_cont ≥ −8 points |
| C-0104 pure censoring | R_LE inside ±8 points; per-problem gain 16k→48k = ℓ_i·p_E,i (pooled ratio of observed to predicted gain inside [0.8, 1.2]) | R_LE CI excludes 0, or the gain ratio CI excludes 1 |
| C-0120 late finishers less valid | R_LE ≤ −15 points | R_LE inside ±8 points with MDE ≤ 15 |
| C-0109 few mixed problems | Q̂′ ≤ 0.04 | Q̂′ ≥ 0.08 with clustered lower bound > 0.04 |
| C-0110 grading artifact on this contrast | grader-minus-adjudicator accept rate differs by ≥ 10 points between FORCE16 and CONT48 proofs, or D_cont changes sign or decision row under the second judge | difference < 10 points and same decision row under both judges |

Mathematical model: E[V(CONT48)] = c·p_L and E[V(FORCE16)] = κ = φ·P(S ≤ 16k, V=1 | alive), with S the latent settle token and φ the forced write-up fidelity. Waste: D_cont = c·p_L·(1−φ) ≈ 0. Work: D_cont ≈ c·p_L. The utility identity on the same trajectories is ΔU(FORCE16 − ONE@48k) = a·[0.5·(L̄_post − F̄) − 100·D_cont] + w, where w is the exactly measured term for writing-at-16k attempts truncated at 22k. Break-even D* = 0.5·(L̄_post − F̄) points.

## Design
- Manipulated variable: at the 16k fork, continue (CONT48) versus close thinking and force the proof (FORCE16), on the same token-ID prefix. The injected token sequence is fixed in code before the dry run: the harmony end-of-message token, then `<|start|>assistant<|channel|>final<|message|>`. There is no wording search.
- Controlled variables: model checkpoint and tokenizer hash; vLLM version and serving config; reasoning effort high; temperature 1.0, top_p 1.0; the same generation prompt (problem text plus a fixed one-line instruction to write a complete rigorous proof, frozen in the manifest); seeds = hash(problem_id, attempt index); forced-proof cap 6k; grader prompt, model and seed frozen after G0.
- Population: 100 problems drawn with numpy seed 20261203 from OPC problems (`nlp_data/proof/opc/opc.jsonl`) with at least 2 human-labelled proofs. The draw does not condition on labels or on other models' success. PR-SEL S1 problems are excluded, because they were used for judge development. The manifest (problem_id, year, competition) and its sha256 are written before any generation. Results describe this sample of OPC problems only.
- Strongest simple baselines, measured on the same problems and trajectories (compute exact, no tuning):
  - ONE@16k: the first attempt truncated at 16k;
  - ONE@48k: the first attempt to 48k;
  - first-finished-of-k: k = 3 attempts generated in parallel, the first naturally finished one submitted, all tokens up to that point charged on every attempt (short-1@3, the no-check variant of [arXiv:2505.17813]);
  - RESTART: up to three sequential 16k attempts, submit the first that completes, every discarded token charged;
  - FORCE16 policy (the method candidate) as defined above.

  All policies are replayed offline from the logged trajectories, with attempt order fixed by attempt index (label-independent).
- Small-model cost baseline (secondary; runs only if the projected 120b cost leaves ≥ 3 GPU-h under the cap): gpt-oss-20b ONE@16k and ONE@48k, 4 attempts per problem, same prompt, reported on the active-parameter-weighted cost frontier.
- Model / data: gpt-oss-120b on gpu-server via `python -m rloop job` (vLLM, prompts passed as token IDs for forks). The offline grader is gpt-oss-120b at medium effort with the stored strict `JUDGE` prompt of `host/proof/opc_sel.py`, unless G0 replaces it. The second judge on discordant pairs is OPC-R1-8B as in PR-SEL5.
- Seeds: 8 independent attempts per problem (distinct sampling seeds, fresh sessions, not continuations); 1 fork per alive attempt. Inference uses a paired, problem-clustered bootstrap (10,000 resamples of problems; all attempts of a resampled problem kept).
- Fork-point rule (fixed now, reads completion statistics only): if the dry run shows a < 0.25 at 16k, the fork moves to 8k and every "16k" above becomes "8k". This is decided before any grading of dry-run outputs.
- Gates before the main run:
  - **G0 (zero GPU, rule 14 evaluation first).** On stored PR-SEL OPC rows (human labels plus stored gpt-oss-120b first-reading verdicts):
    - (a) check whether the human labels' standard matches the strict JUDGE rubric, on 30 labelled proofs read by Claude, with the rubric mismatch rate reported;
    - (b) false-accept rate by within-problem length tercile (C-0111 criterion);
    - (c) false-accept intraclass correlation (C-0119);
    - (d) overall f and g for the Q′ sensitivity band.

    If |d_f| ≥ 10 points, the second judge reads every FORCE16 and CONT48 proof, not only discordant pairs.
  - **G1 (zero GPU, known-answer).** A planted-mechanism simulation with dry-run-calibrated completion times. Mechanisms: censoring, waste (φ = 1), work (κ = 0), degradation, recall mixture, no effect. It must show the following, or the primary readout is declared non-diagnostic and the run stops at the dry run:
    - D_cont recovers planted values of 0, +15 and −10 points inside its 95% interval at ≥ 93% coverage over 1,000 replications;
    - the no-effect mechanism gives nominal coverage.
  - **G2 (dry run, 10 problems × 8 attempts, excluded from inference).** All logging, forking and grading are exercised. It measures a, L̄_post, F̄, tokens per GPU-hour, and s_D for D_cont (a clustered bootstrap on 10 problems, reported as crude), and then:
    - projects the MDE at n = 100;
    - admits the main run only if projected MDE(D_cont) ≤ min(15, D*) points and projected cost ≤ 14 GPU-h.

    Otherwise, run the largest n with MDE ≤ min(15, D*) that fits the cap. If none exists, record **infeasible as designed** and do not run.
- Known-answer / sanity tests:
  1. **Prefix identity.** For 20 random forks, the 16k prefix token IDs sent to the fork equal the logged IDs byte for byte, and prompt log-probabilities re-scored on the prefix match the logged sampled log-probabilities to within 1e-3. Any mismatch stops the run.
  2. **Replay equivalence.** 20 attempts are regenerated with `max_tokens` = 16k and the same seed. They must reproduce the first 16k tokens exactly. If they do not (batch non-determinism), coupling is reported as "statistically equivalent" and that is stated.
  3. **Forced-proof format.** At least 90% of FORCE16 outputs contain a non-empty final-channel proof that terminates by 6k. Otherwise the force instrument fails, the outcome is infeasible, and the injection is not tuned.
  4. **Planted analysis effect.** On a copy of the dry-run rows, flip labels to plant D_cont = +15 and R_LE = −15. The estimators recover both inside their 95% intervals.
  5. **Accounting.** On synthetic rows with truncated, empty, refused and errored attempts, every policy's denominators and charged tokens equal hand-computed values.

## Metrics
- Primary (diagnostic): D_cont over all alive-at-16k trajectories (V(CONT48) = 0 if unfinished by 48k), equal problem weights over problems with ≥ 1 alive trajectory, with paired problem-clustered 95% CI and computed MDE.
- Secondary:
  - the work fraction ω;
  - R_LE with MDE;
  - the 16k→48k gain ratio (C-0104);
  - Q̂′ with CI and grader-noise sensitivity band;
  - Y for every policy;
  - for every policy and baseline: accuracy, mean charged tokens, mean active-parameter-weighted tokens, U, paired accuracy difference and paired ΔU against ONE@48k and against first-finished-of-k, with Pareto plot;
  - length-adjusted R_LE (descriptive only; C-0121 between-attempt form);
  - per-arm grader-minus-adjudicator accept rate;
  - year stratum (pre/post cutoff).
- Traces logged for every generation: full token IDs, sampled-token logprob and top-5 logprobs, channel boundaries (thinking versus proof token counts), finish reason, truncation flag, request ID, seed, timestamps, retries and errors. Failure kinds: truncated, empty final, refusal, malformed channel, server error. Errored requests are retried once with the same seed; both requests are charged and both are logged.
- Cost accounting: deployment cost per policy (generated tokens only) is reported separately from the measurement bill (grader and adjudication tokens, the second judge and the dry run). Both are recorded completely.
- Adjudication (C-0110 control): Claude, blinded to arm and with arm markers stripped, adjudicates a probability sample of 40 FORCE16 proofs and 40 CONT48 proofs, plus all discordant pairs up to 60. Inclusion probabilities are kept. Claude is not independent ground truth, and results are labelled "grader-recorded validity" with sensitivity bounds.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change (proposed; applied only at A-gate agreement) | Next stage |
|---|---|---|---|
| G0/G1/G2 gate fails, or the force instrument fails | infeasible as designed | none | P: repair the named instrument |
| D_cont inside ±8 and MDE ≤ min(15, D*), and ΔU(FORCE16 − ONE@48k) CI > 0 | thinking past 16k is waste at this cap; the forced-proof policy is a no-check method candidate | C-0107 toward supported (pilot); C-0122 toward refuted | P: propose budget-forced proof generation as a solution, then a confirm-tier PoC against ONE@48k and first-finished-of-k on a fresh problem draw |
| D_cont ≥ +15, CI excludes 0 | thinking after 16k does real proof work; forcing is ruled out as a method at this cap | C-0122 toward supported; C-0107 waste mechanism toward refuted | P: methods shift to allocation across attempts (restart or first-finished) |
| D_cont between +8 and +15, CI excludes 0 | partial work; the method is decided by economics | none; report D_cont versus D* | P: a FORCE policy is viable only if D_cont < D*; otherwise drop it |
| D_cont ≤ −8, CI excludes 0 | extra thinking degrades the same prefix | C-0121 causal core toward supported; C-0107 toward supported | P: as the waste row, with stronger motivation |
| R_LE inside ±8 with MDE ≤ 15 | no late-validity deficit | C-0120 toward refuted only; C-0104 consistent | no effect on C-0105 or C-0107 |
| R_LE ≤ −15, CI excludes 0 | late finishers less valid (associational) | C-0120 toward supported; C-0104 toward refuted | joint reading with D_cont (see Analysis) |
| Q̂′ ≥ 0.08 with lower bound > 0.04 | many mixed problems | C-0109 toward refuted | P: two-attempt reselection remains open |
| Q̂′ ≤ 0.04 | few mixed problems | C-0109 toward supported (recorded only, with sensitivity band) | — |
| Arm-bias check positive (≥ 10 points) or the second judge flips the decision row | the grading artifact drives the contrast | C-0110 toward supported for this contrast; no mechanism claim | P: grader repair before any method claim |
| Any CI wider than its ±MDE band | imprecise | none | A: decide on expansion from measured variance |

## Budget
- Max GPU-hours: 14 total, inside CHARTER's 16 per experiment. Planning (spec, replaced by the G2 measurement):
  - ≤ 800 attempts × ≤ 48k = ≤ 38.4M generated tokens;
  - forks ≤ 800 × 6k = ≤ 4.8M;
  - grading ≈ 1,600 proofs.

  The dry run costs ≤ 1 GPU-h. The gpt-oss-20b baseline runs only from the remainder.
- Max wall-clock: 24 h. GPU memory and temporary files on gpu-server are cleaned in the job wrapper on exit.

## Pseudocode
```
manifest = sample_opc(seed=20261203, n=100, min_labelled=2, exclude=PRSEL_S1); write sha256
G0: stored_audit(prsel_rows) -> rubric_mismatch, d_f, icc_f, f, g ; freeze grader config
for prob in (dry10 then manifest):
  for k in 0..7:
    traj = vllm.generate(prompt_ids(prob), max_tokens=48000, seed=h(prob,k), temp=1.0, effort=high, logprobs=5)
    log(traj.ids, logprobs, channel_bounds, finish, ts, req_id)
    if state_at(traj, 16000) == "analysis":
      prefix = traj.ids[:prompt_len+16000]
      assert prefix == logged prefix
      force = vllm.generate(prefix + FORCE_TOKENS, max_tokens=6000, seed=h(prob,k,'F'))
      log(force)
G1: simulate(mechanisms, params_from(dry10)) -> coverage table; abort if D_cont coverage < 0.93
G2: from dry10: a, Lpost, Fbar, tok_per_gpuh, s_D -> MDE_100, cost_100, D*; admit / shrink n / infeasible
grade all submitted proofs (CONT48 natural, ONE@16k truncation, FORCE16) with frozen grader; second judge per G0 rule
adjudicate blinded sample; compute arm bias
D_cont = mean_i mean_{alive j in i} [V(cont_ij) - V(force_ij)]   ; CI by problem bootstrap
R_LE, gain ratio, Q', Y(policy)
for policy in [ONE16, ONE48, FF3, RESTART3x16, FORCE16, (20b ONE16, ONE48)]:
   replay -> acc, charged_tok, active_param_tok, U ; paired dU vs ONE48 and vs FF3 (problem bootstrap)
apply decision table; write results.json + traces under results/ ; cleanup gpu-server
```
~~~

---

~~~brief
**What changed.** Part P's first proof-generation experiment is now fully designed. Its main test is interventional instead of correlational: on the same 16,000-token prefix, does continuing to think beat forcing the proof right away?
**Question.** For gpt-oss-120b on hard competition proofs, with no checking at answer time, is thinking past 16,000 tokens wasted? If so, does a "force the proof at 16k" generation policy beat plain single attempts on accuracy and tokens?
**Result.** One planned run:
- 100 Open Proof Corpus problems × 8 fresh attempts to 48,000 tokens, with every attempt still thinking at 16,000 forked once into a forced proof.
- The run also tests whether the token cap merely cuts off valid proofs (C-0104) and whether few problems have mixed outcomes (C-0109).
- A derived formula says the forced-proof policy wins on utility exactly when forcing loses fewer validity points than 0.5 × the thousands of tokens it saves.
**Why we think so.** Reasoning only, plus verified papers on forcing answers early for final-answer math. No proof from our model has been graded yet.
**What would prove it wrong.** If continuing beats forcing by 15 points or more on the same prefix, "long thinking is waste" (C-0107) fails and forcing is dead as a method.
**Disagreements.** None at this stage. The single-author design is reviewed at this gate.
**Next.** First, a zero-GPU audit of the grader against human labels and a simulation check that the estimator recovers planted effects. Then a 10-problem dry run, and the full run only if the computed detectable effect is at most 15 points. At most 14 GPU-hours.
~~~

## Vote

This D stage locks one executable pilot that discriminates C-0107 (waste) from C-0122 (thinking does work) and C-0121 (degradation). It covers C-0104 and C-0109 from the same rows, and it prices a no-check method candidate against measured baselines. Once the prereg is queued, this thread's experiment exists, so A is the valid next stage. A will analyse the gates, the dry run and then the results. Idea work pauses while the experiment waits, which is acceptable because nothing else in T07 is worth designing before the first graded proofs exist. Priority stays high: the run gives Part P its first data from our own generator and can kill or open the forced-proof method cheaply.

```vote
next: A
focus: [C-0107, C-0122, C-0104, C-0109]
reason: "Run and then analyse the FORK16 pilot: 100 proof problems x 8 gpt-oss-120b attempts with a forced proof at 16k tokens versus continuing to 48k on the same prefix, testing whether long thinking is waste (C-0107) or does real work (C-0122), whether the cap only cuts off valid proofs (C-0104), and how many problems have mixed outcomes (C-0109)."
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