# Kőnig transfer: translation failures and accepted proof traces

Completed on 2026-11-30. This analysis uses the completed
[retained results and ledger records](../experiments/konig_transfer_v1/results.json) and the saved model
candidates, generation metadata, pipeline reports and Lean audit reports.
It describes the frozen experiment; no prompt, parser, audit, search rule or
budget was tuned from these outputs.

The main bottleneck was translating the intended theorem into the statement
language. All five distinct model generations that preserved the intended
theorem led to a Python proof certificate and passed Lean. Many other outputs
were valid JSON with valid field types but changed the mathematical problem.
Structural feedback improved format compliance without adding an accepted
proof in this experiment. Fresh sampling added two accepted translations.

## What the counts mean

Each task has six initial cohorts: cheap and thinking modes, each with seeds
0, 1 and 2. One-shot, structural repair and fresh sampling share each initial
response. Both continuation policies permit at most three additional calls,
and only a structural rejection triggers them. The first structurally valid
answer is terminal, even when its later faithfulness audit rejects it.

Thus a valid but wrong initial answer receives no semantic correction attempt.
An initial success appears in all three policy outcomes without another model
call or another proof verification. There are 18 initial cohorts and 54 policy
rows, not 54 independent problems.

| Task | Policy | Structurally valid | Faithful and Lean accepted | Additional calls after the shared initial |
| --- | --- | ---: | ---: | ---: |
| Submatching projections | One-shot | 5/6 | 2/6 | 0 |
| Submatching projections | Structural repair | 5/6 | 2/6 | 3 |
| Submatching projections | Fresh sampling | 6/6 | 2/6 | 2 |
| Submatching cover bound | One-shot | 1/6 | 1/6 | 0 |
| Submatching cover bound | Structural repair | 4/6 | 1/6 | 9 |
| Submatching cover bound | Fresh sampling | 3/6 | 3/6 | 11 |
| Expanded left cover bound | One-shot | 3/6 | 0/6 | 0 |
| Expanded left cover bound | Structural repair | 6/6 | 0/6 | 3 |
| Expanded left cover bound | Fresh sampling | 3/6 | 0/6 | 9 |

The policy totals are 3/18 accepted for one-shot, 3/18 for repair and 5/18 for
fresh sampling. These include the same three initial successes. The experiment
made 18 initial calls, 15 repair calls and 22 fresh calls: 55 actual model calls.
Summing accepted policy rows gives 11, but only five distinct generation runs
produced an accepted result. All five used thinking mode.

## Submatching projections

The intended theorem says that if M is a matching in E and N is a subset of M,
then N has exactly as many distinct left endpoints as edges, and likewise for
right endpoints. In symbols, both |left(N)| = |N| and |right(N)| = |N|.

All three cheap initial responses passed the structural guard but reversed the
graph and matching roles. For example,
[`ktv1-sp-cheap-s0-base`](../experiments/konig_transfer_v1/evidence/ktv1-sp-cheap-s0-base/statement.json)
contains:

```json
{"predicate": "matching", "edges": "M", "matching": "E"}
```

This says E is a matching in M, whereas the task requires M to be a matching in
E. Its conclusions are also tautologies: |left(N)| = |left(N)| and
|right(N)| = |right(N)|. Removing unused declarations L and R cannot fix either
error. The faithfulness audit rejected these outputs, and both continuation
policies reused those terminal failures with zero further calls.

Thinking seed 0 had the intended mathematical clauses but encoded the two goals
as a bare array instead of an object containing an `all` array. The actual
structural error was `Goal comparison requires exactly: left, relation, right.`
In [`ktv1-sp-think-s0-repair`](../experiments/konig_transfer_v1/results.json),
all three new candidates have the same SHA-256 as the initial candidate.
The feedback did not change the malformed goal wrapper. Neither the previous
answer nor the diagnostic was truncated.

