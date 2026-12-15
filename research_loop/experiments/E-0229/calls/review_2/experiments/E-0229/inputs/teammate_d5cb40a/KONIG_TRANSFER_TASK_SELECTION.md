# Selection of new Konig-related transfer lemmas

Selected on 2026-11-30 (Asia/Seoul), before model generations on this suite.

## Purpose and selection boundary

The comparison transfers the existing model-statement translation, structural
guard, symbolic proof search and Lean verification workflow to three new
compositional lemmas. Their mathematical content is related to restricting
matchings and enlarging covers, both useful operations in arguments toward
Konig's theorem.

Selection was based on mathematical relevance and the capabilities of the
existing statement language and inference rules, not on model outputs for the
new tasks. The tasks are new to this experiment sequence. They are not claimed
to be absent from model pretraining, independently sampled hard problems or a
broad benchmark.

The goal is to compare frozen inference policies on supported new tasks. It is
not to claim that the current symbolic engine can prove arbitrary matching
theorems or the general Konig theorem.

## Selected statements

Let E be a finite bipartite edge set. A matching in E is a subset of E whose
left and right endpoint projections are each injective. A cover (CL, CR)
contains at least one endpoint of every edge of E.

### 1. Submatching endpoint counts: submatching_projections

Given a matching M in E and an edge set N contained in M, prove:

|pi_L(N)| = |N| and |pi_R(N)| = |N|.

The canonical hypotheses are hM : IsMatching E M and hNM : N subset M.
The conclusion concerns N, not the larger matching M.

Restricting an injective endpoint projection to a subset preserves injectivity.
An injective map on a finite set has an image of the same cardinality. Apply
this separately to the two endpoint maps and combine the equalities.

This tests whether translation preserves which set is the matching, which is
its subset and which set appears in the conclusion. It adds a restriction
premise and corresponding proof steps to the earlier endpoint-count task.

### 2. A cover bounds a submatching: submatching_cover_bound

Given a matching N in E, an edge set M contained in N, and a cover (CL, CR) of E,
prove:

|M| <= |CL| + |CR|.

The canonical hypotheses are hN : IsMatching E N, hMN : M subset N and
hC : IsCover E CL CR. Here M denotes the smaller edge set that must be bounded.

The matching's endpoint injectivity restricts to M, and the subset chain
M subset N subset E allows the cover property to be applied to edges of M.
Partition M according to whether its left endpoint belongs to CL. Inject that
part into CL and the remainder into CR, then add the cardinality bounds.

This is relevant when a proof examines only a selected portion of a matching.
It tests preservation of a subset chain together with the matching and cover
relationships. The target is a general statement about finite edge sets,
not a collection of sampled graph instances.

### 3. Enlarging one side of a cover: expanded_left_cover_bound

Given a matching M in E, a cover (CL, CR) of E and CL contained in DL, prove:

|M| <= |DL| + |CR|.

The canonical hypotheses are hM : IsMatching E M, hC : IsCover E CL CR and
hL : CL subset DL. The given cover still uses CL; the conclusion uses DL.

The existing partition argument first identifies matching edges whose left
endpoints lie in CL. Their endpoint inclusion can be transported through
CL subset DL, giving a bound by |DL|. The other part is bounded by |CR|.

This isolates a cover-expansion composition without requiring a new
cover-valued goal in the statement language. It is useful when comparing a
candidate cover with a larger set of selected vertices.

## Relationship to Konig's theorem

Weak duality bounds every matching by every cover. Konig's theorem additionally
requires construction of a matching and a cover attaining the same size, or an
equivalent optimality argument. The selected lemmas support restrictions,
endpoint counting and cover comparisons used in such arguments.

Passing these three lemmas would not supply the missing alternating-path or
optimal-witness construction. They are three closely related compositions in
the matching/cover setting, not three independent theorem families.

## Existing language and backend limits

