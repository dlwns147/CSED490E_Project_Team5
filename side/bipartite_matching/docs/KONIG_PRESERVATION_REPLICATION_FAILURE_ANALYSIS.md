# Preservation replication: failure analysis and proof provenance

The frozen preservation guide accepted 0/18 new outputs, compared with 3/18
for the baseline on seeds 3, 4 and 5. There are no guide-only gains, three
baseline-only successes, no shared successes and fifteen shared failures.
All three paired losses occur in thinking mode. Both arms are freshly generated;
no historical outcome is counted as a new success.

This is a seed-robustness replication on three known development tasks. The
guide, task language and acceptance rules were frozen before these outputs.
The result supports retaining this guide as an unsuccessful experimental
condition on this suite, rather than adopting it as the default. It does not
show that preservation instructions are universally harmful.

See the [main report](KONIG_PRESERVATION_REPLICATION_RESULTS.md), the
[registered protocol](../experiments/konig_preservation_replication_v1/PROTOCOL.md),
and the [complete results](../experiments/konig_preservation_replication_v1/results.json)
for costs, exact paired records and request provenance.

## Where the outputs stopped

Each cell reports a count out of three new seeds for that task/mode.

| Task | Mode | Baseline structure | Guide structure | Baseline exact | Guide exact |
| --- | --- | ---: | ---: | ---: | ---: |
| Submatching projections | Cheap | 3 | 3 | 0 | 0 |
| Submatching projections | Thinking | 2 | 2 | 2 | 0 |
| Submatching cover bound | Cheap | 0 | 0 | 0 | 0 |
| Submatching cover bound | Thinking | 2 | 1 | 1 | 0 |
| Expanded left cover bound | Cheap | 0 | 1 | 0 | 0 |
| Expanded left cover bound | Thinking | 2 | 3 | 0 | 0 |

The baseline has nine structural rejections, six faithfulness rejections and
three accepted proofs. The guide has eight structural rejections and ten
faithfulness rejections. Structure alone therefore slightly favors the guide
(10/18 versus 9/18), while exact task success favors the baseline (3/18 versus
0/18). No faithful candidate fails later search or Lean verification.

All cheap outputs fail. The baseline reaches two theorem targets; the guide
reaches none. The previously successful guided expanded-left-cover result is
not reproduced by any of the three new seeds.

## Submatching projections

The intended statement assumes that M is a matching in E and N is a subset of M.
It concludes that each endpoint image of N has cardinality equal to |N|.

Cheap baseline outputs replace the requested endpoint-count assertions with
reflexive equalities: each endpoint image is compared with itself. They also
reverse the graph and matching roles. These tautological conclusions are true
but do not answer the requested problem. For example, see
[baseline seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-cheap-s3-base/statement.json).

Cheap guided outputs instead declare independent left/right endpoint sets and
compare their sizes with |N|. A suggestive name does not relate an arbitrary
set to an endpoint image. [Guided seed 4](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-cheap-s4-guide/statement.json)
does preserve the matching and subset assumptions, but its extra endpoint sets
are still unconstrained. Taking N empty and one of these sets nonempty makes
its conclusion false. Seeds 3 and 5 additionally reverse the matching roles.
Removing unused L/R declarations does not repair either defect.

The thinking results distinguish three separate failure mechanisms:

- Baseline seed 3 uses an unsupported bare array for the conjunction goal and
  reverses the matching roles. The first guard error is: Goal comparison
  requires exactly: left, relation, right.
- [Guided seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-think-s3-guide/statement.json)
  uses matching(M,M), making E unused. This altered assumption still makes M a
  matching and can support the requested endpoint counts for N. Its rejection
  means that the fixed object/premise contract was not preserved; it does not
  establish that this altered theorem is false.
- [Guided seed 4](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-think-s4-guide/statement.json)
  uses matching(M,E), which says that E is a matching inside M. That does not
  say that N, a subset of M, has injective endpoints. For example, E may be empty
  while M=N contains two edges sharing a left endpoint. The premises then hold
  but the left-endpoint equality fails.
- [Guided seed 5](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-think-s5-guide/statement.json)
  omits the required matching field. The guard reports: Assumption requires
  exactly: edges, matching, predicate.

Baseline thinking seeds 4 and 5 both translate the intended statement faithfully
and pass Python search and Lean. Their paired guided outputs fail, accounting
for two of the three losses.

## Submatching cover bound

The target assumes matching(E,N), subset(M,N) and cover(E,CL,CR), and asks for
|M| <= |CL| + |CR|.

Every cheap baseline output places a single comparison inside an all wrapper.
The registered language requires two to four comparisons in a conjunction,
so the guard rejects it. These outputs also reverse the matching roles.
Every cheap guided output applies an endpoint-image operator to CL or CR,
which are vertex sets rather than edge sets, and changes the requested bound.
The first reported type error is: Goal comparison.left.set requires a symbol
of type edges. See the paired [baseline seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-sc-cheap-s3-base/statement.json)
and [guided seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-sc-cheap-s3-guide/statement.json).
Neither output is silently reformatted.

[Baseline thinking seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-sc-think-s3-base/statement.json)
is faithful and passes a 20-node searched proof. Its paired
[guided output](../experiments/konig_preservation_replication_v1/evidence/kprv1-sc-think-s3-guide/statement.json)
omits the matching field, producing the third paired loss.

Baseline thinking seed 4 uses an unsupported card_le goal predicate instead of
the relation field, together with invalid image expressions. Guided thinking
seed 5 also uses card_le. Their first reported error is a goal-field mismatch,
so they never reach a semantic assessment or proof search.

