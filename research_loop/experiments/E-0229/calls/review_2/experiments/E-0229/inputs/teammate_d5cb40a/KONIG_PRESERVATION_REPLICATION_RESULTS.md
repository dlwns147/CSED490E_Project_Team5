# Fixed preservation guidance: new-seed replication

Date: 2026-12-04 (Asia/Seoul).

The fixed common checklist accepted 0/18 new trajectories at 53,852 total
input+output tokens. The original prompt accepted 3/18 at 54,489. Guidance saved
637 tokens (1.17%) but produced no verified answer. This does not justify making
the checklist the default.

The earlier seeds 0/1/2 had yielded 3/18 original and 2/18 guided successes.
New seeds 3/4/5 reproduce the direction of that ordering, while the two earlier
guided successes do not recur in the new seed block. This is robustness evidence
on three known development tasks, not an evaluation on unseen theorems.

## What was fixed and what was changed

The [protocol](../experiments/konig_preservation_replication_v1/PROTOCOL.md)
was prepared with implementation commit 67d34b2. Registration commit 4b515db
froze all 36 requests and 124 source inputs before inference.

Both arms were generated anew: three tasks, two modes and three seeds, giving
eighteen paired conditions and 36 new calls. No historical outcome or proof
replaced a current generation. Task order and mode order were fixed, and the
first arm alternated by registered parity: nine baseline-first pairs and nine
guide-first pairs.

Seeds 3/4/5 were absent from the 63 relevant earlier generation records.
Every new baseline request equals its retained baseline request after changing
only the seed from 0/1/2 to 3/4/5. Independent preflight also checked this against
the corresponding eighteen old guided requests. The guide itself was unchanged.

Settings remained qwen3:4b-q4_K_M, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, context 16384, temperature 0.6, top_p 0.95 and top_k 20.
The official raw template and keep_alive 0 were retained. Output limits were
2048 for cheap mode and 8192 including thinking for think mode; per-call timeout
was 1800 seconds. Each arm had one call per condition and a maximum allowance
of 92,160 output tokens, or 184,320 combined.

Maximum output allowance was matched; realized total cost was measured.
The common appendix adds 1,310 rendered bytes and 236 actual input tokens per
guided call. There were no examples, extra formatting calls, repairs, feedback,
new prompt variants, model training or adaptive extra seeds.

## Stages

1. Reconstruct and register exact paired requests, sources and costs.
2. Ask the actual local model to translate each English theorem into v2 JSON.
3. Check JSON structure/types without silently repairing it.
4. Apply the unchanged unused_symbols_v2 preservation audit before proof search.
5. Compile the accepted actual statement into the Python search context and
   goal; search, check the certificate, export Lean and run the full Lean audit.
6. Reconcile raw response usage, generation metadata, pipeline reports and
   evidence; retain failed outputs and paired losses.

Search remained bounded by 5000 bindings, 128 facts, 20 rounds and ten seconds.
No parser, audit contract, mathematical rule, search algorithm, exporter or Lean
checker changed. The reference-based preservation audit is offline evaluation
assistance, not feedback supplied to the model or a general equivalence oracle.

## Primary results: new calls only

| Method | Exact success | Structure valid | Input | Output | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original one shot | 3/18 (16.7%) | 9/18 | 20,946 | 33,543 | 54,489 |
| Fixed preservation guide | 0/18 (0%) | 10/18 | 25,194 | 28,658 | 53,852 |

The guide adds 4,248 input tokens and reduces output by 4,885, a net reduction
of 637. More structurally valid answers did not produce more faithful answers.

| Stage | Original | Guide |
| --- | ---: | ---: |
| New generations | 18 | 18 |
| Structure valid | 9 | 10 |
| Faithful to the registered task | 3 | 0 |
| Search found a certificate | 3 | 0 |
| Full Lean acceptance | 3 | 0 |

There were no faithful-input backend failures. Nine original and eight guided
outputs were rejected at translation/structure; six original and ten guided
outputs failed the preservation audit. The pipeline never attempted to prove a
rejected translation as though it were the requested problem.

| Mode | Original success; total tokens | Guide success; total tokens |
| --- | ---: | ---: |
| cheap | 0/9; 12,681 | 0/9; 14,935 |
| think | 3/9; 41,808 | 0/9; 38,917 |

Cheap guidance costs 2,254 more tokens with no success. Thinking guidance
costs 2,891 fewer but loses three successes. Neither is an observed improvement.

| Task | Original success; total tokens | Guide success; total tokens |
| --- | ---: | ---: |
| submatching_projections | 2/6; 22,779 | 0/6; 22,039 |
| submatching_cover_bound | 1/6; 15,797 | 0/6; 16,675 |
| expanded_left_cover_bound | 0/6; 15,913 | 0/6; 15,138 |

These are repeated trials of three related tasks, not eighteen independent
mathematical problems. Current task coverage is 2/3 for original and 0/3 for guide.

## Paired outcomes and actual proofs

There are zero guided gains, three guided losses, zero shared successes and
fifteen shared failures. The losses occur at projection thinking seeds 4 and 5,
and submatching-cover thinking seed 3. Every successful current output comes
from the original arm.

| Actual model generation | Certificate nodes | Final verification |
| --- | ---: | --- |
| kprv1-sp-think-s4-base | 7 | Accepted |
| kprv1-sp-think-s5-base | 7 | Accepted |
| kprv1-sc-think-s3-base | 20 | Accepted |

