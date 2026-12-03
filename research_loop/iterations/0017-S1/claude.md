# S1 Diagnose — Iteration 17, main thread (Part A, standard no-check setting)

## Summary

I read the charter, the directives, STATE.yaml, the iteration-16 synthesis and decision, and the ledger entries for the four focus claims: C-0047, C-0048, C-0057 and C-0059. No real-data measurement has been made on the main thread since E-0047, which was the no-check token gate (GATE-NC) on MathConstruct. E-0048, the Euler failure-partition diagnostic, stopped in synthetic calibration. E-0049, its repair, was rejected twice for statistical over-specification and never locked.

My conclusion is that the bottleneck is the design process, not the science. The repair should start with the one quantity that decides whether Euler can be informative at all: the number of first attempts that fail. That count reads no correctness labels, takes minutes on CPU, and was flagged by both models and the operator escalation. The three proposals below are ordered so that the cheapest decisive measurement runs first. I am confident about the ordering. I don't know any of the scientific effect sizes yet.

Common definitions:
- **U** = 100·accuracy − 0.5·thousands of tokens, with every stage's tokens charged.
- **ONE** = keep the first attempt.
- **D** = 100·S·(Y2 − Y1) − 0.5·K2. This is the utility change from buying attempt 2 and keeping the shorter attempt, where S = 1 if attempt 2 is strictly shorter, Y is correctness, and K2 is the charged cost of attempt 2.

All three proposals use 0 GPU-hours.

---

## Proposal 1 (top): E-0049-min, an Euler failure-partition diagnostic gated on a label-free count

**1. Targets.**
- C-0059: Euler first attempts that end in a process failure (timeout, truncation, code error, no parsable answer) are rescued by a fresh second attempt more often than wrong first attempts that submitted an answer.
- C-0057: how large the first-attempt partition ceiling is, relative to the hindsight ceiling.
- C-0047, restricted to this partition: decision-relevant information arrives only after the decision to buy attempt 2.

**2. What is measured.** There are two stages. The second runs only if the first passes.
- **Stage 0 (no labels read).** Using first-attempt traces only, over the 170 Euler problems × seeds 1–6, I count:
  - n_F, the number of failed first attempts out of 1,020 cyclic ordered pairs;
  - the number of distinct problems with at least one failure;
  - finish reasons, truncation counts and unknown metadata;
  - generated tokens per stratum.

  q̂ is n_F/1,020.
- **Stage 1 (labels read, only if Stage 0 passes).** I compute:
  - m_F = E[1{Z=failure}·D] and m_N = E[1{Z=normal}·D], where Z is the failure flag;
  - the partition ceiling A = max(m_F, 0) + max(m_N, 0);
  - the hindsight ceiling H = E[max(D, 0)], reported as a descriptive number only;
  - the rescue difference R = P(Y2=1 | Y1=0, failure) − P(Y2=1 | Y1=0, normal).

  Intervals come from one procedure: a problem-clustered percentile bootstrap with 2,000 replicates, Bonferroni-corrected over three intervals. If a bootstrap replicate has a zero denominator for R, R is reported as "not estimable" with that rate. I am not comparing two interval procedures, because that comparison is what made iteration 16 impossible to lock.

  The trace read covers finish reasons, token counts, whether the answer was printed by the attempt's own code (provenance), and logprobs where they were stored.

**3. Predictions under the competing hypotheses.**

| Quantity | C-0059 true | C-0047 true (restricted) | Neither: failures are just hard problems |
|---|---|---|---|
| R | Lower limit ≥ 0.10 | ≈ 0 | ≈ 0 or negative (a failure marks a hard problem, so a retry also fails) |
| A versus max(0, E[D]) | A > 2.0 U, driven by m_F > 0 | A < 2.0 U while H > 2.0 U | A ≈ max(0, E[D]) < 2.0 |
| Within-problem pattern | Failures are spread across problems; rescues happen in the same problem | Not applicable | Failures concentrate in a few problems with p ≈ 0 |

The hypotheses predict different values of R and A, so the experiment can discriminate between them.

