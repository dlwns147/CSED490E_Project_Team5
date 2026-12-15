# Common preservation guidance: matched one-shot results

The common preservation checklist accepted 2/18 trajectories at 50,307 total
input+output tokens, versus the original prompt's 3/18 at 50,775. It saved only
468 tokens while losing one net success. The observed result does not justify
replacing the original prompt with this checklist.

The paired view matters: the guide gained two previously failed cases but lost
all three previously successful cases. It produced the first model-verified
expanded-left-cover proof in this series, while losing the projection task.
Both prompts reach two of three task targets, but they reach different targets.

This is a development intervention on known tasks, designed after earlier
failures. It is not evidence of held-out generalization or universal harm from
preservation guidance. All failures and regressions remain in the results.

## Intervention and matched conditions

The [registered protocol](../experiments/konig_preservation_v1/PROTOCOL.md)
compares eighteen fresh guided one-shot calls with the eighteen exact retained
one-shot controls from the [three-lemma transfer study](KONIG_TRANSFER_RESULTS.md).
Implementation was committed as 751936b, and the complete request registration
as 2595e37 before new inference.

The same [1,272-byte checklist](../prompts/statement_preservation_v1.txt) is
appended once to every task/mode request. It asks the model to:

- Keep each object tied to its name and mathematical role.
- Preserve stated assumptions, argument roles and relation directions, without
  inventing or duplicating premises already expressed by compound predicates.
- Preserve exactly the requested conclusion, including all parts and directions.
- Compare the proposed statement with the English task before returning JSON.

The original system message and v2 guide already asked broadly for preservation.
The intervention adds explicit checks; it is not the first preservation
instruction in the prompt. It includes no task-specific variable assignment,
worked example, reference answer or proof step.

The model/runtime, task text, v2 guide/schema, system message, seeds and all
non-prompt request fields match the retained controls exactly. The only request
change is the common user-prompt appendix: 1,310 rendered bytes including its
header. Actual input cost increases by exactly 236 tokens per call.

Pinned settings remain qwen3:4b-q4_K_M, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, context 16384, temperature 0.6, top_p 0.95, top_k 20,
official raw template and seeds 0, 1, 2 in each mode/task. Output caps are 2048
cheap and 8192 thinking, including thinking; timeout is 1800 seconds per call.
Both primary arms permit one call per cohort, eighteen calls and 92,160 output
tokens overall. Maximum output allowance is matched; realized input+output
spending is measured, not artificially forced equal.

No training, worked examples, formatter, repairs, extra samples or semantic/Lean
feedback occurred. The checklist's internal self-check is part of the same
single generation and its token budget.

## Stages of the experiment

1. **Freeze and validate the comparison.** Reconstruct every original request,
   verify exact equality with retained raw requests, and register the guided
   request hashes. Preserve model options, seeds and acceptance gates.
2. **Generate actual local-model statements.** For each of the three tasks,
   run cheap/thinking with seeds 0/1/2, adding only the shared appendix.
3. **Check structure.** Parse the actual JSON and validate the typed statement
   language. No hidden formatting or field repair is applied.
4. **Audit preservation.** Use the unchanged conservative offline reference
   contract to assess objects, assumptions and goal before proof search.
   This is evaluation assistance, not a general semantic-equivalence oracle.
5. **Search, export and verify.** Compile the actual accepted model clauses,
   search using existing Python rules, check the certificate, export Lean and
   verify the exact target through independent kernel replay.
6. **Compare paired outcomes and complete cost.** Count failures, capped output,
   thinking and added input. Include regressions from previously successful
   seeds instead of reporting only new successes.

The parser, faithfulness policy unused_symbols_v2, actual-response binding,
mathematical inference rules, search algorithm and Lean gates stayed unchanged.
Search limits remain 5000 bindings, 128 facts, 20 rounds and 10 seconds. Neither
new accepted statement required unused-symbol removal; both pass strict raw
faithfulness as well.

## Primary results

Each arm has 3 tasks * 2 modes * 3 seeds = 18 cohorts. The 36 rows are paired
views of eighteen conditions, not 36 independent theorem problems.
Input, output and total include every attempt.

| Method | Exact success | Structure valid | Input | Output | Total tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original one shot (retained) | 3/18 (16.7%) | 9/18 | 20,946 | 29,829 | 50,775 |
| Preservation checklist (new) | 2/18 (11.1%) | 10/18 | 25,194 | 25,113 | 50,307 |

