# Weak duality: fresh sampling versus structural feedback

Completed 2026-11-30 (Asia/Seoul). Development comparison on the same six frozen
initial no-examples v2 responses.

Fresh sampling accepted **0/6** trajectories at **43,918 cumulative tokens**.
The retained structural-feedback policy accepted **1/6** at **29,760**.
When the fresh traces are capped at the repair arm's actual call allowances,
fresh still accepts **0/6** at **31,378**. The observed repair policy is better
on aggregate correctness and cost in this setting; this is not a general theorem
about feedback or a held-out benchmark result.

## Design and meaning of matched budget

The [protocol](../experiments/weak_duality_fresh_resample_v1/PROTOCOL.md) and
[frozen manifest](../experiments/weak_duality_fresh_resample_v1/protocol.json)
were committed before inference. Implementation commit: 156ffe1.
Preregistration and execution revision: 08cfedf.

Both complete policies start from the same six actual initial responses. Only
the same five structural failures can trigger additional calls. Both allow up to
three new calls per eligible trajectory, with cheap/thinking output caps of
2048/8192, giving a maximum of 15 new calls and 67,584 new output tokens.
Both stop at first structural validity, even if the subsequent mathematical
audit fails. An already valid but unfaithful initial response receives no call.

This matches maximum calls and output allowance, not realized token expenditure.
The fresh policy used thirteen new calls, while repair used seven. Generated
lengths and input lengths also differ. Actual expenditure is reported, never
described as equal merely because the upper limits match.

All other model/runtime settings remain pinned: qwen3:4b-q4_K_M, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, context 16384, temperature 0.6, top_p 0.95, top_k 20 and the
official raw template. No training, grammar formatter, examples, hints or
selection calls were introduced.

Fresh requests use exactly the initial prompt. The only changed request field
is options.seed, following the registered schedule
1000 + 10 * initial_seed + new_round:
1001/1002/1003, 1011/1012/1013 or 1021/1022/1023. No previous answer, error,
failure notice or reference enters the prompt. The cohort label remains the
initial seed 0/1/2; actual new seeds are stored separately.

The earlier repair policy retained its original seed on each call. These are
therefore complete policies with different feedback and seed schedules, not a
pure causal ablation of diagnostic text. Repeating the unchanged original
prompt and seed would risk replaying the original failure. Distinct seeds do not
guarantee distinct outputs or independent mathematical test problems.

## Execution stages

1. Validate the six original raw responses, requests, model identity, source
   hashes, usage and structural findings. Reuse each initial call once.
2. Generate a fresh statement with the unchanged task/guide/schema and a
   registered new seed. Return no earlier answer or structural error.
3. Apply the same Python structural guard. Continue only on structural failure,
   up to three new calls; retain all failed costs.
4. Stop at the first valid statement and apply the unchanged independent
   faithfulness audit. It checks whether the original theorem is preserved;
   it provides no information to the model.
5. Pass faithful statements to the existing Python proof search, certificate
   checker and final Lean gate. None qualified in this fresh experiment.

Thus there were **no new proof-search or Lean calls**. These are translation
failures before proving, not failed Lean proofs. The retained repair success
already passed the exact-type and independent-kernel checks; it was neither
regenerated nor rescored here. Backend sources and acceptance gates are unchanged.

## Primary comparison: equal maximum allowance

All rows aggregate three initial trajectories. Costs include the initial call,
all new calls, all failures and thinking.

| Policy | Mode | Accepted | Structure valid | Total calls | Input | Output | Total tokens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Structural feedback | Cheap | 0/3 | 2/3 | 8 | 10,497 | 1,732 | 12,229 |
| Fresh sampling | Cheap | 0/3 | 0/3 | 12 | 13,896 | 2,602 | 16,498 |
| Structural feedback | Thinking | 1/3 | 3/3 | 5 | 6,171 | 11,360 | 17,531 |
| Fresh sampling | Thinking | 0/3 | 3/3 | 7 | 8,078 | 19,342 | 27,420 |

Across both modes, fresh costs 14,158 more cumulative tokens than repair
(43,918 versus 29,760) and yields zero accepted results instead of one.
Cheap fresh adds 4,269 tokens without a success; thinking adds 9,889 tokens and
does not recover the repair arm's success. This is a descriptive comparison on
the shared development cohort.

