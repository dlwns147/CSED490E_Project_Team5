# S1 Diagnose — Iteration 16, main thread (Part A, standard no-check setting)

## Summary

The previous experiment, E-0048 (the Project Euler failure-partition diagnostic), was stopped before it touched any real data. Its rescue-rate interval could not be formed in 41–43% of synthetic panels when only 5% of first attempts fail. Among the panels where it could be formed, coverage was fine at 95–96%. The ceiling calibration also showed a second problem that the stop decision did not name: at a 5% failure rate, a planted 3.0 U ceiling (U = 100·accuracy − 0.5·thousands of tokens) is detected only 6.8% of the time [OBS:experiment/results/ka.json]. So even after the interval is repaired, the scientific question may be underpowered if process failures on Euler are rare. We don't know how rare they are.

I propose three 0-GPU diagnostics, ranked by information per unit cost:

1. A repaired E-0048 that first counts the failure partition, without looking at outcomes, and decides from those counts whether the endpoint is powered.
2. A test of C-0047 (late-arriving information) on MathConstruct, where an informative terminal signal is already known.
3. A bounded test of C-0048 (grading/cost distortion) on the Euler pairs that the hindsight oracle would actually select.

None of these proposes a method. I am fairly confident in the ranking. I have low confidence in any predicted magnitude, because no Euler failure counts have been computed yet.

## Focus claims

| ID | What it says (one line) | Status |
|---|---|---|
| C-0047 | Information that predicts whether a second attempt pays arrives mainly after the decision to buy it. Pre-purchase features are weak; terminal traces are strong. | hypothesized |
| C-0048 | Recorded correctness or cost differs from valid correctness or full cost. Hindsight selection preferentially picks misgraded or undercharged attempts, which inflates headroom. | hypothesized |
| C-0057 | How large are the hindsight ceiling H_D, the first-attempt partition ceiling A_Z and a cross-fitted cell rule for the "buy attempt 2, keep the shorter" utility change D, on Euler, MathConstruct and OR? | open question |
| C-0059 | On Euler, wrong first attempts that end in an observable process failure (timeout, truncation, code error, no parsable answer) are rescued by attempt 2 at least 10 points more often than first attempts that submitted a wrong answer. | hypothesized |

Nothing below re-proposes a graveyard entry. Two neighbours are relevant: G-0002 (more runtime for timed-out Euler sessions, 0 hits in 84 replays) and G-0007 (provenance-gated PHP, imprecise at n = 170). Proposal 1 measures rescue by a *fresh* attempt, not by extended runtime, so it does not revive G-0002 [INFER].

---

## Proposal 1 — E-0048R: a failure-partition diagnostic that is count-gated and stays defined for rare groups (Euler)

**Targets:** C-0059 and C-0057 (Euler cell), with C-0048 as a validity limitation. Part A, standard no-check setting.

### Step 0: an outcome-blind feasibility count (new, cheapest step)

Before any correctness label is read, count four quantities from the stored traces of `tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl`:
- n_F: the number of first attempts with an observable process failure;
- the number of distinct problems containing such a failure;
- the per-problem failure frequency;
- the share of attempts whose failure metadata is unknown.

Z (failure versus normal) is a pre-purchase observable, so counting it cannot bias the outcome endpoint [INFER].

Then compute the power of the registered ceiling endpoint at the observed q with the existing simulation harness, which is already calibrated (ka.json). The rule is fixed now:
- If the planted-3 U detection rate at the observed q is below 50%, C-0059 is recorded as **infeasible at this sample size**. The diagnostic stops, and that statement is the finding.
- Otherwise, proceed to Step 1.

### Step 1: a repaired rescue interval

Replace the percentile bootstrap of R = P(Y2=1 | Y1=0, failure) − P(Y2=1 | Y1=0, normal) with a **cluster-adjusted Newcombe hybrid score interval** for a difference of proportions:
- Wilson limits per arm;
- effective n per arm = number of contributing problems, divided by the design effect estimated from within-problem rotations.