**4. Smallest setup.** I use stored rows only: `tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl` resolved through `poc/stratledger.py::files()`, and the revised `poc/euler_failure_diagnostic.py`, run through `gpu-server_job.sh` or `python -m rloop job` with logged jobs.jsonl rows. I hash inputs before Stage 1.

**Stage-0 gate.** Fix σ_total = 30 U at intraclass correlation 0.3 as a declared assumption. Run one planning simulation that keeps the observed Z matrix and plants A = 3.0. If detection (lower limit > 2.0) is below 0.80, or 3/q̂ > 100, stop. In that case:
- record the A and R endpoints as **"not run: underpowered at observed failure prevalence"**, which is distinct from falsified;
- report the inventory plus the ONE, ASC-2 and PHP baselines;
- hand the lead to Proposal 2.

For scale, at q̂ = 0.05 the stored E-0048 calibration (C-0079) detected the planted ceiling in only 6.8% of panels, so a stop is likely.

**Audit.** If Stage 1 runs, I audit at most 40 ordered pairs, stratified as 10 per cell of failure status × discordance (PCG64 seed 20261213). I re-grade each pair against gold answers and the specification, blind to the payoff.

**5. Known-answer checks.**
- Enumerate all binary (Y1, Y2, S) combinations through the production payoff function. The output must match hand-computed D, and max(0, E[D]) ≤ A ≤ H must hold to 1e-9.
- An empty-failure fixture must return "not estimable".
- ONE must reproduce at 51.5% and 10.50k tokens.
- A deliberately broken fixture must halt the run.

**6. Cost.** 0 GPU-hours. About 0.2 CPU-hours for Stage 0 and at most 3 CPU-hours plus 4 audit-hours for Stage 1.

**7. Ledger consequences.**

| Outcome | Ledger effect | Next |
|---|---|---|
| Stage 0 stop | A note on C-0059 saying it cannot be tested on stored Euler at this prevalence. No status change. | Proposal 2 becomes the lead (S1, then S2) |
| R lower limit ≥ 0.10 and A lower limit > 2.0, after the audit | C-0059 becomes scoped candidate evidence; still an oracle ceiling | S2 gap review, then S3 for a failure-triggered retry |
| A upper limit < 2.0 with H > 2.0 | Supports the restricted C-0047 | S2 |
| Intervals straddle the thresholds | Imprecise. No change. | Retire the Euler partition line; don't redesign it again |

---

## Proposal 2: C-0047 information-timing test on MathConstruct, one fixed payoff

**1. Target.** C-0047: information available before buying attempt 2 (call it F1) predicts poorly whether attempt 2 pays, while terminal traces do.

**2. What is measured.** The data are stored OWN-EF attempts: 276 instances, 12 seeds, 1→2 cyclic pairs. The payoff D is the same for every information set: buy attempt 2 and keep the shorter one.
- **F1 (pre-purchase partition):** first-attempt token tercile × normal-or-failed finish, giving 6 cells.
- **F2 (terminal partition):** F1 × whether attempt 2 is shorter, giving 12 cells.

I compute these partition ceilings:
- A_F1 = Σ_z max(m_z, 0) over the F1 cells;
- A_F2 = the same sum over the F2 cells;
- H = E[max(D, 0)].

Conditional Jensen gives max(0, E[D]) ≤ A_F1 ≤ A_F2 ≤ H. The test statistic is Δ = A_F2 − A_F1. I also compute a held-out (cross-fitted by problem) version of the F1 cell-sign rule. That version is a realizable lower bound on what F1 can achieve, and it can be compared with GATE-NC's +1.87 accuracy points for +1.88k tokens (C-0058).

To read the traces, I report per-cell finish reasons, token distributions, and how often the shorter attempt is truncated.

**3. Predictions.**

| | C-0047 true | C-0047 false (F1 already sufficient) | Shortness is only a termination proxy (C-0073, thread T01) |
|---|---|---|---|
| A_F1 | < 2.0 U | ≈ A_F2 | — |
| Δ = A_F2 − A_F1 | > 2.0 U | ≈ 0 | Δ shrinks to ≈ 0 when finish state is held fixed inside the F2 cells |
| Cross-fitted F1 rule versus GATE-NC | No better | Matches or beats it | — |

