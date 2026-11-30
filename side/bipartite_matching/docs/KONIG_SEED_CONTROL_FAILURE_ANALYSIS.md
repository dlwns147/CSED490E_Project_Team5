# Kőnig seed control: format repair without theorem preservation

The completed seed-control diagnostic retained the same initial translations
and used the fresh-resampling seed schedule for structural repair. The new arm
still accepted 3/18 trajectories, all inherited initial successes. None of its
13 new calls produced a faithful translation or reached proof search or Lean.

The changed schedule improved final structural validity from the historical
repair arm's 15/18 to 17/18. It did not improve exact task success. The useful
distinction is between repairing the required data fields and preserving what
those fields say about the original graph.

See the [registered protocol](../experiments/konig_seed_control_v1/PROTOCOL.md)
and [complete recorded outcomes](../experiments/konig_seed_control_v1/results.json)
for configuration, all round candidates, errors, costs and source hashes.
Historical evidence is retained in the
[transfer experiment](../experiments/konig_transfer_v1/results.json).
This analysis made no additional model calls or Lean checks.

## Shared initial responses and comparison boundaries

There are eighteen task-mode-seed cohorts: three tasks, cheap/thinking modes and
three initial seeds. Nine initial responses are structurally valid and therefore
terminal under both continuation policies. Their outcomes are reused without
new generation or verification. Nine structurally rejected initial responses
are eligible for up to three new calls.

For each eligible cohort, round r uses seed 1000 + 10 * initial_seed + r in both
fresh resampling and the new repair arm. Fresh receives the original base prompt.
Repair receives that same base prompt plus the preceding final answer and its
actual structural error. The prompt therefore differs by a feedback package;
this does not separate the diagnostic text from the effect of showing the prior
answer. The comparator outputs were already observed, so this is a development
diagnostic, not a new held-out evaluation.

Both policies stop at the first structurally valid response, even if the later
offline faithfulness audit finds wrong mathematics. No semantic/reference
judgment or Lean error is returned to the model.

| Task | Historical fixed-seed repair: valid / accepted | New seed-matched repair: valid / accepted | Historical fresh: valid / accepted |
| --- | ---: | ---: | ---: |
| submatching_projections | 5/6 / 2/6 | 5/6 / 2/6 | 6/6 / 2/6 |
| submatching_cover_bound | 4/6 / 1/6 | 6/6 / 1/6 | 3/6 / 3/6 |
| expanded_left_cover_bound | 6/6 / 0/6 | 6/6 / 0/6 | 3/6 / 0/6 |
| All three tasks | 15/18 / 3/18 | 17/18 / 3/18 | 12/18 / 5/18 |

The two extra structurally valid results are thinking seeds 0 and 1 of
submatching_cover_bound. Both remain mathematically wrong. Changing the seed
schedule did not add an accepted result.

## Submatching projections: the same malformed goal persists

The intended statement is that N, a subset of a matching M in E, has exactly
as many distinct left and right endpoints as edges. Thinking seed 0 already
expresses the intended assumptions and comparisons but puts the two comparisons
directly in a goal array:

```json
"goal": [
  {"relation": "eq", "left": [{"image": "left", "set": "N"}], "right": ["N"]},
  {"relation": "eq", "left": [{"image": "right", "set": "N"}], "right": ["N"]}
]
```

The frozen language requires an object containing an `all` array for a
conjunction. The guard reports
`Goal comparison requires exactly: left, relation, right.`

In [kscv1-sp-think-s0-repair](../experiments/konig_seed_control_v1/evidence/kscv1-sp-think-s0-repair/statement.json),
all three repaired candidates are byte-identical to the original candidate,
despite using seeds 1001, 1002 and 1003. They also match the unchanged malformed
candidate in the historical fixed-seed repair branch. The actual feedback was
not truncated. The new arm costs 18,318 cumulative tokens on this cohort,
versus 22,354 for fixed-seed repair, with the same structural failure.

At the paired first seed 1001, fresh resampling also fails, but with malformed
JSON rather than the same goal-wrapper error. It later becomes structurally
valid but unfaithful. Neither continuation adds a success on this task.

Cheap initial outputs remain terminal mistranslations. Thinking initial seeds
1 and 2 remain accepted. These five initial outcomes are reused; the new
experiment did not regenerate or reverify them.

## Submatching cover bound: adding a field preserves the wrong graph

The intended premises say that N is a matching in E, M is a subset of N, and
CL/CR cover E. The conclusion bounds the number of edges in M by the cover size.

The two initially invalid thinking outputs contain:

```json
{"predicate": "matching", "edges": "N"}
```

