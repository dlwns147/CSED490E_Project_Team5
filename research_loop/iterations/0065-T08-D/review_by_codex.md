I reviewed the proposed reader experiment against the ledger and the implementation it cites. The shallow-brace extraction defect is supported by source inspection, but the experiment is **not ready for queue admission**: it conflates extraction with equivalence, uses censored answers, and contains contradictory decision rules. These are design and implementation findings; I ran no experiments and produced no new measurements. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/run_compute.py] [INFER]

**C-0133 concerns whether text equality splits equivalent MathConstruct answers.** The proposed comparison changes both boxed-answer extraction and object comparison, so an increase in stopping cannot identify which mechanism caused it. The current extractor supports only shallow nesting, whereas the benchmark parser balances braces. [OBS:~/SJ/POSTECH/nlp/poc/run_compute.py] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] [INFER]

Counter-proposal: compare three readers on identical full outputs:

- \(R_T\): the existing shallow extractor followed by whitespace-stripped text equality.
- \(R_B\): balanced last-box extraction followed by the same text equality.
- \(R_C\): balanced extraction followed by exact typed-object equality.

The \(R_B-R_T\) contrast isolates extraction; \(R_C-R_B\) isolates canonicalization. Keep the fallback reader fixed for these mechanism contrasts, then report the complete policies separately. This adds a CPU-only comparator without requiring another generation arm. [INFER]

The proposed approximate float comparison is unsuitable for defining canonical classes: tolerance-based equality need not be transitive, and it need not match equality of `repr(normalise(obj))`, which the draft uses for plurality. Counter-proposal: define one deterministic, type-aware key and use key equality for stopping, plurality and distinct-object counts; preserve order and multiplicity, and use exact numeric representations in the primary analysis. Approximate matching can remain a separately audited extension. [OBS:draft.md] [INFER]

**C-0134 concerns genuinely distinct valid constructions making agreement rare but informative.** Comparing agreement correctness with held-out attempts from the same problem is a useful way to address difficulty composition. However, the ledger predicts a pooled precision advantage of at least five percentage points, while the draft substitutes a positive within-problem lift; these are different estimands. Neither alone establishes that construction diversity causes low agreement. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

Counter-proposal: retain the registered pooled comparison descriptively and add the within-problem lift as a separately named endpoint. Freeze event versus problem weighting, exclude both agreeing attempts from their reference accuracy, and define zero-agreement and zero-eligible-problem outcomes as unestimable. Report the distinct-valid-object endpoint only for its stated selected population. Treat scarcity, informativeness and diversity as separate findings that may coexist with reader defects. [INFER]

**C-0135 concerns false merges and parseability effects.** Sharing the grader’s parser does not establish specification-level equivalence. Moreover, the draft’s tolerance-based equality can merge different parsed objects, and the stored string differs from the full string originally graded. The claim that merged answers necessarily share a verdict therefore does not hold for the proposed implementation. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]

A changed fallback can also be a legitimate benefit of better parsing; its contribution is not automatically an evaluation artifact. Counter-proposal: distinguish three outcomes—sound-equivalence stopping, parseability-mediated selection, and invalid merging or grading—and reserve “artifact” for the last category. [INFER]

For an exact decomposition, let \(V_{ag}\) be mean accuracy when agreement uses reader \(a\) and fallback uses reader \(g\), with \(T\) and \(C\) denoting text and canonical readers. Use

\[
\phi_A=\tfrac12[(V_{CT}-V_{TT})+(V_{CC}-V_{TC})],\qquad
\phi_F=\tfrac12[(V_{TC}-V_{TT})+(V_{CC}-V_{CT})].
\]

Then \(\Delta a=\phi_A+\phi_F\). Report both signed contributions; define the proposed absolute-contribution share as unavailable when its denominator is zero. This avoids the draft’s ambiguous expression using an unspecified common agreement event. [INFER]

Audit newly merged \(R_T/R_C\) pairs separately from pairs merged only by the exploratory sorted reader. Use declared sampling probabilities and stratum weights; a pooled proportion and ordinary binomial interval do not account for the proposed stratified sample or repeated problems. Before attributing accuracy gains, also audit the changed selections against the problem statement, not only agreement between grader verdicts. [OBS:draft.md] [INFER]

**C-0136, the additional focus item about degenerate wrong pluralities, should remain descriptive.** Freeze plurality membership, all-empty behavior, covariance normalization and zero-denominator handling. A covariance screen on gpt-oss-120b attempts does not establish reward alignment for another model or for an actual reinforcement-learning update; it can motivate that model’s own screen. [OBS:draft.md] [INFER]

The following shared defects also require concrete revisions:

- **The replay input is censored.** The generation script grades the full answer and then retains only its final 3,000 characters. Counting grader-correct rows with empty canonical reads misses corrupted wrong answers and nonempty misreads. Recover complete outputs with provenance, or collect a fresh fully logged panel; do not accept the current five-percent threshold as proof of replay validity. Preserve suffix-based results only as explicitly historical comparisons. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]

