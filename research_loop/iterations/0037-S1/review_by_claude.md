I read both candidates and checked their key facts against the ledger, the directives and the E-0049 record. My blind review follows.

# Blind review — S1, iteration 37 (main thread)

**Summary.** Both candidates propose the same top experiment. It is a matched panel on Project Euler (170 problems, gpt-oss-120b, no-check setting) that compares a second attempt shown the first answer ("hinted", H) against a fresh second attempt (F). It targets C-0085 (the open question of how hinted and fresh second attempts differ) and C-0088 (the hypothesis that differences in execution conditions alone explain the historical gap). Both use the same exact rescue/preservation decomposition of Δa = E[Y_H − Y_F]. Candidate B is more useful. It turns the precision and cost gaps that last iteration's synthesis called blocking into explicit formulas, a calibration stage and a stop rule. Candidate A names those gaps but leaves them open, with "Estimated GPU-hours: unknown." B has one real flaw in its third proposal. I am fairly confident in this verdict.

I checked these facts against the bundle:
- The Euler figures B quotes match the 12-02 operator lines in `process/directives.md`: the +7.6-point historical PHP-vs-single-attempt gain, ONE ≈ 10.5k tokens and the 16 GPU-h per-experiment cap.
- B's statement that the 12-03 user directive prefers fresh, fully logged generation also matches `process/directives.md`.
- E-0049's failure (outputs cut to 300 characters, retry costs never logged) matches `experiment/exec_stdout.md`.
- The PHP citation arXiv:2304.09797 ("Progressive-Hint Prompting Improves Reasoning in Large Language Models") is verified in `knowledge/literature/refs.jsonl`.
- I recomputed B's MDE table, 2.80·sqrt(q(1+(m−1)ρ)/m)/sqrt(170). For example, q = 0.30 with m = 1 gives 11.8 points, and q = 0.20 with m = 4 and ρ = 0.3 gives 6.6 points. Every cell is correct.

---

## Candidate A

**Fatal flaws.** None. The design is sound and avoids the three fatal errors the last synthesis listed:
- calling one hinted continuation "PHP";
- using the historical PHP gain as the power prior;
- treating a failure to remove a margin as falsifying distortion.

**Evidence problems.** None found. A makes no FACT citations, and its OBS tags point to the files that contain those facts.

**Fixable weaknesses.**
1. **It does not resolve the blocking gaps.** The last synthesis stopped the panel because both the cost and the per-endpoint precision were missing. A says the MDE "must be established", gives "Estimated GPU-hours: unknown" and repeats the 16 GPU-h cap as a ceiling. That breaks the stage requirement to estimate GPU-hours. It also breaks rule 11, which asks for a computed detectable effect before any run. Without a calibration step with a defined size and stop rule, this is likely to produce another S1 that cannot be executed, a failure mode the 12-02 directive names.
2. **The predictions are qualitative.** The table says only that a "sufficiently precise nonzero contrast contradicts" pure confounding. It gives no adoption channel or termination channel, so the run gives fewer ways to tell the hypotheses apart.
3. **Proposal 2** (an audit of grading distortion on the fresh panel) leaves the validation cost and sample size "unknown." Its formula ΔU_recorded − ΔU_validated = 100·E[e_π − e_b] + 0.5·E[m_π − m_b] is correct and useful, but it has no plan behind it.
4. A ranks the proposals by "expected scientific information, not measured information per GPU-hour." That openly drops the ranking criterion the stage asks for.

**Unique value.**
- The signed-distortion identity for the difference in U between two arms. It shows that the mere presence of defects does not fix the sign of the bias, and it should be carried into the synthesis.
- The rule that hindsight selections must be recomputed after label correction, rather than correcting only the winner that was originally selected.
- Scoring a missing final answer as incorrect, and recording first attempts with no answer instead of silently dropping them.

**Clarity.** Good overall. ONE, ASC-2 and PROV2 get only brief glosses, and the phrase "useful-effect margin" in Proposal 2 is never given a value.

