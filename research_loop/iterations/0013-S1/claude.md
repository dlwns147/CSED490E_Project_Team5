# Iteration 13, Stage S1: diagnostics for the Euler no-check acquisition gap

**Summary.** I read the charter, the directives, the iteration-12 synthesis and decision, and the focus claims C-0047, C-0048, C-0057, C-0059, C-0060 and C-0061. These claims are competing explanations for one result. On Project Euler, buying a second attempt in hindsight gives 55.5% accuracy at 10.92k tokens. One attempt gives 51.5% at 10.50k. Yet the audited token gate GATE-NC from E-0047 falls back to the single attempt. [OBS:prev/synthesis.md]

I propose three diagnostics, ranked by information gain per GPU-hour. The top one is a 0-GPU, CPU-only pass over stored Euler seeds 1–6. It is deliberately minimal, because four earlier S1 iterations failed to lock oversized designs. [OBS:process/directives.md] None of these numbers has been measured yet. Every predicted outcome below is reasoning only. I have not opened the stored rows in this phase, so whether the records qualify is unknown. The cheapest check is a schema and coverage scan, which is step 0 of P1. [INFER]

All three proposals are in the standard no-check setting, setting (iii). No external checker or self-built test is used at answer time. Correctness labels are used only offline, for the diagnostic.

**Notation (used throughout):**
- Y₁ and Y₂ are the validated correctness (0/1) of attempts 1 and 2.
- K₂ is the fully charged cost of attempt 2, in thousands of tokens (ktok).
- S is a frozen selector. S = 1 means the selector keeps attempt 2.
- D_S = 100·S·(Y₂ − Y₁) − 0.5·K₂ is the utility change from buying attempt 2, compared with keeping attempt 1. Utility is U = 100·acc − 0.5·ktok.
- A_Z(S) = Σ_z P(z)·max(E[D_S | z], 0) is the population partition ceiling for a fixed, observable partition Z of first attempts.
- V_CF is the held-out value of a rule whose cell signs are learned on training folds of problems and applied to held-out problems ("cross-fitted").

---

## P1 (top): Euler seeds 1–6, one locked CPU pass: eligibility, cost reconciliation, failure-kind partition, rescue rates and power

**1. Targets.**
- **C-0059:** whether observable process failures are rescued more often than submitted wrong answers.
- **C-0047:** whether decision-relevant information arrives only after purchase, tested for this partition only.
- **C-0061:** whether the minimum detectable effect (MDE) for V_CF exceeds 2.0 U.
- **C-0048:** grading or cost distortion, through an audit restricted to the pairs that contribute.
- **C-0057:** answered for Euler only.

**2. What is measured.** Use the 170 problems × 6 seeds. Form ordered attempt pairs from seed rotations (1→2, 2→3, …, 6→1). These are re-evaluations of the same problems, not population replications. Clustering is by problem.

- **(a) Eligibility.** For each attempt, check that these fields exist: finish reason, truncation flag, parsed final answer, code-error or timeout flag, generated tokens, tool-call tokens.
- **(b) Cost reconciliation.** Recompute K₂ from all tokens charged at every stage, and compare it with the recorded count.
- **(c) Observable partition Z_fk, frozen before reading labels.** Three cells: {no parsable final answer}, {answer submitted after a timeout, truncation or code error}, {clean submitted answer}. The middle cell merges into the first if it has fewer than 15 problems.
- **(d) Ceilings.** A_Z_fk(S_short) and H = E[(D_short)₊], where S_short keeps the shorter attempt.
- **(e) Offline rescue rates.** R_k = P(Y₂ = 1 | Y₁ = 0, kind k) for "process failure" versus "submitted wrong". This is a diagnostic only, never a gate feature.
- **(f) Power.** V_CF uses 5-fold cross-fitting over problems. Its s_D is computed with the signs relearned inside each of 2,000 problem-clustered bootstrap replicates, and MDE = 2.80·s_D/√170.
- **(g) Audit.** A blinded audit of correctness labels covers every discordant pair (Y₁ ≠ Y₂) in the cells where the estimated E[D | z] > 0, plus an equal number of concordant controls. Claude labels them. Hindsight choices are then recomputed with the corrected labels.

