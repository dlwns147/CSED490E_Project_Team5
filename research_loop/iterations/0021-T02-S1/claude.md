# S1 Diagnose — thread T02: is the shorter-attempt selector what limits the Euler opportunity? (C-0060)

## Summary

Hypothesis C-0060 says that on Euler pairs, the value of buying a second attempt, gated by the submitted-status partition, goes above 2.0 utility units when the tail-confidence selector CONF-TAIL picks the answer, but stays below 2.0 when the shorter-attempt selector does. Reading the record, I derived that the two selectors can only differ in one cell. When attempt 1 has no parsable final answer, attempt 1 is wrong by construction, so any sensible selector keeps attempt 2 whenever it submits an answer. So the contrast is decided almost entirely in the "answer submitted" cell. There, the stored Euler numbers suggest that neither selector pays for a roughly 9.3k-token second attempt. If that is right, C-0060 is false, and the binding limit is the cost of the purchase, not the choice of selector. This is reasoning only and still needs to be measured.

I propose two experiments:
- **Top:** a zero-GPU decomposition on the only Euler pairs that store tail confidence. It starts with a census that does not use labels, so it can be stopped for low power before any outcome is read.
- **Fallback:** a small GPU replication, run only if that census shows the stored panel is underpowered.

Confidence that the top proposal discriminates the hypotheses: moderate. Its main risk is power. The failure cell is rare, and C-0079 (from the E-0048 calibration: a planted 3.0-unit ceiling with a 5% failure cell was detected in only 6.8% of synthetic panels) shows rare cells are hard to detect.

## Facts this rests on

**Where CONF-TAIL exists.** CONF-TAIL is only defined on attempts run through the log-probability harness `poc/tir_dispute2.py` / `poc/lp_session.py`. Those are Euler attempt-seed pairs 14/15 and 16/17, each covering 170 problems. It is not defined on the S0 seeds 1–6 that C-0057/C-0059 use [OBS:docs/prereg/PREREG_DIFF.md:1735]. So the "eligible pairs" in C-0060 are at most 2 × 170 = 340 pairs. Two notes on that:
- Seed pairs that continue the same problems are not population replications (rule 16). Inference has to be clustered by problem, with n = 170.
- I could not find these rows under the local `results/conf/`. They are probably on the gpu-server NAS mirror. *Unknown — the cheapest check is listing `/NAS/SJ/POSTECH/nlp/results/x44` for the dispute2 outputs.*

**Pooled numbers on seeds 16/17 (170 problems), unaudited pre-loop record** [OBS:docs/prereg/PREREG_DIFF.md:1873-1874]:

| Arm | Accuracy | Mean tokens | Utility |
|---|---|---|---|
| ONE (keep attempt 1) | 45.6% | 9.30k | 40.94 |
| CONF-TAIL (always buy) | 50.6% | 18.61k | 41.29 |
| ORACLE2 | 53.5% | 18.61k | 44.23 |

- Always buying with CONF-TAIL is therefore worth only **+0.35 U** over ONE.
- Even a perfect selector would add only **+3.29 U** over ONE (44.23 − 40.94).
- Within the 27 pairs with exactly one correct attempt, CONF-TAIL picked the correct attempt 0.70 of the time. Fewer tokens picked it 0.56 of the time. On seeds 14/15 the tail-confidence figure was 0.79 over 24 such pairs.

## The model that drives the predictions

Notation:
- Z is the submitted-status cell of attempt 1: F = no parsable final answer, A = answer submitted.
- S = 1 when the frozen selector keeps attempt 2.
- c ≈ 0.5 × 9.31 ≈ 4.65 U is the charged cost of attempt 2.
- D_S = 100·S·(Y2 − Y1) − c.
- A(S) = Σ_z P(z)·max(E[D_S | z], 0) is the partition ceiling.

**Cell F.** Here Y1 = 0, so E[D_S | F] = 100·P(S = 1, Y2 = 1 | F) − c. Any selector that never prefers "no answer" over a submitted answer gives the same value here, up to the rows where attempt 2 also fails or both attempts are degenerate. Call that common value v_F. [INFER]

**Cell A.** Write δ_A for the share of discordant pairs in this cell and r_A for the selector's within-pair accuracy. If correctness is exchangeable within the cell, E[D_S | A] ≈ 50·δ_A·(2r_A − 1) − c. Exchangeability is only approximate here, because conditioning on attempt 1 having submitted breaks the symmetry. [INFER]