| Policy | Structure valid | Faithful | Search found | Lean accepted |
| --- | ---: | ---: | ---: | ---: |
| Initial one-shot no-examples | 1/6 | 0/6 | 0/6 | 0/6 |
| Structural feedback | 5/6 | 1/6 | 1/6 | 1/6 |
| Fresh sampling, full allowance | 3/6 | 0/6 | 0/6 | 0/6 |
| Fresh historical-call-cap view | 1/6 | 0/6 | 0/6 | 0/6 |

## Secondary comparison: same realized call opportunities

Before generation, the secondary analysis froze the repair arm's observed
new-call caps: [3,1,1,1,1,0] in interleaved cheap/thinking order for initial seeds
0, 1, 2. It uses only those prefixes of the fresh traces. It is not a second
experiment and adds no inference cost.

Both compared views therefore use seven new calls and thirteen cumulative
calls. They still do not have equal realized token counts.

| Policy/view | Mode | Accepted | Input | Output | Cumulative total |
| --- | --- | ---: | ---: | ---: | ---: |
| Structural feedback | Cheap | 0/3 | 10,497 | 1,732 | 12,229 |
| Fresh historical call caps | Cheap | 0/3 | 9,264 | 1,692 | 10,956 |
| Structural feedback | Thinking | 1/3 | 6,171 | 11,360 | 17,531 |
| Fresh historical call caps | Thinking | 0/3 | 5,770 | 14,652 | 20,422 |

The fresh prefix uses 31,378 total tokens versus repair's 29,760: **1,618 more**.
Its shorter inputs save 1,634 tokens, but its outputs use 3,252 more.
Cheap's cheaper zero-success prefix is not evidence of a useful solver.
At matched call opportunities, thinking remains worse in both observed success
and cumulative cost.

Fresh thinking cohorts 0 and 1 only became structurally valid on their second
new call. Their historical one-call prefixes are therefore structural failures.
Those later statements and their costs are excluded from the prefix view.
All truncated prefixes are verified to contain only structural failures, so no
later candidate, semantic judgment or proof outcome can enter their results.

Historical caps depend on the previous repair outcomes. This preregistered
sensitivity view is not an independently randomized trial, and no exact
realized-token-budget comparison was run.

## New spending and shared initial costs

| Scope | Calls | Input | Output | Total tokens |
| --- | ---: | ---: | ---: | ---: |
| Shared initial no-examples calls | 6 | 6,936 | 9,378 | 16,314 |
| Prior new repair calls | 7 | 9,732 | 3,714 | 13,446 |
| New fresh calls in this experiment | 13 | 15,038 | 12,566 | 27,604 |
| Complete fresh policy | 19 | 21,974 | 21,944 | 43,918 |
| Fresh prefix only, new-call portion | 7 | 8,098 | 6,966 | 15,064 |

Only **27,604 tokens** were newly incurred now. The 15,064-token prefix portion
is already contained in those calls, not extra spending. Across the original,
repair and fresh records there are 26 unique calls costing 57,364 tokens:
16,314 + 13,446 + 27,604. Do not count the shared initials or derived prefix twice.

Cheap used nine new calls (12,401 tokens); thinking used four (15,203). No
generation hit an output cap, produced no final answer, failed at infrastructure
level or reported unknown usage. Every new request matched its actual original
except its registered seed.

The fresh continuation loop took 139.09 seconds. New model calls took about
138.92 seconds; cumulative model-call time including the shared initials was
230.78 seconds. No Lean time was incurred. Existing pipeline generation timing
covers the new continuation controller only; the comparison ledger records
cumulative model-call timing.

## Per-trajectory observations

| Mode, initial seed | New seeds actually used | Fresh new calls | Repair cumulative | Fresh cumulative | Fresh prefix cumulative | Fresh final outcome |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Cheap 0 | 1001, 1002, 1003 | 3 | 6,245 | 5,459 | 5,459 | Structure rejected |
| Thinking 0 | 1001, 1002 | 2 | 6,014 | 11,079 | 7,425 | Faithfulness rejected |
| Cheap 1 | 1011, 1012, 1013 | 3 | 2,992 | 5,591 | 2,773 | Structure rejected |
| Thinking 1 | 1011, 1012 | 2 | 6,865 | 11,689 | 8,345 | Faithfulness rejected |
| Cheap 2 | 1021, 1022, 1023 | 3 | 2,992 | 5,448 | 2,724 | Structure rejected |
| Thinking 2 | None; initial reused | 0 | 4,652 | 4,652 | 4,652 | Faithfulness rejected |

