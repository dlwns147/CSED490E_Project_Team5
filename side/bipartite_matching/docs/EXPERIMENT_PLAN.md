# End-to-End Bipartite Matching Proof Experiment

## Intended scope

Rebuild the complete experiment and verification workflow used in the existing
side project on a new domain problem, beginning with maximum bipartite matching.
This includes implemented stages and the intended progression from failure
analysis to better search and certified fallbacks. The objective remains exactly
right LLM-assisted solutions and proofs at low total cost.

The scope is not limited to competitive-programming code generation and tests.
Formalization, construction/search, certificates, independent checking, Lean
verification, error analysis, and method improvement are all part of the plan.
Domain-specific mechanisms must be adapted to graphs rather than copied literally
from geometry.

Work stays under side/bipartite_matching in the parent repository. Preserve existing
side files. Documentation is English; explain progress to the user in Korean.

## Relationship to the existing side workflow

| Existing geometry/proof workflow | Bipartite matching counterpart | Current state |
|---|---|---|
| Problem statement and formal DSL | Precise finite bipartite graph and maximum-matching specification | Public task selected; formal definitions pending |
| Faithfulness of the formalized statement | Check that parsing and encoding preserve the original graph and objective | Input validation exists; formal correspondence pending |
| Figure construction | Construct/parse graph instances and validate their constraints | Implemented for the current dataset |
| Symbolic search and auxiliary constructions | Construct a matching, search for augmenting paths, and construct an optimality witness | Reference solver exists; certificate-producing experiment pending |
| Proof certificate | Matching M plus vertex cover C with equal cardinality | Not implemented |
| Independent exact checker | Check matching validity, cover validity, and equal cardinality without reading gold answers | Not implemented |
| Lean rule library and theorem export | Prove certificate-checker soundness and bind each checked instance to the actual graph | Not implemented |
| Tampered-proof controls | Reject corrupted graph bindings, matchings, covers, sizes, and proof objects | Certificate controls pending; basic grader controls exist |
| Failure analysis and search improvement | Separate specification, construction, certificate, checking, and resource failures; improve the responsible stage | Initial compile failure recorded |
| Certified fallback and cost comparison | Compare alternative certified constructions/search policies and count only verified outcomes | Not implemented |

The existing Lean files, such as GeoBase.lean and GeoRules.lean, formalize geometric
objects and rules. The workflow and trust discipline are reusable; graph definitions
and matching theorems need their own formalization.

## What is already available

- Library Checker Matching on Bipartite Graph, pinned at
  5994acc0f088a2fe84e8cc854a671053a9bfbaf6.
- One public example, 40 development graphs, and 43 evaluation graphs.
- Development optimal sizes cross-checked by the reference solver and an
  independent exhaustive oracle.
- Isolated C++17 compilation/execution and the official gold-aware grader.
- Local Qwen3 inference, token/timing records, and exact model/runtime pins.
- English documentation, bootstrap commands, and infrastructure regression tests.

These are supporting components. The proof-producing workflow is not complete.
The official grader uses a known optimal size and cannot substitute for the planned
independent certificate checker or Lean verification.

All 84 graphs are instances of one programming task. They are not 84 independent
natural-language problem statements. The original constraints require at least
one edge and forbid duplicate edges. Extensions must be labeled separately.

## First complete example

Use the small development graph with edges (0,0), (0,1), (1,0), with two vertices
on each side. A matching M={(0,1),(1,0)} has size two. The cover consisting of both
left vertices also has size two.

The complete walkthrough should:
1. State the original graph and optimization objective.
2. Encode them as precise finite objects without adding the conclusion as an assumption.
3. Construct a candidate matching and cover.
4. Serialize a certificate bound to the original input.
5. Accept it with an independent checker that does not read a reference answer.
6. Verify the relevant definitions, checker-soundness theorem, and concrete
   instance in Lean.
7. Reject deliberately corrupted versions and record the time and assumptions.

The target is this entire chain on one understandable example before a large run.

## Certificate and mathematical guarantee

A certificate contains a candidate matching M and a vertex cover C for the same
graph G. Check that:
- Every matching edge belongs to G.
- No two matching edges share an endpoint.
- Every graph edge has at least one endpoint in C.
- The matching and cover cardinalities are equal.