The appendix adds 4,248 input tokens, while output falls by 4,716, leaving a
net reduction of 468 (about 0.9%). That small cost decrease accompanies lower
success and should not be presented as an overall solver improvement.

| Method | Mode | Exact success | Input | Output | Total tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| Original one shot (retained) | cheap | 0/9 | 10,491 | 2,202 | 12,693 |
| Original one shot (retained) | think | 3/9 | 10,455 | 27,627 | 38,082 |
| Preservation checklist (new) | cheap | 0/9 | 12,615 | 2,324 | 14,939 |
| Preservation checklist (new) | think | 2/9 | 12,579 | 22,789 | 35,368 |

Cheap remains unsuccessful and becomes more expensive. Thinking loses one net
success while using 2,714 fewer tokens. Both new successes occur in thinking.

Each task cell below is success/6 followed by total tokens:

| Task | Original one shot | Preservation checklist |
| --- | ---: | ---: |
| submatching_projections | 2/6; 21,106 | 0/6; 17,211 |
| submatching_cover_bound | 1/6; 14,773 | 1/6; 16,052 |
| expanded_left_cover_bound | 0/6; 14,896 | 1/6; 17,044 |

## Gains, regressions and changed task coverage

The two gains are:

- submatching_cover_bound, thinking seed 1: a formerly malformed matching
  assumption becomes the correct matching-in-graph premise. The actual statement
  passes search and Lean.
- expanded_left_cover_bound, thinking seed 0: the matching premise omitted
  by the original output is preserved. This is the first model success on this
  task in the recorded sequence.

The three regressions are:

- submatching_projections, thinking seed 1: the guided answer omits a required
  matching field and uses an unsupported goal wrapper.
- submatching_projections, thinking seed 2: the guided statement makes the
  matching its own ambient graph, failing the registered task contract.
- submatching_cover_bound, thinking seed 2: the guided output uses an unsupported
  goal predicate and also changes the matching/graph relation.

There are zero shared successes and thirteen shared failures. Task coverage
count stays 2/3: the original solves projection and submatching-cover cases;
the guide solves submatching-cover and expanded-left-cover cases.

Do not treat the union of the successful outputs as a free combined solver.
Selecting between prompts or running both would require a separately specified
policy, appropriate selection information and charged calls. The paired results
show complementary behavior, not an implemented low-cost selection method.

## What failed and what the audit means

The guide sometimes repairs one component while changing another. The first
projection thinking output fixes the old malformed conjunction but reverses the
graph/matching roles. Cheap projection outputs invent independent endpoint-set
symbols instead of relating the endpoint images to the edge set. Several cheap
cover outputs apply an endpoint-image operator to vertex sets, violating types.

The matching(N,N) pattern in the cover tasks loses the premise connecting a
matching to the graph covered by the selected vertices. Such a size bound can
be false: an empty covered graph may coexist with a one-edge matching elsewhere.

The projection case needs a more careful interpretation. A changed premise
such as matching(M,M) may still support the endpoint-count conclusion. Rejection
there means failure of the frozen task-preservation contract, not necessarily
that the altered theorem is mathematically false. The conservative audit does
not prove arbitrary equivalence or accept every valid generalization. No
posthoc relaxation or rescoring was applied.

See [the detailed failure analysis](KONIG_PRESERVATION_FAILURE_ANALYSIS.md) for
actual candidate links, the stage table and these distinctions.

## Two genuine new searched proofs

| Guided generation | Certificate nodes | Search attempts | Search rounds | Final Lean |
| --- | ---: | ---: | ---: | --- |
| kpv1-sc-think-s1-guide | 20 | 962 | 7 | Accepted |
| kpv1-ec-think-s0-guide | 18 | 749 | 7 | Accepted |

Both proofs consume the actual model-produced statement and compiled context.
Certificate conclusions and deterministic exported bytes match the saved
artifacts. The exact theorem type and independent kernel replay pass.
Reference modules are unavailable; the only dependencies audited as axioms are
propext, Quot.sound and Classical.choice. No human statement or reference proof
replaces a failed output. Both faithful inputs pass search and Lean, with no
faithful-input backend failure.

These are two new model-generation/proof-verification events, not reused
baseline successes. The [evidence directory](../experiments/konig_preservation_v1/evidence/)
contains their exact contexts, certificates, proof bodies and verifier reports,
plus the eighteen final model statements.

## Secondary comparison with earlier multi-call methods

