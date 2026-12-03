# Phase B blind review: iteration 45, S1 (Diagnose), main thread

**Summary.** Both candidates propose the same core experiment for the three focus claims: newly generated hinted and fresh second attempts on the 170 Project Euler problems, under matched execution conditions. The focus claims are C-0085 (open question: how a hinted second attempt differs from a fresh one), C-0088 (hypothesis: the historical hinted-versus-fresh gap is entirely an execution-condition artefact) and C-0048 (hypothesis: grading and cost errors inflate apparent headroom).

Candidate A is more useful for the project's next step.
- It gives a mathematical model with signed, quantitative predictions.
- It gives a computable launch rule.
- It replaces the underpowered accuracy endpoint with a more powerful answer-match endpoint.
- It adds a zero-GPU census of gold answers and problem statements.

Candidate B is careful but repeats the failure recorded at iteration 39: its design is not launch-ready. Its own admission inequality can be shown, by simple arithmetic, to fail almost surely. A has real but fixable flaws, chiefly a weak and misquoted revival test for graveyard entry G-0006 and the omission of the no-answer stratum from the hinted arm. I am fairly confident in this ranking. I checked the cited numbers against `experiment/results/report.json`, `inventory.json`, `prev/synthesis.md` and `poc/php_eul.py`.

---

## Candidate A: "MATCH-2" answer-match panel, Euler gold/specification census, historical PHP stratum decomposition

### 1. Fatal flaws
None that invalidate the main proposal. The most serious problems are listed below as fixable, because each can be repaired without changing the core design.

### 2. Evidence problems
- **The numbers check out.**
  - 1,020 stored attempts with 783 submitted, per `inventory.json`.
  - Single-attempt baseline (ONE): 51.47% accuracy at 10.50k tokens over six seed rotations.
  - Historical Progressive-Hint Prompting (PHP) run: 59.41% at 23.54k tokens, against ONE seed 5 at 51.76% at 9.99k tokens, per `report.json`.
  - That run used seed 73.
  - `tir_submit.py:180–184` does not charge the tokens of a failed try that is retried.
  - The old ONE reader credits final text without an explicit submission.
  - These last two points are recorded in `prev/synthesis.md`.
- **The derived numbers are consistent.**
  - The planning value MDE_W ≈ 0.13 (independent instances) to 0.20 (fully dependent) follows from 2.80·0.61/√172 and 2.80·0.61/√70. Here MDE is the minimum detectable effect, and MDE_W is the MDE for Δmatch_W, the gap in how often the hinted versus the fresh attempt repeats the first attempt's answer in stratum W.
  - The population MDE of 3.7–5.9 points follows from √(2E[p(1−p)]/680) with E[p(1−p)] between 0.06 and 0.15.
  - A labels s_D = 0.61 and the E[p(1−p)] bracket as planning values, not measurements. That is acceptable.
- **Citations are correct.** Both are real papers with correct ids: arXiv:2304.09797 (PHP) and arXiv:2310.01798 (*Large Language Models Cannot Self-Correct Reasoning Yet*). I have no fabrication concern.
- **The G-0006 revival condition is misquoted.** G-0006 is the retired idea that hint adoption is an adoption-only mixture mechanism. The graveyard's `revive_if` reads: "a two-component model (adoption + recomputation) predicts held-out **PERT** outcomes within 8 points." A restates this as "predicts held-out outcomes within 8 points" and claims that its half-split test "measures the condition." "PERT" refers to a specific perturbed-hint outcome set that A's experiment does not generate. So A's claim that the revival condition would be "met with evidence" is unsupported as worded.
- **Claim-id collision.** A proposes the new claim "**C-0103**", but C-0103 already exists in `knowledge/INDEX.md` ("Efficiency learning fails across unseen families"). The next free id is C-0104.

### 3. Fixable weaknesses
1. **The held-out M1 test cannot discriminate.**
   - M1 is A's model: with probability α the hinted attempt copies the first answer (A1); otherwise it recomputes like a fresh attempt.
   - The test fits α on half the problems and checks whether the other half's Δ_C and Δ_W fall within 8 points. Δ_C and Δ_W are the hinted-minus-fresh accuracy contrasts in stratum C (first attempt submitted and correct) and stratum W (first attempt submitted and wrong).
   - Each half has only about 35 problems with a W first attempt. With a per-problem difference SD near 0.5, the standard error of held-out Δ_W is about 0.5/√35 ≈ 0.085, so the 95% noise band is roughly ±17 points. An 8-point criterion therefore passes or fails mostly by chance.
   - Under M0 (no hint effect), the fitted α̂ ≈ 0 predicts zeros, which also pass.
   - Fix: drop the G-0006 revival from the ledger-effect table, or replace it with an interval-based calibration test that is powered to fail.
