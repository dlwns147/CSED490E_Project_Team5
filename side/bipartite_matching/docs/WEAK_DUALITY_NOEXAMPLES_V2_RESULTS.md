# Weak duality v2: no-examples control

Completed 2026-11-29 (Asia/Seoul). No training or fine-tuning.

## Result

Removing the example appendix did not improve complete success: **0/3 in cheap
mode and 0/3 in thinking mode**, matching the prior example-assisted failures.
Structure acceptance fell from **5/6 with examples to 1/6 without examples**.

The six new calls used **6,936 input + 9,378 output = 16,314 tokens**.
The retained six example calls used 15,675 tokens. Removing the appendix saved
1,944 input tokens but added 2,583 output tokens, for **639 more total tokens
(+4.1%)**. Lower prompt cost did not imply lower complete inference cost.

There is no successful solver winner in this comparison. Cheap no-examples
cost less than cheap examples, but both solved nothing. Thinking no-examples
cost more and also solved nothing.

## What changed and what stayed fixed

The [registered design](../experiments/weak_duality_noexamples_v2/PROTOCOL.md)
removed exactly one assistance block: EXAMPLES_HEADER plus the complete
[statement_examples_v1.txt](../prompts/statement_examples_v1.txt) contents.
The removed block is 1,261 UTF-8 bytes, comprising the 1,166-byte file and its
header. It contains two worked examples, accompanying language reminders and
explanatory lines. This ablation does not separate those components individually.
The stored example file itself was not modified.

All six actual saved requests matched their prior example-assisted counterparts
after exactly that deletion. Every other field was identical: English task,
v2 guide/schema, system instruction, raw template, model, seed, mode, sampling
options, context, output cap and runtime request settings.

Both conditions used local qwen3:4b-q4_K_M with the same pinned digest and managed
Ollama 0.40.19, temperature 0.6, top_p 0.95, top_k 20 and context 16384. Seeds were
0, 1 and 2. Cheap mode allowed 2048 output tokens without thinking; thinking
allowed 8192 including thinking. No formatter, repair, retry, fallback,
adaptive prompt change or extra selection call occurred. All six new calls
returned complete final outputs within the budget.

The v2 language, prospective unused_symbols_v2 audit policy, source code,
search limits, task declaration, Basic definitions and final Lean gate remained
unchanged. The prior examples cohort was retained rather than regenerated.
The [machine registration](../experiments/weak_duality_noexamples_v2/protocol.json)
freezes sources, order, settings and expected request hashes.

## Step-by-step execution

1. **Verify the isolated prompt change.** Five focused CPU controls passed.
The six reconstructed requests matched the previous requests minus the appendix.
The same equality was checked again against actual saved requests after execution.
No production code changed, so the prior backend controls remained applicable.
2. **Generate a translation.** The real local model translated the same English
weak-duality statement into v2 JSON, now with no examples. Metadata explicitly
records examples absent; no example snapshot exists in the new run directories.
3. **Check the language structure.** Five outputs failed the schema/typed-language
guard. These failures stop before a registered faithfulness verdict.
4. **Check the mathematical statement.** The one structurally valid output
described M as a matching in itself, rather than a matching in E. This drops the
essential M subset E assumption. It failed faithfulness; normalization removed
no symbols.
5. **Search and verify only faithful inputs.** None reached Python proof search
or Lean. The backend was not given a substitute reference statement. The
previous human v2 control that found a 17-node proof and passed Lean remains a
separate infrastructure result, not a model success in this comparison.
6. **Count every attempt.** Every input/output token, including thinking and
all failures, is included. Original and new costs are distinguished rather than
counting the retained cohort as newly executed.

## Complete cost comparison

Each row aggregates three seeds and three model calls. Output includes thinking.

| Example appendix | Mode | Accepted | Input | Output | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| Present, retained | cheap | 0/3 | 4,446 | 433 | 4,879 |
| Removed, new | cheap | 0/3 | 3,474 | 623 | 4,097 |
| Present, retained | think | 0/3 | 4,434 | 6,362 | 10,796 |
| Removed, new | think | 0/3 | 3,462 | 8,755 | 12,217 |

Cheap removal reduced total cost by **782 tokens (16.0%)**. Thinking removal
increased it by **1,421 tokens (13.2%)**. Each new call used exactly 324 fewer
input tokens than its paired counterpart, but output changes varied.

Newly incurred spending is **six calls and 16,314 tokens**. The retained
cohort's 15,675 tokens were paid previously. The combined twelve-trajectory
comparison represents **31,989 tokens**, not new spending. Cost per accepted
trajectory is undefined because neither cohort has a success.

## Paired seeds

Deltas below are no-examples minus examples. Every row failed in both conditions.

