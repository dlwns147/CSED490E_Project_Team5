# Matching Projections: What Each Stage Does

## Mathematical task

Let E be a finite set of bipartite edges and let M be a matching contained in E.
A matching has no two distinct edges sharing a left endpoint or sharing a right
endpoint. Let pi_L(M) and pi_R(M) denote its sets of left and right endpoints.

The theorem requires BOTH equalities:

|pi_L(M)| = |M| and |pi_R(M)| = |M|.

For example, three matching edges touch three distinct vertices on each side.
The experiment proves the general statement for arbitrary finite matchings,
rather than checking a collection of three-edge examples.

## Proof idea and domain knowledge

On M, each endpoint map is injective: if two edges have the same chosen endpoint,
the matching assumption says they are the same edge. The image of a finite set
under an injective map has the same cardinality as the original set. Apply this
fact to each endpoint map, then combine the two equalities.

This uses a common combinatorial proof technique: turn a counting statement into
a statement about an injective map. The reusable mathematical library encodes the
technique. The model is responsible for different work in different experimental
conditions; no model weights are updated.

## 1. Freeze the original theorem

The existing task declaration in proofs/tasks.json remains the authority. It
requires both endpoint equalities with the existing matching definition and
Basic-only imports. The candidate cannot replace this goal with a weaker one.
The audited reference proof is excluded from model prompts and candidate runtime.

The English translation input is statements/matching_projections.txt. It gives
definitions and the requested result, without the proof idea. A separate hint
file supplies the idea above ONLY to the labelled direct-proof hint condition.

## 2. Ask the local model for its part

The four routes intentionally assign different responsibilities:

- Direct Lean: the model writes the complete proof against the fixed declaration.
- Hinted Lean: it writes the same proof with an additional mathematical outline.
- Free translation: it expresses the English assumptions and conclusion in the
  typed statement language; it does not write a proof.
- Grammar translation: it first drafts that statement, then makes a second,
  actually constrained model call to express it in the JSON schema.

The last route pays for both calls. The registered comparison has no repairs;
this separates output-formatting effects from error-feedback effects.

## 3. Check the model statement's structure and meaning

Language v2 adds endpoint-image expressions, such as
{"image":"left","set":"M"}, and a goal containing multiple comparisons under
"all". Each expression denotes a finite set; comparisons use its cardinality.
The grammar allows incorrect mathematics and does not encode the target answer.

The structural guard checks fields, types, references and bounds. An output can
be valid JSON and still describe the wrong theorem. The separate offline
faithfulness audit checks the actual proposed statement against the original
task before any proof result is inspected. It accepts renaming, reordered
conjuncts and reversed sides of an equality; it rejects an image of E instead of
M, a missing endpoint conclusion, or extra hypotheses.

This is a conservative task-specific audit. It can reject equivalent statements
outside its supported forms. Its mismatch messages are evaluation results and
are never sent to the model in this comparison.

## 4. Search for a derivation in Python

An accepted statement is compiled into typed sets, hypotheses and the goal.
These are constructed from the actual normalized model data. Failed translations
stop; no human statement is substituted.

The bounded forward search enumerates applicable rule bindings, derives their
conclusions, and retains new conclusions. It stops when it derives the exact
conjunction or reaches its budget. The projection vocabulary consists of:

- matching_injective: extract an endpoint's injectivity from a matching premise;
- image_card: derive equal cardinality for an injective endpoint image;
- and_intro: combine two proved facts.

The engine does not read a completed reference proof or a stored proof sequence.
Its rule vocabulary is deliberately small and provided by human engineering.
The deterministic control found a five-node derivation in six attempted bindings
over three rounds: two injectivity facts, two cardinality facts, and one
conjunction. The extra admitted conclusion is an unused conjunction, discarded
when extracting the final proof's ancestors.

## 5. Check the certificate and export Lean

The certificate is an ordered data-only derivation. The independent Python
checker reconstructs every conclusion from the stated premises and rules, and
checks that the final fact is the exact task goal.

The exporter translates each checked rule into Lean. For example, image_card
uses the generic finite-set fact Finset.card_image_of_injOn; conjunction uses
And.intro. It does not call the target's reference theorem or insert a whole
reference proof when a candidate fails.

## 6. Verify with the unchanged Lean gate

The same final checker is used for all routes:

1. Parse exactly one complete proof term.
2. Compile against the fixed declaration with the allowed imports.
3. In a fresh isolated process, replay the proof through the Lean kernel, compare
   the exact target type and audit axiom dependencies.

A successful export or a successful Python check alone is not acceptance.
The final proof must pass the full gate. The original policy and resource limits
are unchanged. A deliberately corrupted exported proof failed Lean elaboration
in the pre-experiment control.

## 7. Compare complete workflows

The question is which fixed-model workflow produces correct answers with fewer
total inference tokens. For each route/mode, count all three seeds, all failed
generations, all thinking tokens and formatter calls. Report input and output
separately, their sum, and search/verification time.

A short but wrong answer is not a useful cheap solution. A longer workflow that
solves more trials can be a useful tradeoff. Compare correctness first, then
cost among conditions reaching the same observed correctness; retain the full
tradeoff rather than selecting a winner in advance.

Direct routes receive the audited Lean statement. Translation routes start from
English but receive a symbolic engine and an offline reference-based audit.
These are different assistance packages, so the comparison measures complete
workflows. Formalization, reusable rules and software engineering are necessary
infrastructure; their work is not included in local-model inference tokens.

See the [frozen protocol](../experiments/matching_projections_methods_v1/PROTOCOL.md).
The earlier [weak-duality result](WEAK_DUALITY_STATEMENT_EXPERIMENT.md) used one
seed per mode and language v1. Cross-task differences are descriptive, not
evidence that one theorem or method intrinsically costs a particular amount.