- **The pseudocode can select using correctness.** In `first_nonempty(...).y or a.y`, a selected incorrect answer falls through to the first answer’s correctness. Select an attempt index using reader output alone, default explicitly to the first attempt when none parses, and only then retrieve its offline label. Use a dedicated parse-failure sentinel so valid parsed zero or empty objects are not silently treated as missing. [OBS:draft.md] [INFER]

- **Feasibility and power remain uncomputed.** No executable reader implementation, dry-run evidence or measured planning minimum detectable effect is supplied. The pseudocode generates missing rows before its power gate, and a stop-rate calculation does not establish precision for the required accuracy-equivalence interval. Have Claude supply the executable and a disjoint fresh calibration run, compute cluster-aware uncertainty with the intended instance weighting, and evaluate feasibility before completing the evaluation panel. Repair the sanity tests: a permutation may leave an object unchanged, and a fixed list cannot represent arbitrary problem classes’ reference solutions. [OBS:draft.md] [INFER]

- **Costs are not fully recoverable from the proposed fields.** The generator catches exceptions and writes zero output tokens, potentially discarding incurred work. Require per-request usage and failure records, retain retries and discarded work, and separate total collection expense from each replayed policy’s consumed-attempt cost. Report input and output usage alongside the declared utility and active-parameter cost convention. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]

- **The machine-readable and prose decisions conflict.** The experiment declares `claim_promotion: false`, but its table promotes and refutes claims. Its positive reader row also omits the registered accuracy-equivalence and token-interval conditions. Make every pilot outcome leave claim status unchanged; successful screens can nominate a confirmation with the complete conjunction of conditions. Missing logs or failed instruments are infeasible; valid runs with wide intervals are imprecise. [OBS:draft.md] [INFER]

- **The proposed observation overwrites an existing claim.** C-0138 already identifies the proof-generation restart-cutoff solution. Allocate the reader observation from the current free identifier, C-0143, after checking the shared ledger. Also declare the actual dependency on E-0101, the fresh MathConstruct RESTART evaluation, or provide a self-contained generation entry point and budget. [OBS:knowledge/INDEX.md] [OBS:draft.md]

```verdict
pass: false
issues:
  - issue: "Blocking: The reader contrast changes extraction and canonicalization together, while approximate float equality is inconsistent with a reliable canonical partition. [OBS:draft.md] [INFER]"
    counter_proposal: "Add a balanced-extraction text reader between the existing and canonical readers, hold fallback fixed for mechanism contrasts, and use one exact deterministic key for agreement, plurality and distinct-object counts."
  - issue: "Blocking: Stored answers are truncated after grading, and the proposed censoring screen cannot establish exact replay validity. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]"
    counter_proposal: "Require complete outputs and provenance before evaluation; recover qualifying full logs or collect a fresh fully logged panel, and label suffix-only comparisons as historical."
  - issue: "Blocking: The fallback pseudocode can branch on offline correctness, and parse failure is not distinguished reliably from parsed zero or empty objects. [OBS:draft.md] [INFER]"
    counter_proposal: "Select the attempt index solely from reader outputs, use a dedicated failure sentinel, define every all-unparsable case explicitly, and retrieve correctness only after selection."
  - issue: "Major: The C-0134 informativeness endpoint changes the ledger estimand and lacks weighting and empty-denominator conventions. [OBS:knowledge/claims.jsonl] [OBS:draft.md]"
    counter_proposal: "Retain the original pooled comparison descriptively, register within-problem lift separately, freeze weighting and held-out attempts, and report undefined endpoints as unestimable."
  - issue: "Blocking: Parser agreement does not rule out specification errors, fallback gains are not inherently artifacts, and the proposed audit mixes distinct reader populations. [OBS:draft.md] [INFER]"
    counter_proposal: "Separate sound stopping, parseability-mediated selection and invalid merges; use the exact four-policy decomposition; audit primary changed selections and newly merged pairs separately from sorted-reader merges with design-appropriate weighting and uncertainty."
  - issue: "Blocking: Executable dry-run evidence and computed endpoint-specific power are absent, and generation precedes the power gate in the pseudocode. [OBS:draft.md]"
    counter_proposal: "Have Claude provide the executable, valid sanity fixtures and disjoint fresh calibration results; calculate cluster-aware detectable effects and accuracy-equivalence feasibility before completing evaluation generation."
  - issue: "Blocking: The generator can erase incurred token costs on exceptions, so recorded output tokens alone do not support fully charged comparisons. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py]"
    counter_proposal: "Retain request-level usage, retries, failures and execution provenance; distinguish collection expense from policy cost and report accuracy, tokens, active-parameter cost and utility together."
  - issue: "Blocking: Pilot claim promotion contradicts the declared tier, the decision table drops required conditions, and C-0138 is already allocated. [OBS:draft.md] [OBS:knowledge/INDEX.md]"
    counter_proposal: "Make all pilot status changes none, carry the complete criteria into any later confirmation, allocate the observation from the next free claim ID, and declare the generation dependency and budget explicitly."
  - issue: "Major: The plurality covariance screen lacks complete conventions and cannot establish training benefit for another model. [OBS:draft.md] [INFER]"
    counter_proposal: "Freeze reward membership, empty cases and covariance denominators; retain the screen as descriptive and require model-specific evidence before using it to justify training."
endorse: []
```