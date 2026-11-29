# Matching projections: API guidance and translation examples

Completed 2026-11-29 (Asia/Seoul). Fixed local Qwen3 weights; no training.

## Result

Example-assisted translation in cheap mode had the strongest observed
correctness/cost tradeoff in this development comparison: **3/3 accepted,
4,873 total input+output tokens**. API-assisted direct Lean generation improved
thinking-mode acceptance from 0/3 to 2/3 and reduced total tokens relative to the
mathematical-hint baseline. API assistance did not rescue cheap direct generation.

The twelve new trajectories used twelve actual model calls, **17,070 input +
10,205 output = 27,275 tokens**, with eight accepted and four rejected. All
usage is known. Costs include failures, guidance input, and all thinking output.

This is one known theorem, three seeds per condition, and guidance designed
after inspecting development failures. It is not a broad accuracy estimate or
proof that a method is universally best.

## What each stage does

The fixed task states that a finite matching M has exactly as many distinct left
endpoints as edges, and exactly as many distinct right endpoints as edges.
A matching never repeats an endpoint. Each endpoint projection is therefore
injective on M; its image has cardinality |M|.

1. **Freeze the task and assistance.** The target declaration, Basic definitions,
final checker, model digest, runtime, sampling settings and output caps are
unchanged. The [protocol](../experiments/matching_projections_guidance_v1/PROTOCOL.md)
and its [machine-readable registration](../experiments/matching_projections_guidance_v1/protocol.json)
were committed before model generation. Cheap and think modes each use seeds
0, 1 and 2, with respective output caps of 2048 and 8192.
2. **Ask the real local model.** In the API arm, the model writes a Lean proof
using the historical math outline plus generic library/syntax examples. In the
examples arm, the model translates the English task into the existing v2 JSON
statement language. It receives two different example statements, not the
reference matching statement or proof.
3. **Check the translation.** For the examples arm, Python checks JSON structure,
symbol types and references, then independently audits preservation of the
original hypotheses and both conclusions. A valid proof of the wrong translation
would still fail. No reference mismatch is returned to the model.
4. **Find a proof.** The Python search consumes the actual audited model
statement. It derives left injectivity, left image-cardinality equality, right
injectivity, right image-cardinality equality, and their conjunction. All six
example-assisted runs found a five-node proof using six rule attempts over three
rounds. This is bounded symbolic search, not model generation of proof steps.
5. **Check the proof in Lean.** The plan checker validates rule premises and the
exporter emits Lean. Both routes then use the unchanged full-term parser,
Basic-only declaration, elaborator, fresh kernel replay, exact-type check and
axiom audit. A compiler exit code alone is insufficient.
6. **Count every attempt.** The new arms have no repair or formatting call.
All twelve trajectories ran, including failures. Historical grammar rows include
their extra formatting calls. The comparison does not count replayed model costs
twice.

## Assistance and validation

The [API hint](../prompts/matching_projections_api_hint_v1.txt) preserves the exact
360-byte mathematical outline and adds guidance on existing hypotheses, Lean 4
syntax, restricted injectivity, the selected image-cardinality lemma, and
conjunctions. Its full size is 2,352 bytes. Selecting the useful lemma is material
human mathematical/library assistance. Six exact generic snippets compiled under
the pinned Lean toolchain; this is a human control, not model success.
See [API validation](API_HINT_VALIDATION.md).

The [translation examples](../prompts/statement_examples_v1.txt) occupy 1,166
bytes. One illustrates a subset/image cardinality inequality; the other
illustrates a conjunction of finite-set cardinality inequalities with no
assumptions. Neither gives matching assumptions or the target projection
equalities. Examples are supplied verbatim, snapshotted and hashed.

The implementation passed 267 CPU tests across the regression, examples and
plumbing suites, plus two API controls including actual Lean compilation.
All twelve reconstructed historical first-call translation/grammar request
dictionaries matched their saved requests exactly. Protected generator/checker,
task and search files remained unchanged. Assistance fits the original context
without truncation or increased output caps.

## Full same-task comparison

Each row aggregates all three seeds. Accepted means complete task success.
Input/output counts are runtime tokens; output includes thinking.
Historical controls were retained rather than generated again.

| Condition | Mode | Calls | Accepted | Input | Output | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Historical direct Lean | cheap | 3 | 0/3 | 2,160 | 2,135 | 4,295 |
| Historical direct Lean | think | 3 | 0/3 | 2,148 | 7,706 | 9,854 |
| Historical math hint | cheap | 3 | 0/3 | 2,397 | 251 | 2,648 |
| Historical math hint | think | 3 | 0/3 | 2,385 | 11,667 | 14,052 |
| Historical free translation | cheap | 3 | 0/3 | 3,462 | 632 | 4,094 |
| Historical free translation | think | 3 | 2/3* | 3,450 | 14,114 | 17,564 |
| Historical grammar translation | cheap | 6 | 0/3 | 7,586 | 1,264 | 8,850 |
| Historical grammar translation | think | 6 | 2/3* | 7,478 | 14,650 | 22,128 |
| New math + API hint | cheap | 3 | 0/3 | 4,113 | 185 | 4,298 |
| New math + API hint | think | 3 | 2/3 | 4,101 | 2,817 | 6,918 |
| New examples + translation | cheap | 3 | 3/3 | 4,434 | 439 | 4,873 |
| New examples + translation | think | 3 | 3/3 | 4,422 | 6,764 | 11,186 |

