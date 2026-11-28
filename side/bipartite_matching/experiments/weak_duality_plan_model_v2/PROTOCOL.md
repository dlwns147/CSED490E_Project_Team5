# Weak-Duality Model-Generated Plan Experiment v2

Preregistered after the two v1 outcomes and before v2 generation on 2026-11-29
(Asia/Seoul). This is adaptive prompt development, not a blind replication.

## Motivation and change

Both v1 candidates were rejected as invalid JSON (duplicated colon tokens).
The cheap candidate also nested fields inside a parameters object; the think
candidate used booleans where partition_card requires references. Inspection
revealed that the v1 guide's global "positive is a JSON boolean" wording was
ambiguous: that applies only to filter.positive.

V2 keeps the same schema_version 1 and all existing rule semantics. Its guide:

- Explicitly distinguishes filter.positive booleans from partition_card
  positive/negative node-reference strings.
- Adds two isolated flat JSON node examples (matching_subset and subset_trans),
  not a complete solution plan.
- Clarifies flat fields, exact rule fields, JSON colons, and subset-fact references.

The original hint is byte-identical. Neither v1 candidate nor its actual error
message is included in the v2 prompt. Nevertheless the prompt improvement was
chosen after viewing v1 failures; account for that development assistance.

## Fixed comparison and stop rule

Exactly one cheap and one think generation, seed 0, sequentially. Same pinned
Qwen3 4B Q4_K_M, Ollama 0.40.19, sampling, context 16,384, and output caps
2,048/8,192 as v1 and the direct-Lean conditions.

Use --rules-version v2. No output repair, automatic JSON decoder, complete
human plan, changed checker, new rule, feedback loop, or extra seed.
After these two calls, stop this comparison regardless of outcome. The current
campaign has four new local-model calls: two v1 plus two v2.

Keep the v1 implementation/protocol and outcomes. Do not overwrite v1 or present
the best of v1/v2 as a preselected single method. Compare each condition separately
with direct hinted Lean, and also report cumulative adaptive-development cost.

## Verification and metrics

Use the same generation, Python checking, deterministic export, and independent
Lean audit as v1. Invalid plans never bypass validation. Report accepted only
after the full Lean gate; retain every failure and its token usage.

Record input/output tokens (including reported thinking), generation time,
validation/export/verification time, source/prompt/configuration hashes, model
identity, and exact outcome stage. A missing usage report means unknown cost,
not zero.

The companion protocol.json pins all files and actual rendered prompts. Commit
this protocol and the tested version-selection change before generation.

## Commands

From side/bipartite_matching:

```bash
.venv/bin/python scripts/plan_model.py --mode cheap --seed 0 --rules-version v2 --run-id wd-plan-model-v2-cheap-s0
.venv/bin/python scripts/plan_model.py --mode think --seed 0 --rules-version v2 --run-id wd-plan-model-v2-think-s0
```
