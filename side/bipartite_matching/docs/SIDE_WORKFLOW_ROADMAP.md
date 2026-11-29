# Adapting the Side Proof Workflow to Matching

Status: updated 2026-11-29. The first typed plan/check/export route is implemented
and verified with human-authored controls. Whole-plan model generation has been
evaluated, and bounded deterministic search has produced a Lean-accepted plan.
See [STRUCTURED_PROOF_PLANS.md](STRUCTURED_PROOF_PLANS.md),
[the model results](WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md), and
[algorithmic search](MATCHING_SEARCH.md). Model-guided rule selection remains planned.

## Updated primary direction

The user requires model involvement in the main research route. Follow
[MODEL_REQUIRED_WORKFLOW.md](MODEL_REQUIRED_WORKFLOW.md): replicate the original
model statement translation, guarded symbolic search, certificate checking and
Lean verification. The CPU engine below is a backend/control. The model-statement
frontend, constrained decoding, structural repairs and offline faithfulness audit
are implemented for weak_duality; see the registered statement pilot.

## Why there are already Python files

Python manages installation, data, model calls, checking, repair, accounting,
symbolic plan validation/export, and bounded rule search. Lean expresses the general statements
and provides the final proof check.

The initial domain-specific search gap is now filled for the small weak-duality
fragment. The broader remaining work is richer auxiliary constructions, harder
lemmas, and effective search guidance. Whole-plan model generation is available
but its first four candidates failed JSON syntax.

| Original side component | Role | Current matching counterpart |
| --- | --- | --- |
| `geo_translate.py` | Propose formalizations and auxiliary objects | Human-reviewed statements in `proofs/tasks.json`; automated translation is not currently needed |
| `geo_decl.py` | Declare objects and constraints; construct numerical figures | `Basic.lean` defines matching objects; graph data supports examples, not general proofs |
| `geo_closure.py` | Search domain rules and auxiliary constructions; record derivations | Typed plans and bounded forward rule search implemented |
| `geo_check.py` | Independently replay exact certificate steps, subject to stated limitations | Plan validation implemented; existing Lean audit remains the final correctness gate |
| `geo_lean.py` | Deterministically export certificates using proved rules | Rule-by-rule deterministic Lean export implemented for the initial fragment |
| Model runs and failure analysis | Measure methods, inspect failures, improve search | `proof_model.py`, `proof_check.py`, `proof_repair.py`, reports and regression controls |

Numerical figures in the geometry workflow guide search; they are not universal
proofs. Its Python certificate checker also documents limitations concerning
nondegeneracy and configuration readings. The transferable idea is to separate
proposal, search, checking, and export, with explicit assumptions at each stage.

## What the initial experiments established

The direct-Lean baseline, partition-hint condition, and bounded feedback repairs
are documented in:

- [Unassisted experiment](WEAK_DUALITY_EXPERIMENT_V1.md).
- [Partition-hint experiment](WEAK_DUALITY_HINT_EXPERIMENT_V1.md).
- [Compiler-feedback repair experiment](WEAK_DUALITY_REPAIR_EXPERIMENT_V1.md).

No model proof was accepted. Every candidate from the hinted and repair
conditions failed parsing. This is narrow development evidence from one theorem
and seed, not a general model ranking. It motivates separating mathematical
choices from Lean syntax in the next implementation.

The existing pipeline and failed runs remain useful comparison baselines. The
current primary route is the model-statement frontend and faithfulness evaluation in
the existing side-style pipeline. The bounded CPU search is its backend/control.

## First milestone: a symbolic weak-duality plan

Keep the exact general theorem: for arbitrary finite bipartite edges, a matching
`M`, and a cover `(CL, CR)`, prove `M.card ≤ CL.card + CR.card`.

Represent a derivation over symbolic sets and hypotheses, not over a particular
sampled graph:

1. Define `ML = {e ∈ M | e.1 ∈ CL}` and
   `MR = {e ∈ M | e.1 ∉ CL}`.
2. Derive that these filters partition `M`, hence
   `|M| = |ML| + |MR|`.
3. Restrict matching endpoint injectivity to each filtered set.
4. Derive that the left image of `ML` lies in `CL`.
5. Use `M ⊆ E`, the cover disjunction, and the negative filter condition
   to derive that the right image of `MR` lies in `CR`.
6. Apply image-cardinality and subset bounds, then add the inequalities.

The model can eventually propose predicates, projections, intermediate
obligations, and rule applications. It must not be able to introduce an
unproved injectivity claim, strengthen the hypotheses, or change the target.

Implemented components and the remaining search extension:

