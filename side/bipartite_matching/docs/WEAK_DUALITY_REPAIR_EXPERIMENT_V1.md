# Weak Duality: Up to Three Compiler-Feedback Repairs

Date: 2026-11-29 (Asia/Seoul).

**Outcome:** both trajectories exhausted their three-repair limit. All six new
candidates failed Lean parsing at the same first error as their respective
initial candidates. No model proof reached elaboration or independent kernel
replay. The repair calls added **7,898 input tokens and 17,736 output tokens**.

Including each original hinted generation once, the two repair trajectories cost
**9,802 input tokens and 25,423 output tokens**, with zero verified proofs.

## 1. Reuse the same starting proofs and hint

This experiment continues the two trajectories from
[the partition-hint experiment](WEAK_DUALITY_HINT_EXPERIMENT_V1.md).
It does not regenerate their initial candidates.

The [partition hint](../prompts/weak_duality_partition_hint.txt), frozen theorem,
Basic-only imports, local Qwen3 4B model digest, sampling settings, seed 0,
16,384 context, and per-call output caps remain unchanged. Cheap allows 2,048
output tokens per call; think allows 8,192. Lean remains 4.15.0 with the same
pinned Mathlib and checker.

The [protocol](../experiments/weak_duality_repair_v1/protocol.json) was recorded
before the first repair. Source commit: `130f8f9`.

The unit is one theorem with two mode trajectories. Each trajectory has one
reused initial attempt plus at most three new repair calls. These are not eight
independent theorem tasks.

## 2. Return the actual verifier error to the model

Each repair prompt contains:

1. The original definitions, fixed declaration, and unchanged partition hint.
2. The last checked candidate proof body.
3. The actual failing verifier stage's stdout and stderr.
4. A request for a replacement proof of the same declaration.

Only the latest checked proof and diagnostic are supplied, not the entire prior
conversation. No human correction, reference proof, extra mathematical hint, or
library-lemma signature is added.

The controller verifies the body hash, saved checked copy, exact task, and source
fingerprints before using a diagnostic. All actual repair requests were later
compared with their initial hinted requests: removing the labelled feedback
block restored the exact initial request prompt, and other request fields were
identical.

Feedback has a 3,000-byte UTF-8 cap. Proof excerpts may occupy up to 1,800 bytes,
and diagnostics up to 900 bytes, reduced if headers need room. Any clipping is
marked, and complete originals remain available. **No proof or diagnostic was
clipped in any of these six actual calls.**

If a future repair produces no candidate, the controller retains the last
checked proof/error, reports the generation failure separately, and counts its
cost. That fallback was tested but was not needed here: all six calls produced
candidate files.

## 3. Generate, check, and stop under a fixed budget

After each generation, the new candidate is checked unchanged. A verified
`ACCEPTED` result would stop that mode immediately. Otherwise, another call is
allowed until the three-repair budget is used. Cheap ran first, followed by
think; GPU generations did not overlap.

The controller and feedback-generation changes passed **44 no-GPU tests**:
25 generation tests and 19 repair tests. They cover unchanged prompts without
feedback, snapshots, stopping rules, lineage updates, missing-output fallback,
UTF-8 limits, unknown token counts, and cumulative accounting.

## 4. Results by repair round

| Mode | Repair | Input tokens | Output tokens | Generation request time | Lean result |
| --- | ---: | ---: | ---: | ---: | --- |
| cheap | 1 | 1,355 | 304 | 6.727 s | Parse rejected |
| cheap | 2 | 1,330 | 329 | 6.632 s | Parse rejected |
| cheap | 3 | 1,355 | 329 | 5.312 s | Parse rejected |
| think | 1 | 1,372 | 2,499 | 24.376 s | Parse rejected |
| think | 2 | 1,243 | 6,917 | 65.193 s | Parse rejected |
| think | 3 | 1,243 | 7,358 | 68.987 s | Parse rejected |

All six generations ended normally, rather than reaching their output caps.
Output figures include the runtime-reported thinking cost. A shorter final proof
body is not evidence of a lower total output-token cost.

### Cheap trajectory

Every repair retained the first parser error:

```text
/input/body.leanproof:5:21: expected '|'
```

The source still contained:

```lean
have h1 : ML ∪ MR = m, by simp [ML, MR]
```

The first repair altered a later part of the proof but did not fix this line.
Repairs 2 and 3 returned the exact initial candidate. Their saved raw responses
were checked against the extracted candidate bytes, so this is model output
repetition rather than accidental reuse of a stale file.

### Think trajectory

Every repair retained:

```text
/input/body.leanproof:2:25: expected '↦', '=>'
```