The unchanged v2 statement grammar supports typed finite sets, matching, cover,
subset and cardinality-bound assumptions, and goals built from cardinality
comparisons, endpoint images and bounded conjunctions.

It cannot directly express matching-valued or cover-valued conclusions,
unions, disjointness, empty-set constructors, alternating paths or quantified
optimality statements. Consequently, existing manifest tasks such as
matching_subset, cover_monotone, disjoint_matching_union and
equality_certificate cannot simply be supplied to this frontend as new tasks
without a language extension.

The backend also pins exact supported task identifiers, contexts, goals and
Lean declarations. New tasks therefore require explicit task registration,
conservative reference-agreement audits, actual-statement compilation and
exporter declaration pins before generation. This is task-adapter work, even
when the mathematical inference rules remain unchanged.

The selected three need no new statement syntax, model-language guide,
mathematical inference rule or per-rule Lean rendering template. Their
derivations compose existing matching injectivity, subset transport,
restriction, image cardinality, partition, bound addition and conjunction
rules. The final experiment must disclose these adapters and freeze them
before model outputs are examined.

## Prospective backend feasibility checks

A read-only in-memory feasibility check used the existing derive function,
binding enumeration, rule order and budgets:

- At most 5,000 attempted bindings.
- At most 128 newly admitted facts or set definitions.
- At most 20 rounds.
- Ten seconds of search time.

The check constructed human-specified contexts and goals and ran the existing
rule loop. It did not call a model or Lean, write a proof artifact, or replace
a failed model statement. These results are backend feasibility evidence, not
model successes or completed Lean controls.

| Candidate | Search outcome | Attempted bindings | Admitted facts | Rounds | Extracted certificate nodes |
| --- | --- | ---: | ---: | ---: | ---: |
| submatching_projections | Found | 22 | 20 | 4 | 7 |
| submatching_cover_bound | Found | 962 | 59 | 7 | 20 |
| expanded_left_cover_bound | Found | 749 | 79 | 7 | 18 |

The preliminary projection check named the larger matching N and its subset M.
The final canonical convention above names the larger matching M and subset N.
These are alpha-renamings of the same mathematical statement; the table records
the prospective in-memory check. The task adapters and real preflight controls
must use the final registered names and declarations.

Each extracted node is an application of an existing rule. The feasibility
check does not make the resulting certificate available to model prompts.
Actual human-input search/Lean controls belong in the separate implementation
validation record and must remain distinct from model evaluation.

## Excluded candidate and fixed resource limit

A two-sided expanded-cover candidate was also checked before model generation:

Given IsMatching E M, IsCover E CL CR, CL subset DL and CR subset DR,
prove |M| <= |DL| + |DR|.

With the original rule loop and the unchanged limits, it exhausted the
128-fact budget after 1,062 attempted bindings in round 8 before deriving the
goal. This is a limitation of the bounded search configuration, not evidence
that the mathematical statement is false.

The selected one-sided expansion keeps a cover-monotonicity composition while
remaining within the existing resource bound. The budget was not increased
and the inference rules were not optimized to rescue the excluded candidate.
This support-based selection is disclosed; it is not random theorem sampling.

A second feasible alternative, a matching in E bounded by a cover of a
supergraph F with E subset F, was considered but is not included in the final
three-task suite. Its preliminary check found an 18-node certificate in
886 attempts, 57 facts and seven rounds. It must not be silently added after
model outcomes are known.

## Interpretation requirements

Freeze the final statements, adapters, prompts, model/runtime, seeds, budgets,
stopping rules and acceptance criteria before model inference. Keep all failed
generations and cumulative costs. Count end-to-end success only when the actual
model translation preserves the selected theorem and its searched proof passes
the unchanged Lean gate.

The suite measures prospective transfer within a supported, related problem
family. It cannot establish general superiority, freedom from pretraining
exposure or general Konig proof capability. If its model outcomes guide later
changes, treat those outcomes as development evidence and use a fresh task
selection for subsequent evaluation.