[Guided thinking seed 4](../experiments/konig_preservation_replication_v1/evidence/kprv1-sc-think-s4-guide/statement.json)
and baseline thinking seed 5 have a different problem: matching(N,N) removes
the connection between N and E. Take E empty, N=M a singleton edge set, and
both cover sets empty. The translated premises hold but the requested bound
becomes 1 <= 0. This is a substantive missing premise, not a cosmetic naming
difference. Guided thinking seed 5 contains the same premise error in addition
to its unsupported goal syntax.

## Expanded left cover bound

The intended assumptions are matching(E,M), cover(E,CL,CR) and CL subset DL.
The conclusion is |M| <= |DL| + |CR|.

All cheap baseline outputs use a one-element conjunction, make M its own graph,
and reverse the size bound using the original cover. The conjunction guard
stops them before those mathematical changes are assessed.
Cheap guided seeds 3 and 4 apply endpoint-image operators to vertex sets and
are rejected by the type guard.

[Cheap guided seed 5](../experiments/konig_preservation_replication_v1/evidence/kprv1-ec-cheap-s5-guide/statement.json)
is structurally valid, but replaces the conclusion with
|CL| + |CR| <= |DL| + |CR|. That inequality follows from CL subset DL; it is a
different, easier true consequence and does not bound the matching size.
It also reverses the matching roles. This is another reason not to equate
faithfulness rejection with a mathematically false conclusion.

Both baseline thinking seeds 3 and 4 omit the matching assumption.
Baseline thinking seed 5 likewise omits it and additionally uses an unsupported
edges image operator; the latter causes its structural rejection.
[Guided thinking seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-ec-think-s3-guide/statement.json)
replaces matching(E,M) with matching(M,M). Guided thinking seeds 4 and 5 omit
the matching assumption entirely.

These thinking candidates do not connect M to the covered graph E. Choose E
empty, M a singleton, and CL=DL=CR empty: the remaining premises hold while the
claimed bound is 1 <= 0. Adding a self-matching premise still permits that
counterexample. The guide's three structurally valid thinking outputs therefore
remain semantically unsuccessful.

## Repetition across new seeds

The table counts distinct SHA-256 hashes of the saved final candidate JSON
bytes. The pooled columns add the original seeds 0, 1 and 2 under the same
task/mode/arm. These are output-diversity counts, not success counts.

| Task | Mode | Baseline distinct /3 new | Guide distinct /3 new | Baseline distinct /6 pooled | Guide distinct /6 pooled |
| --- | --- | ---: | ---: | ---: | ---: |
| Submatching projections | Cheap | 2 | 2 | 3 | 4 |
| Submatching projections | Thinking | 3 | 3 | 5 | 5 |
| Submatching cover bound | Cheap | 1 | 1 | 1 | 1 |
| Submatching cover bound | Thinking | 3 | 3 | 5 | 4 |
| Expanded left cover bound | Cheap | 1 | 2 | 2 | 3 |
| Expanded left cover bound | Thinking | 3 | 3 | 5 | 6 |

The cheap submatching-cover arm is especially repetitive: each prompt variant
produces its own byte-identical failed candidate across all six seeds 0-5.
The three new cheap expanded-cover baseline outputs are also byte-identical.
Projection cheap seeds 3 and 5 repeat within each arm, while seed 4 differs.

A different candidate hash may reflect formatting, unused declarations or
symbol choices rather than a different mathematical approach. Conversely,
identical final candidates do not imply identical thinking text or token cost.
The two successful projection candidates have different JSON bytes but yield
the same canonical statement and deterministic certificate. New seeds provide
additional generation events; they do not create new theorem problems.

## Actual successful proof provenance

Only these three new baseline generations pass the complete pipeline:

| Generation | Certificate nodes | Search attempts | Search rounds | Final Lean |
| --- | ---: | ---: | ---: | --- |
| kprv1-sp-think-s4-base | 7 | 22 | 4 | Accepted |
| kprv1-sp-think-s5-base | 7 | 22 | 4 | Accepted |
| kprv1-sc-think-s3-base | 20 | 962 | 7 | Accepted |

All three accepted statements require no unused-symbol removal. Their actual
model candidates are bound to the saved generated responses and compiled into
the search context and goal; the certificates are checked and exported
deterministically. The exact-target and independent kernel replay stages pass,
with only propext, Quot.sound and Classical.choice as audited axioms.
Reference modules are unavailable to candidate verification.

The saved verifier reports for [projection seed 4](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-think-s4-base/verification.json),
[projection seed 5](../experiments/konig_preservation_replication_v1/evidence/kprv1-sp-think-s5-base/verification.json)
and [submatching-cover seed 3](../experiments/konig_preservation_replication_v1/evidence/kprv1-sc-think-s3-base/verification.json)
record actual new checks. They are not reused historical acceptances or
human-reference substitutions. The two projection runs share the same derived
proof, but both incur and retain their own model and verification work.

## Interpretation

The replication again separates format compliance from preservation of the
problem. The guide slightly increases structural validity without producing a
faithful statement. Its two earlier successes are not evidence of stable
performance across seeds: the fixed guide has no success in this replication,
while the baseline reproduces three successes on the same two task targets.

Some failures would require data-format correction; others require restoring
object roles or a missing graph-membership premise. Still others replace the
goal with a true but irrelevant consequence. These categories must remain
separate. The registered audit is conservative and does not decide arbitrary
mathematical equivalence, but its goal-preservation requirement prevents trivial
or unrelated truths from becoming apparent solver successes.

No prompt, guard or score was changed after observing these outputs. The result
does not select a new method, prove universal inferiority of guidance, or finish
general Konig. It records a negative fixed-guide replication and locates the
remaining translation failures for any separately registered future study.