**What the stored rates imply.** Take δ_A ≈ 27/170 ≈ 0.16, an upper-end guess that counts all one-right pairs.
- The cell is positive only if r_A > 0.5 + c/(100·δ_A) ≈ 0.79.
- CONF-TAIL (r = 0.70) and shorter (r = 0.56) are both below that.
- So both are predicted to give max(E[D|A], 0) = 0, and A(CONF-TAIL) ≈ A(shorter) ≈ P(F)·max(v_F, 0). [INFER]

This yields a quantitative prediction that can be falsified: **|A(CONF-TAIL) − A(shorter)| < 1.0 U.** C-0060 instead predicts that this difference is at least 2.0 U minus the shorter selector's ceiling. A sanity bound applies to any selector on the full panel: A ≤ the hindsight ceiling H_D = E[max(D, 0)].

**Tie and undefined rules (frozen before any row is read).** The selectors must be defined when an attempt has no answer:
- An attempt with no parsable answer is never kept over one that has an answer.
- If both attempts have no answer, keep attempt 1.
- Tail confidence is DeepConf's mean confidence over the last 2,048 tokens. If those tokens are missing, the pair is ineligible and is counted.
- Shorter means fewer generated tokens. Ties keep attempt 1.

---

## Proposal 1 (top): two-stage zero-GPU decomposition on the stored log-probability Euler pairs

**1. Targets.** C-0060 directly. It also gives a side reading on C-0059 (Euler first attempts with a process failure are rescued more often than first attempts that submitted a wrong answer) and on C-0047 (information that arrives before attempt 2 is bought predicts poorly whether buying pays). Part A, standard no-check setting (iii).

**2. What is measured.**

*Stage 0 — label-free census. Correctness is not read.* Per seed pair and pooled by problem:
- P(F), the share of first attempts with no parsable answer, broken down by failure kind (truncation / timeout / code error / no boxed answer), with finish reasons;
- eligibility counts, i.e. how many pairs have the confidence fields;
- the label-free disagreement rate between CONF-TAIL and shorter in each cell;
- the token distribution of attempt 2 (the cost term c).

*Stage 1 — runs only if the Stage 0 gate passes.* For each selector:
- per-cell E[D_S | z] and A(S);
- the paired difference A(CONF-TAIL) − A(shorter);
- H_D, ORACLE2, ONE, and always-buy for each selector.

All of this is shown as accuracy-vs-tokens points next to ONE, PROV2 and PHP, and as U = 100·acc − 0.5·ktok with every stage's tokens charged. Intervals come from a problem-clustered bootstrap (2,000 replicates, n = 170, both seed pairs inside each cluster). The max(·, 0) is taken inside each replicate, with C-0079's Bonferroni propagation.

Traces read:
- finish reason and truncation for every F row;
- for every discordant pair in cell A: tail confidence, tokens, call count and execution provenance, so that the signal behind r_A can be identified.

**Power gate (rule 11), computed in Stage 0 before any label is read.** The selectors can differ only through rows where they disagree. So the largest possible |ΔA| is 100·P(disagree)/2 in either direction, bounded by the label-free disagreement mass. Two stop conditions:
- If 100·P(disagree)·(1/2) < 2.0 U, C-0060 is **refuted on its own terms without reading labels**. That bound is deterministic, so no MDE is needed.
- Otherwise, compute the MDE ≈ 2.80·s_D/√170 for ΔA. s_D comes from a planted-outcome simulation that uses the observed cell sizes and disagreement pattern, as in the E-0048 calibration. If MDE > 2.0 U, stop and report the panel as *underpowered* (an imprecise-in-advance outcome), then go to Proposal 2.

**3. Predictions.**

| Quantity | C-0060 (the selector is the limit) | H-cost (derived above: the purchase price is the limit; selectors equal) | H-null (no opportunity under any selector) |
|---|---|---|---|
| E[D_CT \| A] | > 0, and drives A(CT) | ≤ 0 | ≤ 0 |
| E[D_SH \| A] | ≤ 0 | ≤ 0 | ≤ 0 |
| A(CT) − A(SH) | ≥ about 2 U, lower bound > 0 | within ±1 U | within ±1 U |
| A(CT) lower bound | > 2.0 U | > 2.0 only if P(F)·v_F > 2 | < 2.0 U |
| Label-free disagreement in cell F | any | near 0 | any |
| Implied r_A for CONF-TAIL | ≥ 0.79 | ≈ 0.70 | any |

The three columns differ on the third and fourth rows, so the experiment discriminates between them.

**4. Smallest setup.**
- Data: stored dispute2 Euler rows, seeds 14/15 and 16/17, 170 problems.
- Code: one new analysis script that reuses `poc/tir_score.py` for U and the clustered bootstrap. It runs through `python -m rloop job` so that a jobs.jsonl provenance row is written.
- Compute: none. GPU-hours: 0.
- Prerequisite (rule 14, evaluation first): hand-audit the Euler grader on every pair where the two selectors disagree in cell A (expected at most about 30). Euler gold is a single integer, so this is cheap, but labels must be validated before ΔA is read.

