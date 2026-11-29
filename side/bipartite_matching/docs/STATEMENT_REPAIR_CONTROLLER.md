# Structural-error continuation controller

`scripts/statement_repair.py` continues an existing one-shot, free-format v2
statement translation without regenerating its initial answer. It does not read
the reference statement, proof plans, faithfulness reports, or Lean diagnostics.

## Inputs and lineage

`validate_initial(initial_generation_id)` checks the original request, raw
response, candidate extraction, input snapshots, source fingerprints, model lock,
and raw-response token accounting. The current configuration and base prompt must
match the original request exactly. It recomputes the original structural guard
finding before accepting it as feedback.

`continue_generation(initial_generation_id, run_id, max_repairs=3, timeout=1800)`
creates a new directory under `runs/statements`. Existing run directories are
never overwritten. The original metadata, first request and response, candidate,
and task/guide/schema snapshots are copied byte for byte. The original experiment
directory remains unchanged. The continuation records their hashes and the
initial generation ID.

## Correction policy

Only a structural rejection triggers a new model call. Each repair uses the
unchanged base prompt, model, mode, seed, sampling settings, context limit, and
per-call output budget. The appended feedback contains the actual previous final
answer and actual Python structural error. The shared feedback formatter bounds
their size, marks truncation, and records the clipping flags and full input
hashes. The actual prompt must fit the shared context check.

At most three new model calls are allowed. The controller stops at the first
structurally valid answer, even if that statement later fails the separate
faithfulness audit. An initially structure-valid statement receives no new
model call. Incomplete generation, a missing final answer, or a transport failure
also stops the trajectory; an earlier candidate is never substituted for it.

The unchanged `statement_pipeline.py` subsequently binds the exact final
candidate to its model response and performs its existing offline faithfulness,
symbolic search, certificate, and Lean checks. Structural validity alone is not
an end-to-end success.

## Cost accounting

`calls`, `model_calls`, `usage`, and `known_usage` include the initial call once
plus every new repair call. The initial call has `reused_initial: true` and
`charged_this_run: false`; new repair calls have the opposite markers.
`incremental_model_calls`, `incremental_usage`, and related fields report only
newly incurred correction costs. Missing runtime usage remains unknown, while
known costs are retained separately. Output usage includes thinking tokens.

`total_wall_seconds` measures the new continuation execution.
`initial_generation_wall_seconds` preserves the original generation time.
`cumulative_model_wall_seconds` and `incremental_model_wall_seconds` sum recorded
model-call wall times, avoiding confusion between reused historical execution
and new work.

For the six weak-duality no-examples v2 trajectories, five initial responses are
structurally invalid and one is already structurally valid. With three repairs
per eligible trajectory, the registered upper bound is 15 new calls and 67,584
new output tokens. Actual input tokens and all generated output are measured,
including unsuccessful attempts. This is a paired development continuation,
not a fresh independent sample or a guaranteed method improvement.