Every matching N has size at most the size of any vertex cover C. Consequently,
a valid certificate establishes |N| <= |C| = |M| for every matching N, so M is maximum.
This implication does not need a gold optimum value.

For bipartite graphs, Konig's theorem guarantees that a maximum matching has a cover
of equal size. Proving the certificate's sufficient condition does not require first
formalizing the entire existence theorem.

Represent left and right vertex types distinctly. Reject out-of-range identifiers,
duplicate certificate entries, nonexistent edges, and malformed data. Bind the
certificate to the actual graph: a hash records identity but does not by itself prove
that a parser or formalization preserved its meaning.

## Lean work and trust boundary

Introduce finite graph, matching, cover, and optimality definitions. Implement a
computable certificate predicate/checker and prove a theorem of the form:

    check(G, M, C) = true -> M is a maximum matching of G

Then connect the parsed instance and certificate to those exact definitions.
An abstract mathematical lemma alone does not verify an arbitrary Python/C++
implementation. A proof about an incorrectly encoded graph is still a proof about
the wrong input. Record the input binding, assumptions, Lean/Mathlib versions, and
the actual successful checks. Do not use sorry or silently assume the target claim.

This is an instance-level guarantee for an accepted result. It does not automatically
prove that an LLM-generated C++ program terminates and solves every possible input.
Universal solver correctness is a separate potential extension.

## Experimental progression

1. Formalize the problem and certificate contract; explain each object and guarantee.
2. Implement the first small complete certificate example and independent checker.
3. Add Lean definitions, the soundness proof, and the concrete-instance connection.
4. Add mutation controls and checks of parser/graph binding before relying on acceptance.
5. Define the LLM's role explicitly for each arm: producing a solver, a construction,
   a certificate, a formalization, or a proof. Keep the interfaces and information
   available to each method comparable.
6. Freeze the protocol and compare cheap generation, more reasoning, and
   certificate-guided repair/search. Reuse initial candidates where comparisons
   require it. Keep setup observations separate.
7. Analyze failures by stage rather than reporting only one score.
8. Investigate graph-specific improvements: augmenting-path search, alternating
   reachability for cover construction, and alternative certified constructions.
   Compare against a trusted classical solver and state where the LLM contributes.
9. Expand to larger/reserved instances and eventually other domain problems only
   after the small full pipeline is working.

The old geometry plan's auxiliary-point filtering and algebraic fallback motivate
the search-improvement and certified-fallback stages. A matching experiment needs
graph-appropriate mechanisms; it does not literally need geometric auxiliary points.

## Evaluation and cost

Distinguish:
- Programs passing the finite judge suite.
- Graph instances with an accepted optimality certificate.
- Graph instances connected to a successful Lean-checked claim.

Never collapse these into one unqualified correctness number. Report compiler errors,
invalid outputs, failed certificates, rejected formal proofs, and timeouts separately.
Count all generation/reasoning tokens, including failed attempts and repairs, and
measure construction/search/checker/Lean CPU and wall time.

Code-generation cost belongs to a generation/repair episode; per-instance verification
cost is separate. Many graphs for one generated program do not create independent
LLM tasks. Quantify variation over repeated generations without overstating
generalization from one problem.

Before decisive comparisons, record the hypotheses, conditions, budgets, evaluation
rules, and decision criteria. Freeze development/evaluation boundaries. Evaluation
data used to change a method must become development data. Public upstream inputs
are not guaranteed absent from pretraining.

## Current local inference configuration

Use the explicit original hybrid tag qwen3:4b-q4_K_M, with digest and runtime pins
in configs. The moving qwen3:4b alias used during setup selected a thinking-only
checkpoint and is not the active model.

The qwen3-official-raw-v1 renderer uses the official one-system/one-user format.
Cheap has an empty closed thinking prefix and a 2,048 output-token cap. Think has
the assistant prefix and an 8,192 cap. Context is 16,384, temperature 0.6,
top_p 0.95, and top_k 20. These are initial settings, not an established optimal policy.

See README.md for operational commands and SETUP_VERIFICATION.md for observed
setup results. Lean and certificate implementation are the next substantive stages.
