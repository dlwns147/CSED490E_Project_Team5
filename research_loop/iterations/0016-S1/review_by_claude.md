I've reviewed both candidates. B is the more useful next step.

**Summary.** Both candidates propose a zero-GPU repair of E-0048 (the Project Euler failure-partition diagnostic, which stopped during synthetic calibration). I checked their numbers against `experiment/results/ka.json` (calibration results), `experiment/exec_stdout.md` (execution report) and `experiment/prereg.md` (the registration). B's numbers all match the records. B also uses a fact from the stored calibration that A misses: even with a repaired interval, the ceiling endpoint (the best utility gain available within the failure/normal split) is badly underpowered when process failures are rare. Neither candidate has a fatal flaw in its top proposal. B's Proposal 2 has an internal inconsistency that the synthesis must fix. I am fairly confident in the preference for B.

---

## Candidate A

**Fatal flaws.** None.

**Evidence problems.**
- A says "No numerical minimum detectable effect is presently established." That misses evidence the bundle already holds. `ka.json` shows the q = 0.05 ceiling configuration ("KA4 cfg3", failure probability 5%, planted ceiling 3.0 utility units) detecting a lower bound above 2.0 in only 6.8% of 500 panels. In the q = 0.5 configuration (cfg1) detection is 96.6%. So the power problem is already measured for the rare-failure case. A never mentions it.
- A's other tags are supported. The registered 170 problems, seeds 1–6, the 40-pair audit cap and the list of audit safeguards all appear in `prereg.md` and `audit_codex.md`. A cites no external papers, so there is nothing to check for fabrication.

**Fixable weaknesses.**
1. **The repair fixes whether the interval is defined, but not whether it can detect anything.** A proposes reporting the rescue contrast R as the full range [−1, 1] whenever any bootstrap replicate has an empty group. R is the difference in rescue rate between failed and normal wrong first attempts. At q = 0.05 that full range would be reported in about 41–43% of panels. Those panels can never count as detections. The ceiling endpoint stays at 6.8% detection regardless. A's plan could therefore pass calibration and then run an endpoint with almost no chance of informing C-0059 (process failures predict useful second attempts).
2. **There is no step that measures the real failure rate before committing.** A's outcome table goes straight to infeasible, imprecise, supported or falsified. It lacks the cheap gate of first measuring how often Euler first attempts actually fail.
3. **A's probability formula is correct, and the synthesis should keep it.** A gives P(at least one bootstrap replicate omits the failure group) = 1 − [1 − (1−k/n)^n]^B. As a check: with n = 170, k ≈ 8.5 and B = 2,000, this gives roughly 0.29. Adding the variation in k from panel to panel makes the observed 0.41–0.43 plausible. This is reasoning only; I did not simulate it.

**Unique value.**
- The derivation above. It explains why the old "unresolved" rule gets stricter as B grows, and it gives a quantitative prediction about the instrument.
- Careful scoping. A states that the ceiling is an oracle bound, not a deployable policy, and that the six seed rotations are not independent replications.
- A clear rule for counting a full-range interval: it counts toward coverage, never toward detection.

**Clarity.** The text is mostly clear. Terms like "ASC-2" and "Progressive-Hint Prompting" are named but not explained. "The existing scoped falsifier" is cited without being restated.

---

## Candidate B

**Fatal flaws.** None in Proposal 1, the top-ranked proposal.

**Evidence problems.** None found. I verified each of these against the files:

| B's number | Where it is in the records |
|---|---|
| 41–43% of panels unresolved at q = 0.05 | `exec_stdout.md` table: 0.428 and 0.414 |
| 95–96% coverage among resolved panels | `exec_stdout.md`: 0.948 and 0.962 |
| 6.8% detection of a planted 3.0-unit ceiling at q = 0.05 | `ka.json`, "KA4 cfg3", together with `prereg.md` step 4 |
| ONE baseline (keep the first attempt) at 51.5% accuracy and 10.50 thousand tokens | `prereg.md` step 3 |
| Shorter attempt correct in 0.661 of discordant pairs, interval [0.545, 0.770] (C-0054, MathConstruct) | present in the claims ledger |

B cites no external papers.

**Fixable weaknesses.**
1. **Step 0's stopping rule depends on more than the failure rate.** B stops if a planted 3.0-unit ceiling would be detected less than 50% of the time at the observed failure rate. But power also depends on the planted effect sizes. The registered q = 0.05 configuration plants an implausibly large mean gain of 60 utility units in the failure cell. The rule must fix the planted means and the noise before Step 0 runs. Otherwise the stop can be tuned after the fact.
2. **Step 0 stops on ceiling power alone.** The rescue contrast R has its own power, which should be gated separately. Calling C-0059 "infeasible" when the design is underpowered is acceptable under project rule 15 (infeasible, falsified and imprecise are kept apart). But the ledger wording should say it was "not run because underpowered", not "infeasible" as though execution had failed.
3. **The new interval needs more justification.** B replaces the bootstrap with a cluster-adjusted Newcombe interval (Wilson score limits per arm, effective sample size divided by a design effect). The design effect is estimated from six seed rotations that are not independent, as both candidates themselves say. B's claim that the undefined rate falls below 5% holds for the synthetic panels: 0.95^170 ≈ 2×10⁻⁴. On real data it requires at least one wrong first attempt that also failed. Coverage still has to be calibrated, and B does require that through KA6′, its new known-answer check.
4. **Proposal 2 contradicts itself.** It defines V = 100(1−Y1)Y2 − 0.5·K2, which credits the correct answer whenever attempt 2 is right. That is oracle selection. A_early uses V, but A_term uses the shorter-attempt rule. A_term can then fall below A_early, which breaks the claimed ordering A_early ≤ A_term. As written, the information-timing comparison mixes up "when the information arrives" with "oracle versus shorter-attempt selection". The fix is to use the same selector on both sides. The proposal also relies on the C-0046 relation p(1−p)(2r−1), which belongs to thread T01 (Part B, RL training), and calls C-0044 "already rejected" without checking that here. I did not verify the C-0044 status either.
5. **Proposal 3 is underpowered, and B says so.** B states that only enrichment of about 30 points is detectable with 20 pairs per group.

**Unique value.**
- B is the only candidate that notices the power problem already in the stored calibration (6.8% detection).
- An outcome-blind count of the failure rate before any correctness label is read. It is cheap and decisive, and it cannot bias the outcome because the failure flag is observable before attempt 2 is bought.
- B reports three numbers separately: coverage among defined intervals, the undefined rate, and power.
- B checks the graveyard explicitly. G-0002 (more runtime for timed-out Euler sessions, 0 hits in 84 replays) is a different intervention from a fresh second attempt, so Proposal 1 does not revive it.
- B gives an outsider-readable table of the focus claims.

**Clarity.** Good overall. "OWN-EF" and "GATE-NC" are only partly explained. "PHP" (Progressive-Hint Prompting) is never spelled out.

---

## Head-to-head

Both repair the same instrument. B goes further: its outcome-blind Step 0 can settle whether the C-0059 question is answerable at 170 Euler problems within minutes, and B's numbers match the records. A's [−1, 1] repair is principled. Its omission-probability derivation should be kept, but A's plan could pass calibration and still run an endpoint that detects a real 3-unit ceiling only 6.8% of the time. The synthesis should take B's Proposal 1, fix the planted effect sizes in Step 0, gate the rescue contrast separately, and fix B's Proposal 2 to use the same selector on both sides before ranking it.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```