# Matching projections: API guidance and translation examples, v1

Registered on 2026-11-29 (Asia/Seoul), before any new model generation.

## Objective

With fixed model weights and no training, compare complete inference workflows
for proving the frozen matching_projections theorem accurately with fewer total
tokens. This is a development experiment on one known theorem, not a held-out
benchmark or evidence of general theorem-proving ability.

The target says that both endpoint projections of a finite matching have the
same cardinality as the matching. Neither the declaration nor final acceptance
policy changes.

## New conditions

1. **api_hint:** direct Lean proof generation with the exact historical
mathematical outline followed by selected Lean 4 API/library and syntax guidance.
The additional guidance includes generic restricted-injectivity,
Finset.card_image_of_injOn, and conjunction examples. It contains no assembled
target proof. Selecting a useful library lemma is substantive human assistance,
not merely a formatting change.
2. **examples:** free model translation from English to the existing v2 statement
language, with two generic English-to-JSON examples appended. Neither example
states matching_projections or weak_duality. They teach finite-set declarations,
image cardinality, inequalities and conjunctions. The actual model statement is
structurally checked and audited, then consumed by Python proof search, plan
checking, deterministic Lean export and the unchanged final Lean gate.

No grammar formatter, repair, adaptive prompt change, retry after failure,
candidate substitution, or reference answer is supplied in these new arms.
No rule library, symbolic search budget, or final checker change is part of this
experiment. Model-guided rule ranking is outside this comparison.

## Matched settings and bounded design

Use qwen3:4b-q4_K_M, digest recorded in protocol.json and model-lock.json,
managed Ollama 0.40.19, the official raw Qwen3 prompt template, context 16384,
temperature 0.6, top_p 0.95, top_k 20. Cheap mode has no thinking and 2048 maximum
output tokens; think mode permits thinking with 8192 maximum output tokens.
Use seeds 0, 1 and 2 in both conditions and modes: 12 trajectories, 12 calls,
at most 61,440 output tokens. Per-call timeout is 1800 seconds. The order is
frozen in protocol.json, alternating the first route between seeds. Run serially.

Record exact assistance bytes/hashes, prompts, requests, responses, thinking,
generation outcomes, candidate lineage, runtime identity, source revision,
search outcomes, verifier outcomes and all input/output costs. Runtime output
usage includes thinking. Missing usage is unknown, never zero.

## Faithfulness and acceptance

Freeze unused_symbols_v2 prospectively for the examples arm. This policy can
remove only unused universal Finset declarations; it cannot add, remove or
change hypotheses or goals. Then apply the existing independent canonical
faithfulness audit before proof search. A structurally valid but unfaithful
translation is a failure. No faithfulness mismatch is fed back to the model.

A direct proof must pass the frozen Basic-only declaration, full-term parsing,
Lean elaboration, independent kernel replay and axiom audit. Translation success
additionally requires actual-response lineage, faithful translation, checked
search certificate and the same final Lean acceptance. Generic example
compilation is a human control, not a model success.

## Historical comparison and preregistered expectations

Retain all results of matching_projections_methods_v1. Compare direct and
math-hint baselines as recorded. For free/grammar translation, report both the
original strict score and the separately frozen normalization replay score.
Use normalized historical scores for the closest policy-matched comparison,
explicitly noting that normalization was selected posthoc in the historical
experiment and is prospective here. Do not count replay's original generation
costs a second time.

Reconstruct no-example baseline requests and verify exact equality with saved
historical requests; proof_model.py, Basic, task declarations and final checker
remain unchanged. Changed code-source hashes alone do not imply changed baseline
generation semantics. All selected historical artifacts are hashed.

Predictions fixed before generation:
- API assistance will produce at least 1/3 accepted cheap proofs and 2/3 accepted
thinking proofs, versus 0/3 for both historical direct/math-hint conditions.
- Examples will produce at least 2/3 faithful and Lean-accepted cheap translations,
versus 0/3 previously, and at least 2/3 thinking successes, matching or improving
the historical normalized free score.
- Examples-thinking will use fewer than 17,564 total input+output tokens across
three seeds (the historical free-thinking cost). Input overhead is expected to
increase; savings must come from output to support this prediction.

These are falsifiable development hypotheses, not stopping criteria. Run all
12 registered trajectories regardless of early results. No data-driven followup
calls are included. Guidance is deliberately informed by prior failures and seeds
are reused, so this is not an independent holdout or an isolated causal estimate
of each hint component.

## Reporting and decision rule

For every route/mode, report accepted/3, input, output and input+output tokens
summed over all three attempts, including failures. Also report translation
structure/faithfulness, search and Lean stages, failure reasons, generation and
verification time, and per-seed outcomes. Prefer higher verified counts; compare
cost on tied counts. Cost per accepted trajectory is descriptive and includes
failed-attempt costs; no ratio is defined if none succeeds. Do not rank a cheap
invalid output as a correct solution.

Compare same-task historical results primarily. weak_duality has a different
task/language and fewer seeds, so any cross-task discussion is descriptive.
Three samples on one theorem cannot establish broad method superiority.
Report implementation/human-library assistance separately from inference tokens.

## Reproduction and storage

Run scripts/run_method_comparison.py with this directory's protocol.json from
the lab virtual environment. Source hashes must match. Existing run IDs are
never overwritten; a deliberate rerun requires a newly registered ID and costs.
Exact source reproduction uses the recorded implementation/preregistration
commits. Raw runs stay ignored; tracked protocol/results retain hashes and
compact per-trial evidence. All documentation is English. Commit verified work
on codex/side-work and do not push.