**4. Setup.** Stored rows only, read with the existing E-0047 loader. The **MDE is computed first:** 2.80·s_D/√276 from the per-problem bootstrap SE of the linear contributions m_z. Partition ceilings are nonlinear, so the MDE is a lower bound on the uncertainty of Δ. If the MDE for m_z is above 2.0 U, the test is underpowered and is not run.

**5. Known-answer check.** A synthetic panel with planted Δ = 3.0 U, built by making attempt-2 shortness informative only within the F2 cells, must be recovered inside its interval. A panel with Δ = 0 must give an interval that contains 0.

**6. Cost.** 0 GPU-hours, about 1 CPU-hour.

**7. Ledger consequences.**
- If Δ > 2.0 with A_F1 < 2.0, C-0047 is supported on MathConstruct. Part A methods then have to defer the decision: buy cheaply, then decide what to do using the terminal signal, for example by truncating the second attempt early. That is S2 material.
- If Δ ≈ 0, C-0047 is refuted there, and F1 gates like GATE-NC are near the ceiling.
- Either result also tells thread T01 whether shortness carries independent signal beyond termination. I won't test C-0073, because T01 owns it.

---

## Proposal 3: C-0048 distortion-enrichment audit, with a power model

**1. Target.** C-0048: the hindsight oracle prefers attempts that were misgraded or undercharged, which inflates the E-0035 headroom of 2.9–14.3 U.

**2. What is measured.** On Euler, I audit discordant ordered pairs the oracle selects against pairs it does not select, matched by problem where possible. For each pair I record gold and specification validity, grader correctness and missing token charges. The quantity is the difference in defect rates, δ = d_sel − d_unsel. From it I compute the headroom after correction.

**3. Predictions.**

| | C-0048 true | C-0048 false |
|---|---|---|
| δ | > 0 | ≈ 0 |
| Headroom after correction | Falls below 2.0 U | Stays above 2.0 U |

**4. Setup and power (to compute before running).** With 20 audited pairs per arm, clustered by problem (design effect of about 1.3 with 2 pairs per problem), a two-proportion test detects δ ≈ 0.40 at 80% power when the baseline defect rate is 0.1. Euler's recorded defect rate is low: the large defects were on OR and MathConstruct (E-0005 and E-0006). Only a large δ is therefore detectable. I would rank this audit higher on OR, where E-0006 found 20 defects in 40 sampled wrong answers, but OR is not part of the Euler question that Proposal 1 answers.

**5. Known-answer check.** Plant 5 known grader defects in a shuffled audit set. The auditor must flag them while blind to which arm each pair came from.

**6. Cost.** 0 GPU-hours, about 4 audit-hours.

**7. Ledger consequences.** If δ > 0 and the corrected headroom is below 2.0 U, C-0042 (the E-0035 headroom result) needs a validity caveat, and C-0057's ceilings are inflated. If δ ≈ 0, C-0048 loses ground and the headroom stands.

---

## Why the top proposal beats the others

Proposal 1's Stage 0 costs minutes, reads no labels, and settles the question that has blocked four iterations: whether Euler has enough failed first attempts for the ceiling and rescue tests to mean anything. If it stops, which the 6.8% calibration figure suggests is likely, the main thread moves to Proposal 2 with one measurement taken and no more redesign. If it passes, it is the only design that targets the Euler gap the operator asked about (Euler hindsight room of 55.5% at 10.9k tokens against ONE's 51.5% at 10.5k).

Proposal 2 probably has more scientific value, because it decides whether pre-purchase gating is a dead end on the family where gating works. But its MDE is unknown, so it should go second. Proposal 3 protects the validity of the headroom numbers, but on Euler it can only detect a large enrichment.

## Parking lot
- Repeat the C-0048 audit on OR, where defects are common.
- A cheap, terminal-signal-driven early truncation of attempt 2. This is a method, and only follows if Proposal 2 supports C-0047.