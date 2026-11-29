# Structured Weak-Duality Proof Plans

## Scope and result

This is the first implemented structured-proof route for the matching lab.
A human-authored symbolic plan is parsed in Python, checked against a small rule
language, exported deterministically to Lean, and passed to the existing isolated
exact-statement kernel audit.

Both the 17-node left-first plan and the 18-node right-first plan passed all
three Lean stages on 2026-11-29 (Asia/Seoul). This validates the implementation,
not model proof discovery. No language model was called. The developer used the
existing mathematical walkthrough and checked reference to implement and review
the human controls; these are not blind or held-out tasks.

## 1. Represent a general proof, not a graph instance

The fixed input context is:

- `E, M : Finset (L × R)`, `CL : Finset L`, `CR : Finset R`.
- `hM : IsMatching E M`: matching edges belong to the graph, and both
  endpoint projections are injective on the matching.
- `hC : IsCover E CL CR`: each graph edge has a selected endpoint.

The exact goal remains `M.card ≤ CL.card + CR.card`. The endpoint types and
sets are symbolic; no particular finite graph is sampled.

The main plan is [weak_duality.json](../proofs/plans/weak_duality.json).
For example, its first node is:

```json
{
  "id": "left_part",
  "rule": "filter",
  "source": "M",
  "side": "left",
  "target": "CL",
  "positive": true
}
```

This defines `ML = {e ∈ M | e.1 ∈ CL}`. A matching negative filter defines
`MR = {e ∈ M | e.1 ∉ CL}`. The negative filter is essential: an edge with
both endpoints covered must be counted only once.

The remaining nodes establish:

1. `ML ⊆ M`, `MR ⊆ M`, and `MR ⊆ E`.
2. Left projection is injective on `ML`; right projection is injective on `MR`.
3. The left image of `ML` lies in `CL`.
4. The right image of `MR` lies in `CR`, using `hC`, `MR ⊆ E`, and
   the fact that the left endpoint is not selected.
5. Thus `|ML| ≤ |CL|` and `|MR| ≤ |CR|`.
6. Complementary filters give `|M| = |ML| + |MR|`; adding the bounds proves
   the fixed goal.

The [right-first plan](../proofs/plans/weak_duality_right_first.json) instead
partitions by right-cover membership. It uses the opposite projections and an
extra commutativity step to restore the target's left-then-right sum. It is a
second control of rule composition, not a second independent theorem.

## 2. Check the rule derivation in Python

[proof_plan.py](../scripts/proof_plan.py) supplies immutable `Term`, `Fact`,
`Node`, and `Plan` data structures. Terms distinguish edges, left vertices,
right vertices, and natural-number expressions.

A JSON plan has exactly `schema_version`, `task`, `nodes`, and `result`.
Nodes form an ordered acyclic derivation: references must point to fixed roots
or earlier nodes. The language has no arbitrary assumption, claimed conclusion,
Lean source, Python execution, or reference-theorem rule.

[plan_check.py](../scripts/plan_check.py) computes each conclusion from its
premises. It does not trust a conclusion written in the input.

| Rule | Required premises and derived fact |
| --- | --- |
| `filter` | A finite edge set, endpoint side, same-side target, and polarity define a filtered set |
| `matching_subset` | Matching hypothesis gives `M ⊆ E` |
| `matching_injective` | Matching hypothesis gives injectivity of the chosen projection |
| `filter_subset` | A filter is contained in its source |
| `subset_trans` | Compose subsets with the same middle set |
| `restrict_injective` | Restrict an injective projection along a subset of its actual domain |
| `filter_image` | The positive filter's chosen projection lands in the filter target |
| `cover_image` | A negative cover-membership filter inside `E` lands in the opposite cover side |
| `card_bound` | Matching projection, domain, injectivity and image inclusion give a cardinality bound |
| `partition_card` | Complementary filters of the same source and predicate give a cardinality equality |
| `add_bounds` | Add two natural-number inequalities |
| `rewrite_card` | Replace the bound's left side using an equality with exactly matching middle expression |
| `commute_bound` | Commute the two summands on an inequality's right side |

The final inferred fact must be exactly the frozen goal. The checker rejects
missing premises, wrong types, noncomplementary filters, mismatched domains,
unknown rules, duplicate names, forward references, and altered targets.

Limits are 64 KiB for input files, 128 nodes, 48-character ASCII identifiers,
and 2,048 expanded expression nodes at depth at most 32. Expanded-size accounting
also bounds repeated references to shared expressions. Duplicate JSON keys are
rejected. These limits are implementation bounds, not mathematical restrictions
on the arbitrary graph in the theorem.

A `PLAN_VALID` result means the supported rule checks passed. It is **not**
the final Lean acceptance result.

## 3. Export individual steps to Lean

[lean_export.py](../scripts/lean_export.py) revalidates the plan and renders each
rule using a fixed Lean fragment. It creates internal names `p0, p1, ...`,
independent of user-supplied labels. It never inserts arbitrary input as Lean
source, imports the reference module, or reads a saved reference proof body.

For example, the filter node becomes:

```lean
let p0 := (M.filter (fun e => e.1 ∈ CL))
```

A cardinality-bound node uses the separately derived injectivity and image facts:

```lean
have p12 : (p0).card ≤ (CL).card := by
  rw [← Finset.card_image_of_injOn p8]
  exact Finset.card_le_card p10
```

The complete output is one `by ...` term. It proves the existing declaration
using only `MatchingProofs.Basic` and its generic finite-set dependencies.
There is no target-sized proof template selected by task name: changing the
valid plan changes the sequence of rendered rule applications. The adapter is
nevertheless intentionally limited to this task context and rule fragment.
The initial human controls did not use automatic search or model generation.
Subsequent implementations are documented in [MATCHING_SEARCH.md](MATCHING_SEARCH.md)
and [the model experiment report](WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md).

## 4. Apply the unchanged Lean gate

With `--check`, export calls the existing `proof_check.check`:

1. Parse exactly one complete proof term.
2. Compile against the unchanged frozen theorem with Basic-only imports.
3. Independently replay kernel declarations, compare the exact target, and
   audit axiom dependencies.

The verifier, trusted Basic module, task manifest, sandbox limits, and reference
exclusion policy were not changed for this implementation. The positive controls
reported only the allowed foundations `propext`, `Quot.sound`, and
`Classical.choice`.

Python rules can contain implementation mistakes; the Lean gate is the final
mathematical check. Human review is still needed for correspondence between the
formal statement and the intended theorem.

## 5. Run it yourself

In the existing WSL environment:

```bash
cd /home/maz2r/projects/CSED490E_Project_Team5/side/bipartite_matching
source .venv/bin/activate
python scripts/plan_check.py proofs/plans/weak_duality.json
python scripts/lean_export.py --plan proofs/plans/weak_duality.json --run-id my-wd-plan-01 --check
```

Use a new run ID each time. Prior artifacts are never overwritten.

The second command saves the exact plan, generated proof, source hashes, source
Git state, timings, and zero model-call/token counts under
`runs/plans/my-wd-plan-01/`. The existing Lean report is under
`runs/proofs/my-wd-plan-01-check/report.json`.
Without `--check`, status is only `EXPORTED`, never `ACCEPTED`.

The runner does not infer authorship from arbitrary input. The supplied fixtures
and this report explicitly label the current controls as human-authored.
Zero model tokens does not measure or erase human/assistant implementation cost.

Fast Python controls:

```bash
python -m unittest discover -s tests -p 'test_proof_plan.py' -v
```

Real Lean controls, with a fresh prefix:

```bash
PLAN_CONTROL_PREFIX=my-wd-controls-01 python -m unittest discover -s tests -p 'test_plan_integration.py' -v
```

This runs two positive plans, a missing-cover negative plan, and a deliberately
corrupted exported proof. All raw artifacts remain under ignored `runs/`.

## 6. Observed verification

The final integration run used prefix `wd-plan-v1`.

| Control | Result | Lean verification time |
| --- | --- | ---: |
| Left-first, 17 nodes | `ACCEPTED`: parse, compile, kernel audit | 3.918 s |
| Right-first, 18 nodes | `ACCEPTED`: parse, compile, kernel audit | 3.605 s |
| Cover premise removed | `PLAN_REJECTED`; no Lean candidate emitted | Not invoked |
| Last exported term replaced by `hM` | `ELABORATION_FAILED`; parsing passed | 1.986 s |

The fourth control simulates an exporter defect: a matching hypothesis does not
have the required cardinality-inequality type. It demonstrates that final
acceptance does not rely solely on the Python plan checker.

All 44 fast Python controls passed. The real Lean integration test passed all
four control expectations in 9.538 seconds. Validation and export for each
positive plan were each below one millisecond in this run; these single-machine
control timings are not performance benchmarks.

An earlier development left-plan check also passed (5.053 seconds); its artifacts
are retained as `wd-plan-v1-dev-left`. It is not counted as a separate theorem.
No models were called in either development or final controls.

The compact [results record](../experiments/weak_duality_plan_v1/results.json)
contains artifact hashes and per-stage results. Runs were performed before the
implementation commit; source hashes identify the exact files, and Git state
records the then-untracked implementation files. The result record also binds
the test sources used for reproduction.

## Subsequent experiments

[Model-generated plans](WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md) were tested under
two guide versions; all four candidates failed JSON parsing. Separately,
[bounded deterministic search](MATCHING_SEARCH.md) found a plan that passed Lean.
The human controls above remain infrastructure validation, not model results.
Model-guided rule choice and broader theorem families remain future work.

## Task-aware projection extension

The initial experiments above concern weak_duality. The current certificate
checker also supports matching_projections, with E, M and the matching premise
as roots and the conjunction of both image-cardinality equalities as its goal.
The generic image_card and and_intro rules extend the library to 15 rules;
the weak-duality search retains its original 13-rule vocabulary and counts.
Each task is pinned to its existing exact Lean declaration. See
[MATCHING_PROJECTIONS_WALKTHROUGH.md](MATCHING_PROJECTIONS_WALKTHROUGH.md).
