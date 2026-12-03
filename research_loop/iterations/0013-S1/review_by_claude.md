# Phase B blind review, iteration 13, stage S1 (Euler no-check acquisition gap)

**Summary.** Both candidates propose the same top experiment. It is a 0-GPU pass over the stored Project Euler attempts: 170 problems, seeds 1–6, paired by seed rotation. It sorts first attempts by an observable failure kind and measures how much utility a gate could gain by buying a second attempt only in some groups. Utility is U = 100·acc − 0.5·ktok. The pass is meant to test C-0059 (process failures are rescued more often than submitted wrong answers) against C-0047 (the useful information arrives only after purchase), C-0048 (grading or cost distortion) and C-0061 (the learned gate is underpowered at n = 170).

Neither candidate has a fatal flaw, and I found no fabricated citations; neither cites any paper. I checked the code-path statements in B against the repository, and they are accurate. B's inference plan for the nonlinear ceiling is correct where A's is not, so I prefer B by a modest margin. A contributes several concrete controls that should survive into the synthesis.

---

## Candidate A

### 1. Fatal flaws
None.

### 2. Evidence problems
- No citations, so there is nothing to suspect of fabrication.
- The figures "51.5% at 10.50k" for ONE (one attempt) and "55.5% at 10.92k" for the hindsight arm match the iteration-12 synthesis.
- A says the code path is "the existing E-0047 reader". It does not name the file, which is `poc/stratledger.py`, called by `poc/gate_nc.py`. This is a minor gap, not an error.

### 3. Fixable weaknesses
- **Ceiling inference is biased near zero.** P1 bootstraps the population partition ceiling A_Z = Σ_z P(z)·max(E[D|z], 0) directly. Its only coverage check is that "the bootstrap interval must cover 3.0" on one synthetic panel. A percentile bootstrap of a positive-part maximum is biased upward when a cell mean is near 0, and one planted value does not test coverage when cell means are zero. B's fix should replace it: build simultaneous intervals for the linear cell terms E[1{Z=z}·D], then take Σ max(L_z, 0) and Σ max(U_z, 0).
- **One prediction is assigned to the wrong claim.** In the P1 table, the "late information" column (C-0047) predicts R_fail − R_wrong ≈ 0 ± 5 pp. Here R_fail and R_wrong are the rates at which a fresh second attempt is correct after a process failure and after a submitted wrong answer. C-0047 says information available before purchase predicts payoff poorly. It is compatible with a large rescue gap if the process-failure cell is small, so the ceiling A_Z still stays below 2 U. C-0047's own registered prediction is H > 2 and A_early < 2, where H is the hindsight ceiling and A_early is the ceiling using only pre-purchase information. The R row therefore separates C-0059 from "no failure-kind effect", not from C-0047.
- **P3's null model is not a wrong-answer model.** The collision test "permutes wrong answers across seeds of matched problems". Different problems have different answer spaces, so a collision rate under a cross-problem permutation has no clear meaning. The iteration-12 synthesis dropped this test until an explicit wrong-answer distribution and an independent-lineage comparator exist. A's permutation null supplies neither, so P3 should stay deferred.
- **P1 is large.** Its seven sub-measurements (eligibility, cost reconciliation, partition, ceilings, rescue rates, power with relearning, blinded audit) approach the size the directives warn against. Four earlier S1 iterations failed to lock because their designs were too large. The audit sample size is "every discordant pair in positive cells", which is unbounded before the data are read.
- **The 3-cell partition is fragile.** If the middle cell has fewer than 15 problems, it merges into the first. The rule depends only on unlabelled counts, which is fine, but A should state that the counts are frozen before labels are read.
- **P2 has a GPU fallback (4–8 GPU-h, unverified).** It is fine as a fallback, but A should say it runs only after P1 passes eligibility and power.

### 4. Unique value (keep in the synthesis)
- **Difficulty control for the rescue contrast.** A reports a leave-pair-out estimate p̂ beside each R_k. Under C-0046 (independent attempts), R_k ≈ the cell's mean p, so a difficulty difference between cells would otherwise look like a failure-kind effect.
- **Exact baseline reproduction.** The reader must reproduce the E-0047 ONE row (51.5% at 10.50k) before any new number is read.
- **Explicit cost reconciliation.** K₂, the second attempt's fully charged cost in thousands of tokens, is recomputed from every charged stage and compared with the recorded count.
- **Ledger effect for C-0061.** If the MDE exceeds 2 U, the next design should use more attempts per problem rather than more problems.