2. **The hinted arm leaves out the stratum where A's own theory puts the gain.**
   - A's identity says that under M1 a hinted round cannot beat keeping A1 on submitted first attempts, so any PHP gain must come from stratum N (no parsable submitted answer).
   - Yet A defines H (the hinted attempt) as "undefined" on N.
   - The real PHP template does act on N. `poc/php_eul.py` line 37 substitutes the literal `"unknown"` into "(Hint: The answer is near to {h}.)".
   - Fix: add an H-with-`unknown` arm on N. That is about 0.23 × 680 ≈ 160 extra attempts at m = 4, where m is the number of first-attempt blocks per problem.
3. **The endpoint change narrows what can be learned about C-0088.**
   - C-0088's registered prediction concerns the population **accuracy** contrast.
   - A's primary endpoint, Δmatch_W, rejects only A's stronger "M0" (the hint does not change the answer distribution at all).
   - A says this openly ("C-0088's accuracy-level statement stays imprecise"), which is to its credit.
   - Still, Δmatch_W > 0 has a high prior: an anchoring hint like "near to X" is likely to raise copying of X. Most of the information is therefore in the sign test against M3 (rescue by excluding the wrong answer) and in the size of α, not in rejecting M0. The synthesis should say so.
4. **The cost comparison mixes eras.**
   - First attempts come from stored seeds {1, 2, 3, 5}.
   - Arm costs are placed "next to the stored ONE point (10.50k)". That point inherits the uncharged-retry defect A itself cites.
   - A's last M1 row (a hinted round versus keeping A1) also compares a fresh attempt with a stored one, which is exactly the execution confound C-0088 is about.
   - Only the F-versus-H contrast is matched. Cost and keep-A1 comparisons should either use freshly charged first attempts, as B does, or be labelled descriptive.
5. **The M1 bound is not specific to hints.** "Cannot beat keeping A1 on C ∪ W" holds just as well for a fresh resample: its loss is −E[p(1−p)(1−s)], where p is a problem's single-attempt accuracy and s is the probability that a wrong attempt still submits an answer. The bound is correct, but it should not be presented as a hint-specific prediction.
6. **Proposal 2 overstates what a census can refute.**
   - Project Euler does not publish official answers, and the eulert block (pe943–pe992) consists of recent problems. So the census can validate statements and reader normalization, but not whether the gold answers are correct.
   - C-0048's own falsifier also requires a contribution-weighted correction with reconciled accounting, not just a zero defect rate.
   - Therefore "zero defects ⇒ C-0048's grading component refuted for Euler" is too strong.

### 4. Unique value (should survive into the synthesis)
- **Model M1 and its closed-form predictions.** Δ_C = α(1−f_C), Δ_W = −α·f_W, and Δa = α·E[p(1−p)(1−s)], where f_C and f_W are fresh-attempt accuracy in strata C and W, and Δa is the population accuracy contrast. With the competing hypotheses M0 (no effect), M2 (selective preservation: copying more often when A1 is right), M3 (rescue by exclusion) and M4 (termination: hints make attempts submit), this is a model with signed, falsifiable predictions, which is what rule 12 asks for.
- **The structural explanation for why earlier S1 rounds failed.** Adoption gains in stratum C and losses in stratum W cancel, which leaves Δa at roughly 1–4 points against an MDE of roughly 4–6 points.
- **The gold-light endpoint Δmatch_W**, with a launch rule computable before any GPU is used: m ∈ {4, 6} and MDE_W ≤ 0.18.
- **The zero-GPU census** with planted statement mutations as a known-answer check.
- **Known-answer and identity checks:** planted panels for the estimator, and in stratum C the reader-identity check ("F's answer equals A1" must match "F is correct").
- **The parking-lot idea:** buy a second attempt only when the first did not submit. It belongs to threads T05 (Part A frontier) and T02 (C-0060, the selector-versus-purchase question), and it connects this diagnostic to the methods objective.

### 5. Clarity
- "b_H" appears in the references section ("motivates the breakage term (b_H)"), but A never defines it. It looks like leftover notation.
- "PERT" is never explained.
- "m^F_z" is defined in notation, but its estimation in stratum C (where it equals f_C) should be stated explicitly.

---

## Candidate B: one fresh matched hinted-versus-fresh diagnostic

