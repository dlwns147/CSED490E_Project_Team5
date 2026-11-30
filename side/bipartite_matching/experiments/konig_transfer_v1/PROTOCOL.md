# Konig-related lemma transfer with frozen inference policies

Registered 2026-11-30 (Asia/Seoul), before model generation on these tasks.

## Question and prospective selection

Transfer the current no-examples v2 workflow to three new-to-model-experiment
lemmas: submatching_projections, submatching_cover_bound and
expanded_left_cover_bound. Compare one-shot translation, structural-error
feedback and fresh no-feedback sampling under fixed model and output budgets.

See docs/KONIG_TRANSFER_TASK_SELECTION.md for statements, relevance and
prospective exclusions. These are related compositions of existing rules, not
three independent hard theorem families or a claim of pretraining-unseen data.
Their selection used mathematical relevance and pre-model backend feasibility,
never model outputs from this suite.

The existing frontend/backend was explicitly limited to two task identifiers.
Register new English statements, reference contracts, contexts/goals and exact
Lean declaration pins before inference. Preserve v2 syntax/schema/guide,
mathematical rules, rule-binding enumeration, search algorithm/limits,
per-rule Lean export, final checker and Basic definitions. This is a frozen
method applied through new task adapters, not a byte-identical entire program.
No prompt or rule tuning is allowed after model outcomes.

The two-sided expanded-cover candidate was excluded before inference because
the original 128-fact search budget was exhausted. The one-sided candidate fits
that budget. Record the support-based selection; do not hide the exclusion or
raise the limit to rescue it.

## Tasks and mathematical obligations

1. submatching_projections: hM says M is a matching in E; hNM says N is a subset
   of M. Prove both endpoint images of N have cardinality |N|.
2. submatching_cover_bound: hN says N is a matching in E; hMN says M is a subset
   of N; hC says (CL, CR) covers E. Prove |M| <= |CL| + |CR|.
3. expanded_left_cover_bound: hM says M is a matching in E; hC says (CL, CR)
   covers E; hL says CL is a subset of DL. Prove |M| <= |DL| + |CR|.

Exact tasks and allowed hypotheses are pinned in proofs/tasks.json and the
statement files. Human-input controls must pass the same search and complete
Lean gate before model generation. They are controls, not model successes.
Their search plans and reference proof bodies must not enter model prompts.

## Fixed design and settings

Three tasks x two modes x seeds 0, 1, 2 = eighteen initial cohorts.
Each cohort contributes three dependent policy evaluations (54 rows total),
sharing its original initial call. There are three mathematical tasks, not
54 independent problems.

Policies:
- one_shot: one original no-examples v2 translation.
- structural_repair: reuse that exact initial response; if structurally invalid,
  allow at most three new calls with the existing bounded actual-answer/error
  feedback. Keep the original seed on each repair.
- fresh_resample: reuse the same initial response; if structurally invalid,
  allow at most three new calls containing only the unchanged base prompt.
  Fresh seeds are 1000 + 10 * initial_seed + new_round (rounds 1..3).

Both continuation arms independently start from the original response, not from
each other's output. Stop at first structural validity even when semantic
faithfulness later fails. Already valid or terminal incomplete/failed initials
receive zero new calls. Reuse their unchanged verification results; do not
generate again or cherry-pick a different candidate. An incomplete/no-final
continuation or infrastructure failure ends that trajectory with incurred cost.

The policies exactly retain their earlier distinct seed conventions. Therefore
this compares complete policies, not a pure feedback-text causal ablation.
The independent tasks change the task input; no examples or new hints are added.

Use qwen3:4b-q4_K_M with the recorded model digest, Ollama 0.40.19, official raw
template, context 16384, temperature 0.6, top_p 0.95 and top_k 20.
Cheap output cap is 2048; thinking cap is 8192 including thinking.
Each model call has an 1800-second timeout. No training, grammar formatter,
Lean API guidance or additional model-selection call occurs.

Maximum unique inference: eighteen initial calls plus up to 108 continuation
calls = 126 calls and 645,120 output tokens. This is a worst-case allowance;
early stopping reduces actual usage. Report actual input/output separately.
Equal per-policy caps do not mean equal realized cost.

