# Kőnig theorem proof tasks

## Research objective

The experiment asks whether a local language model can produce correct Lean proofs at low generation and repair cost. The mathematical subject is finite bipartite matching. The final target is **Kőnig's theorem**: the maximum matching cardinality equals the minimum vertex-cover cardinality.

A successful run supplies a proof accepted by Lean for the exact fixed statement. Finding a matching for one graph, passing Python tests, or producing convincing prose does not prove the general theorem.

The initial suite mixes small onboarding lemmas with a general theorem target. It establishes a reproducible proof-generation and checking workflow; it is not yet a broad benchmark or evidence of a research improvement.

## Mathematical representation

A graph is a finite edge set `E : Finset (L × R)`. Both endpoint types have decidable equality. The types need not be finite: finite edges suffice, and isolated vertices do not change either optimum. They represent distinct parts even when instantiated with the same underlying type.

The definitions in `lean/MatchingProofs/Basic.lean` are:

| Definition | Meaning |
| --- | --- |
| `IsMatching E M` | `M` contains graph edges, and both endpoint projections are injective on `M`. |
| `IsCover E CL CR` | Every edge has its left endpoint in `CL` or its right endpoint in `CR`. |
| `IsMaximum E M` | `M` is a valid matching at least as large as every valid matching. |
| `IsMinimumCover E CL CR` | The cover is at most as large as every valid cover. |
| `KonigGoal E` | There exist a valid matching and a valid cover with equal cardinalities. |

The equal-size witness formulation yields the usual optimal-value equality by weak duality. A **maximum** matching has largest cardinality; an inclusion-maximal matching is insufficient.

`KonigGoal` is a proposition definition, not a proof or an assumed axiom.

## Initial task suite

The authoritative statements are in `proofs/tasks.json`. Each `declaration` ends before `:=`; the checker appends the proposed proof body.

| ID | Split | Purpose |
| --- | --- | --- |
| `empty_matching` | smoke | Check the empty matching. |
| `matching_subset` | smoke | Restrict a matching while preserving injectivity. |
| `matching_projections` | smoke | Count the endpoint sets of a matching. |
| `cover_monotone` | smoke | Enlarge a cover. |
| `weak_duality` | development | Bound every matching by every cover. |
| `equality_certificate` | development | Deduce optimality from equality and explicit weak duality. |
| `disjoint_matching_union` | development | Unite matchings whose endpoint sets are disjoint. |
| `konig_single_edge` | development | Construct the equal-size witness for a one-edge graph. |
| `submatching_projections` | prospective_transfer | Preserve endpoint counts after restricting a matching. |
| `submatching_cover_bound` | prospective_transfer | Bound a selected subset of a matching using a cover. |
| `expanded_left_cover_bound` | prospective_transfer | Transport the left-side bound through an enlarged cover set. |
| `konig_general` | challenge | Prove the witness theorem for every finite edge set. |

Eleven tasks have checked reference proof bodies, including three prospective-transfer backend controls. The general theorem is **statement-checked only** and has no reference proof in this setup. These statuses describe artifacts, not model performance.

The split labels are an initial work allocation, not an independent train/test partition. These tasks are closely related. Do not describe them as independent hard benchmark problems.

## Dependencies and reference policy

Every candidate imports only `MatchingProofs.Basic`. Basic imports `Mathlib.Data.Finset.Card`, supplying generic finite-set definitions and lemmas. It does not import the reference proofs, Hall's theorem, or all of Mathlib.

`lean/MatchingProofs/Reference.lean` gathers the eight proofs under distinct names. The root library imports it so `lake build` checks them. Candidate files must not import the root `MatchingProofs` module or `MatchingProofs.Reference`.

The `equality_certificate` statement explicitly assumes the following bound for its fixed graph:

> For every matching N and cover (DL, DR), |N| <= |DL| + |DR|.

This is the weak-duality dependency, passed as a hypothesis. The task checks the deduction of optimality; it does not independently reprove weak duality. All other initial reference bodies use only their displayed hypotheses and generic imported lemmas. All `allowed_local_lemmas` lists are empty.

Reference bodies are visible development artifacts. Keep them out of model prompts and retrieval unless running a separately labelled reference-assisted experiment. Their existence does not establish that a model reproduced them independently.

## What the weak-duality proof does

1. Partition matching edges according to whether their left endpoint is selected by the cover.
2. Inject the first group into the selected left vertices.
3. Use the cover property to place every remaining edge's right endpoint in the selected right vertices.
4. Inject that second group into the selected right vertices.
5. Add the two cardinality inequalities.