**3. Predicted outcomes.**

| Quantity | Late information (C-0047) | Failure-kind rescue (C-0059) | Grading or cost distortion (C-0048) | Imprecision (C-0061) |
|---|---|---|---|---|
| R_fail − R_wrong (offline) | about 0 (±5 pp) | ≥ +10 pp | any value | interval spans both bands |
| A_Z_fk(S_short) vs 2 U | upper bound < 2 | lower bound > 2 | drops by ≥ 1 U after correction | interval crosses 2 |
| H (hindsight) after correction | > 2 U | > 2 U | ≤ 2 U | — |
| Discordant defect rate vs concordant | equal | equal | discordant higher | — |
| MDE(V_CF) | — | — | — | > 2.0 U |

The hypotheses differ on at least one row each, so the experiment discriminates between them. C-0061 is answered by a computed number rather than a contrast. Under C-0046 (independent attempts), R_k ≈ the mean p of the cell's problems. A leave-pair-out p̂ is reported beside each R_k so that a difficulty difference between the cells is not mistaken for a failure-kind effect. [INFER]

**4. Smallest setup.** Stored rows only, on Euler seeds 1–6. The code path is the existing E-0047 reader, extended with the three cell definitions, run through `python -m rloop job` so that jobs.jsonl and its logs are kept. [OBS:process/directives.md] Other families are excluded on purpose, to keep the design executable.

**5. Known-answer checks.**
- **(i) Planted ceiling.** Build a synthetic panel with the observed cell sizes and a planted A_Z of 3.0 U. The bootstrap interval must cover 3.0, and the plug-in bias is reported.
- **(ii) Identity check.** max(0, E[D]) ≤ Â_Z ≤ Ĥ must hold. A violation indicates a bug.
- **(iii) Baseline reproduction.** The reader must reproduce the E-0047 ONE row (51.5% at 10.50k) exactly before any new number is read.

**6. Cost.** 0 GPU-hours. CPU is estimated at under 1 hour, but this is unverified. Claude's labelling time depends on the number of discordant pairs in the positive cells.

**7. Ledger effect.**
- **Failure-kind lower bound above 2 U and the rescue gap confirmed:** C-0059 is supported for this partition. Go to S2/S3 for a derived failure-kind acquisition method, compared against ONE, ASC-2, PHP, PROV2 and CONF-TAIL.
- **Upper bound below 2 U and a positive hindsight ceiling H:** C-0059 is falsified. C-0047 is strengthened for this partition only. P2 follows.
- **Correction removes the margin:** C-0048 is supported, and the Euler headroom claim is downgraded.
- **MDE above 2.0 U:** C-0061 is supported. Any Euler method claim needs a redesign, for example more attempts per problem rather than more problems.
- **Required fields missing:** the result is recorded as infeasible.

---

## P2: Selector bottleneck, CONF-TAIL vs shorter-attempt partition ceilings (C-0060)

**1. Target.** C-0060: is the shorter-attempt selector the limit, rather than the decision to buy? H5 / C-0051 (execution-state confounding) is tested as a control.

**2. What is measured.** On one panel where both selectors can be computed, A_Zsub(S_conf) and A_Zsub(S_short) over the submitted-status partition Zsub. CONF-TAIL (S_conf) keeps the attempt with the higher mean log-probability over its tail tokens; Zsub splits first attempts into "answer submitted" and "no parsable final answer". Also measured:
- The exact contrast 100·E[(S_conf − S_short)(Y₂ − Y₁)].
- The within-discordant-pair accuracy of each selector.
- Logit traces: the tail-confidence distribution of attempts that are correct, attempts that submit a wrong answer, and attempts that fail in the process.

**3. Predicted outcomes.**

