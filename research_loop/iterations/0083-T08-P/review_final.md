The revised design has a sound core: compare readers on identical attempts, isolate reference-derived shape information, and bound reward–validity contrasts without treating unresolved labels as known. However, the preparation run still contains fixtures that contradict the source it must reproduce, so I cannot approve it as written. This conclusion comes from source inspection only; I ran no experiments and produced no labels. [INFER]

### C-0155 — negligible reader effects

C-0155 predicts negligible changes when reference-derived shape is replaced with public-schema information. The revised all-fields-match argument is correct: identical extraction, parsing operations and shape arguments imply identical rewards, hence zero covariance contrasts regardless of correctness labels. [INFER]

**Major issue: the depth fixtures still mix public serialization conventions with the benchmark’s Python-object behavior.** In `get_depth`, only lists and tuples enter the recursive branch. A Python set returns depth zero; an empty list reaches `depths[0]` and raises `IndexError`. Therefore the proposed `{1,2,3} → 1` and `[] → unspecified` fixtures cannot both be asserted to reproduce this function. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py]

The distinction matters because the parser separately normalizes escaped set notation into list notation. A mathematical set’s serialized representation can therefore have a different depth from a raw Python set. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py]

**Counter-proposal:** split the fixtures into two explicitly named contracts:

- **Benchmark-object contract:** preserve the actual `get_depth` behavior, including set depth zero and the empty-list exception.
- **Public-schema contract:** derive expected serialization from quoted public formatting instructions. A set serialized as a list has one container level; ambiguous serialization remains unspecified. Marking a schema unspecified is a manifest policy, not a claim that `get_depth([])` returns `None`.

Freeze both contracts before manifest construction. Require equality only where the contracts describe the same representation. This repairs the preparation gate without changing the hypotheses or requiring additional generation. [INFER]

### C-0156 — positive reward-alignment contrast

C-0156 predicts that reference-shaped parsing increases covariance between finish or shortness rewards and adjudicated validity. Its revised positive-only rule, including failure under exact zero contrasts, is coherent. Keeping unresolved adjudications inside deterministic bounds also avoids manufacturing evidence from missing labels. No additional target-specific objection remains. [OBS:draft.md]

### C-0157 — majority-class merging

C-0157 predicts that the reference reader merges public-reader answer classes without splitting them. Restricting its structural test to commonly parsed attempts correctly separates partition changes from changes in parse coverage. [INFER]

**Minor issue:** equal partitions with different canonical strings do not necessarily produce a tie-rule effect. There may be a unique largest class, or lexical ordering may still select the same tied class. The implementation selects the lexicographically first canonical string among maximum-frequency classes. [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py]

**Counter-proposal:** report canonical renaming separately. Call a difference “tie-rule-only” only when the parsed domains and partitions are equal but the selected majority-membership vectors differ because lexical ordering chooses different tied classes. [INFER]

### Additional focus: C-0162 and C-0163

C-0162, comparator sensitivity to validation versus coercion, now avoids interpreting residual disagreement as proof that public information is missing. C-0163, a negative reward-alignment contrast, now separates the empirical sign prediction from its possible parameter-change explanation. Neither needs a further target-specific revision. [OBS:draft.md]

### Queue transition

**Major issue:** the proposed `next: A` repeats the transition that the previous decision rejected because this thread had no queued or running experiment and no results to analyze. The current Run info likewise lists no pending experiment for this thread. This is an execution-path problem, independent of the scientific design. [OBS:prev/decision.yaml] [OBS:PROMPT.md]

**Counter-proposal:** submit the corrected preparation preregistration through proposal-stage queue admission, with the reader-validity comparison dependent on preparation passing and the main panel being available. Remain in P until admission is recorded; use A when results exist. No broader redesign or PI permission is needed to make this correction. [INFER]

The fixed-panel bounds are appropriate for this diagnostic; they do not establish population effects or training gains. No strong claim-status changes are justified or requested. [INFER]

```verdict
pass: false
issues:
  - issue: "The preparation gate requires depth fixtures to reproduce get_depth, but the source returns depth zero for a Python set and raises IndexError for an empty list, whereas the draft expects depth one and unspecified. The gate therefore cannot pass literally, and conflating public serialization with Python-object depth can manufacture schema conflicts."
    counter_proposal: "Separate benchmark-object fixtures from public-schema fixtures. Preserve the source behavior for sets and empty lists in the benchmark fixtures. Derive public-schema depth from quoted serialization instructions, treating a set serialized as a list as depth one and ambiguous serialization as unspecified. Require equality only for matching representations, and freeze both fixture contracts before constructing the manifest."
    severity: major
  - issue: "Different canonical strings under equal partitions do not necessarily change the majority selected by the lexical tie rule, so the proposed fixture can overreport tie-rule-only differences."
    counter_proposal: "Record canonical renaming separately. Report a tie-rule-only effect only when both readers have identical parsed domains and partitions but select different majority-membership vectors because lexical ordering resolves a maximum-frequency tie differently."
    severity: minor
  - issue: "The draft proposes next: A despite having no admitted experiment or results for this thread, repeating the transition explicitly rejected in the previous decision."
    counter_proposal: "Keep the transition at P while submitting the corrected preparation preregistration for queue admission and retaining the comparison as dependent on preparation and main-panel availability. Move to A when results are available, and report queue admission separately from scientific approval."
    severity: major
endorse: []
```