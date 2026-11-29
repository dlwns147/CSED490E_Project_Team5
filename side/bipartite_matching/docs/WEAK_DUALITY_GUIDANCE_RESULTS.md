# Weak duality: fixed-example transfer and Lean API guidance

Completed 2026-11-29 (Asia/Seoul). No model training or fine-tuning.

## Result

**All twelve new trajectories failed the registered end-to-end criterion.**
The exact translation examples that succeeded on matching_projections did not
produce a faithful, accepted weak_duality translation in these trials. New
task-specific API guidance also produced no accepted direct Lean proof.

The twelve calls used **18,768 input + 29,491 output = 48,259 total tokens**.
All usage is known. This includes failed outputs, two exhausted thinking budgets,
and all prompt guidance. Lower token expenditure among failed conditions is not
evidence of a useful solver or a correctness/cost winner.

These are development results on an already-studied theorem. Existing successful
weak-duality proofs and earlier model-translation results remain valid; this
experiment evaluates different assistance and language conditions.

## What was held fixed

The [translation examples](../prompts/statement_examples_v1.txt) were reused
byte-for-byte: 1,166 bytes, SHA-256
541c2d35d05460051ff6a4893700fab51b8742ecc752ac10319c1ddb3ffae2c5.
The v2 guide/schema, appendix wording, model configuration and budgets were
unchanged from the matching-projections example arm. All six actual saved model
requests differ from their same-mode, same-seed predecessors only in the English
task text. This was checked before generation and again on actual run artifacts.

The [weak-duality API hint](../prompts/weak_duality_api_hint_v1.txt) is a new
task-specific condition. Its 3,144 bytes retain the historical 885-byte partition
outline and add generic filter, injection/cardinality, propositional and sum APIs.
It supplies selected useful lemmas and a mathematical strategy, which is material
human assistance. It does not contain an assembled target proof or reference
proof. See [validation](WEAK_API_HINT_VALIDATION.md).

Both routes use qwen3:4b-q4_K_M with the same pinned digest, Ollama 0.40.19,
temperature 0.6, top_p 0.95, top_k 20, context 16384, and seeds 0, 1, 2.
Cheap/think output caps are 2048/8192. There were no formatter calls, repairs,
fallbacks, adaptive prompt changes, retries or candidate substitutions.

The [protocol](../experiments/weak_duality_guidance_v1/PROTOCOL.md) and
[machine registration](../experiments/weak_duality_guidance_v1/protocol.json)
were committed before model generation. Production generators, statement
language, normalization, proof search, plan checker/exporter, Basic definitions
and final Lean checker were unchanged.

## The stages and what happened

1. **State the theorem.** For a matching M contained in graph E and a cover
(CL, CR) of that same graph, prove |M| <= |CL| + |CR|. The containment and the
shared graph are essential assumptions.
2. **Generate with the local model.** The API arm requests a Lean proof body.
The examples arm requests a v2 JSON description of objects, assumptions and
conclusion. These are separate responsibilities; the translator does not write
the proof steps.
3. **Validate model statements.** Five of six translation outputs passed
structural validation, but all five failed the independent faithfulness audit.
The sixth omitted a mandatory field and failed structure. None reached proof
search. The prospectively fixed unused_symbols_v2 policy only removed unused L
and R declarations in cheap seeds 0 and 1; logical clauses stayed unchanged.
Their substantive mathematical errors remained. No failure here was caused
solely by unused declarations or an unsupported equivalent formulation.
4. **Search and export when the input is faithful.** The existing Python backend
can split matching edges by membership of their left endpoint in CL, bound each
part through its injective endpoint map, and add the bounds. A separately labelled
human v2 control found a 17-node proof in 550 rule attempts over seven rounds and
passed Lean. It made zero model calls and is not a model success. No new model
candidate reached this stage.
5. **Check generated Lean.** Four direct model outputs were complete candidates:
three failed parsing and one failed elaboration. Two thinking calls exhausted
8192 output tokens without a final proof. None reached successful kernel audit.
The final checker still requires the exact frozen declaration, full-term parsing,
Basic-only compilation, fresh kernel replay and allowed axioms.
6. **Account for the complete attempt.** All twelve registered calls were
completed and retained. Failed candidates were neither corrected nor retried.
Historical and human-control costs are separate from the new inference total.

Preflight validation comprised six focused CPU transfer tests, three API controls
including compilation of all seven exact generic Lean snippets, and the human
v2 search/Lean control. Context checks passed without increasing output budgets
or truncating guidance. The previously passing regression suite was not rerun
because production code did not change.

## Primary same-task comparison

Each row is three seeds and three actual model calls. Output includes thinking.
Success means the full registered workflow, not merely a valid JSON object.

| Workflow | Mode | Accepted | Input | Output | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| Mathematical + Lean API hint | cheap | 0/3 | 4,950 | 856 | 5,806 |
| Mathematical + Lean API hint | think | 0/3 | 4,938 | 21,840 | 26,778 |
| Frozen examples + translation/search | cheap | 0/3 | 4,446 | 433 | 4,879 |
| Frozen examples + translation/search | think | 0/3 | 4,434 | 6,362 | 10,796 |
| **All new calls** | both | **0/12** | **18,768** | **29,491** | **48,259** |

No cost-per-success value is defined because no new trajectory succeeded.
Examples cost less than API guidance in both modes, but that is a comparison of
failed attempts, not a method win.

## Per-seed evidence and failure mechanisms