| Quantity | Selector is the bottleneck (C-0060) | Late information (C-0047) | Execution-state confound (C-0051) |
|---|---|---|---|
| A(S_conf) | lower bound > 2 U | upper bound < 2 U | > 2 pooled |
| A(S_short) | upper bound < 2 U | upper bound < 2 U | — |
| CONF-TAIL within-pair accuracy | ≥ 0.70 | ≥ 0.70 possible, but its value cannot be captured through Zsub | drops to about 0.5 within matched lineage |

**4. Smallest setup.** First check whether seeds 16/17 qualify: they need logprob fields, matching problem IDs and lineage, and full costs. This is a 0-GPU inspection. If they do not qualify, regenerate 2 fresh attempts × 170 Euler problems with gpt-oss-120b, logprobs stored, on gpu-server GPUs 2–7, using the same recipe as seeds 1–6.

**5. Known-answer check.** On the regenerated panel, an attempt duplicated with its own logprobs must tie under CONF-TAIL. A planted selector with accuracy r = 1 must reproduce the hindsight ceiling H.

**6. Cost.** 0 GPU-hours if seeds 16/17 qualify. Otherwise about 3.6M generated tokens (≈ 2 × 170 × 10.5k), which I estimate at 4–8 GPU-hours, unverified. This is within the 16 GPU-hour cap.

**7. Ledger effect.**
- **C-0060 supported:** the next stage designs a joint acquisition-and-selection method.
- **A(S_conf) upper bound below 2 U:** C-0060 is falsified, and terminal confidence cannot rescue Euler through this partition.
- **The effect vanishes within lineage:** C-0051 is supported.

---

## P3: Answer-collision test of conditional independence (C-0046 against persistent error modes)

**1. Target.** C-0046 assumes independent attempts, so rescue happens at rate p. The alternative is persistent wrong modes: wrong attempts on the same problem concentrate on the same wrong value. This decides whether a fresh resample is even the right acquisition action.

**2. What is measured.** For each Euler problem with at least 2 wrong attempts among the 6 seeds:
- The observed wrong-answer collision rate.
- The same rate under a null that permutes wrong answers across seeds of matched problems. This is the first explicit wrong-answer model, a prerequisite the iteration-12 synthesis named before this test could be run.
- The leave-one-out calibration of P(Y₂ = 1 | Y₁ = 0) against p̂_{−pair}.

**3. Predicted outcomes.**
- **Independence (C-0046):** collision equals the null, and calibration slope ≈ 1.
- **Persistent error modes:** collision exceeds the null, and P(Y₂ = 1 | Y₁ = 0) < p̂.
- **Failure-kind rescue (C-0059):** the shortfall appears only in the submitted-wrong cell.

**4. Setup.** Stored seeds 1–6. Caveat: if seeds continue the same sessions, collision is confounded with lineage. Lineage is checked in P1's eligibility step.

**5. Known-answer check.** A synthetic panel with planted modal-wrong mass 0.3 is detected, and an independent panel is not.

**6. Cost.** 0 GPU-hours; CPU under 0.5 hours (estimated).

**7. Ledger effect.** A new claim, C-0062, for persistent error modes would be added only if collision exceeds the null. Otherwise C-0046's independence assumption gains support on Euler.

---

## Why the top proposal beats the others

P1 costs 0 GPU-hours. It is the gate for everything else: eligibility, full-cost reconciliation, the audit for C-0048, and per-endpoint power for C-0061. A Euler method claim cannot be interpreted without these. In the same pass, it discriminates failure-kind rescue (C-0059) from late information (C-0047) on a frozen, observable partition.

P2 may need GPU time, and its result is uninterpretable if P1 shows grading or cost distortion, or an MDE above 2 U. P3 is cheap, but it informs mechanism, not whether any gate can clear 2 U. If P1 shows the Euler endpoint is underpowered, that alone redirects the line before any GPU is spent.

## Parking lot
- The same failure-kind partition on MathConstruct OWN-EF (seeds 1–12), where E-0047 found the only trade-off gain. This is deferred to keep P1 executable.