### 1. Fatal flaws
1. **The design fails its own admission rule, and B leaves the precision question open instead of computing it.**
   - B uses one block per problem at n = 170, a primary endpoint of population Δa, and a 4-point target. Its admission condition is 2.80·s_D/√170 ≤ 0.04, which requires s_D ≤ 0.186.
   - D takes values in {−1, 0, +1}, so s_D ≈ √P(D ≠ 0). The condition therefore needs fewer than about 3.5% of problems to be discordant between H and F.
   - With two roughly independent attempts per problem, P(discordant) ≈ 2E[p(1−p)]. Keeping it below 3.5% would need E[p(1−p)] below about 0.018. That is implausible with 51.5% mean accuracy and a recorded 3.3-point gain from a second attempt (ASC-2, 54.8%, against ONE, 51.5%). (This is my reasoning, not a measurement.)
   - B had the stored seeds to compute this and instead writes "No endpoint-compatible numerical s_D is supplied."
2. **It repeats the procedural failure the directives prohibit.**
   - The iteration-39 decision exists because S1 produced no launchable design. The directive says "a fifth unexecutable S1 is a failure".
   - The 12-03 pilot-tier directive says: short design, quick pre-flight, then run.
   - B's own conclusion is "not launch-ready", with an unknown GPU estimate. It offers no fallback design, even though the directive asks for up to six pilots.

### 2. Evidence problems
- No fabrication.
- The `unknown` missing-answer behaviour is verified in `php_eul.py`.
- The PHP citation is correct.
- The 6–12 GPU-hour figure is correctly marked as not inheritable.
- The brief's sentence "Source inspection confirms inconsistent submission requirements and missing failed-retry costs" rests on previous reviews recorded in `prev/synthesis.md`, not on an inspection made in this session. It should say so.

### 3. Fixable weaknesses
- **Weak theory.** The decomposition Δa = (1−p)(r_H − r_F) + p(b_F − b_H) is an accounting identity: r is the rescue rate on wrong first attempts and b is the breakage rate on correct ones. B says itself that it "describes outcomes without establishing an internal reasoning mechanism." The competing rows predict only zero or non-zero, with no magnitudes, so rule 12 is only weakly met.
- **Conditional contrasts have no power check.** The rescue and preservation contrasts have no precision assessment, though B notes they need one.
- **The `unknown` hint confounds strata.** Pooling `unknown`-hint problems into the primary population mixes "a hint sentence is present" with "the hint carries the first answer". B acknowledges this only for the removed random-number arm.

### 4. Unique value (should survive into the synthesis)
- **Fresh first attempts in each block.** This removes era confounding from the keep-A1 and cost comparisons and charges the first attempt's full cost. It fixes A's weakness 4.
- **Keeping stratum N with the real `unknown` hint.** This fixes A's weakness 2.
- **The signed correction identity** ΔU_recorded − ΔU_valid = 100·E[e_H − e_F] + 0.5·E[m_H − m_F], with the explicit warning that finding some errors does not establish inflation. Here e is recorded-minus-valid correctness, m is omitted cost in thousands of tokens, and U = 100·accuracy − 0.5·thousands of tokens.
- **The stale-artefact fixture:** dependent steps must refuse to run when a prerequisite deliberately fails, even if stale passing artefacts are present.
- **The three-point cost report:** keep A1, A1 + F, A1 + H, with the first attempt charged to both branches.

### 5. Clarity
Readable. However, "B's" restricted-model table never says what effect size would count as "distinguishable from zero", and the brief does not tell the PI that the design is expected to fail admission.

---

## Head-to-head
A is more useful for the next step. It turns the recurring admission failure into a computable launch rule with an endpoint whose planned effect (0.18–0.27) is comparable to its MDE (0.13–0.20). It also adds a zero-GPU census that rule 14 (evaluate the grader and gold labels first) asks for.

B's design, as specified, almost certainly fails its own admission inequality, and it leaves that unresolved for another round.

The synthesis should take A's model and endpoint plus B's fresh first attempts and `unknown`-hint coverage of stratum N. It should also drop A's G-0006 revival claim and its C-0103 id.

```verdict
preferred: A
fatal:
  A: []
  B:
    - "Not launch-ready again: admission requires s_D <= 0.186 at n=170 for a 4-point target, which arithmetic from the stored records shows is almost surely unmet with one block per problem, and B leaves the precision calculation open instead of computing it, contrary to the directive that a further unexecutable S1 is a failure"
fabrication_suspected:
  A: []
  B: []
```