The problematic line remained:

```lean
let ML := M.filter (λ e, e.1 ∈ CL),
```

Repair 1 shortened the body, and repair 2 returned that same shortened body.
Repair 3 changed the output again, but the initial comma-style lambda error
remained. More reported output tokens did not remove the first syntax obstacle
in this trajectory.

### Verification scope

All six actual checker reports contain the parse stage only. No elaboration,
exact-type comparison, kernel replay, or axiom audit was reached for these
candidates. The accepted reference proof from the earlier setup is not counted
as a model success, and no additional reference-control run was performed here.

Both final trajectory statuses are `REPAIR_BUDGET_EXHAUSTED`. No fourth repair
was attempted and no generated proof was edited by hand.

## 5. Count new costs and cumulative costs separately

| Mode | Initial hinted output | New repair output | Cumulative output | Cumulative input |
| --- | ---: | ---: | ---: | ---: |
| cheap | 329 | 962 | 1,291 | 4,994 |
| think | 7,358 | 16,774 | 24,132 | 4,808 |
| Total | 7,687 | 17,736 | 25,423 | 9,802 |

The incremental repair cost is 7,898 input and 17,736 output tokens across six
new calls. The cumulative rows include the two original hinted generations
exactly once.

Comparison with the earlier experiments:

| Condition | Model calls charged | Input tokens | Output tokens | Verified model proofs |
| --- | ---: | ---: | ---: | ---: |
| No hint, one call per mode | 2 | 1,462 | 8,517 | 0 |
| Partition hint, one call per mode | 2 | 1,904 | 7,687 | 0 |
| Same hint plus up to three repairs per mode | 8 | 9,802 | 25,423 | 0 |

The repair condition uses about 3.31 times the hint-only output tokens without
obtaining a verified proof in this observation. Its larger number of calls and
feedback inputs are explicit parts of the method, not a matched one-call budget.

For the complete historical campaign, count the unassisted calls and the
cumulative hinted-repair trajectories once each: **10 actual model calls,
11,264 input tokens, and 33,940 output tokens**. Do not add the hint-only row
again, because those initial calls are already included in the repair row.
The earlier empty-matching setup experiment is outside this weak-duality total.

Measured new repair-stage time was 177.265 seconds for generation pipelines and
13.253 seconds for checking, summing to 190.518 seconds. With initial hinted
stages included, the corresponding total is 273.999 seconds.

These are sums of recorded stages, not full task elapsed time. They exclude
controller implementation, tests, hint authoring, and human/assistant analysis.
Input and output tokens are separate resource measurements; no monetary
equivalence is assumed. Cost per verified success is undefined because there
were no successes.

## 6. Interpret the result and choose a distinct next condition

Under this specific model, prompt, hint, seed, and three-repair budget, repeatedly
returning the raw verifier error did not remove the first syntax error. The
requests contained the correct previous body and diagnostic without clipping,
so this observed repetition is not explained by a stale or truncated feedback
artifact.

This is a development result on one familiar theorem. It does not show that all
compiler-feedback methods fail or that the mathematical proof is incorrect.

A separate next condition could provide a small target-independent example of
valid Lean 4 syntax, or constrain the model to fill a valid proof skeleton.
Either adds assistance beyond raw compiler feedback and must be labelled
separately. Neither was tried here.

## Artifacts and reproduction

The [machine-readable results](../experiments/weak_duality_repair_v1/results.json)
include source pins, every round's lineage, raw-artifact hashes, exact request
comparisons, and incremental/cumulative costs. The
[experiment bundle](../experiments/weak_duality_repair_v1/) contains the protocol,
two trajectory ledgers, and each round's exact feedback, failed candidate, and
checker report.

Full raw requests, model responses/thinking, and metadata remain in the ignored
`runs/proofs/wd-repair-v1-cheap*` and `runs/proofs/wd-repair-v1-think*` paths.
The committed failed candidates are evidence, not trusted Lean library theorems.

With the original local starting artifacts present, use a fresh prefix:

```bash
python scripts/proof_repair.py --task weak_duality --mode cheap --initial-generation wd-hint-v1-cheap-s0 --initial-check wd-hint-v1-cheap-s0-check --hint-file prompts/weak_duality_partition_hint.txt --run-prefix wd-repair-repeat-cheap --max-repairs 3 --seed 0
```

For think mode, change the mode, starting IDs, and new prefix consistently.
On a fresh checkout, first reproduce a hinted generation and its check, then pass
those local run IDs. Original raw run directories are Git-ignored. Existing
prefixes are refused, and GPU inference is not guaranteed bitwise reproducible.