All three statements pass raw faithfulness without removing symbols. The actual
model statements supply the compiled contexts and goals. Certificate checking,
deterministic export, exact theorem type and independent kernel replay pass.
Reference modules are unavailable; audited axioms are limited to propext,
Quot.sound and Classical.choice. These are three new generation/verification
events on two existing theorem targets, not three newly discovered theorems.

The two successful projection generations use 2301 and 7940 output tokens for
the same requested theorem. This substantial variation is one reason to report
all trial costs instead of only a convenient successful example.

## Failure patterns and diversity

The [failure analysis](KONIG_PRESERVATION_REPLICATION_FAILURE_ANALYSIS.md)
documents each pair and representative actual statements.

Projection failures include reflexive equalities, independent endpoint sets,
reversed roles and unsupported goal wrappers. Cover failures include malformed
matching fields, type-invalid endpoint images and missing graph-membership
premises. The additional checklist did not reliably prevent these changes.

Rejection must be interpreted carefully. A projection statement with
matching(M,M) can still imply endpoint-count conclusions but fails the frozen
role-preservation contract. Expanded-cover cheap guide seed 5 instead asks for
the true consequence |CL|+|CR| <= |DL|+|CR| of CL subset DL: it changes the
requested target |M| <= |DL|+|CR|. Neither rejection establishes that every
altered proposition is false. No audit relaxation or posthoc rescoring occurred.

New seeds do not always yield substantially different candidates. All three
cheap submatching-cover outputs within each arm are byte-identical; the three
cheap expanded-cover baseline outputs are also identical. Projection cheap
arms each have two exact candidate files across three trials. All thinking
groups have three distinct files, which does not by itself mean three distinct
mathematical approaches. Exact hash counts are in results.json.

## Original block and pooled descriptive view

| Seed block | Original success; total | Guide success; total |
| --- | ---: | ---: |
| 0/1/2, previous study | 3/18; 50,775 | 2/18; 50,307 |
| 3/4/5, this replication | 3/18; 54,489 | 0/18; 53,852 |
| 0-5, descriptive pooled | 6/36 (16.7%); 105,264 | 2/36 (5.6%); 104,159 |

The pooled table contains 72 distinct generation events. Historical spending
is not new spending. Across both blocks the guide saves 1,105 tokens while
returning four fewer accepted outcomes. Pooling is secondary: the first guide
was designed using prior task failures, and all three tasks remain development
data. It does not establish universal inferiority of preservation guidance.

Previous repair/fresh-resampling policies permit additional calls and are not
matched-budget controls in this replication. Nor does selecting the union of
stored successes constitute a tested deployable combined-prompt policy.

## Cost, predictions and verification

New spending is 36 calls: 46,140 input + 62,201 output = 108,341 tokens.
Both arms are new. The previous one-shot comparison plus this one uses
209,423 tokens across 72 distinct calls. The longer transfer/seed-control/
guidance/replication sequence uses 122 unique calls and 345,846 tokens;
that scope includes earlier continuation policies and excludes earlier weak-duality studies.

Both preregistered predictions were supported: guide success does not exceed
baseline success, and guided cheap success remains zero. There was no
directional total-cost prediction. The small saving does not compensate for
zero verified answers under the observed correctness/cost objective.

Model-call wall time sums to 569.29 seconds and current Lean checks to 12.27.
Runner monotonic time is 582.38 seconds. Recorded UTC timestamps, corresponding
to 17:08:44-17:19:11 Asia/Seoul, span 626.97 seconds; these clock observations
are retained separately without inferring a cause. Pooled summaries omit
durations because historical baseline rows encode zero newly incurred
verification time.

All eleven new runner CPU tests passed before inference. Exact preflight checked
all 36 requests, both historical prompt variants, balanced ordering, unused IDs
and a conservative maximum context usage of 14,918 below 16,384. At completion,
all 124 frozen source hashes and 18 baseline reference request hashes matched.
No infrastructure failure, repair, extra sample or hidden model call occurred.

An independent post-run audit passed 2,667 checks. It reconciled all raw costs
and copies, bound the nineteen structurally valid candidates to actual model
responses, re-derived the three certificates from their actual contexts, and
compared deterministic exports with stored Lean proofs. This audit made no
additional model call or Lean execution.

[results.json](../experiments/konig_preservation_replication_v1/results.json)
contains all 36 rows, raw-call cost records, paired outcomes, stage summaries,
predictions, candidate diversity, provenance and 511 artifact hashes.
The [evidence directory](../experiments/konig_preservation_replication_v1/evidence/)
contains 36 exact final candidates and twelve exact supporting proof artifacts.
Full prompts, responses and thinking remain in ignored local runs.

## Decision and next research step

Keep the original prompt as the current translation baseline and retain the
checklist as an experimental condition, not a new default. The present bottleneck
is faithful translation under the fixed contract; the three faithful statements
all pass the backend.

This finite replication is complete. The useful next step is a separately
registered evaluation on independently chosen related theorem tasks with
frozen methods, or an explicitly labelled intervention that changes the
translation representation. More arbitrary seeds or prompt wording changes on
this same suite would be further development, not broad evidence.
The general Konig theorem remains pending.
