# Kőnig Proof Setup Verification

Date: 2026-11-29 (Asia/Seoul). This is an infrastructure/setup record, not a
preregistered model-performance comparison.

## Environment

- WSL Ubuntu, Python 3.12.3.
- Project-local Lean 4.15.0, official Linux x86_64 release.
- Mathlib revision: `9837ca9d65d9de6fad1ef4381750ca688774e608`.
- All nine dependency revisions verified against `lean/lake-manifest.json`.
- Generic `Mathlib.Data.Finset.Card` cache: 525 files downloaded successfully.
- Existing project-local bubblewrap 0.9.0.
- Existing local Ollama 0.40.19; original hybrid `qwen3:4b-q4_K_M`.
- Model digest: `2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0`.
- RTX 4070 SUPER. No external inference API was used.

The standalone toolchain avoids global/profile modifications. Mathlib's old
post-update hook assumes elan; bootstrap disables that hook and explicitly
fetches caches with the pinned local Lake executable.

The Lean archive SHA-256 is
`af71a2569a9f68337de2434829b3008cd8e32c436e9cb6bd8c84a2c2ba3585c9`.
This is an observed reproducibility hash. The old GitHub release asset did not
publish an independent digest.

## Mathematical artifacts

The Basic module contains definitions only. Eight reference proofs compile with
Basic-only imports:

- Empty matching.
- Subsets of matchings.
- Cardinalities of matching endpoint projections.
- Cover monotonicity.
- Matching-cover weak duality.
- Optimality from equality and an explicit weak-duality premise.
- Union of endpoint-disjoint matchings.
- An equal-size matching/cover witness for a one-edge graph.

The full `konig_general` declaration elaborates as a proposition. It is
**not proved** in this change. No unfinished theorem was inserted into the trusted
library to conceal that gap.

Task-manifest SHA-256 at setup:
`251e5e975d4e9fa3389b58bf672c79dc15fd878227fd563d079ad077d76e901f`.

## Checks actually run

1. Full Lean bootstrap, version/dependency checks, and `lake build`: passed.
2. Eight proof bodies compiled independently without importing Reference: passed.
3. Eight bodies through isolated parsing, compilation, and separate kernel
   replay: **8/8 accepted**, in runs named `setup-reference-v1-<task-id>`.
4. Kernel dependencies were limited to `propext`, `Classical.choice`, and
   `Quot.sound`.
5. Integration controls rejected incomplete proofs, appended commands, changed
   goals, extra imports, hidden reference/Hall access, additional axioms, and
   incorrect proof terms. Reference and host-home paths were not mounted.
6. A deliberately forged term compiled when the initial kernel check was disabled
   in the negative control; the independent replay rejected it with a kernel
   declaration-type mismatch. This checks more than compiler return codes or
   searching output for axiom names.
7. Model-generation tests cover fixed statements, reference exclusion, raw chat
   formatting, model identity, truncation, extraction, and failure token records.
8. Early-input and missing-prerequisite controls ensure failures receive reports.

Final combined regression run: **30 tests passed in 32.299 seconds**. The final
trusted-library build also passed.

The reproducible test command is:

```bash
python -m unittest discover -s tests -p 'test_proof*.py'
```

## First local-model smoke attempt

Run: `setup-empty-cheap-s0`; check:
`setup-empty-cheap-s0-check`.

| Field | Observation |
| --- | --- |
| Task | `empty_matching` |
| Mode/seed | cheap / 0 |
| Input tokens reported by Ollama | 692 |
| Output tokens reported by Ollama | 67 |
| Request/response wall time | 6.545 seconds |
| Check wall time | 2.465 seconds |
| Final status | `ELABORATION_FAILED` |

The model attempted `apply MatchingProofs.IsMatching`. This names a proposition
definition, not the constructor needed to supply its conjuncts, and Lean reported
failure to unify `Prop` with the required matching proposition.

The raw candidate, response, diagnostics, and costs were retained. No reference
proof was substituted for the model output. This single setup failure is not a
reliable estimate of model success rate.

In this first artifact, generation wall time covers the API request and response
processing; it excludes prior server/identity preparation. The current script
additionally records `setup_wall_seconds` and `total_wall_seconds` for future
runs. Ollama duration fields and full thinking/response text are also retained.

## Limits and remaining work

- The general Kőnig theorem, alternating-path definitions/lemmas, automated repair,
  and comparative experiments remain future work.
- This is a small, related development suite of known mathematics, not a novel or
  contamination-free benchmark.
- Independent replay relies on the pinned Lean kernel, trusted Basic/dependency
  modules, the auditing code, and the host isolation/runtime. It does not prove
  that an informal statement was translated faithfully; that requires review.
- The feature policy deliberately excludes some valid metaprogramming approaches.
  Unsupported proofs are failures under this experiment policy, not evidence that
  the mathematical statement is false.
- Python/C++ graph programs are not universally verified by these Lean lemmas.
- Raw run artifacts, dependencies, and models are local and Git-ignored; this
  document preserves the reviewed setup observations for teammates.