**5. Known-answer test.** Use a synthetic panel with the observed P(F) and token costs:
- plant r_A = 0.90 for one selector and 0.50 for the other, with δ_A = 0.16, so ΔA is 3.2 U by construction (50·0.16·0.8 − 4.65 = +1.75 against −4.65 → clipped to 1.75 vs 0, ≈ 1.75·P(A)); I'll report the exact planted ΔA;
- the estimator must recover it within its interval in at least 90% of panels;
- a second planted panel with identical selectors must give ΔA = 0 exactly.

**6. Cost.** 0 GPU-hours. A few CPU-minutes. The cap is 16 GPU-hours.

**7. Ledger consequences.**

| Outcome | Change to the ledger | Next stage |
|---|---|---|
| Stage 0 bound < 2 U | C-0060 → refuted, with the label-free deterministic bound as evidence | T02 goes to S2 with the gap restated as "the price of attempt 2 on Euler", for example cheaper second attempts or early stopping, modelled by c |
| Underpowered | C-0060 stays hypothesized and is marked imprecise-in-advance; C-0061 gets a sibling observation | Proposal 2 |
| ΔA lower bound > 0 and A(CT) lower bound > 2 | C-0060 → supported (stored rows only; unaudited until Codex audits) | S3, where a CONF-TAIL-gated buy is locked against PROV2, PHP, ASC-2 and ONE |
| ΔA within ±1 and A(CT) lower bound < 2 | C-0060 → refuted (falsified); new observation that on Euler the selectors differ by less than 1 U | Same as the first row |

---

## Proposal 2 (only if Proposal 1 is underpowered): fresh log-probability Euler seeds

**1. Targets.** C-0060, and the C-0079 power problem. Part A, setting (iii).

**2. What is measured.** The same estimands as Proposal 1, on one new, never-run seed pair (for example 18/19). The script is `poc/tir_dispute2.py`, unchanged, run on gpt-oss-120b over all 170 problems, recording top-5 log-probabilities. This is pooled with the stored pairs only as an extra seed inside the problem cluster. It is not a new population.

**3. Predictions.** Same table as Proposal 1. The new seeds reduce s_D only through within-problem variance, and this has to be shown in Stage 0 before the run is approved. If the planted simulation shows that the MDE stays above 2.0 U even with three seed pairs, **this proposal is dropped as unrunnable**. In that case the outcome is "imprecise at any affordable n", and C-0061 gets its evidence.

**4. Setup.** gpu-server GPUs 2–7 via lanes, with GPU-memory and storage cleanup written into the job.

**5. Known-answer test.** Re-run 10 problems from seed 16 with identical sampling settings. The recorded tail confidence must match the stored values to within floating-point tolerance, which confirms the harness is unchanged.

**6. Cost.** About 340 attempts × about 10k tokens ≈ 3.4M generated tokens. I estimate this at 3–5 GPU-hours on gpt-oss-120b. That is an estimate, not a measurement.

**7. Ledger consequences.** The same mapping as Proposal 1, with n raised.

I dropped a third candidate: measuring r_A by failure kind on S0 seeds 1–6. Those rows have no tail confidence, so C-0060's two-selector contrast would predict the same outcome under every hypothesis there.

## Why the top proposal beats the others

- **It costs nothing.**
- **Its first stage can settle C-0060 without labels.** The selectors can differ only where they disagree, so the label-free disagreement mass caps |ΔA|. That makes the experiment deterministic and immune to grader error.
- **It checks power before a real outcome is read**, which avoids C-0079's failure mode.
- **It tests the structural prediction directly.** That prediction is that the selectors coincide in cell F, and that cell A cannot pay at a cost of about 4.65 U unless r_A exceeds about 0.79. It is the cleanest discrimination between "the selector is the limit" (C-0060) and "the purchase price is the limit".
- **Either outcome redirects T02.** If the price is the limit, the research gap is reducing the cost of attempt 2, not selecting better.
- Proposal 2 buys power only if it turns out to be needed.

**Effect on other threads.**
- T04 (stored provenance may miss answers that code printed): if cell F is dominated by truncation, T04's censoring question also applies to how F rows are classified.
- T01 (RL with a label-free reward): its candidate reward "shorter is better" has r ≈ 0.56 on Euler. By the cost-free version of C-0046, that predicts a weak learning signal there.

## Parking lot
- A cheaper second attempt, such as a capped budget or early stopping on low tail confidence: it targets c directly. This is a method idea for S2/S3 and is not proposed here.