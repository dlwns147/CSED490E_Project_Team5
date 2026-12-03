**E-0024 passes for the registered “NOT SHOWN” decision.** No blocking findings. The stored rows support zero accepted closures in both arms; they do not establish that numerical root hints are generally ineffective.

1. **Prereg conformance.** The implemented decision rule matches [prereg.md:7](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0024/prereg.md:7): HINT ≥5 closures and HINT−WHOLE ≥4. The 57 targets exactly match the G2 dev statements with no successful stored Goedel samples 1–8. Both new arms contain every expected pair exactly once: HINT seeds 301–308, WHOLE 401–408.

   **Nonblocking deviations/documentation:** The documented pre-generation amendment added endpoint 2π, replaced WHOLE seeds 9–16 with 401–408, strengthened pair completeness, and acknowledged prompt length as a confound ([prereg.md:9](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0024/prereg.md:9)). The script’s introductory comment still says seeds 9–16; executable code and rows use 401–408. Stored root counts now agree on **57/57**, so the registration’s 56/57 describes the pre-fix artifact. No population change or actual token imputation was found. [check_HINT.log:1](~/SJ/POSTECH/nlp/host/proof/numhint/check_HINT.log:1) records a cancelled checker job followed by a completed check; the report does not explain that cancellation. This is not evidence of generation resampling.

2. **Correctness.** The scorer checks generated proof bodies against the dataset’s header and statement, then independently checks accepted candidates’ axioms. The `count` field is used only in the root audit; the prompt receives coefficients-derived roots and the theorem, which already states its target cardinality. No answer-key leakage was found. Generation exceptions propagate through `fu.result()`; JSON parsing does not silently skip malformed rows. There is no bootstrap or confidence interval here: the decision operates on statement-level closures.

   **Nonblocking checker weaknesses:**
   
   - [numhint.py:99](~/SJ/POSTECH/nlp/host/proof/numhint/numhint.py:99) validates generation pairs but does not validate check-file coverage, accepted seed membership, or correspondence to the current rows. I independently verified that both present check files contain exactly the 57 targets, all with empty success lists. The files retain no per-attempt failure diagnostics.
   - [blocker_fill.py:78](~/SJ/POSTECH/nlp/host/proof/blocker/blocker_fill.py:78) does not require a successful process exit and matches an unqualified axiom-output line rather than specifically `blocker_check`. The pre-flight review already identified this. It is a potential false-acceptance weakness, with no accepted proofs in this run.
   - [numhint.py:80](~/SJ/POSTECH/nlp/host/proof/numhint/numhint.py:80) scans comments as well as executable proof text. HINT row 36 (`g2_dev_065`, seed 302) is excluded because a comment contains `sorry`. Its proof validity is unestablished, but this single exclusion cannot meet the ≥5-closure threshold. Thus “zero accepted closures” is safer than “none of the generated proofs could compile.”
   
   Extraction uses the last fenced block and first `:= by` within it ([run_lean.py:49](~/SJ/POSTECH/nlp/poc/run_lean.py:49)); this is a format-dependent acceptance pipeline, not an exhaustive search of every generated proof fragment.

3. **Baseline fairness — nonblocking limitation.** WHOLE is the registered fresh whole-proof baseline, using the same problems, eight samples, card prompt, temperature setting, and 16,000-output-token cap ([numhint.py:60](~/SJ/POSTECH/nlp/host/proof/numhint/numhint.py:60)). Seeds differ between arms by design. Samples and output caps are matched; input tokens, realized output tokens, and root-computation cost are not. There is no length-matched placebo hint. Model identity and serving overrides are external configuration, not recorded in these rows. The comparison supports the stated baseline contrast, not superiority over every simple prover strategy.

4. **Raw spot-checks.** Generation rows and check artifacts are readable. Read-only aggregation reproduced:

   | Stored quantity | HINT | WHOLE |
   |---|---:|---:|
   | Accepted statement closures | 0/57 | 0/57 |
   | Truncated outputs | 214/456 | 252/456 |
   | Mean output tokens | 13,288.7346 | 13,893.4035 |

   These match [results.md:3](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0024/results.md:3) after rounding. All four degree-specific truncation counts also match, as do 242/204 extracted bodies and 68/37 bodies containing arc-function names.

   **Nonblocking secondary reporting discrepancies:** [PROOF.md:854](~/SJ/POSTECH/nlp/host/PROOF.md:854) reports HINT median body length as 17.5k characters; stored bodies give **17,369.5**, conventionally 17.4k. A literal `pi`-followed-by-division search reproduces 173 HINT bodies but **134**, not 135, WHOLE bodies. Without the original trace-counting rule, 135 remains unreconciled. Neither affects the registered decision.

5. **Claim scope — nonblocking overclaims.** [PROOF.md:859](~/SJ/POSTECH/nlp/host/PROOF.md:859) limits the rational-multiple claim to denominator ≤12; [results.md:9](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0024/results.md:9) drops that qualification. Text containing `π / n` also does not itself establish that the model asserted a false root rather than used an interval boundary or auxiliary expression.

   Although labeled a hypothesis, “Knowing where the roots are is not the obstacle” and “degree does not drive truncation” ([PROOF.md:862](~/SJ/POSTECH/nlp/host/PROOF.md:862)) exceed the evidence. This selected, previously unsolved population and unsuccessful intervention do not isolate the causal bottleneck or exclude a degree effect. Frequent degree-1 truncation does support the narrower observation that truncation also occurs at low degree.

```verdict E-0024
pass: true
blocking: []
nonblocking:
  - "N1: Stale seed/root-agreement documentation and an unexplained cancelled checker job."
  - "N2: Report lacks check-artifact provenance and coverage guards; current coverage was independently verified."
  - "N3: Axiom recheck lacks exit-status and theorem-specific output checks; no accepted proofs were affected."
  - "N4: Comment-sensitive rejection excludes one HINT body; insufficient to change the registered decision."
  - "N5: Samples and output caps match, but seeds, input length, realized tokens, and assistance cost do not."
  - "N6: Secondary HINT median-length discrepancy and unreconciled WHOLE pi-expression count."
  - "N7: Rational-multiple qualification is lost in import; mechanism and degree-effect claims exceed the evidence."
prereg_deviations:
  - "Documented before generation: add the closed endpoint 2π."
  - "Documented before generation: replace WHOLE seeds 9–16 with 401–408."
  - "Documented before generation: require exact statement/seed pairs and acknowledge prompt-length confounding."
  - "Checker log records a cancellation followed by completion; restart details are not documented."
licensed_claim: "On the 57 selected G2 dev statements previously unsolved by stored Goedel ×8, both numerical-root HINT and fresh WHOLE sampling produced zero accepted closures under eight samples per statement and a 16k output cap, so the registered improvement criterion was not met."
```