# Weak-duality API hint validation

This is a human-written generic-library control for the weak-duality guidance
comparison. It is not model-generated proof evidence and does not certify any
candidate.

## Frozen assistance

- Hint: prompts/weak_duality_api_hint_v1.txt.
- UTF-8 bytes: 3144.
- SHA-256: 415c9afc9c6e00632d7c6de3096329fe05656c026df1a98eaac2d672dded067c.
- Exact prefix: all 885 bytes of prompts/weak_duality_partition_hint.txt.
- No target reference module, reference proof or human target plan was read to
  construct this guidance. No assembled target proof is supplied.

The appendix teaches Lean 4 hypothesis/conjunction syntax and generic APIs for
filter partition cardinality, filter membership/subset, restricting injectivity,
injective-map cardinality bounds, eliminating a false disjunct, and adding
natural-number inequalities. Signatures were checked in the pinned Mathlib
source. Selecting these useful library facts is material human assistance,
not merely syntax correction.

## Validation

Command from the lab:

~~~sh
.venv/bin/python -m unittest discover -s tests -p test_weak_api_hint_control.py -v
~~~

All three controls passed in 2.589 seconds:

1. Preserve the historical mathematical-outline prefix exactly.
2. Compile all seven exact fenced examples with MatchingProofs.Basic in the
   pinned Lean 4.15 environment.
3. Fit the unchanged direct-generator prompt and full output caps within the
   registered context without calling a model or truncating assistance.

The compiled control source SHA-256 is
d0270e6110b1af6fdb6053fd06d6184849b7850c9d5e011582b5e2e1b471afec.

Conservative UTF-8 input allowance plus 512 is 6438 in cheap mode and
6419 in thinking mode. Adding respective output caps of 2048 and 8192
stays below context 16384. Actual inference-token costs are measured later;
these byte-based preflight allowances are not billed token counts.

No managed model call, proof-checker modification, new target axiom, or candidate
acceptance-policy change was part of this validation.