| Mode | Seed | With examples total | Without examples total | Input delta | Output delta | Total delta |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| cheap | 0 | 1,656 | 1,373 | -324 | +41 | -283 |
| cheap | 1 | 1,590 | 1,362 | -324 | +96 | -228 |
| cheap | 2 | 1,633 | 1,362 | -324 | +53 | -271 |
| think | 0 | 3,579 | 2,993 | -324 | -262 | -586 |
| think | 1 | 3,876 | 4,572 | -324 | +1,020 | +696 |
| think | 2 | 3,341 | 4,652 | -324 | +1,635 | +1,311 |

## Failure analysis

| Stage reached | With examples | Without examples |
| --- | ---: | ---: |
| Completed model response | 6/6 | 6/6 |
| Passed structure | 5/6 | 1/6 |
| Faithfulness evaluated | 5/6 | 1/6 |
| Faithful to the original task | 0/6 | 0/6 |
| Reached proof search | 0/6 | 0/6 |
| Reached Lean | 0/6 | 0/6 |
| End-to-end accepted | 0/6 | 0/6 |

The three new cheap candidates use an invalid singleton goal.all list: v2
conjunctions require two to four comparisons, while a single inequality belongs
directly in the goal. Inspection also finds substantive or additional encoding
errors, including self-matching, reversed inequalities and malformed bare-set
cardinality terms. Their failures are not just equivalent singleton-conjunction
representations. Seeds 1 and 2 produced identical final candidates.

Thinking seed 0 omits the mandatory matching field of the matching predicate.

Thinking seed 1 is a narrower interface failure. Its objects, matching/cover
assumptions and intended inequality align with the task on inspection, but the
goal uses an assumption-style predicate: card_le instead of the required goal
key relation: le. It is appropriate to call this correct-looking mathematical
content with a schema-key error. The registered guard rejected it before
faithfulness or proof search; it is not a verified solution. No repair or
counterfactual rescore was performed.

Thinking seed 2 is the only structurally valid output. Its matching premise
uses M as both graph and matching, dropping M subset E. The cover still refers
to E, so faithfulness correctly rejects it. There were no unused declarations
to erase. For the other five candidates, normalization was never reached.

## Interpretation and predictions

The registered expectation of at least one accepted thinking trajectory was
not met. Predictions of lower input cost in both modes and lower cheap than
thinking total cost were met, without producing a correct answer.

The observed comparison supports two limited conclusions: removing the whole
appendix did not fix weak-duality translation in these trials, and the appendix
was associated with better structural adherence here. It does not show that
examples universally help or harm, that v2 is inherently unsuitable, or that
the library/backend is broken. These are three seeds per mode on one known
development theorem, with a control chosen after earlier failures.

This comparison controls the prompt difference more closely than the earlier
v1-to-v2 comparison. It still reuses historical controls and does not promise
bitwise repeatability from matching seeds under different prompts. Older
successful v1 thinking translations remain descriptive historical context,
not a matched causal test of language versions.

A useful next bounded condition would target structural adherence, for example
feedback using only the actual structural guard error or a separately charged
constrained-formatting call. Its success must still require independent
faithfulness and Lean; fixing a key name cannot rescue a mathematically wrong
statement. Such a condition needs a new frozen protocol and all its additional
calls counted. No such followup is included in this experiment.

## What Lean API guidance means

The prior API-hint arm assisted the model with **using existing Lean/Mathlib
declarations**: which library lemma expresses a mathematical step, which
arguments are explicit or implicit, what hypotheses must be provided, and how
Lean 4 syntax and nested conjunction projections work.

For example, the validated generic invocation
Finset.card_le_card_of_injOn f hm hi requires a map f, evidence hm that its
images lie in the target finite set, and restricted injectivity evidence hi.
The hint showed how to invoke this existing lemma; it did not provide the
assembled weak-duality proof.

The arm also retained the mathematical partition outline and selected useful
library lemmas. It therefore provided more assistance than syntax-only advice.
This no-examples control concerns statement translation; it made no new
API-hinted direct-proof calls. See the
[previous guidance report](WEAK_DUALITY_GUIDANCE_RESULTS.md).

## Timing and artifacts

New generation wall time summed to 91.914 seconds. The registered execution
loop took 91.978 seconds, excluding initial server setup. No search or Lean
verification was run for the new model candidates because the frontend
rejected them. Human engineering effort and CPU checks are not inference
tokens and are separate from these measurements.

[results.json](../experiments/weak_duality_noexamples_v2/results.json) records
every new outcome, paired costs, actual request hashes, stage counts, failure
analysis and prediction outcomes. Full raw artifacts remain in ignored runs
directories with the wd-noexamples-v2 prefix. The ledger is
runs/comparisons/weak-duality-noexamples-v2/ledger.json.

Preparation commit: d7fffc8. Preregistration commit: 2942315.
Existing IDs are never overwritten. Later intentional repetitions require
fresh registered IDs and their own costs. All documentation is English.
