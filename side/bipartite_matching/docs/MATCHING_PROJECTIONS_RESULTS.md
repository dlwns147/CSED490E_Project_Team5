# Matching Projections: Method and Token-Cost Comparison

Observed 2026-11-29 (Asia/Seoul). Fixed model weights; no training or fine-tuning.

## Main finding

On this theorem and these three seeds, thinking-mode statement translation plus
symbolic search was the least costly workflow among those reaching the highest
observed acceptance count. Adding a second grammar-formatting call did not
increase final acceptance and used more tokens.

There are two explicitly separated evaluations:
- The preregistered strict audit accepted 1/3 free-thinking translations and 1/3
  grammar-thinking translations.
- A separately registered POSTHOC normalization replay accepted 2/3 in each.
  It corrected evaluator false negatives caused by unused universal finite-set
  declarations. It did not change any assumption or conclusion or call a model.

Direct Lean and mathematical-hint Lean accepted 0/3 in each mode. Cheap
translations also accepted 0/3 in each route. This is one known theorem and a
small development sample, not a general method ranking.

## Objective and what was implemented

The project objective is to obtain exactly correct answers at low total
inference cost without changing model weights. Direct generation, hints, error
feedback, and translation plus symbolic search are methods to compare. The
symbolic route is one candidate method, not the research objective itself.

For matching_projections, both endpoint-image cardinalities must equal the
matching cardinality. The implementation adds:
- Statement language v2: typed endpoint-image expressions and conjunctions.
- Task-aware certificate contexts, goals and exact Lean declaration pins.
- Generic image-cardinality and conjunction rules with deterministic Lean export.
- Actual-model-output lineage into the correct task-specific search context.
- A bounded four-route comparison runner with failure-inclusive cost accounting.
- An explicit opt-in unused-symbol normalization policy for evaluation coverage.

The [walkthrough](MATCHING_PROJECTIONS_WALKTHROUGH.md) explains each stage.
The existing final checker, Basic definitions, task declarations and axiom policy
were unchanged. The old weak_duality v1 inputs and raw results remain preserved.

## Design and provenance

[Original protocol](../experiments/matching_projections_methods_v1/PROTOCOL.md);
[exact frozen inputs](../experiments/matching_projections_methods_v1/protocol.json);
[original results](../experiments/matching_projections_methods_v1/results.json).

Four routes x cheap/think x seeds 0, 1, 2 = 24 trajectories. The grammar route has
two calls per trajectory; the other routes have one. No repairs were used.
The actual 30 calls consumed **31,066 input and 52,419 output tokens**, or
**83,485 input-plus-output tokens**, including every failed attempt and formatter.
All usage was known. Output includes runtime-reported thinking tokens.

Model: Qwen3 4B Q4_K_M at the pinned digest, Ollama 0.40.19, official raw Qwen3
template, context 16,384. Free calls use temperature 0.6, top_p 0.95 and top_k 20.
Output caps are 2,048 cheap and 8,192 thinking. Formatter calls use temperature 0,
nonthinking mode and cap 1,024. The same frozen model/runtime was used throughout.

Implementation commit: 4cab84d6d512d5163a95513ba1912ab7e9cfa042.
Preregistration commit: 93f8944. Original results were preserved in 6d2cfbf
before the normalization policy was attached to the pipeline.

There were 232 relevant CPU tests before the original model run. The extended
suite, including normalization and a deliberately faulty normalizer, has
251 passing tests. Real controls accepted the supplied projection statement and
the weak-duality regression, and rejected a corrupted exported projection proof.
Human controls are excluded from model success and token totals.

## Results by route and mode

Every row includes all three seeds, including failures. Tokens are original
generation costs and are identical under both evaluation policies.

| Route | Mode | Calls | Strict v1 accepted | Posthoc normalized v2 accepted | Input | Output | Input + output |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct Lean | cheap | 3 | 0/3 | 0/3 | 2,160 | 2,135 | 4,295 |
| Direct Lean | think | 3 | 0/3 | 0/3 | 2,148 | 7,706 | 9,854 |
| Mathematical hint + Lean | cheap | 3 | 0/3 | 0/3 | 2,397 | 251 | 2,648 |
| Mathematical hint + Lean | think | 3 | 0/3 | 0/3 | 2,385 | 11,667 | 14,052 |
| Free translation + search | cheap | 3 | 0/3 | 0/3 | 3,462 | 632 | 4,094 |
| Free translation + search | think | 3 | 1/3 | 2/3 | 3,450 | 14,114 | 17,564 |
| Grammar translation + search | cheap | 6 | 0/3 | 0/3 | 7,586 | 1,264 | 8,850 |
| Grammar translation + search | think | 6 | 1/3 | 2/3 | 7,478 | 14,650 | 22,128 |

