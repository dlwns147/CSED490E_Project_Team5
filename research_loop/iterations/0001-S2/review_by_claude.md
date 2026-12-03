# Phase B: blind review of S2 candidates (iteration 1)

**What I checked.** I read both candidates against the bundle and the project record: E-0001, E-0002, E-0004, E-0012, E-0015 to E-0018, E-0022, E-0024 and E-0026, `host/PROOF.md` (§FALSE-STEPS relabel, T2 baseline), `kit_gen/BRIEF.md`, and `kit_gen/examples/*.lean` sizes. I fetched B's 8 new arXiv ids from their abstract pages. All 8 exist, with the titles B implies. A's citations are all in `refs.jsonl` with `verified: true`.

---

## Candidate A

### 1. Fatal flaws
None. Every factual claim I checked matches the record (see §2).

### 2. Evidence problems
- **No misreported numbers.**
  - 23/56 repairs are the artifact. [OBS:prev/synthesis.md]
  - The relabel: 29/40 standalone false, 8 not entailed in context, 1 unknown, 21 with an earlier false claim. [OBS:host/PROOF.md §FALSE-STEPS re-labelled]
  - E-0026 cap is 4 GPU-h. [OBS:E-0026/prereg.md:33]
  - Provenance adds +0.016 nats. [OBS:E-0018]
  - The calibration-flag conflict is real: `STATE.yaml` has `calibration_passed: true`, while `prev/decision.yaml` says "false until E-0026 re-audit". E-0026 has no results file yet. [OBS]
- **No new literature search.** "Closest work" for all three items uses only `refs.jsonl`. Item #1 cites two general benchmark-defect papers. It does not search for work on policies whose feedback comes from a noisy grader or reader, which is the narrower estimand A claims is open. A calls the novelty "provisional", which is honest but leaves the gap unverified. Directives 12-01 require the closest work to be verified by search.

### 3. Fixable weaknesses
- **The models are mostly identities.** Rule 12 asks for a model with a quantitative prediction a PoC can contradict. [INFER]
  - #1's ΔŨ − ΔU decomposition is an accounting identity.
  - #2's Pr(S_D) ≤ Pr(V_D) and the min-over-holes bound hold by construction.
  - Neither yields a number an experiment could contradict.
- **#1 is a near-duplicate of E-0026.** A says so itself ("avoid duplicating it"). The 0-GPU-h reconciliation is the gold-independent re-read that E-0026 and E-0025 already target. The information gain beyond the pending run is small. [INFER]
- **#2's cheapest experiment does not test #2's question.** The question is whether decomposition reduces search burden. The experiment re-validates the E-0023 annotations, which tests whether obligations are valid, not how hard the valid ones are. A admits that "comparative difficulty remains unknown". [INFER]
- **#3 is already answered prospectively.**
  - P-PHP is a decision rule driven by provenance. Its decision value was measured at about +1 U per seed, with break-even at about 0.9 points per kilotoken. [OBS:E-0015, E-0016]
  - The power note says an effect of about 1 U is below the MDE of 4.7 at n = 170. [OBS:E-0017]
  - A retrospective V_Z replay would re-estimate a quantity whose prospective value is known and sits below detectability. That is G-0007 territory. A notes the graveyard boundary but not that the decision value has already been measured. [INFER]
- **The ranking is entirely qualitative.** The stage asks for (significance × P(real)) / cost. A declines to give the numbers and explains why. That is acceptable, but it gives the synthesis less to work with.

