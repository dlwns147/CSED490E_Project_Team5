# Unused-Symbol Normalization Replay v2

This is a post-hoc evaluation-policy correction, registered after inspecting
matching_projections v1 outputs and before the replay. It is not a new independent
model experiment or a change to the original preregistered results.

## Observation and correction

The free and grammar thinking outputs at seed 1 contain the intended matching
assumption and both correct endpoint-cardinality equalities. They also declare
unused left_endpoints and right_endpoints finite sets. The strict v1 audit rejects
all extra symbols, including these unused universal binders. This is a coverage
limitation of the evaluator, not a mathematical error in those statements.

Every symbol in this language is a universally quantified finite set.
Each finite-set type has the empty set as an inhabitant. Removing a declaration
that is not referenced anywhere in any assumption or conclusion therefore
preserves the statement's meaning. No assumption or goal is removed or changed.

## Explicit policy

Keep strict_v1 as the default. Add an explicit unused_symbols_v2 audit option:
1. Validate the actual candidate structurally with the unchanged language.
2. Collect references in ALL hypotheses and ALL goal conjuncts, including image
   source sets and every cardinality-sum item.
3. Remove only symbol declarations unused everywhere.
4. Apply the same task-specific strict audit to the normalized statement.
5. Compile that actual normalized data, search, check the certificate and run
   the unchanged exact-target Lean gate.

Do not repair types, malformed JSON, invented operations, cover assumptions,
wrong images, inequalities, tautologies or missing conjuncts. Do not erase a
symbol merely because it is absent from the goal if an assumption uses it.
Do not read a human statement or proof as a replacement.

Persist the original candidate byte-for-byte and its generation binding.
Record the normalized statement, removed declarations and both hashes separately.

## Scope and selection

Replay ALL 12 translation trajectories from the completed v1 comparison,
including structural failures and already accepted cases, in their registered
order. Direct and hinted Lean results are unaffected by this statement-language
normalization. Each replay uses fresh artifact IDs and leaves all original
reports unchanged.

Freeze the replay input metadata/candidate hashes and implementation hashes
before execution. There are zero new model calls. Original generation costs
remain attached to their trajectories; do not add them a second time to total
expenditure or present replay acceptance as free generation.

## Tests and interpretation

Test unused symbols, symbols used only in assumptions, image sources, v1/v2
statements, non-mutation, idempotence and actual malformed/wrong statements.
Run the existing lineage and task checks. Final accepted replays must pass the
same Lean parser, compilation, exact-type kernel replay and axiom audit.

Report strict-v1 and normalized-v2 acceptance side by side. The replay is an
adaptive correction of evaluator false negatives on development outputs; it is
not an independently confirmed method gain. Future model comparisons should
freeze this normalization policy before any generations.