## Candidate B

**Fatal flaws.** None for the top proposal. Proposal 3 has a decision-rule flaw that would be fatal if it ran as written. Its prediction table maps "corrected accuracy headroom stays ≥ 2 U" to "C-0048 false". (C-0048 is the hypothesis that grading defects and omitted costs inflate the apparent headroom.) B itself notes that the cost half of C-0048 cannot be tested from stored rows, because retries were never logged. So a surviving accuracy margin cannot falsify C-0048. This repeats the error the last synthesis called fatal: "Declaring distortion falsified whenever an audit fails to remove the margin."

**Evidence problems.**
- C-0094 (grader errors in Euler discordant pairs) is about label flips that create an apparent within-pair trace signal. Folding it into the "grading artefact" row for Δa stretches the claim a little, though it is not wrong.
- The tokens-per-attempt figure (~11k) and the throughput (1–2k tokens/s per GPU) are tagged SPEC, which is honest. A 120B model probably needs several GPUs per server, so the per-GPU throughput figure should be stated per server.

**Fixable weaknesses.**
1. **The Stage-2 gate is arbitrary.** The ≤ 6-point gate is a "stated practical target", not a derived plausible effect. B admits this. The synthesis should say how a 6-point Δa would map to a U gain greater than 2 for a method.
2. **Stage 2 may never run.** On B's own illustrative table, even q = 0.20, m = 4 gives 6.6 points, which is above the gate. (q is the H/F discordance rate, ρ is the within-problem correlation and m is the number of first attempts per problem.) The proposal should say plainly that the likely outcome is "stop and park", and should price that outcome when it computes information gain.
3. **The calibration stage is too small for ρ.** 40 problems × m = 2 gives only a rough estimate of ρ. Stage 1 should report a confidence interval for ρ and use its upper bound when it recomputes the MDE.
4. **Proposals 2 and 3 have no MDE.**
   - Proposal 2's rescue gap depends on an unknown count of process failures.
   - Proposal 3's 30 discordant vs 30 concordant pairs give a very wide interval for a difference in defect rates.
   Rule 11 asks for a computed MDE even for 0-GPU analyses. Otherwise they should be labelled descriptive.
5. **Proposal 2's table is loose.** The "C-0059 true → A_early could exceed 2" cell makes no prediction.

**Unique value.**
- The closed-form clustered MDE with named unknowns (q, ρ, m).
- The two-stage calibrate-then-gate design with an explicit infeasible-at-budget exit.
- Concrete token and GPU-hour estimates.
- An adoption channel and a termination (submission-failure) channel in the prediction table. These make the hypotheses predict observably different patterns.
- Known-answer checks:
  - an H prompt that contains exactly the parsed A1 answer;
  - an F prompt that is byte-identical to the A1 prompt;
  - reconciliation of summed call-level tokens against the vLLM usage counters;
  - a guard against stale artefacts.
- Reuse of the panel for C-0059 (process-failure rescue) and C-0047 (information arrives after the purchase decision) at no extra GPU cost.

**Clarity.** Very good. Terms are defined up front, and IDs are explained when they first appear. "Tail-confidence tercile" and CONF-TAIL are not defined.

---

## Head-to-head

Both share the same core experiment and decomposition. B is better for the next step because it closes the two gaps that blocked locking last time. It gives an explicit, parameterised MDE with a calibration stage and a stop rule, and it gives a costed GPU-hour estimate. A restates those gaps as open. B's Proposal 3 decision rule must be fixed: a surviving accuracy margin should mean "unresolved", not "C-0048 false". A's signed-distortion identity and its re-selection rule should be merged into B's audit.

```verdict
preferred: B
fatal:
  A: []
  B: ["Proposal 3 maps a surviving accuracy-only headroom to 'C-0048 false' although the cost half of C-0048 is untestable from stored rows; this repeats the previously identified fatal decision rule (non-removal of margin treated as falsification)"]
fabrication_suspected:
  A: []
  B: []
```