This interval is defined whenever each arm has at least one contributing problem. Arms with zero problems are reported as "not estimable", a separate outcome from "not detected".

Calibration then reports three numbers separately: coverage among defined intervals, the undefined rate, and power.

### What is measured

Equal-weight per-problem averages over six cyclic seed rotations:
- m_failure and m_normal, the mean utility change D from buying attempt 2 and keeping the shorter one, within each failure cell;
- A_Z = max(m_F, 0) + max(m_N, 0), the partition ceiling;
- H_D = E[max(D, 0)], the hindsight ceiling;
- R, the rescue-rate difference;
- finish reasons, truncation, error kinds and token counts per cell, and matched baseline rows (ONE, ASC-2, PHP).

### Predictions

| Hypothesis | Step 0 | R | A_Z vs 2.0 U |
|---|---|---|---|
| C-0059 true | q clearly above 5% | lower limit ≥ 0.10 | lower limit > 2.0 |
| C-0047 restricted to this partition | any q | interval includes 0 | upper limit < 2.0 while H_D > 2.0 |
| Rare failures (an alternative not yet in the ledger) | q ≤ 5%; power < 50% | — | not estimable; the stop is the result |
| C-0048 dominant | any q | — | A_Z changes class after audit-corrected labels |

The hypotheses differ at Step 0 or at Step 1, so the experiment is informative.

### Known-answer checks

- Reuse the passing algebra and ceiling checks KA1–KA4.
- New KA6′: at q ∈ {0.05, 0.5} and r ∈ {0, 0.2}, the Newcombe interval must cover in at least 90% of *defined* panels, with the undefined rate reported. At q = 0.05 with 170 problems, the undefined rate should fall below 5% [INFER], because the interval needs only a single failed-and-wrong first attempt per arm rather than one per bootstrap replicate.
- Reproduce ONE at 51.5% accuracy and 10.50k tokens.

The analysis-path repairs listed by the auditor are prerequisites:
- propagate exit status;
- enforce lineage hashes;
- charge full costs;
- ingest audit corrections;
- report matched baselines.

**Cost:** 0 GPU-h, at most 4 CPU-h, and Claude's audit capped at 40 pairs, as in the E-0048 registration.

### Effect on the ledger

| Outcome | Ledger change | Next stage |
|---|---|---|
| Step 0 stop | C-0059 marked "infeasible at n = 170 Euler" | Proposal 2 becomes the lead |
| R lower limit ≥ 0.10 and A_Z lower limit > 2.0 | C-0059 candidate support | S2 gap review, then S3 for a failure-gated re-solve compared with PHP |
| Falsifier met | C-0059 weakened | S2; the Euler gap is then not in this partition |
| Imprecise | No change | S1 |

---

## Proposal 2 — the information-timing test for C-0047 on MathConstruct (stored OWN-EF, 276 instances, 12 seeds)

**Targets:** C-0047 and C-0057 (MathConstruct cell). Part A, standard no-check setting.

**Why MathConstruct.** It is the only family with an audited informative terminal signal: the shorter attempt is correct in 0.661 of discordant pairs, interval [0.545, 0.770], from C-0054 (E-0040). That makes "terminal information exists" a given there, so the experiment isolates the *timing* question. On Euler, both kinds of information could be absent at once, and the result would not discriminate [INFER].

### What is measured

Two finite, prespecified information sets, each with exactly one pre-registered partition (no fitting):
- F1, available before purchase: the first attempt's token tercile (3 cells), crossed with whether it finished normally (2 cells).
- F2, terminal: F1 plus whether attempt 2 is shorter.

Measured quantities:
- A_early = Σ_z P(z) max(E[V | z], 0) over F1, where V = 100(1−Y1)Y2 − 0.5·K2 is the value of buying attempt 2 when the right answer could then be selected;
- A_term, the same quantity with selection by the shorter rule inside each F2 cell;
- H_2 = E[V₊], the hindsight ceiling.

The accounting identities max(0, E[V]) ≤ A_early ≤ A_term ≤ H_2 are checked on every row.