Fresh sampling for this cohort first produced malformed JSON, then a
structurally valid but unfaithful translation. Its
[final candidate](../experiments/konig_transfer_v1/evidence/ktv1-sp-think-s0-fresh/statement.json)
again reverses the matching roles, makes the left equality tautological and
equates the right endpoint count to the left endpoint count instead of |N|.
It therefore improves the structural count without recovering the theorem.

Thinking seeds 1 and 2 translated the theorem correctly on their initial calls.
For each, the fixed Python search found a seven-node certificate in 22 rule
attempts, with 20 accepted facts over four rounds. Lean accepted both.
These two initial successes explain all six accepted policy rows for this task;
repair and fresh sampling added no success.

## Submatching cover bound

The intended theorem assumes N is a matching in E, M is a subset of N, and
(CL, CR) covers E. Its conclusion is |M| <= |CL| + |CR|. The graph E, matching N
and smaller edge set M have different roles, and the translation must retain
all three.

All three cheap initial responses used a singleton `all` conjunction, which
the fixed grammar rejects. They also swapped the graph and matching roles.
The repair calls removed the first structural obstacle by adding conclusions.
For example,
[`ktv1-sc-cheap-s0-repair`](../experiments/konig_transfer_v1/evidence/ktv1-sc-cheap-s0-repair/statement.json)
contains the requested bound plus |CL| <= |M| and |CR| <= |M|. Those extra
inequalities do not follow in general: a cover can contain many vertices while
M is empty. All three cheap repair outputs made this same mathematical change
and retained the reversed matching premise. They passed the structural guard
but failed the faithfulness audit. Cheap fresh sampling exhausted all three
new-call allowances without escaping the singleton-conjunction error.

Thinking seeds 0 and 1 initially omitted the required `matching` field:

```json
{"predicate": "matching", "edges": "N"}
```

The structural error was
`Assumption requires exactly: edges, matching, predicate.`
Both repair branches repeated the defect through all three new calls.
In contrast, both fresh branches produced the correct translation on their
first new call, using the unchanged original prompt and their registered fresh
seeds. See
[`ktv1-sc-think-s0-fresh`](../experiments/konig_transfer_v1/evidence/ktv1-sc-think-s0-fresh/statement.json)
and
[`ktv1-sc-think-s1-fresh`](../experiments/konig_transfer_v1/evidence/ktv1-sc-think-s1-fresh/statement.json).
Their matching premise has `edges: E` and `matching: N`, together with
M subset N, the cover of E and the requested cardinality bound.

Thinking seed 2 already succeeded on the initial call. Each of these three
faithful generations led to a 20-node Python certificate, using 962 rule
attempts, 59 accepted facts and seven rounds, and each passed Lean.
Thus the repair policy retains the initial 1/6 success, while fresh sampling
reaches 3/6. The two fresh successes are actual new accepted model outputs,
not reused baseline results.

## Expanded left cover bound

The intended theorem assumes M is a matching in E, (CL, CR) covers E and
CL is a subset of DL. Enlarging the left part of the cover should preserve the
bound: |M| <= |DL| + |CR|.

Cheap initial outputs again used a singleton conjunction. Their premise
`matching(edges=M, matching=M)` asserted that M is a matching in itself,
losing its connection to E. In
[`ktv1-ec-cheap-s0-repair`](../experiments/konig_transfer_v1/evidence/ktv1-ec-cheap-s0-repair/statement.json)
and seed 2's repair, the model made the conjunction structurally acceptable by
duplicating the same wrong inequality, |CL| + |CR| <= |M|. Seed 1 instead added
three different inequalities, including ones not requested. All three repair
branches became structurally valid on their first new call and then failed the
faithfulness audit. Cheap fresh sampling remained structurally invalid after
all three new calls.