These policies use the same task family and model, but permit up to three
additional calls. They are descriptive context, not matched-budget controls
for the new one-shot arm.

| Policy | Exact success | Cumulative input+output | Maximum calls per cohort |
| --- | ---: | ---: | ---: |
| Original one shot | 3/18 | 50,775 | 1 |
| Preservation checklist | 2/18 | 50,307 | 1 |
| Fixed-seed structural repair | 3/18 | 102,160 | 4 |
| Seed-matched structural repair | 3/18 | 90,340 | 4 |
| Fresh resampling | 5/18 | 96,248 | 4 |

The guidance arm did not match fresh sampling's observed accuracy, but it had
a smaller maximum call allowance. This table cannot isolate guidance content
from additional search opportunities in the multi-call policies.

## Actual spending, time and utility

New spending is exactly the eighteen guided calls:
25,194 input + 25,113 output = 50,307 tokens.
The retained one-shot controls incur zero new cost. Baseline plus guidance,
including historical baseline usage once, is 36 calls and 101,082 tokens.

The preceding transfer and seed-control studies used 68 unique calls and
187,198 tokens. Adding the new arm gives 86 unique calls and 237,505 tokens.
These cross-study totals are distinct from sums of dependent policy tables.

Actual new model time was 248.90 seconds; the two Lean verifications took
9.83 seconds. Runner monotonic elapsed time was 259.16 seconds. The recorded
2026-11-30 timestamps (21:15:30–21:19:58 Asia/Seoul) span 267.71 seconds;
these clock observations remain separate without inferring a cause.

The preregistered project utility is
100 * accepted_fraction - 0.5 * mean_output_tokens / 1000:

| Method | Mean output tokens per cohort | Utility |
| --- | ---: | ---: |
| Original one shot (retained) | 1657.17 | 15.838 |
| Preservation checklist (new) | 1395.17 | 10.414 |

Under this descriptive metric the original prompt ranks above the checklist.
The weights do not establish general deployment preferences.

## Predictions, verification and reproducibility

The predictions were frozen before guided outputs:

- At least 5/18 exact successes: refuted, 2/18.
- At least one cheap success: refuted, 0/9.
- Total tokens at most 50,775: supported, 50,307, with lower accuracy.

Before inference, the 172-test frontend/seed/preservation group and 13 runner
CPU tests passed. The 172 includes eleven new appendix tests. All eighteen
baseline requests were reproduced exactly; conservative context usage stayed
within 16,384. See [validation.json](../experiments/konig_preservation_v1/validation.json)
for commands and source/function invariants.

Post-run independent review checked all eighteen actual registered requests,
exact common guidance snapshots, raw token usage, paired outcomes and the two
proofs. At completion all 78 frozen paths, 684 baseline artifact hashes and
205 prior seed-control artifact hashes matched. No infrastructure or API failure
occurred and no extra attempt was made.

[results.json](../experiments/konig_preservation_v1/results.json) retains all
36 rows, eighteen new raw-call records, exact paired changes, costs, final
candidates, proof evidence and artifact hashes. Full raw prompts, responses and
thinking remain in ignored local runs. Default generation still omits the
optional guide. Historical continuation source validation remains strict;
guidance must not be silently dropped in a later continuation experiment.

## Post-run runner hardening

The results and evidence were committed as 37e9125 before a separate runner
robustness fix. A returned pipeline INFRASTRUCTURE_ERROR now stops the run
after saving the row and its known model-token usage, as raised errors already
did. This prevents later cohorts from running after an infrastructure failure.

No such error occurred in this study. The change makes no new model call,
changes no score or cost, and does not alter the registered protocol or results.
The executed experiment remains identified by registration commit 2595e37
and its frozen source hashes; the later runner and test source intentionally
differ from those executed versions.

All fourteen runner CPU tests pass after the fix. The new mocked regression
checks that the failed row and its charged input/output tokens survive and that
no second generation, request verification or pipeline evaluation occurs.

## What this result supports

A more explicit preservation instruction can help individual cases without
improving the whole method. Here it changes which conditions succeed, reduces
some output length, and introduces enough regressions to lower exact success.
Keep this version as a recorded experimental arm rather than a new default.

The next study should distinguish a reproducible improvement from prompt
sensitivity. A bounded replication with new preregistered seeds could check the
paired reversal; a fixed guide would then need independently selected task
evaluation before any generalization claim. Any combined-prompt policy also
needs its own call budget and selection rule. These are future studies, not
additional calls hidden in the present result. General Kőnig remains pending.