### 5. Clarity
- The notation is defined up front, and the IDs are mostly explained.
- "Zsub", "S_conf" and "H5 / C-0051" in P2 are introduced in passing. C-0051 means the trace signal identifies a stronger seed block or continuation state rather than a better attempt; A should say so at first use.

---

## Candidate B

### 1. Fatal flaws
None.

### 2. Evidence problems
None found. I checked three code statements against the repository:
- **The current gate code does not relearn inside the bootstrap.** B says `gate_nc.py` "bootstraps already-computed held-out differences without relearning". In `poc/gate_nc.py`, `crossfit()` selects the threshold τ once per fold, and `boot()` then resamples the fixed per-problem results. B's correction is necessary for the C-0061 power computation.
- **The PHP comparison uses the seed-5 rotation only.** This matches the E-0047 prereg.
- **The confidence script points at seed pairs 14/15 and 16/17.** This matches `poc/prov_conf_offline.py`. B correctly adds that a code reference does not show that those records are eligible.

### 3. Fixable weaknesses
- **No difficulty control for the rescue contrast.** B notes that R "does not establish a causal effect … groups can differ in problem difficulty", but gives no control. A's leave-pair-out p̂ should be added.
- **The C-0048 prediction is vague.** "Correcting labels and costs removes the margin" names neither the audit sample size nor a contrast in defect rates. A's concordant-control comparison should be added: if C-0048 holds, discordant pairs show more grading defects than concordant pairs.
- **Calibration and audit are open-ended.** "Repeated coverage and power checks" on four synthetic families is correct in principle. It needs a fixed replicate count and a coverage criterion, for example ≥ 90% nominal at 500 replicates, to be executable as written. The audit sample size is also unspecified.
- **No reproduction step for the recorded ONE row.** "Never purchasing reproduces ONE exactly" is an identity check. Reproducing the recorded E-0047 ONE row (51.5% at 10.50k) is the stronger known-answer test.
- **"Proceed to S2" may conflict with the stage plan.** It should be checked against the decision rules; the claim ledger implies that a supported result leads to method design.

### 4. Unique value (keep in the synthesis)
- **Valid inference for the nonlinear ceiling.** Simultaneous problem-clustered intervals for the linear terms m_z = E[1{Z=z}·D] are propagated to [Σ max(L_z, 0), Σ max(U_z, 0)]. Both partitions belong in the same simultaneous family. B also states that the result is only as valid as the component intervals.
- **Two separate frozen partitions.** One is failure versus normal submission, with failure taking precedence when an attempt also submits an answer. The other is answer submitted versus no parsable answer.
- **Missing metadata counts as unknown, not as normal completion.** A complete-record subset is reported separately, as a selected population.
- **The correct C-0047 prediction.** C-0047 predicts H > 2 but A_failure < 2. A "powered upper bound below 2" refutes only this partition.
- **A warning about the confidence data.** CONF-TAIL selects the attempt with the higher mean log-probability over its final tokens. Its confidence values from seeds 16/17 must not be spliced onto seeds 1–6. In the C-0060 selector contrast, acquisition cost cancels.

### 5. Clarity
- The summary is clear, and the IDs are explained at first use.
- The LaTeX-heavy notation is precise but harder to scan in a terminal.
- The "Explanation / Prediction" tables are good. The C-0048 row needs a number.

---

## Head-to-head
Both converge on the same correct first experiment, so the choice is about whether it will run correctly. B gets the statistics of the nonlinear ceiling right. It also identifies, correctly as verified in the code, that the existing bootstrap cannot give C-0061's power, and it assigns C-0047's prediction correctly. A's direct bootstrap of A_Z and its mis-assigned "R ≈ 0 under late information" row would both mislead the readout. A's leave-pair-out difficulty control, exact reproduction of the ONE row, and concordant-control audit should be merged into B's design. A's P3 should stay deferred.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```