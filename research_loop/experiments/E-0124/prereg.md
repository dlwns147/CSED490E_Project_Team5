# Preregistration — PFORCE: forced proof at 16k from stored prefixes (kill-or-size screen) plus medium-effort diagnostic (E-NEW-A; id assigned by the queue)

- Type: poc (pilot tier; changes no claim status; kill-or-size screen, not an effect test)
- Part: P, standard no-check setting. The policy uses only generation-side signals (the thinking boundary and a token count). The judge is an offline measurement, never charged to a policy and never used to choose among attempts.
- Target claims: C-0139 (forced proof at 16k), C-0140 (medium effort), C-0110 and C-0111 (grading and accounting artifacts, length-dependent grader error), C-0185 (variance components), C-0200 and C-0208 (code recomputation)
- Code change: small (E-0114's `pscreen.py` is copied: the high-effort bank phase is removed and replaced by reading the stored bank; the feasibility stop, cancellation, deadline and parser are repaired; a forced-fork phase and a medium phase are re-enabled)
- Depends on: none
- Inputs:
  - `host/rloop/experiments/E-0114/results/bank.jsonl` (180 rows, 59 MB: 125 issued attempts with full token-id lists; checked to exist this stage).
  - `host/rloop/experiments/E-0114/results/judge.jsonl` (the 73 stored judge readings; `final_tail` is the text re-parsed by the repaired parser).
  - `host/rloop/experiments/E-0114/results/manifest.json`, `sanity_set.json`, `heldout_pool.json` (exist).
  - `nlp_data/proof/opc/sel_items.json` and `nlp/host/proof/opc_sel.py` (the strict judge prompt base; exist).
  - A gpt-oss-120b vLLM server with `--max-model-len 65536`, started as in `host/rloop/experiments/E-0114/code/e0114_lane.sh` from `/SSD/huggingface/openai/gpt-oss-120b`. This path is used by E-0114's lane and by `poc/start_server.sh`. I cannot see `/SSD` from this host. A missing checkpoint makes the run infeasible, not falsified.
- Start from: `host/rloop/experiments/E-0114/code/pscreen.py` (functions `prep`, `restart_perm`, `force16_att`, `split_half_pairs`, `vc_bound`, `fork`, `judge_one`, `strict`; copy it into this experiment's `code/pforce.py`) and `e0114_lane.sh`. Changes: (a) the bank phase becomes a read of the stored bank, with rounds 0–3 only so the 120 attempts are balanced; (b) `projection` raises and exits with an INFEASIBLE file before any non-dry request when the projected total exceeds the budget; (c) all generation uses streamed requests so that a cancelled request still records its tokens; (d) the budget timer starts at job start and includes image load, server start-up and the dry run; (e) the score parser accepts `Score`, `SCORE`, bold, thin spaces, `(0-7)` and `7 / 7`; (f) `metrics.json` is always written with every predicted key (null plus a reason if its phase did not run).
- One-item command: `python host/rloop/experiments/E-NEW-A/code/pforce.py one --bank host/rloop/experiments/E-0114/results/bank.jsonl --pid RMM_Extralist_2023_6 --j 0 --out /tmp/one.json` (new subcommand `one`: needs a running server; builds the 16k fork for one stored truncated attempt, generates, and judges it).
- Expected fields: `pid`, `j`, `prefix_len` (16000), `fork_prompt_tokens` (equals the constructed id-list length), `fork_ids`, `fork_tokens`, `finish_reason`, `final_text`, `judge_score`, `judge_verdict`, `v_forced`.
- Question (one sentence): On 30 problems, is the strict-valid rate p_F of a proof forced at 16k generated tokens from the stored thinking prefix near zero, near the 25% of letting the same prefix continue to 48k, or in between, and how many tokens does a medium-effort attempt save against one 48k attempt?

## Machine-readable predictions
The screen is not powered for the plausible effect range of ±8 U (MDE 15–19 U, see Design), so "win" means only "forcing is at least as good as continuing, with no artifact" and "kill" means "forcing is clearly worse". Pilot tier: no claim status changes whatever the labels say. The medium rows have no role on purpose.
```predictions
- claim: C-0139
  role: win
  metric: force16_gain_lb90_U
  group: force16
  vs: one48
  direction: above
  threshold: 0.0
  why: "The one-sided 90 percent lower bound of the paired utility gain of forcing at 16k over continuing to 48k is above zero, so forcing is worth a powered held-out run."
- claim: C-0139
  role: win
  metric: forced_valid_rate
  group: force16
  direction: above
  threshold: 0.15
  why: "Break-even forced validity is about 0.15 (continuation validity of thinking prefixes is about 0.25); below it the 16 ktok saved cannot pay for the lost proofs."
- claim: C-0110
  role: win
  metric: label_or_input_charge_sign_change
  group: force16
  direction: below
  threshold: 0.5
  why: "The sign of the gain must hold under blind-audit labels and with the re-sent 16k prefix charged as input tokens (0 = no sign change, 1 = sign change)."
- claim: C-0139
  role: kill
  metric: force16_gain_ub90_U
  group: force16
  vs: one48
  direction: below
  threshold: 0.0
  why: "The one-sided 90 percent upper bound of the paired gain is below zero: forcing is clearly worse than continuing on this sample (fires with probability about 0.7 at p_F = 0.05 and 0.1 at p_F = 0.15)."
- claim: C-0140
  metric: medium_ktok_ratio_vs_one48
  group: medium
  direction: below
  threshold: 0.65
  why: "Medium effort must cut mean generated tokens per attempt to under 65 percent of one 48k attempt (a saving of at least 12 ktok of 33.8) for a powered run to be worth running."
- claim: C-0140
  metric: medium_valid_rate
  group: medium
  direction: above
  threshold: 0.20
  why: "Below about 0.20 the proof validity of medium effort is too low for its token saving to pay (break-even about 0.275 at a 17 ktok saving)."
- claim: C-0111
  metric: judge_audit_agreement_forced
  group: force16
  direction: above
  threshold: 0.75
  why: "Judge-audit agreement on forced proofs should match the 0.875 balanced accuracy of the instrument check; below 0.75 forced proofs are graded differently and contrasts are evaluation-sensitive."
- claim: C-0185
  metric: heldout_n_req_force16_ub90
  group: force16
  direction: below
  threshold: 560
  why: "The held-out size 1.96*s_D_ub^2 for a 4 U gain fits the 560 frozen problems; above it the powered run is infeasible on this pool."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0139 forcing at 16k beats continuing to 48k | p_F at or above 0.15; gain lower bound above 0 U | p_F near 0 to 0.05 and gain upper bound below 0 U (Part B analogy: forced answers 2.5% correct vs 47% natural) |
| C-0140 medium effort matches the best high-effort policy at fewer tokens | Mean tokens at most 65% of one 48k attempt and valid rate at least 0.20 | Token saving under 12 ktok, or valid rate under 0.10 |
| C-0111 grader errs by length | Judge-audit agreement lower on forced (shorter) proofs than on continued ones | Equal agreement in both strata |
| C-0110 artifact | Gain changes sign under audit labels or input-token charging | Same sign everywhere |
| C-0185 noise | s_D for the forced contrast between 25 and 40 U | s_D below 20 U (power better than assumed) |

## Design
- **Manipulated variable.** (1) Forcing: for every stored attempt (rounds 0–3 only, 120 attempts) whose thinking channel is still open at generated-token index 16,000 (P16, about 95 attempts), the new prompt is the prompt ids, then the first 16,000 generated ids, then the ids of `<|end|><|start|>assistant<|channel|>final<|message|>`, and generation runs for at most 6,000 tokens. (2) Reasoning effort: 2 medium-effort attempts on each of the same 30 problems.
- **Controlled variables.** Same model, harmony prompt, date (2026-12-03), user message (`<problem>\n\nWrite a complete and rigorous proof.`), temperature 1.0, top_p 1.0, 48,000-token cap for medium attempts. Seeds: crc32("pid|200+j") for forks, crc32("pid|10+j") for medium attempts. Attempts already writing the final channel at 16k and attempts that completed earlier are unchanged in the forced arm.
- **Strongest simple baseline (compute-matched).** The continuation arm, which is each stored attempt run to its own natural end or the 48k cap. It is the exact continuation of the same token-id prefix, so the contrast is paired per prefix. The cost-matched fixed-cap frontier is the secondary comparator: ONE@16k and ONE@24k interpolated at the forced policy's mean cost (about 18 ktok).
- **Model / data.** gpt-oss-120b high effort; the 30 frozen bank problems from E-0114's manifest (manifest sha256 9e3a55e9… as frozen). Held-out pool (560) untouched.
- **Cost accounting.** Headline U charges generated tokens: for a forced attempt, 16,000 plus the forced proof tokens; for a continued attempt, its generated tokens. Sensitivity row: charge the re-sent prompt plus 16k-token prefix as input tokens at the generated-token price (worst case without prefix caching). Judge tokens are measurement cost, reported and not charged.
- **Sizing (decision-driven).**
  - **Decision.** Whether a powered held-out fork arm (about 8 to 10 GPU-hours) is worth running.
  - **Smallest effect that would change it.** A p_F at or above 0.15 with a gain lower bound at or above 0 justifies the run. A p_F near 0 kills the arm.
  - **Expected noise.** Per-problem s_D for the forced contrast is about 25–40 U, from validity noise of the continuation arm (about 46 U per attempt, 3.2 prefixes per problem on average). MDE at n = 30 is 2.80·s_D/√30, about 13–20 U, above the plausible ±8 U. The screen is therefore not an effect test.
  - **What it can decide.** p_F has SE of about 0.045 (clustered), so p_F near 0 versus near 0.25 is separable (about 20 U apart). p_F of 0.05 versus 0.15 is not (power about 0.6 and 0.1 for the kill rule at the two values).
  - **If the powered run is needed.** About 95 prefixes × 3.5 gives roughly 330 prefixes (about 100 problems × 4 attempts, 14M tokens, about 7 GPU-hours) for MDE of about 8 U. That run is a separate prereg after this one.
- **Medium diagnostic.** The token ratio is measured with low variance (SD about 14k per attempt, 60 attempts, SE about 2.5k). The frozen comparator set {ONE@48k, ONE@32k} is fixed here before any medium output is graded. The held-out run may choose its own cell on independent problems.
- **Known-answer / sanity tests (a failure makes the run infeasible, not falsified).**
  1. **Replay recomputation (CPU).** Recomputing the RESTART(16k, 2) minus ONE@48k difference in code on rounds 0–3 gives between −17 and −12 U and 23 problems with no completion by 16k (this is C-0200's prediction; above −5 U falsifies C-0200).
  2. **Parser (CPU).** On the 73 stored judgments: 0 null scores remain, and strict-valid completions go from 44 to 45 (EGMO_2021_1 attempt 3). The 5 other previous nulls carry INVALID.
  3. **Planted-effect coverage (CPU).** Synthetic banks with n = 30, planted p_F at 0.0, 0.05, 0.15 and 0.25 and the bank's observed continuation validity: the kill rule fires in at least 0.5 of 300 replications at p_F = 0.05, at most 0.2 at 0.15, and at most 0.05 at 0.25; the win rule fires in at most 0.15 at 0.15 and in at least 0.4 at 0.25. These tolerances follow the analytic values 0.7, 0.1, 0.01 and 0.6.
  4. **Variance components (CPU).** Split-half recovery of σ_b² and σ_w² on a synthetic population is within ±15% at n = 30, m = 4.
  5. **Fork integrity (GPU, dry run).** For 3 stored prefixes: the forked prompt length equals the constructed id-list length, the 65,536 context is asserted, and at least 2 of 3 forks produce non-empty final text. Fewer makes the fork phase infeasible, and the run stops after the medium diagnostic only if its projected cost fits.
  6. **Judge sanity (GPU, before generation).** Strict balanced accuracy at least 0.75 on the 40 labelled proofs of `sanity_set.json`; below it, stop.
  7. **Feasibility stop (CPU).** A test that a projected cost above the ceiling terminates before issuing a request and writes INFEASIBLE.
- **Blind audit (labour, not GPU; Claude).** Reads blind to arm, verdict and length, under the strict rubric: all forced proofs the judge marks VALID or scores 5–6, 10 random other forced proofs, and an equal-size matched sample of continued proofs from the same problems (seed 20261205). Reports judge-audit agreement per arm and per length stratum, labelled "audit label, not ground truth". The contrast is recomputed with audit labels on the audited subset (unaudited proofs keep judge labels; uncertainty is propagated).

## Metrics
- **Primary:** the paired, problem-clustered (2,000 bootstrap draws) gain of the forced policy over the continuation arm in U, with one-sided 90% bounds; p_F with a clustered interval; the decomposition into accuracy points and ktok saved.
- **Secondary:**
  - medium arm: ktok per attempt and its ratio to one 48k attempt, valid rate, ONE@medium utility, and its position against the stored high-effort frontier;
  - the forced-proof terminal table (completed, truncated at 6k, empty, error);
  - judge reading 2 on a seeded half, with agreement;
  - the sensitivity of the gain to the audit labels and to input-token charging;
  - split-half s_D, σ_b², σ_w² and n_req for 4 U;
  - active-parameter tokens (5.1 billion active parameters times charged tokens);
  - wall-clock and GPU-hours, measured.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any CPU test 1–4, 7 fails, or the projection exceeds the ceiling | Infeasible as designed (not falsified) | none | D: repair |
| Judge sanity below 0.75, or fewer than 2 of 3 non-empty fork checks | Instrument or fork phase unfit | none | D: another instrument or fork template |
| All win rows met | Forcing is at least as good as continuing and survives audit and input charging | none (pilot tier) | P/D: powered held-out fork arm sized from s_D (about 7 GPU-hours) |
| Kill row met (forced gain upper bound below 0) | Forcing is clearly worse than continuing on this sample | none; recommend a gate-endorsed note on C-0139 | P: C-0140 held-out or another lever |
| Neither, p_F at or above 0.15 | Imprecise: ran, interval too wide to decide | none | P/D: powered held-out fork arm |
| Neither, p_F below 0.15 | Imprecise, below break-even | none | park the forced family |
| Gain changes sign under audit labels or input charging | Evaluation-sensitive | none | HOLD; sharpen grading target |
| Medium token ratio below 0.65 and valid rate at least 0.20 | A powered held-out medium arm is worth running (about 8 to 10 GPU-hours) | none | P/D: held-out ticket |
| Medium token ratio at least 0.65 | Saving too small to pay for any accuracy loss | note on C-0140 | park medium |
| Medium valid rate below 0.10 | Medium effort collapses on this population | note on C-0140 | park medium |
| n_req above 560 | Undecidable on this pool (not falsified) | none | redesign |

## Budget
- **Max GPU-hours:** 2.0 hard ceiling, measured from job start including image load, server start-up and dry run, logged through the Slurm job. Planned: about 1.3 (start-up 0.15; forks about 0.4M tokens; medium about 1.0M tokens; judging about 0.4M tokens, at the measured about 2M tokens per GPU-hour).
- **Stops.** At 1.6 GPU-h the generator stops issuing and cancels in-flight requests with their tokens recorded. Phases run in priority order: sanity, dry run, forks plus fork judging, medium, medium judging, second readings.
- **Max wall-clock:** 4 h. The audit is labour, not GPU-hours.

## Pseudocode
```
cpu:   load bank rounds 0-3 (120 attempts); re-parse stored judge text with the repaired parser; recompute replay (tests 1-2);
       split-half variance components (test 4); planted-effect coverage (test 3); feasibility-stop test (test 7)
gpu:   start server (65,536 context asserted); sanity on 40 labelled proofs (stop if balanced accuracy < 0.75); dry run (3 forks + context check)
       project total cost; if projected > ceiling: write INFEASIBLE.json and exit (before any non-dry request)
forks: for each stored attempt in P16 (thinking open at 16,000): build prompt ids + first 16,000 ids + closing ids;
       generate <= 6,000 tokens (streamed; deadline cancels and records tokens); judge reading 1 (+ reading 2 on a seeded half)
medium: for j in 0..1: for each problem: generate medium-effort attempt (48k, streamed); judge reading 1 (+ reading 2 on half)
audit: Claude reads blind (forced and continued proofs); merge audit labels
stats: paired clustered bootstrap for force16 - one48 (judge labels, audit labels, input charged); p_F; medium tokens and validity;
       s_D, sigma_b^2, sigma_w^2, n_req; write metrics.json with EVERY predicted key (null + reason if a phase did not run) and verdict
cleanup: kill server, remove temp files on the GPU host
```
