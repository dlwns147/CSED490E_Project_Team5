# Common preservation guidance: registered one-shot comparison

## Question and development status

Does a common checklist for preserving objects, assumptions and conclusions
improve exact task success enough to justify its input-token cost?

The three matching/cover tasks and their one-shot outcomes have already been
observed. Previous structural repairs often fixed format while retaining a
wrong mathematical statement. This checklist is designed using that development
evidence. Registration precedes all new guided outputs, but this is a development
intervention on known tasks, not a held-out generalization study.

The existing system message and v2 guide already ask for preservation. The new
intervention makes that instruction operational through a short common checklist.
It supplies no task-specific formal statement, named-variable assignment, worked
example, proof, reference result or error from a particular candidate.

## Matched comparison and task coverage

Primary comparator: the exact eighteen original one-shot outcomes from
konig-transfer-v1. New arm: eighteen fresh one-shot generations with the same
task, mode and initial seed, adding only statement_preservation_v1.txt.

Tasks:

- submatching_projections: preserve endpoint counts after matching restriction.
- submatching_cover_bound: bound a subset of a matching by a graph cover.
- expanded_left_cover_bound: retain the bound after enlarging the left cover.

Each task uses cheap and thinking modes, with seeds 0, 1, 2. Include all eighteen
pairs, not only previous failures. Report both newly successful and newly failed
pairs, including regressions from previously successful initials.

The historical one-shot result is 3/18 at 50,775 input+output tokens (cheap 0/9 at
12,693; thinking 3/9 at 38,082). Reuse the actual requests/responses and cost
records without regenerating or modifying them.

Historical fixed repair, seed-matched repair and fresh-resampling policies may
be shown as secondary descriptive comparisons. They permit multiple calls and
are not matched-call/output-allowance controls for this one-shot intervention.

## The common appendix

Use exactly the bytes in prompts/statement_preservation_v1.txt, appended once
through a separately labelled preservation section after the unchanged base
task/guide/schema prompt. All tasks and modes receive the same appendix bytes.
Distinguish this field from the existing worked-example mechanism.

The checklist asks the model to maintain object roles, preserve stated
assumptions and relation directions, preserve every requested part of the goal,
and compare the proposed statement with the English task before returning JSON.
It explicitly respects compound-predicate meanings so that definitions already
represented by one predicate are not duplicated as extra premises.

This is ordinary guidance inside the single generation call. No separate
self-check call, constrained formatter, repair, sampling loop, semantic feedback,
Lean feedback or model training is used. Internal thinking remains part of the
recorded output-token budget.

Changing this appendix after seeing guided outputs is prohibited within this
registration. Preserve failed answers and stop after the registered eighteen
calls; no alternative wording, extra seed or unregistered retry.

## Frozen model, request and verification settings

Use qwen3:4b-q4_K_M with digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, official raw template, context 16384, temperature 0.6,
top_p 0.95 and top_k 20. The cheap output cap remains 2048 and thinking 8192,
including thinking. Each call has an 1800-second timeout.

The maximum allowance matches the baseline: one call per cohort, eighteen calls
and 92,160 output tokens total. The input deliberately grows by the appendix.
Therefore maximum output allowance is matched, not realized input+output
spending; charge the full extra input and all failed/capped output.

Before inference, reconstruct each baseline request with the unchanged default
prompt behavior and compare it byte-for-byte/field-for-field with the retained
actual request. Verify that the guided request changes only the rendered user
prompt by appending the one registered section. Model, system message, options,
seed, thinking flag, context/output caps and other request fields must match.
Freeze canonical guided request hashes and actual baseline hashes for all pairs.

The optional generator argument must preserve default request bytes and produce
separate guidance provenance. Its source-file hash changes; historical requests
are audited directly against their retained artifacts and reconstructed defaults.
Do not weaken the existing strict continuation validator to accept old source
hashes or silently omit guidance from a future repair. This experiment uses no
continuation controller.

Keep parser/schema, compound predicate semantics, offline conservative
faithfulness audit, normalization, actual-response binding, search, per-rule
export and final Lean audit unchanged. The audit policy is unused_symbols_v2.
Search limits remain 5000 bindings, 128 new facts, 20 rounds and 10 seconds.

Acceptance requires a faithful actual model statement, a searched and checked
certificate, exact Lean target type, independent kernel replay and permitted
axioms under Basic-only imports. A human reference must never replace a failed
model output. An independently correct proof of a mistranslation is a failure.
The reference-based faithfulness audit is offline evaluation assistance, not a
reference-free semantic guard supplied to the model.

## Execution and evidence

Commit implementation, focused CPU tests, the common appendix and this document
before model inference. Then freeze current sources, model and task identities,
all retained control artifacts, exact run IDs, seed order and planned requests
in protocol.json and commit that registration.

Use original cohort order: tasks in the order above, seed 0/1/2, cheap then think.
Run only the new preservation_guide arm. Historical controls incur zero new
inference and zero new verification.

New IDs must be unused and cannot be overwritten. Save requests/responses,
thinking, usage, extracted statements, structure/faithfulness reports, search
certificates and Lean audit evidence. A runtime/API failure preserves incurred
usage and stops the experiment; incomplete/token-limited or no-final model
outputs are recorded ordinary failures. Never hide or automatically rerun
failed calls.

## Metrics and predictions

Report exact success/18 overall, /9 per mode and /6 per task, plus paired gains,
losses, shared successes and shared failures. Show structural validity,
faithfulness, search and Lean stages separately. Task coverage is distinct from
seed-level consistency.

Report input, output including thinking, input+output total, all-attempt calls,
model/verification time and per-pair cost deltas. Unknown usage stays unknown
with known partials, not zero. Primary new spending is the guided arm only.
The retained baseline costs no new tokens; baseline-plus-guided comparative
cost is a separate historical-inclusive quantity. Do not count earlier shared
initials again in cross-study unique totals.

Secondary descriptive utility:
100 * accepted_fraction - 0.5 * mean_output_tokens / 1000.
Do not use this value to rewrite the success/cost evidence or select extra runs.

Preregistered predictions, before new model outputs:

1. Guided exact success is at least 5/18, two more than the retained baseline.
2. At least one of nine cheap guided outputs succeeds, compared with zero before.
3. Guided total input+output cost is at most 50,775, testing whether reduced
   output compensates for additional guidance input.

Retain refuted predictions and paired regressions. These thresholds do not
change budgets, stopping or acceptance.

## Interpretation and follow-up

This compares the complete common-guidance prompt with the original prompt.
It is not a length-matched placebo experiment; the appendix changes content and
input length. Same seed controls request settings but does not guarantee
identical random draws under different prompts. Retained controls and the
known small task set limit causal and generalization claims.

If this guidance is useful, freeze it before independently selected task
evaluation. If it fails, preserve the negative result before designing another
condition. Neither outcome completes general Konig. Write all persisted
documentation in English, explain meaningful progress to the user in Korean,
and commit coherent results on codex/side-work without pushing.