Endpoint injectivity ensures that two matching edges cannot be charged to the same selected endpoint. This argument applies to arbitrary finite edge sets.

## Experimental workflow

1. **Read and formalize.** Review the English task, exact declaration, definitions, and quantifiers.
2. **Generate.** Give the local model the fixed declaration and allowed context. Request only a Lean proof body beginning with `by`.
3. **Check.** Assemble the fixed declaration with the body. The model may fill the proof but must not replace the statement.
4. **Repair.** For a bounded number of attempts, return compiler diagnostics and request a corrected proof body.
5. **Record.** Save prompts, model/configuration, every body, diagnostics, elapsed time, token counts when available, and final acceptance.
6. **Compare.** Use identical statements and compute budgets to compare one-shot generation with bounded compiler-feedback repair.

Lean acceptance establishes the formal statement. Reviewing whether the formal statement expresses the intended mathematics remains necessary.

Reject unfinished proofs, new axioms, declaration replacement, and imports exposing completed targets. Standard Lean logical axioms such as `propext`, `Classical.choice`, and `Quot.sound` differ from unfinished proofs. Inspect actual axiom dependencies as well as compiler exit status.

## Extending toward the general theorem

Choose and declare one proof route before adding intermediate tasks.

**Alternating paths.** Define alternating reachability from unmatched left vertices of a maximum matching. Prove that no unmatched right vertex is reachable. Construct the cover from unreachable left and reachable right vertices; prove coverage and equal cardinality. Path flipping and its effect on cardinality and injectivity are substantial formalization tasks.

**Minimum cover and Hall.** Choose a minimum cover. Prove a cover-exchange lemma: removing selected left vertices and adding their unselected right neighbors preserves coverage. Minimality yields Hall inequalities. Apply finite Hall on each side, obtaining two matchings with disjoint endpoint sets, and unite them. This is a legitimate Hall-assisted route, but Hall has comparable mathematical strength. It changes the strict assistance policy and must be labelled in a separate task set.

Neither route is silently available as a shortcut in the initial strict imports. Add checked intermediate statements before offering them as model assistance, and preserve the original manifest for interpretable comparisons.

## First milestones

- Reproduce all eight reference checks and the general-goal statement check.
- Measure one-shot and bounded-repair results on smoke tasks.
- Obtain a model-generated weak-duality proof with the same strict imports.
- Add a substantial intermediate lemma for the chosen general-proof route.
- Attempt `konig_general` after its required definitions and dependencies are explicit.

The final milestone is a kernel-checked general theorem with no unfinished proof dependencies. Report that theorem as pending until then, even if graph-instance experiments and helper proofs succeed.


## Prospective transfer suite

Three new-to-experiment composition lemmas use the unchanged v2 cardinality
statement language and existing inference rules. Their precise mathematical
selection, capability boundary and pre-model excluded candidate are documented
in [KONIG_TRANSFER_TASK_SELECTION.md](KONIG_TRANSFER_TASK_SELECTION.md).

The first has hypotheses IsMatching E M and N subset M, and proves both endpoint
image cardinalities of N equal |N|. The second has IsMatching E N, M subset N,
and IsCover E CL CR, and bounds |M| by |CL| + |CR|. The third has IsMatching E M,
IsCover E CL CR and CL subset DL, and bounds |M| by |DL| + |CR|.

Human-input search and the full Lean gate passed for all three before model
inference. Their accepted proof bodies are under proofs/references; the eight
original module-based references remain unchanged. These controls are not model
successes and are excluded from candidate prompts. The three new tasks are
related, capability-selected compositions, not independent hard problem families
or a completed proof of general Konig.

The prospective protocol is
[experiments/konig_transfer_v1/PROTOCOL.md](../experiments/konig_transfer_v1/PROTOCOL.md).
It freezes one-shot, structural-feedback and fresh-sampling policies before
seeing model output, with shared initial generations and explicit unique costs.

The [completed model results](KONIG_TRANSFER_RESULTS.md) solve the first two
tasks in some thinking trajectories. In that transfer study, no model output
for the enlarged-left-cover task passed faithfulness. Reference-checked status denotes the separate human
control, not successful model proof generation.

The subsequent [common preservation guide study](KONIG_PRESERVATION_RESULTS.md)
produced the first faithful model statement and searched Lean proof for
expanded_left_cover_bound (thinking seed 0). It also produced a submatching-cover
proof, while losing the original projection successes. These are experimental
outcomes, not a proof of general Konig or uniformly improved task coverage.