The original strict total is 2/24; under the posthoc normalization policy, the
same 24 generated trajectories have 4/24 accepted. This is not 48 independent
attempts. Direct/hint rows were unaffected and did not need replay.

Within thinking translation, free output used 4,564 fewer tokens than grammar
output: 20.6% less than the grammar workflow, with equal observed acceptance.
The extra formatter cost was 4,028 input and 536 output tokens. Grammar made
more statements structurally valid, but did not improve task-level proof success
in this sample. Low-cost conditions with zero accepted proofs are not useful
correct solutions merely because their token total is smaller.

Original generation/setup took 564.758 seconds; original verification took
31.791 seconds; overall comparison wall time was 596.750 seconds. The posthoc
replay added 17.758 seconds of backend work, including 17.651 seconds of Lean
verification, and zero model calls/tokens. Environment installation, reference
formalization and software engineering are separate infrastructure work.

## What happened at each stage

### Direct and hinted proof generation

The twelve direct/hinted trials produced seven parse failures, four elaboration
failures and one incomplete output that exhausted the 2,048-token cheap cap.
No direct/hinted candidate passed the full Lean gate.

Typical problems were comma/braced tactic syntax, trying to introduce a
hypothesis already in context, using unrestricted Function.Injective with a set
argument, unknown library names and incorrect constructors. Several thinking
outputs described the correct injectivity -> equal image-cardinality -> conjunction
idea but failed to express it as valid Lean. The evidence does not establish that
the mathematical idea was missing.

The mathematical hint alone did not resolve these interface/API failures.
This motivates testing precise generic Lean API guidance as a separate future
assistance condition, not retrospectively giving these candidates a new hint.

### Statement translation

The free route produced 4/6 structurally valid statements. Grammar produced 6/6.
Structural validity did not guarantee preservation of the theorem.

Cheap translations commonly introduced arbitrary left/right finite sets and an
unsolicited cover assumption, or used their cardinalities as if they were
defined endpoint images. These are substantive changes to the problem.

Free-thinking seed 0 used an invented image kind, "edges", to represent M itself.
The formatter turned that into same-side endpoint images, resulting in
|pi_L(M)| = |pi_L(M)| and |pi_R(M)| = |pi_R(M)|.
These tautologies do not prove the requested theorem and were rejected before
search.

Free and grammar thinking seed 2 expressed the intended statement and passed the
original strict audit. Seed 1 expressed the same intended logical clauses but
included two unused declarations; its initial rejection is discussed below.

### Symbolic search and Lean

For every accepted translation, Python compiled the actual normalized model
objects, matching premise and both equality goals. Search found a five-node proof
in six binding attempts over three rounds, in roughly a quarter millisecond in
the original model runs. This is a small, explicitly bounded vocabulary.

The certificate checker reconstructed the facts. The exporter applied the
generic Finset.card_image_of_injOn fact separately to each endpoint injectivity
and combined them with And.intro. It did not call the reference theorem.
The final checker verified the exact frozen conjunction by parsing, compilation,
fresh kernel replay and axiom auditing.

Original accepted Lean runs took 4.097 and 4.179 seconds. Accepted replays took
3.900 to 5.779 seconds. Each audit confirmed exact target agreement and kernel
replay, with only propext, Quot.sound and Classical.choice as foundational axioms.
The model supplied the statement; Python discovered the derivation.

## Why the normalized replay is separate

[Replay protocol](../experiments/matching_projections_normalization_v2/PROTOCOL.md);
[frozen replay inputs](../experiments/matching_projections_normalization_v2/protocol.json);
[replay results](../experiments/matching_projections_normalization_v2/results.json).

The seed-1 thinking candidates had the correct assumption and both correct
equalities, plus unused finite-set declarations named left_endpoints and
right_endpoints. The strict audit rejected all extra declarations, so these
were conservative evaluator false negatives.