The thinking outputs already passed the structural guard but did not preserve
the assumptions. Seeds 0 and 2 omitted the matching premise entirely, leaving
M unrelated to the covered graph. Seed 1 used
`matching(edges=M, matching=M)`, again losing M subset E. Its conclusion
was the requested bound, but the remaining assumptions cannot justify it:
a matching outside E need not be covered by a cover of E. See
[`ktv1-ec-think-s1-base`](../experiments/konig_transfer_v1/evidence/ktv1-ec-think-s1-base/statement.json).
All three were terminal semantic failures, so neither policy attempted to
repair them.

No model output for this task reached proof search or Lean. The repair policy's
6/6 structural validity and 0/6 acceptance illustrate why format compliance is
not a substitute for theorem preservation. A separate pre-inference backend
control established that the fixed search can solve the correctly specified
task; that control is not a model success.

## Five actual accepted generations

| Generation run ID | Origin | Python plan nodes | Lean |
| --- | --- | ---: | --- |
| `ktv1-sp-think-s1-base` | Shared initial | 7 | Accepted |
| `ktv1-sp-think-s2-base` | Shared initial | 7 | Accepted |
| `ktv1-sc-think-s2-base` | Shared initial | 20 | Accepted |
| `ktv1-sc-think-s0-fresh` | First fresh continuation | 20 | Accepted |
| `ktv1-sc-think-s1-fresh` | First fresh continuation | 20 | Accepted |

The two projection generations have identical candidate bytes. The three cover
generations encode the same intended statement. These are five accepted
generation events on two theorem targets, not five different discovered
theorems. Each actual proof report records exact target-type agreement,
independent kernel replay and an unavailable reference-proof module.
Continuation rows that reuse an initial success do not rerun those checks.

## Relation to the earlier weak-duality result

The earlier [weak-duality comparison](WEAK_DUALITY_FRESH_RESAMPLE_RESULTS.md)
found 1/6 accepted with structural feedback and 0/6 with fresh sampling.
That observed repair advantage did not carry over uniformly. Here repair adds
zero successes over the shared initial responses, while fresh sampling adds two
on the submatching cover theorem. On the other two tasks neither continuation
policy adds a success.

This does not establish that feedback is generally inferior. The policies use
different seed schedules as well as different feedback, and these are only
three closely related lemmas. The useful observation is narrower: the method
ranking depends on the task and the failure type. A syntax diagnostic may be
repeatedly ignored, or may induce a valid format with the wrong mathematics.
A fresh sample sometimes restores the missing relation without receiving any
error feedback.

The successful cases show that the fixed backend can certify these faithful
translations within its registered limits. The failed cases chiefly measure
translation and stopping-policy limitations, not Lean's ability to prove the
correctly specified statements. The conservative canonical faithfulness audit
also does not decide arbitrary logical equivalence.

## Artifact checks

After completion, a read-only consistency check verified:

- The [frozen protocol](../experiments/konig_transfer_v1/protocol.json) matches
  the SHA-256 recorded in the ledger's protocol_sha256 field
  `8c72e8f879fb90927e4b24cfb744401ced3ef622727be42bf969a2fe2d82d4e8`.
- All 63 frozen source and input hashes match. The recorded execution source
  commit is `5619f4130af5d206065a0cfe514d072e13aa6b8b`.
- All 36 distinct generation metadata files and their recorded final candidate
  hashes match the ledger; all 36 distinct pipeline-report hashes also match.
  Reused policy rows point to existing artifacts rather than new generation
  directories.
- All five distinct accepted Lean reports contain
  `type_matches: true`, `kernel_replayed: true` and
  `reference_module_available: false`.

Tracked final statements, accepted proof evidence and all round records are
linked above through experiments/konig_transfer_v1. The following raw paths are
local-only and ignored by Git.

Raw candidates and round metadata are under `runs/statements/<generation_run_id>/`.
Pipeline reports are under `runs/statement_pipeline/<pipeline_run_id>/`.
Lean reports are under `runs/proofs/<pipeline_run_id>-check/`.
The ledger records these IDs and hashes, including the aliases used for
terminal initial-response reuse. This analysis performed no additional model
generation or Lean verification.