The guard correctly reports that the matching assumption requires the keys
`edges`, `matching` and `predicate`. It does not tell the model the correct
graph name or provide a reference statement.

With initial seed 0, the first matched-seed repair uses seed 1001 and produces:

```json
{"predicate": "matching", "edges": "N", "matching": "N"}
```

This is structurally valid. It says N is a matching in N, so it no longer
establishes that N lies inside the graph E covered by CL/CR.
The desired conclusion remains unchanged and is not justified.
See [kscv1-sc-think-s0-repair](../experiments/konig_seed_control_v1/evidence/kscv1-sc-think-s0-repair/statement.json).

This is a mathematical failure, not merely a different equivalent phrasing.
For example, take E empty, N=M containing one edge, and both cover sets empty.
The translated premises hold, while the claimed bound becomes 1 <= 0.

At exactly the same first retry seed 1001, the retained fresh output instead has:

```json
{"predicate": "matching", "edges": "E", "matching": "N"}
```

It preserves the intended theorem and passed search and Lean in the preceding
experiment. See [ktv1-sc-think-s0-fresh](../experiments/konig_transfer_v1/evidence/ktv1-sc-think-s0-fresh/statement.json).
The matched repair stops after one new call as a semantic failure; the
historical fixed-seed repair remained structurally invalid after three calls.

Initial seed 1 follows a similar pattern more slowly. New retries 1011 and
1012 repeat the original missing-field candidate exactly. Retry 1013 finally
adds `matching: N` while retaining `edges: N`; it is structurally valid but
unfaithful. See [kscv1-sc-think-s1-repair](../experiments/konig_seed_control_v1/evidence/kscv1-sc-think-s1-repair/statement.json)
and its round records in results.json. In contrast, the first fresh retry at
seed 1011 was already correct and passed Lean:
[ktv1-sc-think-s1-fresh](../experiments/konig_transfer_v1/evidence/ktv1-sc-think-s1-fresh/statement.json).

The cheap branches encounter a different error: a singleton conjunction is
not a supported conjunction. Each matched repair supplies enough comparisons
to pass the format guard while retaining reversed graph/matching roles.
Seed 0 adds, among other clauses, the reverse inequality that the cover size
is at most the matching size. Seeds 1 and 2 add inequalities bounding each
cover side by M. These are not the requested theorem. All three stop after
one new call and fail faithfulness.

## Expanded left cover: malformed conjunctions and terminal semantic failures

All three cheap branches become structurally valid after one new repair.
They retain `matching(edges=M, matching=M)`, so M is not connected to the
covered graph E. Their conclusions also contain duplicated or additional
inequalities. Seed 0 repeats the wrong reverse inequality twice; seed 2 repeats
it three times. Seed 1 supplies three different inequalities, including one
not requested. The actual seed-2 output is retained at
[kscv1-ec-cheap-s2-repair](../experiments/konig_seed_control_v1/evidence/kscv1-ec-cheap-s2-repair/statement.json).

The three thinking outputs were structurally valid initially. Seeds 0 and 2
omit the matching premise; seed 1 relates M to itself rather than to E. All
three retain the inclusion CL subset DL. They receive no continuation under
the registered structural-only policy. Their zero success is a reused
translation failure, not a newly observed proof-search failure.

## Paired first retry

The first new call is directly comparable because both arms start from the
same rejected initial output and use the same retry seed. Later calls can have
different histories and stopping times.

| Eligible cohorts | First retry seed(s) | New repair result | Retained fresh result |
| --- | --- | --- | --- |
| Projection, thinking seed 0 | 1001 | Invalid goal wrapper | Invalid JSON |
| Submatching cover, cheap seeds 0/1/2 | 1001/1011/1021 | Valid structure, wrong theorem | Invalid singleton conjunction |
| Submatching cover, thinking seed 0 | 1001 | Valid structure, wrong graph | Faithful and Lean accepted |
| Submatching cover, thinking seed 1 | 1011 | Missing matching field | Faithful and Lean accepted |
| Expanded left cover, cheap seeds 0/1/2 | 1001/1011/1021 | Valid structure, wrong theorem | Invalid singleton conjunction |

Thus the new repair arm is structurally valid in 7/9 first retries but accepts
0/9; fresh is structurally valid in 2/9 and accepts both. No first-retry
faithfulness result is inferred for a structurally rejected response.

Fresh retains its two additional successes after matching the retry seed
schedule. The observed gap therefore persists in a comparison where seed
schedules agree. It does not prove feedback is generally harmful. The sample
is small, tasks are closely related, the comparison reuses historical outputs,
and feedback includes the previous answer as well as a diagnostic. The evidence
supports a narrower conclusion: fixing a reported data-field violation can
leave the original mathematical mistranslation intact.
