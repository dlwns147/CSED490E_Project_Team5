# S1 — Diagnose, iteration 35 (main thread, Part A, standard no-check setting)

**Summary.** I re-read the focus claims: C-0047 (useful information arrives only after attempt 2 is bought), C-0048 (grading and cost errors inflate the apparent headroom), C-0059 (first attempts that fail as a process are rescued more often), C-0085 (hinted versus fresh second attempts on Euler) and C-0088 (execution confounding explains the hinted contrast). I also re-read the iteration-33 synthesis and the E-0049 withdrawal. The top proposal is one matched, fully logged fresh Euler panel. Every first attempt is shared by a fresh second attempt and a PHP-hinted second attempt, so a single generation run can separate four of the five hypotheses. The second proposal is a cheap audit of the grader and the cost accounting (zero GPU-hours), which rule 14 requires before any gain is attributed. The third is a zero-GPU stratified check of C-0086 (whether shorter-is-right depends on difficulty). I am confident the hypotheses predict different outcomes for proposal 1. I am **not** confident it is powered for the ±2-point equivalence band in C-0088, and I say so below rather than claim it is. No experiment was run and no number below is a new measurement. Every cost or variance figure is labelled as an assumption.

---

## Proposal 1 (top): Matched shared-first-attempt Euler panel, hinted versus fresh, fully logged

**Part A, setting (iii) no check. Target claims:** C-0085, C-0088, C-0059, C-0047 (secondary), with C-0048 validation attached.

### Design
- **Population.** All 170 Project Euler problems, gpt-oss-120b, the S0 TIR solver (`poc/tir_submit.py`), fresh seeds that do not continue stored sessions (rule 16).
- **Per problem:** K = 4 independent first attempts A1. Each A1 gets two second attempts that branch from it:
  - **F (fresh):** a new independent attempt. A1 is not shown.
  - **H (hinted):** the PHP prompt (`poc/php_eul.py`), carrying A1's final answer as the hint.
  - That gives 170 × 4 × 3 = 2,040 attempts.
- **Derived arms, all computed from the same trajectories with frozen rules:** ONE (keep A1), PHP (A1→H), ASC-2 (implemented with its real stopping rule: stop when A1 and F agree, otherwise buy one more fresh attempt), ALWAYS-SHORTER(A1,F), PROV2 and CONF-TAIL.
  - ASC-2's third attempt needs extra generation, but only for pairs that disagree. The cost is set by that disagreement rate, which is not known yet.
- **Logging required (rule 13):**
  - call-level tokens, including failed retries;
  - token log-probabilities;
  - raw finish reasons and truncation flags;
  - **full** tool outputs, with no 300-character prefix (this was the E-0049/T04 defect);
  - failure kind (timeout, truncation, no parsable answer, code error);
  - session lineage.
