# Weak duality: bounded structural feedback without examples

Registered on 2026-11-30 (Asia/Seoul), before any new repair call.

## Question

Does returning the actual Python structural-check error to the local translator
recover faithful, Lean-verified weak_duality results from the frozen no-examples
v2 cohort, and at what cumulative inference cost?

This is a development continuation experiment. It compares a complete repair
policy with one-shot translation, not the isolated causal value of feedback
versus spending the same budget on fresh samples. A matched fresh-sampling
control is needed for that later claim.

## Frozen cohort and settings

Reuse all six actual initial responses from weak_duality_noexamples_v2. Do not
regenerate them. Evaluate all three seeds (0, 1, 2) in cheap and thinking modes.
The five STRUCTURE_REJECTED trajectories are eligible: cheap seeds 0, 1, 2 and
thinking seeds 0, 1. Thinking seed 2 is already STRUCTURE_VALID but unfaithful:
it receives zero new calls and its unchanged statement is rechecked downstream.

Preserve qwen3:4b-q4_K_M and the pinned digest, Ollama 0.40.19, raw official
template, v2 task/guide/schema, temperature 0.6, top_p 0.95, top_k 20, context
16384, mode and seed. Cheap output cap is 2048; thinking cap is 8192 including
thinking. Keep the same seed for each repair within a trajectory. No examples,
grammar formatter, mathematical/API hint, training or model selection is added.

Freeze order as seed 0 cheap/think, seed 1 cheap/think, seed 2 cheap/think.
At most three NEW repair calls per eligible trajectory: at most 15 new calls
and 67,584 new output tokens. Each call has an 1800-second timeout. Retain all
failures, capped responses and unknown usage. No extra recovery call is allowed.

## Feedback and stopping

The first repair receives the original base prompt plus the actual previous
final answer and its actual Python structural error. Subsequent repairs receive
the same base prompt plus only the latest failed answer/error pair. Keep the
existing make_feedback policy: answer excerpt at most 1400 UTF-8 bytes,
diagnostic excerpt at most 500, total feedback at most 2200, with explicit
truncation markers and full artifact hashes. Context is checked before calls.

Stop immediately at the first structurally valid candidate, even if the
subsequent independent faithfulness audit rejects it. Also stop on incomplete
generation, no final answer or infrastructure failure, retaining all incurred
cost. Never extract a hidden candidate from the thinking trace. Otherwise stop
after three new repairs.

Return only structural-check diagnostics. Never return canonical-reference
differences, faithfulness judgments, proof-search failures, Lean errors, human
corrections or a reference statement/proof. No answer is silently edited.

## Unchanged acceptance

Use unused_symbols_v2 prospectively, allowing removal only of unused universal
finite-set declarations. Preserve the structural checker, conservative
reference-based faithfulness audit, model-response binding, search rules/limits,
certificate checker, deterministic Lean exporter and final Basic-only audit.

A success requires a faithful attributable model statement, actual Python proof
search, and the full Lean check: elaboration, fresh kernel replay, exact target
type and allowed axioms. JSON validity alone is not mathematical success.
Only faithful statements enter search; do not replace failed translations with
the human reference. Reuse the previously verified human v2 backend control,
separately labelled and never counted as model success.

## Costs, outcomes and predictions

Primary reports: per-mode accepted/3; structural and faithful counts; search and
Lean outcomes; every per-seed call and failure; input, output and their sum.
Output includes thinking. Report two scopes:
1. Cumulative policy cost: each reused initial call once plus all its new repairs.
2. Incremental spending: only calls newly made in this experiment.

The six initial calls cost 6,936 input + 9,378 output = 16,314 tokens. Keep the
retained example arm separate: cheap 4,879 and thinking 10,796 total tokens,
both 0/3. Never count reused initial calls as newly paid or sum shared arms
as independent expenditure. Unknown usage remains unknown with known partials.

The broader project prioritizes output tokens. Also report mean output tokens
per trajectory and mean utility = 100 * accepted_fraction - 0.5 *
(mean_output_tokens / 1000), using cumulative output for the repair policy.
This is a descriptive project-aligned secondary score, not a replacement for
exact success counts and input/output reporting.

Falsifiable pre-run predictions:
- At least four of six final translations will be structurally valid.
- At least one of three thinking trajectories will pass the entire workflow.
- Cheap cumulative input+output cost will be lower than thinking cumulative cost.

These predictions do not change budgets, stopping or acceptance. Prefer higher
exact correctness; compare cost on successful ties. A zero-success tie is not
evidence of an effective solver.

## Validation and provenance

Before any new model call, validate every initial snapshot against its original
request, actual response, usage, model/runtime, current sources and recomputed
structural finding. Run focused mocked controls for bounds, stop-at-valid
behavior, semantic non-feedback, candidate binding, immutable inputs, cumulative
and incremental costs, unknown usage and protocol validation.

Commit implementation, tests and this document; then freeze code/input hashes,
the initial raw artifacts, comparison results, model identity and ordered IDs in
protocol.json and commit that preregistration before generation. Preserve every
new request, response, candidate, feedback excerpt and diagnostic in ignored
runs. Track compact results with hashes and English analysis.

Run from side/bipartite_matching:

```bash
.venv/bin/python scripts/run_statement_repair_comparison.py --protocol experiments/weak_duality_structure_repair_v1/protocol.json
```

Existing IDs cannot be overwritten. New repetitions require new registered IDs.
Commit coherent results on codex/side-work; do not push.

## Interpretation and next decision

This is one repeatedly studied theorem, one small local model and three decoding
seeds per mode, not three independent mathematical problems. It can diagnose
whether observable interface errors are cheaply recoverable. It cannot establish
general method superiority, solve general Konig, or demonstrate a novel theorem
prover. The canonical faithfulness audit and proof rules are human-engineered.

See PROJECT_ALIGNMENT_REVIEW.md in docs for the broader repository's criteria
and existing error-feedback/fresh-retry evidence. After this bounded diagnostic,
the next useful comparison is equally funded fresh sampling. Then freeze the
frontend and evaluate independently selected held-out theorem families with fair
direct/API baselines and task-level uncertainty, instead of indefinitely tuning
weak_duality prompt variants.