### 4. Unique value (should survive)
- **The calibration-flag inconsistency.** `STATE.yaml` says calibration passed, but `prev/decision.yaml` and the synthesis make it depend on E-0026. This is a process defect the engine should fix before any S3 gate relies on calibration. [OBS]
- **Correct use of the E-0023 two-endpoint relabel.** Standalone-false is 72%, but not-entailed-in-context is only 20% [9, 36]. This bounds the charter's "60–70% false" summary, which B and CHARTER §6 both lean on. [OBS:host/PROOF.md]
- **#3's predictive value ≠ decision value distinction (V_Z).** This is a good criterion to apply to any future selector, even though #3 itself has low value. [INFER]
- **Evaluator-as-feedback identification (#1).** When the reader also produces hints or stopping, correcting final grades does not identify the corrected policy's U. This is a precise statement of a real confound for any PHP-family comparison. [INFER]

---

## Candidate B

### 1. Fatal flaws

**F1. P1's main conclusion ignores sequential stopping.**
- **The claim.** "No sampling, aggregation or selection method can meet §7" on Euler or MathConstraint, because "the best utility any selector over independent attempts can reach (even a perfect verifier) is at most about 2 U above PHP."
- **What B actually computed.** The frontier is max_k[pass@k − pass@1 − 0.5(k−1)t̄]. That is a **static, uniform-k** best-of-k. A perfect verifier is used sequentially: sample until an attempt is verified correct, up to a cap k. Expected cost is t̄·Σ_{j<k}(1 − pass@j), not k·t̄.
- **Recomputed with B's own inputs** (ZIBB a = 0.66, b = 0.27, π0 = 0.26 [OBS:E-0012]; hand arithmetic). [INFER]
  - <email> = 52.5, 59.9, 63.05, 64.9.
  - With cap k = 3, expected attempts are 1 + 0.475 + 0.401 = 1.88.
  - PHP's U is 59.4 − 0.5·23.5 = 47.65. [OBS:E-0001]

  | t̄ per attempt | Sequential oracle U | Above PHP |
  |---|---|---|
  | 8.9k | 54.7–54.9 | about +7.1 |
  | 10k | ≈ 53.7 | about +6.0 |
  | 11.5k | ≈ 52.3 | about +4.6 |

- **Calibrated to the observed pass@1.** The ZIBB fit overstates the observed one-attempt rate (50.0 vs 52.5). Shifting down by about 2.5 U still leaves the frontier at roughly +2 to +5 U, which straddles the Euler MDE of 4.7.
- **MathConstraint.** No MDE is computed for it (the s_D of 22 is Euler's). With one attempt at 91.5%, a sequential oracle pays for a second attempt on only about 8.5% of problems. B's "< 1 U" is again a static-k figure.
- **Consequences.**
  - The headline impossibility does not follow.
  - The proposed falsifier (static max_k) would test the wrong frontier.
  - The class B excludes (sequential acquisition with a stopping signal) is exactly the one the record's own reading points to: "extra attempts pay only on mid-p problems, which agreement / length signals partly identify." [OBS:E-0012 results, Reading (i)]

**F2. P2 treats an upper bound as a lower bound.**
- **The claim.** P2 calls itself "a proof-length lower bound set against the generation horizon", based on the sizes of the generator's emitted proofs (15–41 KB).
- **Why that fails.** The length of an existing proof is an **upper** bound on the minimal proof length. The emitter writes every polynomial out in full, and writes it repeatedly. [OBS:examples/g2_dev_060_pieces.lean, g2_dev_064_full.lean]
- **The bundle contains a counterexample.**
  - For the no-root statements, the emitter's proof is 5.7 KB. [OBS:wc g2_dev_076_full.lean]
  - Goedel proves all of them with a short Cauchy–Schwarz `nlinarith`. [OBS:E-0002]
  - So emitter size overstates the minimal length by a large factor where it can be checked.
- **The proposed test cannot settle it.** Tokenizing the 60 emitter proofs and regressing on degree measures how verbose the emitter is. It cannot falsify "no short proof exists". Only the 32k-cap rerun falsifier is informative. [INFER]

### 2. Evidence problems
- **P2's "every known… proof is 15–41 KB" rests on 3 files.** 60 dev G2 proofs exist [OBS:BRIEF.md Update 3], but only the 3 example files were measured; measuring the other 57 is B's own proposed experiment.
- **P2's "16k cap which also has to hold about 10k tokens of thinking".** 10.1k is the **mean total output per attempt**, including truncated ones. [OBS:E-0022 "mean 10.1k output tokens"; E-0002] It is not a measured thinking budget.
- **P1's "explains why every design so far ties PHP… about 15 methods".** Several tied methods are not selection over independent attempts: the menu, CP-SAT, MCOP/SWI and RECIPE. [OBS:graveyard G-0001, G-0003, G-0004] A selection frontier cannot explain those.
- **P1's core mechanism is already in the record but not cited as prior.** The E-0012 reading states the per-problem marginal-value law and the "price does not repay the low-p tail" explanation. This is internal rediscovery, a process failure listed in CHARTER §6.
- **P3's "decide +kernel 9/9 at 10⁴ vs Goedel 0/15".** The two numbers are on different populations: 9 periodic statements against 15 statements of all kinds. [OBS:BRIEF.md:33–34; E-0002] Like-for-like is Goedel on the 9 periodic.
- **Mild citation misattributions, not fabrication.**
  - arXiv:1811.11093 is the Budan–Fourier formalisation. It extends Isabelle's Sturm work but is not itself "a root-isolation library".
  - arXiv:2408.00724's abstract does not say "FLOPs".
  - All 8 ids exist with matching titles. arXiv:2606.28661 ("modal ceiling", identifiability gap) and arXiv:2611.06372 ("Priors, Not Policies…", static allocation is inverted-U) match B's descriptions.
  - arXiv:2611.06372 is close enough that P1's novelty is mostly about application.

### 3. Fixable weaknesses
- **P1.** Recompute three frontiers on stored rows with problem-clustered bootstrap CIs: static, sequential with an oracle stop, and sequential with each real stop signal (agreement, provenance, length). Compute an MDE for each family from its own s_D. This keeps P1's value as a feasibility screen. [INFER]
- **P3 and P4 use the held-out test rows (1,920) for problem discovery.** Even if the rows are never shown to the teammate, mining the frozen test split for hypotheses spends its held-out status. Use dev only (rule 16, selection is not population).
- **P4 needs one more step.** Its own arithmetic shows whole-proof sampling has U < 0 at this price, unless accuracy is above about 40%. On the proof side the baseline is beaten on U by abstaining (U = 0). B states the arithmetic but not this consequence for §7.
- **P5** is honestly conditioned on P1. Its premise needs the sequential frontier from F1, not the static one.

### 4. Unique value (should survive)
- **A priced-frontier feasibility screen for §7 (P1, once corrected).** This is the only item in either candidate that predicts in advance which method classes can possibly clear the MDE. It is cheap (about 1 CPU-h) and decisive.
- **U is degenerate on the proof side (P4).** Every 16k-token prover arm is below 0 on U at 0.5 per kilotoken, so a proof-population success under §7 needs a different cost regime or a far cheaper prover. This should go to the PI as a gate question, which is blocking under CHARTER §9. [INFER]
- **The size-parameter boundary on G1 (P3).** Success stops at the tactic or kernel limit (recursion depth is the commonest error, 236). The "for all N" period lemma is the capability no model produced (gpt-oss 0/36). [OBS:E-0002; BRIEF.md:52] This is cheap to check on dev and gives a sharp line for the teammate.
- **The 32k-cap rerun falsifier (P2 and P4).** Rerunning 40 truncated pairs at about 1 GPU-h separates "censored by the cap" from "doomed", and serves both P2 and P4.
- **Logits are the one trace channel the directive names that no record uses (P5).** [OBS:no logprob use in E-0001..E-0024 results]
- **New closest work, located and verified:** arXiv:2606.28661, 2611.06372, 2509.12603, 2603.12744 and 2505.18492.

---

## Head-to-head
B is more useful for the next step.
- B covers both tracks, gives numbers, and turns each problem into a cheap check that can be falsified. P1, P3 and P4 decide where §7 can be reached at all. Its two fatal flaws are repairable with the stored rows: use a sequential frontier, and test with a 32k rerun rather than emitter length.
- A is accurate but has low information gain: #1 duplicates E-0026, #2's experiment does not test its own question, and #3 was already measured as P-PHP (G-0007). Its models are identities, not predictions.
- Carry forward from A: the calibration-flag fix, the 20% context-entailment figure, and the V_Z decision-value criterion.

```verdict
preferred: B
fatal:
  A: []
  B: ["P1 frontier is static best-of-k; sequential oracle stopping with B's own ZIBB inputs gives ~+4.6 to +7 U over PHP (≈+2 to +5 after pass@1 calibration), straddling MDE 4.7, so 'no selection method can meet §7' is unsupported", "P2 treats generator-emitted proof length (an upper bound on minimal length) as a lower bound; the in-bundle no-root case (5.7 KB emitted vs Goedel's short nlinarith proof) contradicts it"]
fabrication_suspected:
  A: []
  B: []
```