# Preservation guidance: gains, regressions and failure traces

This analysis compares the completed preservation-guide one-shot arm with its
paired retained unguided one-shot baseline. It uses the same three tasks, modes,
initial seeds and output caps. The common checklist is an added prompt appendix;
it is not an extra checker and does not modify or repair the actual output.

The guide produces two accepted results, compared with three baseline results.
Both guided successes occur on previously failed cohorts. All three baseline
successes regress. These changes matter more than the net count alone: the
guide solves the expanded-left-cover task for the first time in this model
experiment sequence, but loses all projection-task successes.

See the [main results](KONIG_PRESERVATION_RESULTS.md) for all-attempt token costs,
the [registered protocol](../experiments/konig_preservation_v1/PROTOCOL.md) for
the fixed condition, and [results.json](../experiments/konig_preservation_v1/results.json)
for the paired records, raw-call accounting and exact artifacts.

## Paired outcomes and stages

There are eighteen paired task-mode-seed conditions, with three seeds per
task/mode. All guided calls are new one-shot generations. Baseline outputs are
retained controls, not new calls. A success requires faithful translation,
Python proof search, certificate checking and the complete Lean audit.

| Task | Mode | Baseline structure /3 | Guide structure /3 | Baseline exact /3 | Guide exact /3 |
| --- | --- | ---: | ---: | ---: | ---: |
| Submatching projections | Cheap | 3 | 3 | 0 | 0 |
| Submatching projections | Thinking | 2 | 2 | 2 | 0 |
| Submatching cover bound | Cheap | 0 | 0 | 0 | 0 |
| Submatching cover bound | Thinking | 1 | 2 | 1 | 1 |
| Expanded left cover bound | Cheap | 0 | 1 | 0 | 0 |
| Expanded left cover bound | Thinking | 3 | 2 | 0 | 1 |

Total structural validity changes from 9/18 to 10/18. Exact success changes
from 3/18 to 2/18. There are two guide-only successes, three baseline-only
successes, no shared successes and thirteen shared failures. No cheap output
succeeds in either arm.

Both arms cover two of the three theorem targets, but the sets differ:
the baseline covers projections and the submatching bound; the guide covers
the submatching bound and expanded left cover. The union across conditions
covers all three, but neither single policy solves all three targets.

## Submatching projections: partial corrections and new regressions

The target assumes M is a matching in E and N is a subset of M, then asks for
both endpoint-image cardinalities of N to equal its edge count.

All three guided cheap outputs introduce named endpoint sets, such as
left_endpoints/right_endpoints or left_end/right_end. Those names are declared
as independent finite sets; no statement relates them to N. They are not the
language's derived image expressions.

For example, [guided cheap seed 0](../experiments/konig_preservation_v1/evidence/kpv1-sp-cheap-s0-guide/statement.json)
corrects the baseline's swapped matching roles and keeps N subset M, but asks
for |left_endpoints| = |N| using an unconstrained set. Choosing N empty and
left_endpoints nonempty violates that claim. The natural-language name does
not define a derived endpoint set. Removing unused L/R declarations cannot
supply the missing relation. Seed 1 also retains swapped matching roles;
seed 2 likewise introduces unconstrained endpoint sets.

[Guided thinking seed 0](../experiments/konig_preservation_v1/evidence/kpv1-sp-think-s0-guide/statement.json)
fixes the baseline's bare goal array by wrapping the two comparisons in the
required all object. It also changes the correct matching(E,M) premise into
matching(M,E), which reverses the graph and matching roles. Structure becomes
valid, but the theorem contract is not preserved.

Both previously successful thinking seeds regress:

- [Seed 1](../experiments/konig_preservation_v1/evidence/kpv1-sp-think-s1-guide/statement.json)
  omits the required matching field and again uses a bare goal array. The first
  reported guard error is: Assumption requires exactly: edges, matching, predicate.
- [Seed 2](../experiments/konig_preservation_v1/evidence/kpv1-sp-think-s2-guide/statement.json)
  writes matching(M,M), leaving E unused. The audit removes only that unused
  declaration, then rejects the altered object/premise contract.

The seed-2 case illustrates a limit of the acceptance policy: the endpoint
count conclusion may still be provable from the modified matching premise.
The rejection is a failure to preserve the registered translation contract,
not a claim that every rejected statement is mathematically false. The offline
audit checks a conservative set of allowed equivalences, not arbitrary logical
equivalence or every alternative sufficient premise.

The guide therefore scores 0/6 on this task, versus the baseline's 2/6.

## Submatching cover bound: one new success and one lost success

The intended assumptions are matching(E,N), M subset N and cover(E,CL,CR).
The conclusion is |M| <= |CL| + |CR|.

