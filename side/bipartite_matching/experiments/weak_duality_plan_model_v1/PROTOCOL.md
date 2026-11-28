# Weak-Duality Model-Generated Plan Experiment v1

Preregistered before local model generation on 2026-11-29 (Asia/Seoul).

## Question and conditions

Can the pinned local model compose a valid symbolic proof plan for the same
weak-duality theorem when given the existing mathematical partition hint and a
complete reference for the already implemented rule language?

Run exactly one cheap and one think generation, seed 0, in that order. These are
paired development attempts on one theorem, not independent benchmark tasks.

The primary historical comparison is the partition-hinted direct-Lean condition.
Keep the same model, runtime, seed, sampling parameters, context, output limits,
Basic definitions, fixed declaration, exact hint bytes, and final acceptance
policy. The output representation, system instructions, and rule-language
reference change. The deterministic exporter is additional engineering support.
Do not call this an intervention on syntax alone.

## Frozen setup

- Model: qwen3:4b-q4_K_M, digest
  2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0.
- Ollama: 0.40.19; original hybrid Qwen3 raw chat template.
- Seed: 0; temperature: 0.6; top_p: 0.95; top_k: 20.
- Context: 16,384. Cheap output cap: 2,048; think output cap: 8,192.
- Same cheap closed-thinking prefix and think-mode setting as direct Lean.
- Request timeout: 1,800 seconds. Run sequentially on the existing local GPU.
- No constrained JSON decoder, tool calling, retrieved reference proof, or
  complete human solution plan is supplied.
- Exact prior hint: prompts/weak_duality_partition_hint.txt.
- Rule reference: prompts/proof_plan_rules_v1.txt, alphabetic rule listing.
- Maximum two generation calls; no feedback repairs, alternate seeds, or
  post-result prompt changes inside v1.

The companion protocol.json records exact source/configuration hashes, rendered
prompt hashes, hint hash, and rule-reference hash. The implementation/protocol
commit precedes real generation. Runtime metadata records its source commit and
scoped Git state.

## Pipeline

1. Request one complete JSON plan and save the full raw response, including
   thinking and all runtime usage counters.
2. Remove only surrounding whitespace and an optional single enclosing JSON
   fence. Never fix, complete, reorder, or replace model output.
3. Save the extracted candidate, including invalid JSON. Incomplete/token-limited
   generations retain cost and raw output but yield no candidate.
4. The unchanged plan checker computes all rule conclusions, checks types and
   premise references, and requires the exact final weak-duality goal.
5. If valid, deterministically export individual rules to a Lean proof body.
6. Use the unchanged Basic-only isolated parser, compiler, exact-type comparison,
   independent kernel replay, and axiom audit.
7. Report success only for ACCEPTED at that final gate. A valid plan or successful
   export alone is insufficient.

The outer generation report counts the model call and its usage. The subordinate
exporter report counts only export/check work and therefore has zero model calls;
do not mistake that for the full experiment's token cost.

## Failure and stopping rules

Record generation/transport failure, token exhaustion, output-wrapper rejection,
JSON/schema/rule rejection, exporter infrastructure error, and each Lean failure
stage separately. Keep every failed output and its cost. An invalid symbolic
plan must not be sent to Lean or replaced by a human plan.

After both calls, inspect the failure or successful derivation and compare
against archived results. Any follow-up repair/search experiment needs a new
protocol and separately reported costs. Do not add calls to improve v1 results.

For a transport error with no usage returned, report usage unknown rather than
zero. Infrastructure problems may be fixed and documented, but any replacement
run must retain the original failed attempt and be separately labelled.

## Metrics and interpretation

For each mode report input tokens, output tokens including runtime-reported
thinking, generation wall time, validation/export/verification wall time, and
final outcome. Compare with direct no-hint, direct hinted, and cumulative
hint-plus-three-repair trajectories.

The primary per-mode difference is relative to hinted one-shot generation.
Show input/output differences separately; increased prompt cost matters even if
output is cheaper. Do not sum hinted one-shot and hint-plus-repair trajectories
when computing campaign totals, because their initial generations are shared.

Human rule design, the supplied mathematical strategy, and exporter development
are explicit assistance and are not measured by local-model token counts.
Success would establish composition within this supported fragment, not novel
mathematical discovery or broad generalization.

## Commands

From side/bipartite_matching:

```bash
.venv/bin/python scripts/plan_model.py --mode cheap --seed 0 --run-id wd-plan-model-v1-cheap-s0
.venv/bin/python scripts/plan_model.py --mode think --seed 0 --run-id wd-plan-model-v1-think-s0
```

Raw artifacts stay in ignored runs/plan_model, runs/plans, and runs/proofs.
Commit the implementation, protocol, and concise English result summaries.
