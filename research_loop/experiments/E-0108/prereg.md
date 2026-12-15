# Preregistration — PSCREEN-DEV: restart-at-cutoff versus one attempt on a fresh 40-problem proof bank

- Type: poc (pilot tier; changes no claim status; calibration pilot, not an effect test)
- Part: P, standard no-check setting. Policies use only generation-side signals (completion, token count). The judge is an offline measurement and is never charged to a policy.
- Target claims: C-0138 (first test), C-0107, C-0142, C-0120 (readouts from the same bank)
- Code change: new (`host/proof/pscreen.py`; replay and statistics in CPU functions with unit tests)
- Depends on: none
- Question (one sentence): On a fresh bank of gpt-oss-120b high-effort proofs, does the restart cell chosen on training folds beat the training-selected fixed cap and the matched-cost frontier of caps under strict full-proof validity, and what are the paired spread s_D and the yield curve that size the held-out confirmation?

## Machine-readable predictions
```predictions
- claim: C-0138
  role: win
  metric: crossfit_U_gain
  group: restart_crossfit
  vs: fixed_cap_crossfit
  direction: above
  threshold: 2.0
  why: "The same training-selected restart cell, evaluated on each test fold, gains at least 2.0 utility units over the training-selected fixed cap, the useful effect fixed before the run."
- claim: C-0138
  role: win
  metric: crossfit_accuracy_points
  group: restart_crossfit
  vs: one_48k
  direction: above
  threshold: -5.0
  why: "Accuracy of that same cell on the test folds is no more than 5 points below one 48k attempt, so the gain is not bought with accuracy."
- claim: C-0138
  role: win
  metric: crossfit_U_gain_vs_matched_frontier
  group: restart_crossfit
  vs: cap_frontier
  direction: above
  threshold: 0.0
  why: "Restart sits above the matched-cost frontier of the measured caps; if its cost lies outside their range this row is HOLD."
- claim: C-0138
  role: kill
  metric: simultaneous_grid_ub90_U_gain
  group: restart_grid
  vs: one_48k
  direction: below
  threshold: 2.0
  why: "The simultaneous 90 percent upper bound over all 10 restart cells is below 2.0 U, so this grid is discontinued on this sampled population (a pilot screening decision, not a claim-status change)."
- claim: C-0142
  metric: argmax_cutoff_of_yield_curve
  group: population
  direction: above
  threshold: 47999
  why: "C-0142 predicts the yield curve Y(b) peaks at 48k; a peak at an earlier cutoff, read from the whole curve with problem-clustered intervals, supports C-0107 instead."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0138 restart at a dev cutoff beats the fixed cap and one 48k attempt | Same-cell test-fold gain ≥ +2.0 U over the training-selected cap, accuracy within 5 points of one 48k, above the matched frontier | Simultaneous upper bound < +2.0 U: grid discontinued on this population; in between: HOLD |
| C-0107 long thinking wastes tokens | Yield curve peaks before 48k | Curve peaks at 48k |
| C-0142 yield highest at 48k | Curve peaks at 48k | Curve peaks earlier |
| C-0120 late proofs less valid | Within-problem validity of proofs finishing 16–48k below those finishing by 16k | Contrast ≥ 0 |
| C-0110 / C-0111 grader or accounting artifact | Primary and audit labels give policy gains of different sign, or the contrast vanishes on audit labels | Same sign on both label sets |

## Design
- **Manipulated variable:** none live beyond fixed arms. Policies are replayed offline from one bank of independent attempts (distributional replay, conditional on C-0167).
- **Controlled variables:** gpt-oss-120b, local checkpoint (hashes logged), vLLM `--max-model-len 65536` asserted at startup; raw harmony prompt with `Reasoning: high`, date frozen to `2026-12-03`, user message `<problem>\n\nWrite a complete and rigorous proof.`; temperature 1.0, top_p 1.0, max_tokens 48,000, seed = crc32("pid|j") mod 2^31. Logged per attempt: token ids, sampled-token logprobs, finish reason, thinking/final boundary and completion flag.
- **Problems:** 40 drawn uniformly (numpy seed 20261203) from OPC problems in S2test, S3 and S4 of `nlp_data/proof/opc/sel_items.json`, with no label read. S1 and S2dev are excluded (used to develop the judge). The untouched remainder is frozen for the held-out test; a CPU step counts it first.
- **Bank:** 6 attempts per problem, issued attempt-major. A budget stop mid-round does not make win or kill decisions (see decision table).
- **Policies replayed (frozen grid, exact expectation over ordered tuples of distinct attempts):**
  - ONE@b for b in {8, 16, 24, 32, 48}k (the fixed-cap rivals).
  - RESTART(b, K) for b in {8, 12, 16, 24, 32}k and K in {2, 3}: each attempt charged min(T_j, b), first attempt completing by b submitted, none completing scores 0.
  - Exploratory, labelled comparator, gates nothing: short-1@k for k in {2, 3}, replayed from the logged thinking boundary. All k prefixes are charged up to the first thinking finish, plus the selected proof's remaining output.
- **Selection and evaluation (same cell throughout):** 2-fold split by problem, repeated 20 times. On each training fold, choose the restart cell and the fixed cap by replayed U. On the test fold, evaluate accuracy, tokens and U of that same chosen restart cell and of the chosen cap. The matched-cost frontier is the linear interpolation of the measured caps at the restart cell's mean cost, and is unavailable (HOLD) outside the cost range of the caps.
- **Cost:** charged tokens are generated tokens (thinking plus final) of every attempt, including discarded ones. Prompt tokens are reported separately. Active-parameter tokens are the 5.1 billion active parameters times charged tokens (value read from the config). Cancellation overrun is assumed zero in replay (stated assumption).
- **Grading target (one definition):** primary label = strict full-proof validity, i.e. judge score 7 of 7 with no substantive gap. The judge is gpt-oss-120b at medium effort with the `OPCJ` prompt from `host/proof/opc_sel.py`, adjusted to output a 0–7 score and a strict verdict; temperature 0.7, max_tokens 16,000. Only an explicit final `\boxed{...}` verdict counts; anything else is UNGRADED and never counts as valid. Two readings per completed proof (reading 1 primary, reading 2 for agreement). The judge sees the final-channel proof only. Secondary, separately named: acceptance at score ≥ 5 of 7 (the OPC convention).
- **Audit:** Claude reads 20 completed proofs finishing by 16k and 20 finishing in 16–48k (random within stratum, seed 20261205, as many as exist), blind to judge verdict, arm and length, under the same strict rubric. Output: judge–audit agreement per stratum, labelled "audit label, not ground truth". The policy contrast is reported under primary labels and under audit-corrected labels. If the advantage changes sign or loses its interval between them, classify it evaluation-sensitive and HOLD. No larger audit is needed for the pilot.
- **Sizing:** independent items are the 40 problems. MDE at n = 40 is 0.44·s_D (2.7, 4.0, 5.3 U for s_D of 6, 9, 12; speculation), above the plausible +2 to +4 U, so no effect claim is made. Held-out size: n_req = (2.80·κ·s_D_ub/2)² with κ in {1, 1.5}; if it exceeds the frozen pool: "underpowered, redesign".
- **Known-answer / sanity tests (a failure makes the run infeasible, not falsified):**
  1. **Accounting (CPU).** Hand-built attempts covering every terminal category, ties, an all-failed problem and an ungraded proof reproduce hand-computed accuracy, cost and U for every policy.
  2. **Closed form (CPU).** A synthetic population with known F, p and m gives replay equal to N·G and N·m within Monte Carlo error.
  3. **Screen coverage (CPU).** On synthetic banks with planted gains of 0 and +4 U for RESTART(16k,2) minus ONE@48k, n = 40, 300 replications: the simultaneous upper bound discontinues the grid at a +0 gain in at least 80% of replications and at a +4 gain in at most 5% (checks that the kill procedure is neither blind nor trigger-happy).
  4. **Judge sanity (GPU, before the bank).** Run the judge on 40 human-labelled OPC proofs (20 correct, 20 incorrect; seed 20261204; outside the 40 manifest problems), report balanced accuracy for the strict and the ≥5-of-7 labels. Require strict balanced accuracy ≥ 0.75; below that, stop with no generation spent. This aggregate check does not show equal bias by length; the stratified audit does.
  5. **Dry run (GPU, ≤ 0.1 GPU-h).** 3 problems × 2 attempts at max_tokens 8,000: token counts and channel boundaries recomputed from the logged ids must equal the logged values; the 65,536 context assertion; observed throughput and judge cost are recorded and the projected cost is computed. If the projection exceeds the 1.7 GPU-h stop, the manifest is cut to a prefix of its seeded order before any grade is seen.

## Metrics
- **Primary:** same-cell test-fold U gain, accuracy and charged ktokens versus the training-selected cap, ONE@48k and the matched frontier; simultaneous grid upper 90% bound (paired, problem-clustered, 1,000 draws, max statistic over the 10 cells); s_D.
- **Secondary:** terminal-category table (COMPLETED, EMPTY_FINAL, NO_FINAL, TRUNCATED at 48k as administrative censoring, ERROR, BUDGET_CENSORED); completion hazards in 4k bins to 16k and 8k above; the whole yield curve Y(b) for b = 8k…48k with intervals; the descriptive endpoint ratio ρ (undefined if a denominator is not positive); thinking tokens versus total completion tokens; within-problem late-minus-early validity (C-0120, an association among observed completions, with eligibility counts); judge reading 1 versus 2 agreement; judge–audit agreement per stratum; ≥5-of-7 acceptance; short-1@k comparator; mixedness E_i[p_i(1−p_i)] with all-right and all-wrong bounds for ungraded proofs; windowed mean log-probability at 8k and 16k against non-completion; wall-clock and GPU-hours.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any required generation or primary grading incomplete (budget stop, ungraded > 5%, error > 2%) | BUDGET-INCOMPLETE or infeasible: overrides every win and kill row; traces kept and used descriptively and for throughput planning | none | D: smaller fresh pilot |
| Any known-answer test fails | Infeasible as designed (not falsified) | none | D: repair and rerun |
| Strict judge balanced accuracy < 0.75 | Grader unfit; no bank generated | none | D: another offline instrument |
| Simultaneous grid upper 90% bound < +2.0 U | Ran and the prediction failed: discontinue this grid on this sampled population | none from the pilot (a reviewer may endorse a status change at the gate) | P: C-0140 / C-0141 / C-0139 |
| Same-cell gain ≥ +2.0 U over the training-selected cap, accuracy ≥ −5 points, above the matched frontier, same sign under audit labels | Pilot beats measured baselines | none (pilot tier) | P/D: confirm-tier ticket with n from s_D_ub, plus a direct 16k arm and medium / 20b arms |
| Gain depends on disputed labels (sign change under audit) | Evaluation-sensitive | none | HOLD; P: sharpen the grading target |
| Matched-frontier comparison unavailable (cost outside cap range) | That criterion is HOLD | none | P |
| Anything else, interval wide | Imprecise: ran, CI too wide to decide | none | P: held-out ticket sized from s_D |
| Yield curve peaks before 48k | Consistent with C-0107, descriptive only | note on C-0107 | none by itself |
| Yield curve peaks at 48k | Consistent with C-0142, descriptive only | note on C-0142 | none by itself |
| Pool of untouched problems < n_req | Underpowered for confirmation | none | P: redesign before any run |

## Budget
- **Cap:** 2.0 GPU-hours (pilot tier), logged through `python -m rloop job`. At 1.7 GPU-h the generator stops issuing requests and cancels in-flight ones; those are BUDGET_CENSORED, and the verdict is BUDGET-INCOMPLETE. At least 0.3 GPU-h remains for judging and shutdown.
- **Planning figures (speculation, replaced by the dry run):** bank about 6.7M tokens (about 28k per attempt), judge about 3.7M tokens, sanity and dry run about 0.9M; roughly 0.7–1.5 GPU-h on one GPU.
- **Hardware:** one gpu-server GPU among 0–7 (TP=1; TP=2 billed at 2 GPUs only if the context does not fit); GPU memory and temp files cleaned on exit.
- **Labour:** Claude's audit reading is labour, not GPU-hours. **Max wall-clock:** 6 h.

## Pseudocode
```
cpu:    count OPC pool (S2test/S3/S4, no labels), draw 40 (seed 20261203), freeze manifest + sha256; unit tests 1-3
gpu:    start one 120b server (max-model-len 65536, assert); dry run (3 x 2 @ 8k, recount ids, throughput);
        cut manifest to a seeded prefix if projected cost > 1.7 GPU-h
judge sanity: 40 human-labelled OPC proofs outside manifest; stop if strict balanced acc < 0.75
bank:   for r in 1..6: for each problem (manifest order): generate attempt r (48k, logprobs);
        stop file / 1.7 GPU-h -> cancel, mark BUDGET_CENSORED
judge:  two strict readings on every COMPLETED proof (explicit verdict only)
audit:  Claude reads 20 early + 20 late completed proofs, blind
replay: exact tuple expectation for ONE@b, RESTART(b,K), short-1@k; 2-fold x 20 same-cell evaluation
stats:  U, accuracy, tokens, active-param tokens; s_D; yield curve; simultaneous grid bound; verdict.json
report: planning table (n_req for kappa 1, 1.5); cleanup gpu-server
```