| Component | Responsibility and status |
| --- | --- |
| `scripts/proof_plan.py` | Typed expressions, hypotheses, rule applications, and a derivation DAG |
| `scripts/plan_check.py` | Validate types, rule contracts, premise references, side conditions, acyclicity, and the requested conclusion |
| `scripts/lean_export.py` | Render supported, checked plans as deterministic Lean proof bodies |
| `scripts/matching_search.py` | Implemented bounded enumeration; model-guided rule ranking remains future work |

Start with the smallest useful rule fragment: filter membership, subset
composition, disjunction elimination, injectivity restriction, image inclusion,
finite-set cardinality, and addition of bounds. Unsupported steps must fail
explicitly. A schema-valid plan is not automatically a mathematical proof.

The exporter uses the existing Basic-only environment and generic finite-set
facts. With verification enabled, it feeds the unchanged exact theorem into
`scripts/proof_check.py`, including independent kernel replay and axiom audit.
If additional proved rule modules become necessary, introduce a separately
versioned assistance condition and update the audit policy explicitly; never
silently relax the current baseline.

## Development gates

Gates 1-5 below have initial weak-duality development implementations/results,
including failed model attempts and a successful deterministic control. Broader
search comparisons and gate 6 remain future work.

1. **Document the rule fragment and proof obligations.** Review the symbolic
   representation against the existing mathematical definitions.
2. **Build a deterministic end-to-end control.** A human-authored weak-duality
   plan must export to a proof accepted by the current checker. Label this as
   infrastructure validation, not model discovery.
3. **Add rejection controls.** Test missing premises, cycles, incorrect endpoint
   types, a noncomplementary partition, omission of the cover premise, and
   attempted replacement of the target or introduction of the target as an
   assumption. The final Lean gate must reject invalid mathematical derivations.
4. **Add bounded search.** Record which choices are supplied by the human,
   enumerated by Python, or selected by the model, together with node/time
   budgets. Include a deterministic search baseline.
5. **Run a preregistered structured-output comparison.** Preserve the fixed
   theorem, model identity, seed policy, and all cost records. Declare the rule
   vocabulary and supplied mathematical assistance before generation.
6. **Broaden only after this slice works.** Add related finite-set and matching
   lemmas, then formalize path flipping, alternating reachability, and cover
   construction toward Kőnig. These later constructions are not implemented.

A template containing the entire weak-duality proof can validate the pipeline,
but its success is not evidence that a model found the proof. Do not call
`Reference.weak_duality` or provide its body to the model. Generic reusable
rules, target-specific templates, and model-selected steps must be distinguished
in reports.

## Experiments and costs

Compare four explicitly labelled conditions:

- Direct Lean generation.
- Direct Lean generation with the partition hint and bounded compiler feedback.
- Deterministic structured-plan construction/search.
- Model-assisted structured plans with deterministic export.

The structured conditions supply a rule vocabulary and an exporter. Even if
their mathematical hint is unchanged, their assistance differs from direct
Lean generation. Report that difference rather than attributing all gains to
model reasoning.

Measure exact-statement verified success, all input/output tokens including
thinking, failed attempts, search nodes, search time, export time, checking time,
and total per-task cost. Count repair and model-selection calls. Report one-time
rule-library/exporter development and validation separately from per-task
inference cost; do not present hand-written engineering as free model reasoning.

Weak duality is now a development task. Repeated success on it cannot establish
generalization. Freeze additional theorem variants or families before a later
evaluation; keep any final set untouched by method changes.

## Mathematical boundaries

Concrete matching/cover certificates establish claims about particular graphs.
They are useful in the separate programming track and for debugging conjectures.
They do not prove weak duality or Kőnig for every finite graph.

The implemented plan is instead a symbolic derivation under arbitrary variables.
Python validation provides early diagnostics; Lean establishes the resulting
formal theorem. Human review still checks that the fixed formal statement
faithfully expresses the intended mathematics.

No Euclidean coordinates are needed. The relevant auxiliary objects are
partitions, maps, paths, matchings, covers, and reachability sets.

All implementation stays under `side/bipartite_matching`. Existing sibling
work is preserved. Documentation is English; raw trial artifacts remain ignored.

## Completed projection method comparison

The statement frontend now supports matching_projections through language v2
(endpoint images and conjunctions). The [completed comparison](MATCHING_PROJECTIONS_RESULTS.md)
tests direct Lean, mathematical hints, free translation and grammar translation
with fixed model weights and three seeds per mode. It reports original strict
results separately from an explicit posthoc unused-symbol normalization replay.
The objective remains choosing accurate, low-token workflows; a working symbolic
backend is infrastructure for that comparison, not a predetermined winning method.