Freeze order: tasks in the order above; within each task, seeds 0/1/2; within
each seed, cheap then think; within each cohort, initial then repair then fresh.
No automatic retries or extra calls after the registered loop.

## Acceptance and isolation

Use the unchanged structural parser and unused_symbols_v2 policy (erase only
unused universal finite-set declarations). The new conservative task adapters
accept only exact registered mathematical contracts under typed alpha-renaming,
premise/conjunct order, sum commutation and comparison orientation. They are
offline reference-based faithfulness audits, not general semantic solvers.

Compile the actual audited model clauses into the search context and goal.
Never fill missing assumptions, substitute a reference statement/proof, or
feed canonical mismatch/semantic judgments to the model. Structural feedback
uses only the existing observable Python structural error.

Preserve the existing search limits: 5000 attempted bindings, 128 new facts,
20 rounds and 10 seconds. The new task registries select existing applicable
rules; no new inference rule or per-rule Lean code is introduced.
A success requires faithful model input, searched and checked certificate,
Lean elaboration, exact target type, independent kernel replay and permitted
axioms under Basic-only imports. A valid proof of a mistranslation is a failure.

## Accounting, reporting and predictions

For each task/policy/mode report accepted/3, input, output including thinking,
total tokens, all failed/capped calls, stop reason, structural validity,
faithfulness, search and Lean stages. Also report each policy/mode aggregated
over nine trajectories and all three tasks. Show per-task results so one
successful helper cannot conceal failure on another.

Cumulative policy cost includes its shared initial call once. Unique total
spending counts the eighteen initial calls once plus the newly incurred repair
and fresh calls. Do not sum all three policy totals without subtracting the
shared initial duplication. Reused initial verification is identified explicitly.

Unknown usage stays unknown with known partials. Preserve any interrupted run's
raw artifacts and reconcile their costs before reporting; never silently rerun
used IDs. Human controls and implementation/testing costs are separate.

Report mean output tokens and the project's descriptive utility:
100 * accepted_fraction - 0.5 * mean_output_tokens / 1000.
Prefer exact success, then compare all-attempt cost. Zero-success cheap output
is not an effective solver. Do not infer statistical generality from nine
decoding trajectories over only three related tasks.

Pre-run predictions:
- Thinking structural repair will accept at least three of nine trajectories.
- Thinking structural repair will accept more trajectories than fresh sampling.
- Cheap cumulative input+output cost will be below thinking cost for each policy.

These predictions do not affect stopping, ranking, budgets or acceptance.
Retain refuted predictions and all failures. No hidden new-task prompt examples,
reference assistance, posthoc rescoring or backend expansion is permitted.

## Validation, freeze and artifacts

Before inference, run the three human-input search/Lean controls, semantic
mutation controls, old-task regressions and runner cost/provenance controls.
Verify invariant sources and function bodies against the previous revision:
v2 grammar/schema/guide, model request/generation functions, repair/resampling
controllers, mathematical rule contracts, search/binding functions, per-rule
export and final Lean checker must remain unchanged.

Commit implementation, new task inputs, tests and this document; then freeze
source/input/control hashes, model identity, exact cohort/run IDs, seeds and
budget in protocol.json and commit that registration before model calls.

Run from side/bipartite_matching:

```bash
.venv/bin/python scripts/run_konig_transfer.py --protocol experiments/konig_transfer_v1/protocol.json
```

Raw prompts, responses, thinking, certificates and verifier reports remain in
ignored runs; tracked English results retain hashes, compact evidence and costs.
Existing IDs cannot be overwritten. Preserve historical experiment files and
sibling side files. Commit coherent results on codex/side-work; do not push.

## Interpretation boundary

This is prospective transfer within a capability-selected matching/cover
family. The tasks are new to the model experiment sequence, but the adapters
encode their reference contracts and the engine uses human-designed rules.
The experiment does not complete general Konig or establish broad optimality
of a prompting strategy. If these outcomes guide future changes, treat them as
development evidence and select fresh tasks before subsequent evaluation.