| Workflow | Mode | Seed 0: status / total tokens | Seed 1 | Seed 2 |
| --- | --- | --- | --- | --- |
| API hint | cheap | Parse rejected / 1,925 | Elaboration failed / 1,895 | Parse rejected / 1,986 |
| API hint | think | Parse rejected / 7,102 | Output cap / 9,838 | Output cap / 9,838 |
| Examples | cheap | Unfaithful / 1,656 | Unfaithful / 1,590 | Unfaithful / 1,633 |
| Examples | think | Unfaithful / 3,579 | Structure rejected / 3,876 | Unfaithful / 3,341 |

Direct-proof diagnostics:

- Cheap seed 0 uses Lean 3 begin/end and comma-style tactics; cheap seed 2 uses
Lean 3 cases syntax. Thinking seed 0 uses old lambda syntax. These are observed
parser failures; possible later proof defects are not counted as elaborator
outcomes because elaboration did not run.
- Cheap seed 1 parses but applies the partition equality in the wrong direction
and supplies propositions/sets where the API requires membership and injectivity
proofs. Elaboration rejects it.
- Thinking seeds 1 and 2 each spend all 8192 output tokens with no final proof.
Their full input and output costs remain in the table.

Translation diagnostics:

- Cheap seed 0 swaps the graph and matching-set roles and asks for an incorrect
bound on cover size by edge-set size.
- Cheap seed 1 describes a matching in itself and also changes the requested
inequality.
- Cheap seed 2 describes a matching in itself and replaces the target with the
tautology |CL| + |CR| <= |CL| + |CR|.
- Thinking seed 0 gets the goal right but says M is a matching in M, not in E.
This drops the required M subset E premise.
- Thinking seed 1 omits the required matching field in its matching predicate.
- Thinking seed 2 omits the matching assumption entirely. The generic audit
message mentions the required exact premise set; inspection confirms omission,
not an additional-premise error.

For example, the thinking-seed-0 mistranslation is substantively false: take
E empty, M a singleton edge, and both cover sets empty. M is a matching in itself
and the empty cover covers E, but its proposed inequality is 1 <= 0. This is an
explanation of that wrong statement, not a counterexample to weak duality.
The original theorem excludes this case through M subset E. A proof of the
cheap-seed-2 tautology would similarly fail to answer the original question.

## Comparison with earlier evidence

The exact examples previously performed as follows:

| Example-assisted task | Cheap: accepted / three-run tokens | Think: accepted / three-run tokens |
| --- | ---: | ---: |
| matching_projections | 3/3 / 4,873 | 3/3 / 11,186 |
| weak_duality, this experiment | 0/3 / 4,879 | 0/3 / 10,796 |

The prompt examples and runtime were the same, while the theorem changed.
Similar token cost did not produce similar accuracy. The previous success did not transfer to the second theorem in these trials. It does not establish why the transfer failed
or that the examples are harmful in general.

Earlier weak_duality runs used one seed per condition:

| Historical condition | Cheap: accepted / tokens | Think: accepted / tokens |
| --- | ---: | ---: |
| Direct Lean | 0/1 / 1,058 | 0/1 / 8,921 |
| Mathematical partition hint | 0/1 / 1,283 | 0/1 / 8,308 |
| Free v1 translation | 0/1 / 1,440 | 1/1 / 3,967 |
| Grammar v1 translation | 0/1 / 3,083 | 1/1 / 5,532 |

These are descriptive historical results, not matched three-seed controls.
The old translation language/schema and audit policy also differ. On seed 0,
old free v1 thinking passed with 3,967 tokens, whereas new v2 examples thinking
failed with 3,579. The lower cost did not preserve correctness. This comparison
cannot isolate the effect of examples from the v1-to-v2 change.

## Predictions, timings and next diagnostic

All three registered accuracy predictions failed: examples cheap at least 2/3,
examples thinking at least 2/3, and API thinking at least 1/3. The prediction
that cheap examples would cost less than thinking examples was met, without
yielding a correct answer.

New generation wall time summed to 289.773 seconds. Direct candidate verification
summed to 6.996 seconds. The registered execution loop took 296.860 seconds,
excluding initial runtime setup. Model translations consumed no proof-search or
Lean time because the frontend rejected them. The separately measured human
control's Lean verification took 3.653 seconds and is excluded from the new
model-run timings. Human guidance design and engineering effort are not model
inference tokens and are disclosed separately.

The next useful diagnostic is a separately registered weak-duality **v2
no-examples** arm with the same seeds, runtime and audit policy. That would
separate the unchanged-example contribution from the language change. Only
after that comparison should a new representation guide, predicate examples or
bounded structural-feedback condition be proposed and frozen. The present
examples remain unchanged, and no such followup calls are included here.

Both theorems already informed development; this is not held-out generalization.
No broad method winner follows from three seeds on one theorem. General Konig
remains pending.

## Artifacts

[results.json](../experiments/weak_duality_guidance_v1/results.json) contains
per-trial statuses, costs, failure summaries, source/artifact hashes, actual
request-transfer checks, historical comparisons and prediction outcomes.
Raw prompts, requests, responses, thinking, candidates and reports remain in
ignored runs directories using the wd-guidance-v1 prefix. The completed ledger
is runs/comparisons/weak-duality-guidance-v1/ledger.json.

Preparation commit: 139876a. Preregistration commit: c3b9c15.
The runner rejects existing run IDs and checks all frozen source hashes.
An intentional future repeat requires new registered IDs and separate costs.