The design adds two ways of reading the traces that the ledger does not have yet:
- for each cell, the token distribution of rescued versus double-failure second attempts;
- finish-reason mix per cell.

### Predictions

| Hypothesis | A_early | A_term − A_early |
|---|---|---|
| C-0047 (late information) | upper limit < 2.0 | lower limit > 0 and A_term lower limit > 2.0 |
| Early information suffices (the negation) | lower limit > 2.0 | interval includes 0 |
| Difficulty only (C-0044, already rejected on MathConstruct) | ≈ max(0, E[V]) | ≈ 0 |

The C-0046 model gives a prediction we can check. If F1 cells mainly sort problems by difficulty p, A_early approximates E[(100 p(1−p)(2r−1) − c)₊] with r = 0.66, which is evaluable from the stored per-problem frequencies by leave-pair-out estimation [INFER]. A large gap between the measured A_early and this model value would itself be an observation.

**Known-answer check.** On synthetic panels with planted A_early = 0 and A_term = 3 U (and the reverse), using 276 clusters and the Newcombe-type intervals of Proposal 1 for any rate, coverage must be at least 90% and the undefined rate must be reported.

**Power check before any run.** Compute s_D from the stored rows of GATE-NC (E-0047, the token gate plus shorter-attempt selector), which already covered this population. The MDE is 2.80·s_D/√276. If it exceeds 2.0 U, the design is redesigned, not run.

**Cost:** 0 GPU-h and about 2 CPU-h. The 12 seeds allow 12 cyclic rotations.

**Effect on the ledger:** a prediction row 1 result supports C-0047 on MathConstruct, which feeds T01 (Part B, RL training). If timing matters, a label-free reward must be computed at the terminal state, not before. A prediction row 2 result weakens C-0047 there and sends S2 toward pre-purchase gates.

---

## Proposal 3 — enrichment of distortion in hindsight-selected Euler pairs (C-0048)

**Targets:** C-0048, which underlies the validity of all the hindsight numbers (E-0035, 2.9–14.3 U).

**What is measured.** Claude audits a stratified sample, blinded to stratum:
- 20 Euler ordered pairs that the hindsight oracle selects (D > 0);
- 20 pairs it does not select.

For each pair, the audit records:
- gold and grader validity;
- whether the answer depends on the specification;
- tokens that were not charged (for example, unlogged tool output).

The quantity reported is the defect-rate difference between the two strata, together with the corrected-minus-recorded change in H_D. Codex reviews the audit records but does not label.

| Hypothesis | Defect rate in selected minus unselected pairs | Corrected H_D |
|---|---|---|
| C-0048 true | clearly > 0 | drops by an amount that removes the margin over 2.0 U |
| Distortion negligible | ≈ 0 | within audit uncertainty |

**Known-answer check.** Five pairs with planted grader defects (a known gold mismatch) are mixed in blind and must be flagged.

**Cost:** 0 GPU-h, about 4 person-hours.

**Limitation.** With 20 per stratum, only large enrichment (around 30 points) is detectable [INFER], so a null result is "imprecise" and not "falsified". The share of oracle-selected pairs on Euler is also small. For both reasons this proposal ranks third.

---

## Why the top proposal beats the others

- **Proposal 1 resolves the unresolved fatal issue that both models named in the last decision, and it costs almost nothing up front.** Its Step 0 is a single outcome-blind count. If Euler process failures are rare, Step 0 ends C-0059 as infeasible on n = 170, an honest and final answer, within minutes instead of another full registration cycle. That matters because four previous S1 iterations failed on designs that could not be executed.
- **Proposal 2 has higher scientific value if it runs**, and it informs Part B. But it depends on an MDE that has not been computed, so it is second.
- **Proposal 3 protects validity but is underpowered at a feasible audit size.**

The decisive unknown for everything above is q, the Euler first-attempt failure rate. The cheapest check is Step 0 of Proposal 1.

## Parking lot

A fresh-attempt rescue on Euler process failures could become a label-free shaping signal for T01, the Part B RL training thread. It does not belong to this thread.