# Matching Projections: No-Training Method Comparison v1

Registered before model calls on 2026-11-29 (Asia/Seoul). protocol.json freezes
implementation and task/prompt hashes, runtime identity and exact trajectory order.

## Research objective

With fixed model weights, compare inference workflows by exact correctness and
total tokens, including failed attempts and extra calls. A method is useful if
it reaches a desired correctness level at lower cost. Model training and
fine-tuning are excluded. The translation-plus-symbolic workflow is one candidate
method; it is not a predetermined winner.

The task is matching_projections: each endpoint image of a finite matching has
cardinality equal to the matching. Both equalities are required under the exact
existing declaration in proofs/tasks.json. This is a known helper theorem and
a development experiment, not a broad or contamination-free benchmark.

## Conditions

Four routes x two modes x seeds 0, 1, 2 = 24 independent trajectories:

| Route | Model input and responsibility | Further computation |
| --- | --- | --- |
| direct | Fixed Lean target and Basic definitions; generate full proof | Existing Lean checker |
| hint | Same input plus frozen mathematical outline; generate full proof | Same Lean checker |
| translate | English theorem plus generic v2 statement guide/schema; translate assumptions and goal | Structural guard, offline faithfulness audit, bounded search, certificate, Lean |
| grammar | Same free translation, then a second real schema-constrained model call | Same guard/audit/search/certificate/Lean |

The hint has no Lean proof or library lemma identifiers. Translation routes see
no reference JSON, Lean target, proof plan, proof hint or faithfulness verdict.
They use actual model data and never fall back to a human reference.

No route uses repair in this experiment. Grammar-only is separated from structural
feedback so its results are not attributed to a bundled repair mechanism.
All seeds independently regenerate their initial responses; no call is reused.
The route order rotates by seed; cheap then think are run within each route.
Do not change the order or prompts based on intermediate outcomes.

## Frozen budgets and environment

Pinned existing Qwen3 4B Q4_K_M model and Ollama version in configs/model-lock.json.
Official raw Qwen3 template; context 16384; free generation temperature 0.6,
top_p 0.95, top_k 20; output caps cheap 2048 and think 8192.
The second grammar call is nonthinking, temperature 0, cap 1024, same seed.

Maximum 30 model calls and 129,024 output tokens across the whole experiment.
Each call has an 1800-second infrastructure timeout. Incomplete generation is a
failure; thinking text cannot be substituted for final output. Formatter draft
bound 4096 UTF-8 bytes; candidate bound 16 KiB. No hidden truncation.

The same bounded search limits apply to translation trials: 5000 bindings,
128 new conclusions, 20 rounds, 10 seconds. Projection search uses generic
matching-injectivity, injective-image-cardinality and conjunction rules.
The new rules are engineering provided to the solver, not model discoveries.

## Language, faithfulness and final acceptance

Statement language v2 adds endpoint-image set expressions and conjunctions of
cardinality comparisons. It can express incorrect statements, wrong images,
missing conjuncts and extra hypotheses; grammar does not force the answer.
The v1 inputs and historical runs remain preserved.

Offline task agreement is judged before search. The audit accepts alpha-renaming,
symbol ordering, conjunction ordering and equality symmetry for this task.
It rejects extra assumptions, incorrect images, collapsed left/right sides and
missing conclusions. This is a conservative reference-based evaluation policy,
not a general semantic-equivalence checker and not online repair feedback.

Success for direct/hint means the unchanged checker accepts the exact frozen Lean
target. Success for translation means real output lineage, faithful original-task
translation, a valid discovered certificate and the same Lean acceptance.
The original Basic-only imports, full-term parser, isolated compilation, fresh
kernel replay, exact-type check and axiom policy remain unchanged.

## Controls before model generation

Run the relevant existing tests and new multi-task/type/lineage tests.
A supplied audited statement must reach actual Lean acceptance through search.
Also verify a wrong projection/missing premise is rejected and a corrupted
exported proof fails Lean. Recheck weak_duality with the extended backend.
Human controls are excluded from model success and token totals.

## Predictions and decision rules

Before model generation:
- At least two of six free-translation trajectories will be faithful and accepted.
- At least three of six grammar trajectories will be faithful and accepted.
- At least one of twelve direct/hint trajectories will pass the Lean checker.
- Every faithful translation will be solved within the registered search budget.

For each route and mode, report accepted/3 and all input and output tokens.
Keep input/output separate and also show their sum; both matter even on a local
model. Within a mode, compare observed success counts first, then cumulative
tokens when counts tie. Also identify conditions for which another condition is
at least as accurate with no greater token cost. These are development
observations, not a conclusive universal ranking.

Retain every failure. Do not expand a condition's budget, fix its output by hand,
change faithfulness after outcomes, or retry infrastructure failures silently.
Unknown usage stays unknown, with known partial totals reported separately.

## Comparability limits

Direct/hint receive an audited Lean statement; translation starts from English
and receives a reusable symbolic rule engine. This compares whole workflows with
different assistance, not identical information or isolated model ability.
The grammar route has a second-call allowance; its added cost is explicitly paid.

Compare matching_projections with the previous weak_duality results descriptively.
The earlier task used statement language v1 and one seed per mode; the new task
uses v2 and three seeds. Differences in theorem, language and assistance prevent
attributing a cross-task token difference solely to the theorem or the method.

Three seeds on one new theorem do not establish domain-level generalization.
Do not treat 24 trajectories as 24 independent mathematical tasks. General
Kőnig remains pending. One-time formalization, rule implementation, reference
auditing and software engineering are not inference tokens and must be disclosed
as necessary infrastructure. Include search/checker time alongside model cost.
