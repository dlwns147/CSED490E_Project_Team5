# Matching Projections: Generic Lean API Hint Validation

Observed 2026-11-29. This is an engineering control, not a local-model trial or
a successful proof of the matching-projections target.

## Assistance condition

The frozen prompt is
[prompts/matching_projections_api_hint_v1.txt](../prompts/matching_projections_api_hint_v1.txt).
It begins with the exact 360 bytes of the historical mathematical-outline hint,
including its trailing newline. The additional material provides selected Lean
library APIs and generic syntax examples. Therefore this condition is
**mathematical outline plus Lean API/library and syntax examples**, not syntax
assistance alone. Its comparison with the old mathematical hint tests the whole
added assistance package.

An experimenter chose the image-cardinality API after inspecting the previous
development failures. This is stronger human assistance and is not independent
held-out discovery. The matching theorem's complete proof, reference proof and
assembled target-specific hypothesis projections are not in the hint. Six
independent examples use arbitrary finite sets, functions and propositions.

The guidance covers:
- Parameters and hypotheses already bound by a frozen declaration.
- Lean 4 indentation and conjunction subgoal bullets.
- Restricted Set.InjOn versus unrestricted Function.Injective.
- The general Finset.card_image_of_injOn application, with its set and function
  inferred and the restricted-injectivity proof supplied explicitly.
- Conjunction constructors and projections.

## Local API source

The installed Mathlib revision is
9837ca9d65d9de6fad1ef4381750ca688774e608.
In Mathlib/Data/Finset/Card.lean, line 234, the declaration is:

```lean
theorem card_image_of_injOn [DecidableEq β] (H : Set.InjOn f s) :
    #(s.image f) = #s
```

The exact generic examples in the prompt compile using Lean 4.15.0 and the
existing MatchingProofs.Basic import. No additional import or candidate runtime
permission is needed.

## Validation

Run from side/bipartite_matching:

```bash
.venv/bin/python -m unittest discover -s tests -p test_api_hint_control.py -v
```

Both controls passed in 2.837 seconds:
1. The new prompt preserves every byte of the historical math-hint prefix.
2. The exact fenced Lean examples extracted from the prompt compile under the
   pinned Basic-only environment, with no sorry warning.

The test uses the trusted-command wrapper for human-authored generic examples.
It does not invoke the model and does not accept a model proof. Actual generated
proofs must still pass the unchanged proof_check.py parser, compiler, independent
kernel replay and axiom audit.

Prompt: 2,352 UTF-8 bytes.
SHA-256: 7f57a9747402a187eab8d09803312ffe2d1c6c420713004c72181e9c9f5f0759.

Extracted generic control source: 564 UTF-8 bytes.
SHA-256: fbac02f6cad37596a3928b7afbeed01fb9ed6888dad14673e08ccd49184ffe5b.

## Interpretation limits

Compiling these examples establishes local API and syntax compatibility only.
It does not establish that the model can select the needed assumptions or
assemble the target proof. Model success and all-attempt inference costs belong
to the registered experiment results, separately from this zero-model-token
human control.