- **Measurements:**
  1. The accuracy contrast H − F, paired within each shared A1, with the CI from a problem-clustered bootstrap.
  2. Rescue and breakage per arm: r_T = P(final correct | A1 wrong) and b_T = P(final wrong | A1 correct).
  3. For C-0059: q_F − q_N, the rescue rate of fresh second attempts after a documented process failure minus the rate after a submitted wrong answer.
  4. For C-0047: the partition values A_early (cells are the A1 failure kind × A1 tail-confidence tercile) and A_late (that partition refined by F's failure kind and confidence), both for D = 100·S·(Y2 − Y1) − 0.5·K2 with the shorter-attempt selector frozen.
  5. Each arm's (accuracy, mean fully charged ktok) point on a Pareto plot, with U reported as a secondary summary.

### Predicted outcome under each hypothesis

| Hypothesis | H − F accuracy (matched) | Rescue r_H vs r_F | Breakage b_H vs b_F | q_F − q_N | A_early / A_late |
|---|---|---|---|---|---|
| C-0088, pure execution confounding | ≈ 0 (inside the band) | equal | equal | no prediction | no prediction |
| Selective preservation (C-0085 decomposition) | > 0 | r_H ≤ r_F | b_H < b_F; most of the gain comes from breakage | no prediction | no prediction |
| Hint-driven rescue or submission conversion (C-0085, exploratory) | > 0 | r_H > r_F, concentrated where A1 submitted no answer | ≈ equal | no prediction | no prediction |
| C-0059, failure rescue | no prediction | no prediction | no prediction | ≥ +10 points | partition value concentrated in the failure cell |
| C-0047, late information | no prediction | no prediction | no prediction | no prediction | A_early < 2 U < A_late |
| C-0048, distortion dominates | the raw contrast shrinks after validation | — | — | — | both values shrink after correction |

Each column that a hypothesis leaves at "no prediction" is decided by another column, so no two hypotheses share a complete signature. [INFER]

### Power (rule 11), computed rather than asserted
The endpoint is D_i, the mean over the 4 shared first attempts of (Y_H − Y_F). Its spread s_D is not yet measured.
- **Assumption [SPEC]:**
  - about 20–30% of (H, F) pairs disagree, which gives a per-pair variance of about 0.2–0.3;
  - between-problem variance of the true contrast is modest.
- **Result:** s_D ≈ 0.25–0.35, so MDE ≈ 2.80·s_D/√170 ≈ **5.4–7.5 accuracy points**.
- **What this detects:** the historical, unmatched contrast was +7.6 points on one seed (descriptive only). The panel can therefore detect an effect of about that size.
- **What it cannot do:** it **cannot** establish the ±2-point equivalence band for C-0088. A null result would be *imprecise*, not *falsified*.

**Gate.** After the first 40 problems, compute the empirical s_D:
- If the projected MDE exceeds 8 points, stop and redesign (raise K or narrow the problem set) rather than finish an underpowered run.
- The q_F − q_N contrast depends on how many process failures occur. If fewer than 30 wrong first attempts end in a process failure, that endpoint is declared *infeasible*.

### Known-answer sanity checks
1. **Planted-hint test.** On 10 problems, run H with the **gold** answer as the hint. The harness must show near-total adoption, and the grader must score those finals as correct. This checks the hint-injection path and the grader.
2. **Synthetic analysis test.** On a synthetic panel with a planted breakage gap (b_F − b_H = 0.10, r equal), the analysis code must recover the gap inside its interval and report a rescue difference of about 0.
3. **Accounting check.** For 20 attempts, the summed call-level tokens must equal the vLLM usage counters exactly.

### Cost
- **Estimate [SPEC]:** about 2,040 attempts × about 10.5k tokens ≈ 21M tokens, plus ASC-2 third attempts. If one gpu-server GPU sustains about 1.5–3k tokens/s with batching, generation takes roughly 2–4 GPU-hours. Tool-execution latency, not decoding, probably sets wall-clock time.
- **Cap:** 12 GPU-hours, under the 16 GPU-hour per-experiment cap.
- **Calibration:** throughput must be measured in the first 40-problem block before the cap is committed.

### What each outcome changes
- **Matched contrast inside a well-powered ±2-point band:** C-0088 is supported and C-0085 moves toward closure. Work on Euler second attempts then moves to C-0047 and C-0059. Next stage: S2.
- **Contrast at or above the MDE, mostly from lower breakage:** C-0088 is falsified for this population. Preservation becomes a quantified hypothesis (it needs a new claim ID, C-0089). Next stage: S3, which designs a no-check method that protects correct answers. It must still beat PHP and ASC-2 on the trade-off.
- **q_F − q_N ≥ 10 points with CI excluding 0:** C-0059's rescue prediction holds. Its 2 U ceiling is tested on the same rows, and the result also informs T02.
- **A_early < 2 < A_late:** C-0047 is supported, and the method space becomes sequential continuation that charges the prefix already generated.
- **Any outcome:** the panel replaces the censored stored rows that T04 and T02 depend on, and these threads should be notified.

---

## Proposal 2: Contribution-weighted grader and cost audit on Euler (C-0048), zero GPU-hours

**Part A, evaluation validity. Target:** C-0048. Rule 14 requires this before any gain is attributed.

### Design
- **Sample.** From the E-0035 Euler pairs (stored hindsight analysis, seeds 1–6), draw a stratified sample of 30 discordant pairs (exactly one attempt recorded correct) and 30 concordant pairs. Weight each pair by its contribution to the headroom B_2.
- **Labelling.** Claude labels each recorded final blind to the recorded grade:
  - Is the parsed answer the one the session actually submitted?
  - Does it match the gold answer?
  - Is the gold answer itself correct?
  - Labels are taken from the stored text only.
- **Cost check.** For the same pairs, compare recorded tokens with the reconstructable call logs to measure the omitted cost m.
- **Endpoint.** The signed correction 100·E[e_π − e_b] + 0.5·E[m_π − m_b]. Hindsight choices are recomputed after correction.

### Predictions

| Hypothesis | Defect rate, discordant vs concordant | Corrected B_2 |
|---|---|---|
| C-0048 true | discordant clearly higher | ≤ 2 U |
| C-0048 false | about equal | stays > 2 U (recorded range was 2.9–14.3 U across families) |

### Feasibility, sanity check and cost
- **Feasibility risk:** E-0049 showed that retry costs cannot be recovered, so the cost half may be *infeasible*. Declare that up front. The grading half is still informative on its own.
- **Known-answer check:** plant 5 pairs with deliberately swapped labels and confirm the blinded labeller flags them.
- **Cost:** 0 GPU-hours, a few hours of labelling.

### What it changes
- **Correction removes the 2 U margin:** C-0048 moves toward supported. Proposal 1 must then use validated grades only (it does already).
- **Otherwise:** C-0048 is falsified on Euler, and the Euler hindsight room counts as real opportunity.

---

## Proposal 3: Difficulty-stratified shorter-is-right rate (C-0086), zero GPU-hours

**Part A. Target:** C-0086, the open question whether shorter-is-right depends on difficulty. It also bears on T02.

### Design
- **Difficulty estimate.** Compute a cross-fitted per-problem success probability p̂ by leave-seed-out on stored Euler (6 seeds) and MathConstruct (12 seeds) rows.
- **Endpoint.** The within-discordant-pair shorter-is-right rate in each p̂ tercile, and its slope across terciles.
- **Power gate.** Compute the MDE for the slope first. If it is above about 0.15, report the analysis as *imprecise* and do not run it as a test.

### Predictions

| Hypothesis | Pattern across terciles |
|---|---|
| Difficulty-dependent sign | Euler is below 0.5 at low p̂ and above 0.5 at high p̂; MathConstruct is above 0.5 throughout |
| Difficulty-independent | flat; on Euler the rate is about 0.5 in every tercile |

### Sanity check, cost and limitation
- **Known-answer check:** a synthetic panel with a planted slope of 0.2 must be recovered inside its interval.
- **Cost:** 0 GPU-hours.
- **Limitation:** it uses the censored stored rows, which the directives deprioritise. That is why it ranks third.

---

## Why the top proposal beats the others
- **Proposal 1** is the only design whose outcome table separates execution confounding, preservation, hint-driven rescue, failure-associated rescue and late information at once. Its full logging also removes the measurement defect that made E-0049 infeasible.
- **Cost:** it is cheap relative to the 300 GPU-hours remaining, with an estimated 2–4 GPU-hours of generation that a 40-problem calibration block will check.
- **Directives:** it follows the latest directive to prefer fresh, fully logged generation over more stored-row diagnostics.
- **Proposals 2 and 3** each address one claim. Proposal 2 should still run in parallel because it costs no GPU time and protects every later attribution. Proposal 3 is optional.
- **Honest limitation of Proposal 1:** it is powered to detect a contrast of about 6–7 points but not to confirm the ±2-point equivalence that C-0088 predicts. A null result therefore counts only as *imprecise*.

## Parking lot
- A random-number-hint arm would separate hint content from "any number" effects. It touches graveyard G-0006 (the retired hint-adoption mixture). That entry's revival condition (an adoption-plus-recomputation model predicting held-out outcomes within 8 points) is not met, so the arm is not proposed here.