All three guided cheap outputs are byte-identical. They apply an endpoint-image
operator to CL and CR, which are vertex sets rather than edge sets. The guard
rejects this with: Goal comparison.left.set requires a symbol of type edges.
The same outputs also swap the graph/matching roles and change the requested
bound. No semantic audit or proof search runs after this structural failure.
See [cheap seed 0](../experiments/konig_preservation_v1/evidence/kpv1-sc-cheap-s0-guide/statement.json).

[Thinking seed 0](../experiments/konig_preservation_v1/evidence/kpv1-sc-think-s0-guide/statement.json)
becomes structurally valid, but writes:

```json
{"predicate": "matching", "edges": "N", "matching": "N"}
```

This loses the connection between N and the graph E covered by CL/CR. It is
not a harmless change of names. Set E empty, let N=M contain a single edge,
and let both cover sets be empty: the translated premises hold, while the
claimed bound becomes 1 <= 0.

[Thinking seed 1](../experiments/konig_preservation_v1/evidence/kpv1-sc-think-s1-guide/statement.json)
is a genuine new success. Its matching(E,N), subset(M,N), cover(E,CL,CR) and
requested bound all agree with the task. The actual model statement produces
a 20-node Python certificate and passes the exact-target Lean audit.

[Thinking seed 2](../experiments/konig_preservation_v1/evidence/kpv1-sc-think-s2-guide/statement.json)
loses its baseline success. It uses an assumption-style card_le predicate in
the goal instead of the supported relation field, and also writes
matching(N,N). The first reported error is: Goal comparison requires exactly:
left, relation, right. The invalid output is retained; it is not reformatted.

The task-level count stays 1/6, but a different seed succeeds. Reporting only
that unchanged total would hide both the gain and the regression.

## Expanded left cover bound: a new successful target

The target requires matching(E,M), cover(E,CL,CR), CL subset DL and the bound
|M| <= |DL| + |CR|.

[Thinking seed 0](../experiments/konig_preservation_v1/evidence/kpv1-ec-think-s0-guide/statement.json)
now preserves all three premises and the goal. The baseline omitted the
matching assumption. The new actual statement reaches Python search, produces
an 18-node certificate and passes the full Lean gate. This is the first
accepted model result for this target in the experiment sequence; the earlier
human-input control was a separate backend check.

The other guided thinking outputs fail:

- [Seed 1](../experiments/konig_preservation_v1/evidence/kpv1-ec-think-s1-guide/statement.json)
  omits matching, uses card_le as a goal key and supplies M as a string where
  the comparison expects a list of cardinality terms.
- [Seed 2](../experiments/konig_preservation_v1/evidence/kpv1-ec-think-s2-guide/statement.json)
  has valid structure but uses matching(M,M), losing M subset E. Empty E and
  empty cover sets with a nonempty matching M provide a counterexample to its
  claimed bound.

Cheap seeds 0 and 2 are byte-identical and again apply endpoint-image operators
to vertex sets DL/CR. They fail the type guard. Cheap seed 1 is structurally
valid but changes the goal to |DL| + |CR| <= |CL| + |CR| while keeping CL subset
DL. That is the reverse of the inclusion's cardinality implication, and the
requested matching-size bound has disappeared. It also swaps matching roles.
See [cheap seed 1](../experiments/konig_preservation_v1/evidence/kpv1-ec-cheap-s1-guide/statement.json).

The guide improves this task from 0/6 to 1/6, entirely through thinking seed 0.

## Accepted proof traces and interpretation

The two accepted outputs are separate real model generations, not reused
baseline successes:

| Generation | Task | Certificate nodes | Lean |
| --- | --- | ---: | --- |
| kpv1-sc-think-s1-guide | Submatching cover bound | 20 | Accepted |
| kpv1-ec-think-s0-guide | Expanded left cover bound | 18 | Accepted |

Both pass strict faithfulness without unused-symbol removal. Their stored
reports show exact target-type agreement, independent kernel replay and no
reference module available. The only audited axioms are propext, Quot.sound
and Classical.choice. No failed model output was replaced by a reference.

A read-only analysis checked all 78 frozen paths, every guided final candidate
against its recorded actual model response, all eighteen generation metadata
and pipeline-report hashes, and the two existing Lean audit reports. It made
no additional model or Lean calls. Final statements and proof evidence are
retained under the experiment directory; full raw thinking and runtime logs
remain local-only under ignored runs.

The observations support a narrow conclusion: this generic checklist changes
which translations succeed, but does not reliably preserve mathematical roles
or prevent schema mistakes. Some outputs fix one part while changing another.
The experiment alone does not identify why the model made those changes,
nor does it justify selecting the successful seeds as a new policy.

The checklist was designed using previous failures on these known tasks. Treat
this as development evidence. Retain the regressions, preserve the unchanged
acceptance gates, and use new tasks for any later generalization claim.
