# Weak duality v2: no-examples control

Registered on 2026-11-29 (Asia/Seoul), before any new model call.

## Question and isolated change

Measure whether removing the fixed example appendix changes exact task success
and all-attempt inference cost for weak_duality under the same v2 language,
model, seeds and budgets as the previous example-assisted experiment.

Use the existing translate route with examples_file=None. Remove exactly
EXAMPLES_HEADER plus the complete unchanged statement_examples_v1.txt content.
That file includes two worked English-to-JSON examples and their accompanying
language reminders and explanatory lines. This comparison isolates removal
of the entire example appendix, not the separate effects of examples and
reminders. Do not delete or edit the stored example file.

Everything else in the actual model request stays identical: English task,
system instructions, v2 language guide, compact JSON schema, raw template,
model name, seed, mode, sampling options, context and output limit. Verify this
against all six actual saved requests from weak_duality_guidance_v1, before
generation and again using the new saved requests.

## Design and fixed settings

Run six new trajectories: cheap and think modes, each with seeds 0, 1 and 2.
Use qwen3:4b-q4_K_M with its existing model-lock digest and managed Ollama 0.40.19.
Preserve temperature 0.6, top_p 0.95, top_k 20, context 16384 and the official
raw prompt template. Cheap mode disables thinking and permits 2048 output tokens;
thinking mode permits 8192 including thinking. The maximum is six model calls
and 30,720 output tokens; timeout is 1800 seconds per call.

Freeze the order as seed 0 cheap/think, seed 1 cheap/think, seed 2 cheap/think.
No grammar formatter, structural repair, retry, adaptive guidance, reference
fallback or extra selection call is included. Complete all six regardless of
early outcomes. Preserve failures and budget exhaustion without modification.
No training or fine-tuning occurs.

The prior six example trajectories are the matched comparison cohort. They
are retained, not regenerated. Both modes previously achieved 0/3; their total
costs were 4,879 cheap and 10,796 thinking. Original costs are shown for comparison
but are not newly incurred or added twice.

## Acceptance and unchanged backend

Preserve the prospective unused_symbols_v2 policy. It can erase only unused
universal Finset declarations, never hypotheses or goals. Structural checks
and the existing conservative canonical faithfulness audit precede proof search.
Persist faithfulness before seeing a proof outcome. Do not send reference
mismatch information or the reference statement/proof to the model.

Only the actual attributable, faithful model statement can be compiled into
the existing weak-duality search context and goal. The unchanged Python engine
finds a certificate; its rule checker and deterministic exporter feed the same
Basic-only Lean gate. Final acceptance requires parsing, elaboration, fresh
kernel replay, exact target type and permitted axioms. Structural validity or
a proof of a mistranslation is insufficient.

Keep all production sources, task inputs, runtime configuration, search budgets
and checker files byte-identical to the previous registered experiment.
No new human reference-control success is counted as a model success. The
previous v2 human backend control already passed; focused no-examples CPU
controls and request-equality checks are sufficient preflight for this
prompt-only ablation.

## Predictions and reporting

Before generation, predict:
- No-examples thinking will yield at least one complete accepted trajectory.
- Total input tokens will be lower in both modes than with the example appendix.
- Cheap mode will use fewer total input+output tokens than thinking mode.

These are falsifiable expectations, not stopping rules or a predetermined winner.
Do not require a cheap-mode success to complete the experiment.

Report per-mode accepted/3, input/output/total tokens over all attempts, and
paired per-seed outcomes and token deltas. Include every failure, all thinking,
any incomplete generation, and any unknown usage as unknown rather than zero.
Also report structural validity, faithfulness, normalization effects, symbolic
search and Lean stages, failure causes and measured times.

Prefer higher exact success counts, comparing all-attempt cost on ties that
include actual success. If both conditions solve nothing, lower token cost is
only cheaper failure, not an effective solver. Keep newly paid six-call totals
separate from the twelve-trajectory comparison accounting.

## Interpretation

The previous arm and new control use the same task, seed settings and complete
workflow; only the example appendix differs in the model request. This is a
paired-seed development ablation using retained controls. A seed does not make
different prompts share an identical output trajectory, and repeated local
runtime execution is not a promise of bitwise determinism.

One theorem and three seeds per mode cannot establish broad superiority.
The control was selected after prior failures, so this is not held-out evaluation.
If outcomes improve, they support an observed appendix-removal effect in this
setting, not a general claim that examples are harmful. If not, the current
evidence does not support removing examples as a sufficient remedy.

Earlier v1 weak-duality results remain descriptive context because their
language/schema and sampling cohort differ. Lean API guidance is a separate
direct-proof workflow; no API-hinted call is newly run in this control.
The general Konig theorem remains pending.

## Provenance, storage and reproduction

Commit verified control tests and this design, then freeze hashes, source
revision, runtime identity, exact six ordered trial IDs and historical artifacts
in protocol.json before generation. Save every prompt, request, response,
thinking field, candidate and verification report. Raw runs remain ignored;
tracked results retain hashes, costs, diagnostics and compact evidence.

Use the existing scripts/run_method_comparison.py with
experiments/weak_duality_noexamples_v2/protocol.json from the lab virtual
environment. Existing run IDs cannot be overwritten; future repeats need new
registered IDs and separate cost accounting. Write documentation in English,
commit on codex/side-work, preserve sibling files and do not push.