For a finite-set variable S absent from every assumption and conclusion,
(forall S : Finset A, P) is equivalent to P. Finset A is inhabited by the empty
set even when A is empty. Removing only such an unused binder preserves meaning.

The new optional unused_symbols_v2 policy validates structure first, collects
references from every hypothesis and goal, and removes only unused declarations.
An independent pipeline guard requires the full statement to remain identical
except for that filtered declaration list. Used-only-in-assumption symbols stay.
Wrong goals, cover premises, invalid types, invented operations and malformed
outputs are not repaired.

All twelve translation outputs were replayed, not just the two promising ones.
Original raw candidates, metadata and strict reports remained unchanged and
hash-bound. Normalized statements and removed-declaration lists were saved
separately. The model API was disabled during replay.

Four translations passed afterward: free/grammar thinking seeds 1 and 2.
Six remained faithfulness failures and two remained structural failures.
A grammar-cheap candidate also lost unused L/R declarations but still failed,
showing that unused-name removal does not make an incorrect goal acceptable.

This is an adaptive evaluation-coverage correction on development outputs,
not an independently replicated method improvement. Original predictions are
judged against the original strict results: the first three success-count
predictions were not met; both strictly faithful statements did pass Lean.
Do not retroactively mark the original predictions satisfied by the replay.

Implementation of normalization: bec8c71. Replay input freeze: 47a6354.
The CLI default remains strict_v1 for historical reproducibility. Future
prospective experiments should explicitly freeze the intended audit policy.

## Comparison with weak_duality

The earlier statement pilot used language v1 and one seed per mode; projection
uses language v2 and three seeds. The tasks and representation complexity differ.
These are descriptive comparisons, not a causal cross-task cost estimate.

| Route/mode | weak_duality accepted | Projection strict -> normalized | weak_duality tokens per trajectory | Projection mean tokens per trajectory |
| --- | ---: | ---: | ---: | ---: |
| Free / cheap | 0/1 | 0/3 -> 0/3 | 1,440 | 1,364.7 |
| Free / think | 1/1 | 1/3 -> 2/3 | 3,967 | 5,854.7 |
| Grammar / cheap | 0/1 | 0/3 -> 0/3 | 3,083 | 2,950 |
| Grammar / think | 1/1 | 1/3 -> 2/3 | 5,532 | 7,376 |

Tokens in this table are input plus output. The weak-duality total was 7,841
input and 6,181 output across four translation trajectories. Projection
translation alone used 21,976 input and 30,660 output across twelve.
Do not compare these totals as if they had equal sample counts.

Weak-duality search used 550 bindings and a 17-node proof, whereas projection
search uses six bindings and five nodes. Nevertheless the model spent more
thinking tokens on projection statements. Mathematical proof length and the
model's difficulty using a representation need not track each other.

The earlier direct/hinted weak-duality trials also had no accepted proof:
direct 1,462 input/8,517 output over two calls; hint-only 1,904/7,687 over two.
Projection direct used 4,308/9,841 over six calls, and hinted direct used
4,782/11,918 over six. These different tasks and seed counts do not establish a
general hint benefit or cost ratio.

## What to test next

The next comparisons should address the observed failures while keeping model
weights fixed:
1. Generic Lean API/syntax guidance versus mathematical-outline-only hints.
2. Small, task-independent statement-language examples versus the current guide.
3. Separately labelled structural feedback after an actual structural failure.

Freeze the normalized audit policy before fresh outputs, preregister bounded
seeds and keep oracle/reference-mismatch feedback separate from unassisted
translation. Do not weaken the theorem or use a human answer as a fallback.
Broaden theorem families before claiming a generally best method. General
Kőnig remains pending.

## Reproduction and artifacts

From the lab directory, create fresh IDs:

~~~bash
python scripts/statement_model.py --task matching_projections --mode think --seed 2 --run-id my-projection-think-02
python scripts/statement_pipeline.py --task matching_projections --generation-run-id my-projection-think-02 --run-id my-projection-think-02-proof --audit-policy unused_symbols_v2
~~~

The frozen comparison runner intentionally refuses existing run IDs. Repeating a
registered comparison requires a new protocol/IDs and hashes for that code
revision. Use the recorded commits to reproduce the old strict implementation.
Raw generations, thinking, candidate statements and Lean reports remain ignored
under runs/. The committed result files contain compact metrics and evidence
hashes rather than raw model outputs.