All cheap cohorts exhausted their three calls. Their first reported error
remained a one-item conjunction where the schema requires two to four
comparisons. Cheap cohort 0's three new candidates were identical; cohort 2's
initial and all three new candidates were identical; cohort 1's second and
third new candidates were identical. Changing seeds did not ensure useful
output diversity.

Thinking cohort 0 first used an unsupported symbol type, matching. Its second
fresh response was structurally valid but made M a matching in graph M, while
the cover concerned E. Thinking cohort 1 first used unsupported cardinality
terms of the form {"set": ...}; its second response had the same graph mismatch.
Both were rejected before proof search. No unused declarations were removed.

For example, the valid but incorrect matching premise was:

```json
{"predicate": "matching", "edges": "M", "matching": "M"}
```

The original theorem requires a matching M in graph E. Replacing E with M loses
the link needed to combine the matching with the cover of E. A syntactically
valid statement is therefore insufficient.

The contrast is clearest for thinking cohort 1. Its initial response had correct
mathematical relationships but the wrong goal key. The earlier feedback call
preserved that content and corrected the key, passing the complete proof
pipeline at 6,865 cumulative tokens. The fresh policy spent 11,689 tokens and
ended with incorrect mathematical relationships. This observation supports
preserving a useful partial translation in this case; it does not prove a
general causal advantage of error text.

Thinking cohort 2 retains the original valid-but-unfaithful response and makes
zero new calls in both policies. Success denominators include this cohort.

## Registered predictions and interpretation

All three fresh-sampling predictions were refuted:
- Predicted at least one thinking success; observed zero.
- Predicted at least four structurally valid final statements; observed three.
- Predicted fresh historical-call-cap cost below 29,760; observed 31,378.

These failed expectations are retained. No prompt, seed, stopping rule or
acceptance criterion was changed after seeing results.

The project's secondary score uses output tokens:
mean utility = 100 * accepted_fraction - 0.5 * mean_output_tokens / 1000.

| Policy/view | Mode | Mean cumulative output | Mean utility |
| --- | --- | ---: | ---: |
| Structural feedback | Cheap | 577.33 | -0.2887 |
| Fresh full allowance | Cheap | 867.33 | -0.4337 |
| Fresh historical call caps | Cheap | 564.00 | -0.2820 |
| Structural feedback | Thinking | 3,786.67 | 31.4400 |
| Fresh full allowance | Thinking | 6,447.33 | -3.2237 |
| Fresh historical call caps | Thinking | 4,884.00 | -2.4420 |

The repair arm's one success drives its positive score. One known theorem,
three initial seeds per mode and one model do not establish broad superiority.
The initial responses are shared and repeatedly studied; this is development
evidence. Human-engineered representations, proof rules and reference-based
faithfulness auditing remain disclosed assistance.

This control does not support replacing the registered repair policy with
fresh sampling in the observed setting. To isolate diagnostic text itself,
both arms would need the same preregistered per-round seed schedule. Broader
claims require freezing the frontend and testing independently selected theorem
families, rather than extending prompt variants on weak_duality indefinitely.

## Validation and storage

Sixteen new focused tests and 76 related CPU tests passed before inference.
All six initial preflights and eighteen planned request comparisons passed.
An independent postrun audit verified all 131 frozen hashes, six initial
snapshots, thirteen exact fresh requests, three valid response bindings, stop
rules, raw costs and the historical-prefix derivation. No unknown usage or
infrastructure failure occurred. Raw call records preserve
actual seeds, prompts, responses, thinking, final statements and usage.

See [machine-readable results](../experiments/weak_duality_fresh_resample_v1/results.json)
for every trajectory, round, actual request comparison, prefix outcome and raw
artifact hash. The exact comparison ledger remains under
runs/comparisons/weak-duality-fresh-resample-v1/ledger.json. Raw artifacts are
ignored by Git; the tracked compact result preserves final model statements
and evidence. Exact continuation replay requires the original raw archive and
new registered IDs, because existing IDs cannot be overwritten.

All persisted documents are English. Work remains in side/bipartite_matching
on codex/side-work. Existing sibling files and historical results are preserved;
no push was performed.
