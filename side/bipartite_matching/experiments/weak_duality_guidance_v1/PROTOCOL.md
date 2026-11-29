# Weak duality: fixed translation examples versus Lean API guidance

Registered on 2026-11-29 (Asia/Seoul), before new model generation.

## Research question

With fixed model weights, compare the complete inference cost and exact
correctness of two workflows on weak_duality: direct Lean proof with mathematical
and API guidance, versus translation using the exact examples previously tested
on matching_projections followed by symbolic proof search. No training occurs.

Weak duality states that any matching M in E has cardinality at most the sum
of the sizes of a left/right vertex cover CL, CR. The target is a universal
finite-set theorem, not a collection of graph instances.

## Frozen assistance and conditions

**examples:** Use prompts/statement_examples_v1.txt without changing one byte.
Its size is 1,166 bytes and SHA-256 is
541c2d35d05460051ff6a4893700fab51b8742ecc752ac10319c1ddb3ffae2c5.
Keep the v2 language guide, v2 schema, examples appendix delimiter and system
instructions from the matching-projections guidance experiment. Only the English
task changes. The examples are generic subset/image and cardinality-sum statements;
they do not contain weak_duality or its matching/cover assumptions.

The model produces an actual JSON statement. Structural checks and the
prospectively fixed unused_symbols_v2 audit policy precede symbolic search.
Only unused universal finite-set declarations may be erased; hypotheses and
goals cannot be repaired. The unchanged conservative canonical faithfulness audit
assesses the original task before any proof outcome. No reference mismatch or
reference statement is fed back. Search consumes the compiled actual accepted
model statement; it is never replaced by a human answer.

**api_hint:** Direct Lean proof generation with the exact historical
weak_duality_partition_hint.txt outline followed by a new compact collection of
generic Lean 4.15 syntax and relevant finite-set API examples. The outline and
selected library lemmas are substantive human assistance. The file supplies
neither the assembled target proof nor the reference proof. Exact generic snippets
are validated before model generation. The task-specific API appendix is a new
condition; only the translation examples are transferred byte-for-byte.

Both routes use the fixed task declaration, Basic-only context where applicable,
and the unchanged final Lean parser, elaborator, fresh kernel replay, exact-type
comparison and axiom audit. No trusted rules, final acceptance policy, backend
code or search budgets are modified for this experiment.

## Design and budget

Two routes times two modes times seeds 0, 1 and 2 gives **12 trajectories and 12
model calls**, with a maximum of **61,440 output tokens**. Cheap mode permits
2048 output tokens without thinking; think mode permits 8192 including thinking.
Use local qwen3:4b-q4_K_M, exact digest and managed Ollama 0.40.19 as pinned in
model-lock.json; context 16384, temperature 0.6, top_p 0.95, top_k 20 and the
official raw prompt template. Per-call timeout is 1800 seconds.

Trial order is frozen in protocol.json, alternating which route starts each
seed. Run serially and finish every registered trajectory irrespective of early
success/failure. No formatter, repair, retry, prompt modification, additional
sample selection or reference fallback is included. Preserve incomplete outputs
as failures with their paid costs.

Snapshot and hash the English statement, generic guide/schema, examples, API
hint, prompts, requests, responses, thinking, source revision and runtime.
Record the candidate-to-response binding and complete proof reports.

## Preflight controls

Verify exact unchanged example bytes against the previous registration and
verify both mode contexts fit without truncation or enlarged output caps.
Check weak-duality v2 parsing, faithfulness and compilation to the existing
search roots/goal. Negative controls must continue to reject a reversed
inequality and added premises. A separately labelled human statement/search/Lean
control validates the backend without any model call or counted model success.
Compile generic API examples with the pinned Lean toolchain.

Keep the existing generator, statement language, normalizer, pipeline, search,
plan checker/exporter, Basic and final checker byte-identical to the previous
guidance implementation. This task should require new experiment assets and
focused controls, not a new proof backend.

## Predictions and decision rule

Freeze these falsifiable predictions before generation:
- The examples arm will achieve at least 2/3 complete successes in cheap mode.
- The examples arm will achieve at least 2/3 complete successes in thinking mode.
- API-guided thinking will achieve at least 1/3 complete successes.
- The examples arm will use fewer total input+output tokens in cheap mode than
  in thinking mode across the three seeds.

These predictions do not determine stopping or justify dropping failures.
Report accepted/3 and cumulative input, output and input+output tokens for every
route/mode. Prefer higher verified counts; use lower all-attempt cost to compare
tied counts. Also disclose per-seed statuses, structural/faithfulness/search/Lean
stages, search and verification time, generation time and failure mechanisms.
Unknown token usage remains unknown; all thinking, prompt guidance and unsuccessful
attempts count. Human prompt/library selection and CPU checking are separate
engineering resources, not inference tokens.

## Interpretation and historical comparisons

The primary comparison is the two new same-task, same-seed workflow conditions.
Keep the earlier weak-duality v1 results for descriptive context: their schema,
audit policy and one-seed sample differ. A historical v1 to current v2 change
cannot isolate the effect of adding examples. No fresh no-examples baseline is
registered because the current question compares the two assisted workflows.

Also compare the new example-assisted weak-duality results descriptively with
the previous matching-projections example results. The exact assistance,
language, model and budgets match, but the theorem and proof complexity differ.
Keep each task's counts and costs separate.

Both theorems were already used in development, and the examples were chosen
after earlier failures. This is fixed-example transfer to an already-studied
theorem, not a held-out generalization benchmark or a universal ranking of
methods. If future work isolates the examples' causal effect, preregister a
matched v2 no-examples arm. General Konig remains pending.

## Storage and reproduction

Keep new assets in side/bipartite_matching on codex/side-work, preserving siblings.
All documentation is English. Commit the verified hint/control assets and this
protocol, then commit source hashes and ordered trials before generation.
Raw run artifacts stay ignored; tracked results retain compact evidence and
hashes. Do not push.

Run scripts/run_method_comparison.py with
experiments/weak_duality_guidance_v1/protocol.json under the lab virtual
environment. Existing run IDs cannot be overwritten; any later intentional repeat
requires new registration and its own cost accounting.
