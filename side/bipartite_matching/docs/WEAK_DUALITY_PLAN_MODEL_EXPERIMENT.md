# Weak-Duality Model-Generated Plan Experiments

Recorded 2026-11-29 (Asia/Seoul). These are development experiments on one theorem
with one seed per mode. No model-generated proof was accepted.

## What was tested

The local model was asked to generate a complete JSON derivation in the existing
symbolic plan language. The intended route was:

1. Generate a plan using the fixed mathematical definitions and partition hint.
2. Parse JSON and check the typed rule applications and exact final goal.
3. Export accepted rule applications deterministically to Lean.
4. Run the existing isolated parser, compiler, and independent kernel audit.

This separates mathematical plan composition from Lean syntax. It still requires
the model to produce correct JSON and consistent proof dependencies.

All four actual candidates failed JSON parsing, so stages 3 and 4 were **not
invoked** for them. No output was manually corrected or replaced with a human
plan. Human-plan verification from the prior experiment remains a separate
infrastructure control.

## Conditions and provenance

The model, seed, sampling, context, caps, Basic definitions, exact declaration,
and mathematical hint match the earlier hinted direct-Lean experiment:

- qwen3:4b-q4_K_M, digest
  2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0.
- Ollama 0.40.19; seed 0; temperature 0.6; top_p 0.95; top_k 20.
- Context 16,384; output caps 2,048 (cheap) and 8,192 (think).
- The same 885-byte partition hint, SHA-256
  b1ae22650dbf03e086ca4e84f2f512290f90598ad137fcc7f69d47f0fca67956.
- Same Basic-only Lean checker and axiom policy.

The structured conditions additionally supply a rule-language reference and a
deterministic exporter. This is stronger assistance, not merely a syntax-only
change. No complete human solution plan, reference Lean body, constrained JSON
decoder, or candidate-specific feedback was supplied.

V1 used an alphabetic rule reference. Its protocol and implementation were
committed as `4728d38` before its two calls.

After both v1 failures, review found an ambiguity in the guide: its global claim
that `positive` is boolean was correct for `filter.positive`, but
`partition_card.positive` requires a node reference. V2 clarified those types,
added two isolated flat JSON node examples, and clarified exact fields and
subset-fact references. The checker and underlying schema stayed at version 1.
V2 was adaptive prompt development informed by v1, committed as `53ce192`
before its two calls. The default v1 rendering was verified byte-identical to
both archived v1 requests.

Each condition was limited to one cheap and one think call. The comparison
stopped after four calls; no extra attempt was selected to improve the outcome.

See the [v1 protocol](../experiments/weak_duality_plan_model_v1/PROTOCOL.md) and
[v2 protocol](../experiments/weak_duality_plan_model_v2/PROTOCOL.md).

## Observed outcomes and token cost

Output counts include thinking as reported by the local runtime.

| Condition | Mode | Input tokens | Output tokens | Generation time | Result |
| --- | --- | ---: | ---: | ---: | --- |
| Direct Lean + hint | cheap | 954 | 329 | 6.798 s | Lean parse rejected |
| Direct Lean + hint | think | 950 | 7,358 | 71.143 s | Lean parse rejected |
| Structured plan v1 | cheap | 1,593 | 767 | 11.656 s | JSON parse rejected |
| Structured plan v1 | think | 1,589 | 2,757 | 27.355 s | JSON parse rejected |
| Structured plan v2 | cheap | 1,743 | 679 | 9.799 s | JSON parse rejected |
| Structured plan v2 | think | 1,739 | 1,287 | 13.300 s | JSON parse rejected |

The structured checker status is `PLAN_REJECTED`. Its recorded error is an
invalid-JSON error, not a Lean or mathematical-rule rejection. Each candidate
contains a duplicated colon at a key/value separator. The final v2 Python
validation runs each took approximately 0.006 seconds; no Lean checking time
was incurred.

Manual inspection also found dependencies that would need repair if syntax were
fixed: nested parameters in v1 cheap, inappropriate fact/set references,
incorrect projection/domain use, or references such as ML/MR that were never
defined under those names. These are inspection observations, not results from
silently editing and rechecking the candidates.

V2 changed the observed field layout and token usage, but still did not produce
valid JSON. This small development sample does not establish model capability
or a general success rate.

## Comparison with earlier attempts

| Condition | Model calls | Input tokens | Output tokens | Accepted model proofs |
| --- | ---: | ---: | ---: | ---: |
| Direct Lean, no hint | 2 | 1,462 | 8,517 | 0 |
| Direct Lean, partition hint | 2 | 1,904 | 7,687 | 0 |
| Hint plus up to three repairs per mode, cumulative | 8 | 9,802 | 25,423 | 0 |
| Structured plan v1 | 2 | 3,182 | 3,524 | 0 |
| Structured plan v2 | 2 | 3,482 | 1,966 | 0 |
| New adaptive campaign: v1 + v2 | 4 | 6,664 | 5,490 | 0 |

The hint-plus-repair row already contains the two initial hinted calls. Do not
add the hint-only row again when summing history.

Across all 14 distinct weak-duality model calls so far, cost is **17,928 input
and 39,430 output tokens**, with zero accepted model proofs. This excludes human
or deterministic controls as model successes.

Relative to hinted direct Lean, v2 cheap used 789 more input and 350 more output
tokens. V2 think used 789 more input and 6,071 fewer output tokens. Its shorter
failed response is not evidence of cheaper correct proofs; cost per verified
model proof is undefined because none succeeded.

Human/assistant work on the rule language, prompts, exporter, and diagnostics is
not included in these local-runtime token counts.

## Implementation and reproducibility

[plan_model.py](../scripts/plan_model.py) runs generation and validation as one
recorded pipeline. It saves exact prompts, requests, responses/thinking, extracted
candidate bytes, source state, hashes, token usage, and timings. It invokes
[lean_export.py](../scripts/lean_export.py) only on the actual extracted candidate;
the unchanged plan checker must accept before Lean export or execution.

Its outer metadata counts the model call. The subordinate exporter report's zero
model-call count describes only that export/check stage, not the full experiment.

The generation harness passed 31 no-GPU controls before v1, then 36 after version
selection was added. These mocked controls test orchestration, accounting,
reference isolation, input preservation, no-overwrite behavior, and failure
classification; they are not model successes.

To reproduce a v2 run with a fresh ID:

```bash
cd /home/maz2r/projects/CSED490E_Project_Team5/side/bipartite_matching
.venv/bin/python scripts/plan_model.py --mode think --seed 0 --rules-version v2 --run-id my-wd-plan-model-01
```

An exit status of 1 means the candidate was not accepted; inspect metadata for
the actual failure stage. Raw artifacts remain under ignored `runs/plan_model/`,
`runs/plans/`, and `runs/proofs/`.

Committed compact records are [v1 results](../experiments/weak_duality_plan_model_v1/results.json),
[v2 results](../experiments/weak_duality_plan_model_v2/results.json), and
[comparison](../experiments/weak_duality_plan_model_v2/comparison.json). Exact
candidate hashes bind the inspected outputs to the validated bytes.

## Implication for the next method

Asking this model to emit a whole dependency graph still exposes a serialization
and bookkeeping barrier. A deterministic rule-search algorithm can instead
enumerate valid next steps, maintain references itself, and emit the final plan.
A future model could rank those valid choices, without writing the entire graph.

A deterministic search success is a separate algorithmic condition. It does not
turn any of the rejected model attempts above into accepted model proofs.

The separate [deterministic search control](MATCHING_SEARCH.md) is now implemented
and verified. Its success is reported independently from these four failures.