*Historical free/grammar thinking originally accepted 1/3 under strict_v1.
A separately registered posthoc normalization replay accepted 2/3 by erasing
only unused universal finite-set declarations. The table uses that replay score
for the closest policy-matched comparison; original results remain preserved.
The replay made zero new model calls and contributes zero new model tokens.

unused_symbols_v2 was frozen prospectively for the new examples arm. However,
**all six new statements pass raw strict faithfulness without normalization**,
and every removed_symbols list is empty. Their new successes do not depend on
relaxing the declaration audit. The final Lean acceptance policy never changed.

## Per-seed outcomes and failures

| New condition | Seed 0: status / total tokens | Seed 1 | Seed 2 |
| --- | --- | --- | --- |
| API hint, cheap | Elaboration failed / 1,433 | Elaboration failed / 1,433 | Elaboration failed / 1,432 |
| API hint, think | Accepted / 2,217 | Accepted / 2,181 | Elaboration failed / 2,520 |
| Examples, cheap | Accepted / 1,623 | Accepted / 1,627 | Accepted / 1,623 |
| Examples, think | Accepted / 4,069 | Accepted / 3,879 | Accepted / 3,238 |

All API cheap candidates parsed but invented Set.InjOn.prodFst/prodSnd instead
of extracting the actual injectivity hypotheses. Thinking seed 2 selected the
correct cardinality lemma but used hM.2 (the entire conjunction of two
injectivities) and invalid hM.3. Seeds 0 and 1 assembled the nested projections
correctly. Their actual accepted model proof was:

~~~lean
by
  constructor
  · exact Finset.card_image_of_injOn (hM.2.1)
  · exact Finset.card_image_of_injOn (hM.2.2)
~~~

This proof body appears here as a recorded outcome. It was not supplied in the
registered hint. No failed candidate was edited or retried.

All six example translations passed structure, faithfulness, search, plan
checking and Lean. Identical canonical statements and plans across seeds are
expected for this small theorem; six trials are not six independent theorems.

## Interpretation against the registered predictions

- API thinking: 0/3 to 2/3 versus the math-hint baseline, with **50.8% fewer total
tokens**. Added input was offset by much shorter output.
- API cheap: remained 0/3; the preregistered prediction of at least one success
was **not met**.
- Examples cheap: 0/3 to 3/3 versus free cheap translation, with **19.0% more total
tokens**. This is an accuracy improvement with an input-cost increase, not a
same-mode token saving.
- Examples thinking: 2/3 to 3/3 versus normalized free thinking, with **36.3% fewer
total tokens**.
- Examples cheap and thinking both achieved 3/3, but cheap used **56.4% fewer
tokens**. Cheap examples also used 72.3% fewer tokens than historical free
thinking, with a higher observed success count.
- The registered API-thinking acceptance threshold, both examples acceptance
thresholds, and examples-thinking cost threshold were met.

Under the registered accuracy-first rule, examples are preferred within each
mode on this sample. Cheap examples are the best observed complete workflow here.
API thinking is nevertheless a successful lower-cost direct-proof alternative
to earlier direct/math-hint conditions. The objective remains comparing
correctness and all-attempt costs, not forcing symbolic search to win.

New-run generation wall time totaled 113.202 seconds and verification 38.128
seconds; the registered execution loop took 151.455 seconds (excluding initial server setup). Python search itself totaled about
0.0012 seconds across the six accepted translations. These measurements depend
on local hardware and loading behavior. Inference tokens do not include human
prompt design, implementation work, or CPU verification cost; those resources
are disclosed separately rather than called free.

## Artifacts and next experiment

[results.json](../experiments/matching_projections_guidance_v1/results.json)
contains per-trial evidence, hashes, all costs, comparison rows and prediction
outcomes. Exact requests, responses, thinking, candidates and verifier reports
remain in ignored local runs/proofs, runs/statements and runs/statement_pipeline
directories using the mp-guidance-v1 prefix. The completed ledger is
runs/comparisons/matching-projections-guidance-v1/ledger.json.

Implementation commit: 7fae5b2. Preregistration commit: 7b4234c.
To inspect the original registered execution, use those revisions. The runner
refuses to overwrite existing IDs; an intentional repeat needs a new registered
ID and its own cost accounting.

A useful next comparison would freeze these generic examples and test them on
additional matching lemmas before looking at outcomes. Keep API-assisted direct
proof as a competing route, with matched budgets and all failures retained.
Do not change prompts for each new result and then describe the same tasks as a
holdout. General Kőnig remains pending; these results prove only the frozen helper
theorem in the accepted runs.
