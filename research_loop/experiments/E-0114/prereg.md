# Preregistration — PSCREEN-CAL: calibration bank for restart, medium effort and forced proof on 40 frozen proof problems (redesign of E-0108)

- Type: poc (pilot tier; changes no claim status; calibration pilot, not an effect test)
- Part: P, standard no-check setting. Policies use only generation-side signals (completion, token count, thinking boundary). The judge is an offline measurement, never charged to a policy and never used to choose among attempts.
- Target claims: C-0138 (screen of RESTART(16k, 2) plus sizing of its held-out run), C-0140 (medium effort), C-0139 (forced proof at 16k), C-0107 and C-0142 (yield curve), C-0104 and C-0120 (late-versus-early validity), C-0185 (variance components)
- Code change: small (E-0108's `pscreen.py` is kept; new: medium phase, fork phase, split-half variance components, replacement of known-answer test 3, FORCE16 and medium policies in the replay)
- Depends on: none
- Inputs:
  - `nlp_data/proof/opc/sel_items.json` (OPC problems with human labels; exists, checked this stage).
  - `nlp/host/proof/opc_sel.py` (holds the OPCJ judge prompt that the strict judge adapts; exists, checked this stage).
  - A gpt-oss-120b vLLM server with `--max-model-len 65536`, started by the executor from the same checkpoint and lane startup used by E-0107; I could not confirm the checkpoint path from this directory, so a missing checkpoint makes the run infeasible (not falsified).
  - The manifest is rebuilt inside this experiment from `sel_items.json` with numpy seed 20261203. Its sha256 must equal 9e3a55e99b44baf3f7b0eebf3fcc448f137722a92c442e47d483b8e04b3094aa, the hash frozen by E-0108 before any generation or label was read.
- Question (one sentence): On 40 frozen proof problems, how large are the paired spread s_D and its within- and between-problem components for restart, medium-effort and forced-proof contrasts against one 48k attempt, so that a held-out run for the single primary cell RESTART(16k, 2) can be sized (or shown unaffordable), and does that cell already look clearly worse than one 48k attempt?

## Machine-readable predictions
Roles follow the template's "first test needs a win and a kill row". Here "win" means the screen passes and the cell goes to the held-out run with high priority; "kill" means only that this cell is clearly worse than one 48k attempt in this pilot (a screening decision, not C-0138's own falsifier). Pilot tier: no claim status changes whatever the labels say. The feasibility row (n_req) has no role on purpose, to keep infeasible and falsified apart.
```predictions
- claim: C-0138
  role: win
  metric: primary_gain_lb90_U
  group: restart16_2
  vs: one48
  direction: above
  threshold: 0.0
  why: "The one-sided 90 percent lower bound of the paired utility gain of RESTART(16k, 2) over one 48k attempt is above zero, so the cell is worth a held-out run at high priority."
- claim: C-0138
  role: win
  metric: accuracy_points_vs_one48
  group: restart16_2
  vs: one48
  direction: above
  threshold: -5.0
  why: "Accuracy of the primary cell is no more than 5 points below one 48k attempt, so any gain is not bought with accuracy."
- claim: C-0138
  role: win
  metric: gain_vs_matched_frontier_U
  group: restart16_2
  vs: cap_frontier
  direction: above
  threshold: 0.0
  why: "The primary cell sits above the cost-matched linear interpolation of the measured fixed-cap single attempts; if its mean cost lies outside the caps' range, this row is HOLD."
- claim: C-0138
  role: kill
  metric: primary_gain_ub90_U
  group: restart16_2
  vs: one48
  direction: below
  threshold: 0.0
  why: "The one-sided 90 percent upper bound of the paired gain is below zero: this cell is already clearly worse than one 48k attempt on this sample, so no held-out run is spent on it (it fires with probability about 0.9 at a true loss of 5 U at n = 40, s_D 9-12, and about 0.10 at a true gain of 0)."
- claim: C-0185
  metric: heldout_n_req_ub90
  group: restart16_2
  direction: below
  threshold: 560
  why: "The held-out size 1.96*s_D_ub^2 (s_D at m = 3, upper 90 percent bound) fits in the 560 frozen problems; above 560 the restart contrast cannot be decided on this population (infeasible to decide, not falsified)."
- claim: C-0142
  metric: argmax_cutoff_of_yield_curve
  group: population
  direction: above
  threshold: 47999
  why: "C-0142 predicts the valid-yield curve Y(b) peaks at 48k; a peak earlier is consistent with C-0107, read as a descriptive curve with problem-clustered intervals."
- claim: C-0140
  metric: medium_minus_one48_U
  group: medium_one
  vs: one48
  direction: above
  threshold: -2.0
  why: "Descriptive at n = 40 (MDE about 0.44*s_D, probably above 10 U for this contrast): the point estimate and its spread are what size the medium-effort held-out arm."
- claim: C-0139
  metric: force16_minus_one48_U
  group: force16
  vs: one48
  direction: above
  threshold: 0.0
  why: "Descriptive at n = 40: forcing at 16k saves up to 16k+ tokens per slow attempt; the point estimate and the forced-proof validity rate size a held-out fork arm."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0138 restart at a cutoff beats one 48k attempt and the matched cap frontier | Primary-cell gain lower 90% bound above 0 U, accuracy within 5 points of one 48k, above the matched frontier | Upper 90% bound below 0 U (kill, screening only); otherwise HOLD or imprecise and the held-out run is sized |
| C-0107 long thinking wastes tokens | Yield curve Y(b) = E G / E M peaks before 48k | Curve peaks at 48k (C-0142) |
| C-0104 / C-0120 censoring versus late proofs being less valid | Censoring only: within-problem late-minus-early validity near 0; C-0120: below 0 | Direction as stated; the interval is wide at n = 40 and is reported with eligibility counts |
| C-0140 medium effort matches cap policies | Medium-minus-one48 U difference above -2.0 with fewer tokens | Below -2.0; at n = 40 only the spread is decisive for sizing |
| C-0139 forced proof at 16k | FORCE16 gain over one 48k attempt above 0 U with forced-proof validity not far below natural proofs | Forced proofs mostly invalid or incoherent; gain below 0 |
| C-0185 noise is within-problem dominated | sigma_w^2/3 > sigma_b^2 and s_D(m = 3) in 4-15 U, so n_req is at most 560 | Upper bound of s_D above 16.9 U, or sigma_b^2 above sigma_w^2/3 |
| C-0110 / C-0111 grader or accounting artifact | Primary and audit labels give policy gains of different sign, or the contrast vanishes on audit labels | Same sign on both label sets |

## Design
- **Manipulated variable.** The policy applied to a fixed bank, plus two generation arms: reasoning effort (high versus medium) and forced closing at 16k. Policies are replayed offline from one bank of independent attempts (distributional replay, conditional on C-0167 for the restart cells; FORCE16 and the medium arm are exact on stored trajectories).
- **Controlled variables.**
  - gpt-oss-120b, vLLM `--max-model-len 65536` asserted at startup.
  - Raw harmony prompt with `Reasoning: <effort>`, date frozen to 2026-12-03, user message `<problem>\n\nWrite a complete and rigorous proof.`
  - Temperature 1.0, top_p 1.0, max_tokens 48,000.
  - Seeds: crc32("pid|j") mod 2^31 for high-effort attempts j = 0..5; crc32("pid|10+j") for medium attempts j = 0..1; crc32("pid|200+j") for forks.
  - Logged per attempt: token ids, sampled-token logprobs, finish reason, thinking/final boundary, completion category.
- **Problems.** The 40 frozen manifest problems (OPC S2test/S3/S4, drawn before any outcome existed); S1 and S2dev are excluded. The untouched 560 are frozen for the held-out run.
- **Bank phases, in priority order (each later phase starts only if its projected cost fits the 1.7 GPU-h issue limit).**
  1. Judge sanity on 40 human-labelled OPC proofs (20 valid, 20 invalid; seed 20261204; 0 problem overlap with the manifest).
  2. Dry run (3 problems × 2 attempts at max_tokens 8,000; plus 3 forks at a 2k prefix).
  3. **High-effort bank:** 6 attempts per problem at 48k, issued attempt-major. This is the required core.
  4. Judge on the bank's completed proofs.
  5. **Medium arm:** 2 attempts per problem at 48k, then its judging.
  6. **Fork phase:** for each high-effort attempt whose thinking channel is still open after 16,000 generated tokens, build the prompt token ids as prompt ids + the first 16,000 generated ids + the ids of `<|end|><|start|>assistant<|channel|>final<|message|>`, generate at most 6,000 tokens, then judge. A failed dry-run fork check drops only this phase.
- **Policies replayed (frozen).**
  - ONE@b for b in {8, 16, 24, 32, 48}k, from the high-effort bank.
  - RESTART(b, K) for b in {8, 12, 16, 24, 32}k and K in {2, 3}, by exact expectation over ordered tuples of distinct attempts. Each attempt is charged min(T_j, b); the first attempt completing by b is submitted; if none completes, accuracy is 0.
  - FORCE16: for each attempt, if the thinking channel is open at 16k use the fork outcome and cost (16k + forced-proof tokens); otherwise use the unchanged outcome.
  - ONE@medium@b for b in {16, 32, 48}k.
  - Comparator only, gates nothing: short-1@k for k in {2, 3}, with all k prefixes charged up to the first thinking finish.
- **Primary cell and selection.** The single primary cell for the screen is RESTART(16k, 2), fixed here from the cost model in the analysis section and not chosen from any row. All other cells and policies are reported descriptively with no multiplicity claim. The held-out run's cell may be chosen on this bank, since the held-out problems are independent.
- **Cost.** Generated tokens (thinking plus final) of every attempt, including discarded ones; prompt tokens reported separately; active-parameter tokens equal 5.1 billion active parameters times charged tokens. Cancellation overrun is assumed zero in replay (stated assumption). Judge tokens are reported as measurement cost only.
- **Grading target.**
  - Primary label: strict full-proof validity, i.e. judge score 7 of 7 with no substantive gap and an explicit `\boxed{VALID}`; anything else is UNGRADED and never counts as valid.
  - Judge: gpt-oss-120b at medium effort, adapted OPCJ prompt, temperature 0.7, max_tokens 16,000.
  - Reading 1 on every completed or forced proof; reading 2 on a seeded random half of them, stratified by arm, for agreement.
  - Secondary, separately named: acceptance at score ≥ 5 of 7.
- **Audit (labour, not GPU).** Claude reads blind to verdict, arm and length, under the same strict rubric: up to 20 completed proofs finishing by 16k, up to 20 finishing in 16–48k, and 10 forced proofs (random within stratum, seed 20261205). It reports judge–audit agreement per stratum, labelled "audit label, not ground truth", and the policy contrasts under primary labels and under audit-corrected labels. If a contrast changes sign or loses its interval between them, it is classed evaluation-sensitive and HOLD.
- **Sizing (decision-driven).**
  - Decision informed: whether the held-out run for the primary cell is affordable in the 560 frozen problems, and with what n and m; and whether medium and forced-proof arms get held-out arms.
  - Smallest useful effect: +2.0 U. Detectable effect at n = 40: MDE = 2.80·s_D/√40 = 0.443·s_D (2.7, 4.0, 5.3 U for s_D 6, 9, 12; planning guesses, speculation), above +2.0 U, so no effect claim is made.
  - What n = 40 can decide: s_D to about ±11% (1/√(2(n−1))), and large screening losses or gains of about 3–4 U or more.
  - The held-out size is n_req = 1.96·s_D², and s_D² = σ_b² + σ_w²/m_h, with the upper 90% bound used.
  - If n_req exceeds 560, the verdict is "undecidable on this population", not falsified.
- **Known-answer / sanity tests (a failure makes the run infeasible, not falsified).**
  1. **Accounting (CPU, reused from E-0108, passed there).** Hand-built attempts covering every terminal category, ties, an all-failed problem and an ungraded proof reproduce hand-computed accuracy, cost and U for ONE, RESTART and short-1; extended with FORCE16 and ONE@medium hand cases.
  2. **Closed form (CPU, reused, passed there).** A synthetic population with known F, G, M gives replay equal to N·G and N·M within Monte Carlo error.
  3. **Single-cell screen coverage (CPU, replaces the failed E-0108 test 3).** Synthetic banks with n = 40, s_D 9 and 12, 300 replications, planted gains of −5, 0 and +2 U for RESTART(16k, 2) minus one 48k attempt: the one-sided 90% upper-bound kill rule must fire in at least 0.75 of replications at −5, at most 0.20 at 0 and at most 0.05 at +2. These tolerances are looser than the analytic values (0.9, 0.10 and about 0.01) to allow for bootstrap heavy tails.
  4. **Variance-component recovery (CPU).** A synthetic population (per-problem completion times lognormal with per-problem location, validity probability drawn from a Beta distribution independent of completion time) whose true σ_b² and σ_w² are computed from 2,000 problems × 200 attempts. At n = 40, m = 6, the mean over 300 replications of the split-half estimates must lie within ±15% of the truth, and the 90% upper bound of s_D must cover the true s_D in 0.85–0.97 of replications.
  5. **Manifest determinism (CPU).** The rebuilt manifest's sha256 equals 9e3a55e9… (above).
  6. **Judge sanity (GPU, before the bank).** Strict balanced accuracy ≥ 0.75 on the 40 labelled proofs; below that, stop with no generation spent.
  7. **Dry run (GPU, at most 0.1 GPU-h).** Token counts and channel boundaries recomputed from logged ids equal the logged values; the 65,536 context is asserted; the forked prompt's `prompt_tokens` equals the length of the constructed id list; at least 2 of 3 forks produce a non-empty final-channel text. Throughput and judge cost are recorded and the projected total is computed. If it exceeds 1.7 GPU-h, the manifest is cut to a prefix of its seeded order (not below 30 problems) before any grade is seen; below 30 the run is infeasible.

## Metrics
- **Primary:** paired, problem-clustered (1,000 draws) gain of RESTART(16k, 2) over one 48k attempt in U, with its one-sided 90% bounds, accuracy difference in points, and gain over the matched-cost frontier; s_D, σ_b² and σ_w² (split-half) for three contrasts (RESTART(16k, 2)−ONE@48k, ONE@medium−ONE@48k, FORCE16−ONE@48k); n_req = 1.96·s_D_ub² for m_h in {2, 3, 4, 6}.
- **Secondary:**
  - The two-term gain decomposition (cost saved, accuracy lost).
  - Terminal-category table (COMPLETED, EMPTY_FINAL, NO_FINAL, TRUNCATED at 48k as administrative censoring, ERROR, BUDGET_CENSORED).
  - The whole yield curve Y(b) for b = 8k…48k with intervals.
  - Completion hazards in 4k bins.
  - Within-problem late-minus-early validity (C-0120/C-0104) with eligibility counts.
  - Forced-proof validity rate versus natural.
  - Mixedness E_i[p_i(1−p_i)].
  - Judge reading agreement and judge–audit agreement per stratum.
  - ≥5-of-7 acceptance.
  - Active-parameter tokens.
  - Windowed mean logprob at 8k and 16k against non-completion.
  - The full (accuracy, ktok, U) table for every arm and cell, as a Pareto view.
  - Wall-clock and GPU-hours.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any known-answer test 1–5 fails | Infeasible as designed (not falsified) | none | D: repair and rerun |
| Strict judge balanced accuracy < 0.75 | Grader unfit; no bank generated | none | D: another offline instrument |
| High-effort bank incomplete (budget stop, ungraded > 5%, error > 2%) | BUDGET-INCOMPLETE; overrides every row; traces kept for throughput planning | none | D: smaller fresh pilot |
| Medium or fork phase stopped by budget or failed dry-run check | Secondary arm BUDGET-INCOMPLETE; bank-based rows still stand | none | P: queue that arm separately |
| Primary-cell upper 90% bound of gain < 0 U | Ran and the prediction failed in this pilot: this cell is clearly worse than one 48k attempt; screening decision only | none (a reviewer may endorse a note on C-0138 at the gate) | P: C-0140 / C-0139 held-out arms, not restart |
| All win rows met (lower 90% bound > 0, accuracy ≥ −5 points, above the matched frontier) and same sign under audit labels | Cell beats measured baselines in the pilot | none (pilot tier) | P: held-out ticket sized from s_D_ub; add medium and fork arms if their spreads allow |
| Gain depends on disputed labels (sign change under audit) | Evaluation-sensitive | none | HOLD; P: sharpen the grading target |
| Neither win nor kill met, interval wide | Imprecise: ran, CI too wide to decide | none | P: held-out ticket sized from s_D_ub |
| n_req(m_h = 3) > 560 for the primary cell | Undecidable on this population (not falsified) | none | P: redesign (more attempts per problem, larger pool, or Part B offline-trained alternative) |
| Yield curve peaks before 48k | Consistent with C-0107, descriptive only | note on C-0107 | none by itself |
| Yield curve peaks at 48k | Consistent with C-0142, descriptive only | note on C-0142 | none by itself |
| σ_b² above σ_w²/3, or s_D_ub above 16.9 U | C-0185 contradicted: sizing is not limited by within-problem noise | note on C-0185 | P: re-plan sizing from the measured components |

## Budget
- **Max GPU-hours:** 2.0 (pilot tier), logged through `python -m rloop job`. At 1.7 GPU-h the generator stops issuing requests and cancels in-flight ones (those are BUDGET_CENSORED), leaving at least 0.3 GPU-h for judging and shutdown.
- **Planning figures (speculation, replaced by the dry run):**
  - High-effort bank about 6.7M tokens.
  - Medium arm about 1.0M, fork about 0.4M.
  - Judging about 5.7M (reading 1 on all, reading 2 on half).
  - Sanity and dry run about 0.6M.
  - Total about 14M tokens, roughly 1.0–1.9 GPU-h on one GPU.
- **Hardware:** one gpu-server GPU among 0–7 or one Slurm RTXPro6000 (TP = 1; TP = 2 billed at 2 GPUs only if the context does not fit). GPU memory and temp files are cleaned on exit.
- **Max wall-clock:** 6 h. Claude's audit reading is labour, not GPU-hours.

## Pseudocode
```
cpu:    rebuild manifest from sel_items.json (seed 20261203), assert sha256 == 9e3a55e9...; draw sanity set (seed 20261204)
cpu:    known-answer tests 1-5 (accounting, closed form, single-cell coverage, variance-component recovery, manifest hash)
gpu:    start one gpt-oss-120b server (max-model-len 65536, assert); dry run (3x2 @ 8k + 3 forks @ 2k); project cost;
        cut manifest to a seeded prefix (>= 30 problems) if projected > 1.7 GPU-h
sanity: strict judge on 40 labelled proofs; stop if balanced acc < 0.75
bank:   for r in 0..5: for each problem: generate high-effort attempt r (48k, logprobs); stop file / 1.7 GPU-h -> cancel, mark BUDGET_CENSORED
judge:  reading 1 on every completed proof; reading 2 on a seeded half
medium: for j in 0..1: for each problem: generate medium-effort attempt (48k); judge reading 1 (+ reading 2 on half)
fork:   for each high-effort attempt with thinking open at 16,000 tokens: prompt = prompt ids + first 16,000 ids + closing ids;
        generate <= 6,000 tokens; judge reading 1 (+ reading 2 on half)
audit:  Claude reads <= 20 early, <= 20 late, 10 forced proofs, blind
replay: exact tuple expectation for ONE@b, RESTART(b,K), short-1; FORCE16 and ONE@medium from stored outcomes
stats:  primary-cell gain and one-sided 90% bounds; matched-frontier gain; split-half sigma_b, sigma_w, s_D(m); n_req table;
        yield curve; decomposition; late-minus-early; label-set sensitivity; verdict.json
report: planning table for the held-out run; cleanup gpu-server
```
