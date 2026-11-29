# Feedback-free statement resampling

The controller in scripts/statement_resample.py continues a frozen one-shot,
no-examples v2 trajectory using new samples of the original prompt. It is a
control for structural-error repair, not a new proof or semantic checker.

## Interface and policy

```python
continue_generation(initial_generation_id, run_id, max_resamples=3, timeout=1800)
sampling_seed(initial_seed, round_number)
```

The initial artifact is verified through statement_repair.validate_initial:
request, raw response, candidate, source/configuration/model fingerprints,
structural verdict and usage must agree. Its complete snapshots are copied
without regenerating or changing the original call.

Only an initial STRUCTURE_REJECTED status permits sampling. An already valid
initial candidate receives no new call. Fresh samples stop at the first
STRUCTURE_VALID result, even if a later independent faithfulness audit rejects
it. Incomplete generation, missing final output and infrastructure failure also
stop the trajectory; all incurred and unknown costs remain recorded. Otherwise
the controller stops after at most three new calls.

Every fresh request is checked against the actual original request before any
call. The only request-field change is options.seed. No previous answer,
structural error, semantic feedback, example, reference or proof is supplied.
The original prompt, template, mode, model, sampling parameters and per-call
output cap remain unchanged. Structural findings are logged for analysis and
stopping only; they are not inserted into a subsequent prompt.

## Sampling seeds

For initial cohort seeds 0, 1 and 2, fresh rounds 1, 2 and 3 use:

```text
1000 + 10 * initial_seed + round_number
```

This yields 1001-1003, 1011-1013 and 1021-1023. The schedule is fixed before
inference. It avoids repeatedly sending the same prompt with the same seed.
It does not assert statistical independence of generated outputs.

metadata.seed remains the initial cohort identifier. The sampling_seed field
on each round and call records the actual inference seed. The full planned
schedule is recorded in sampling_seed_schedule. The structural-repair arm used
fixed initial seeds, so comparing these policies changes both feedback and the
seed policy; it is not a text-only causal ablation.

## Lineage and cost

Metadata remains compatible with the unchanged statement pipeline. The actual
final response must bind to the candidate, then pass the independent faithfulness
audit, Python proof search, certificate checker and full Lean audit.

The controller reuses statement_repair.update_accounting. Calls and usage are
cumulative: the initial call once plus fresh samples. incremental_* identifies
new spending only. resamples_used counts fresh calls; repairs_used is zero.
Missing runtime usage stays unknown, with known partial costs retained.

total_wall_seconds measures this continuation, while
initial_generation_wall_seconds retains the old generation time.
cumulative_model_wall_seconds sums initial and new model-call durations;
incremental_model_wall_seconds sums new model-call durations only.

The controller refuses existing run IDs and freezes its own source plus the
reused repair helper and original input dependencies. Raw artifacts stay under
ignored runs/statements. Exact continuation on another checkout requires the
original raw artifact archive, not just compact tracked results.

The registered comparison defines the six cohorts, maximum budget, secondary
matched-call-prefix view and interpretation. This controller makes no claim
that realized token consumption is exactly equal across policies.
