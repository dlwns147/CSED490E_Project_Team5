# Initial Bipartite Matching Experiment Plan

## Goal and current stage

The goal is to obtain correct maximum bipartite matching programs from an LLM at
low generation and reasoning cost, following the parent project's overall goal.
This experiment is maintained in `side/bipartite_matching` on the parent
repository's `codex/side-work` branch. It is not a separate repository.

The current stage prepares data, grading, and local inference for an end-to-end
experiment cycle: define the task, validate graph instances and reference
answers, generate programs, apply checks, grade results, analyze errors and
costs, and choose the next method to test. Runs named `setup-*` are environment
checks and must be kept separate from preregistered performance comparisons.
See `SETUP_VERIFICATION.md` for setup observations.

## Fixed problem

Use Library Checker's [Matching on Bipartite Graph](https://judge.yosupo.jp/problem/bipartitematching).
Given `L` left vertices, `R` right vertices, and `M` distinct edges, output
a maximum-cardinality matching and its actual edges.

The official bounds are `1 <= L,R <= 100000` and `1 <= M <= 200000`.
All maximum matchings are accepted. Empty-edge graphs or duplicate edges, if
introduced later, must be identified as extensions outside the official input
specification.

## Data roles

| Split | Count | Permitted use |
|---|---:|---|
| `public` | 1 | Official example; may be included in the model prompt |
| `dev` | 40 | Prompt/checker development and permitted repair feedback |
| `evaluation` | 43 | Final candidate grading after settings are frozen |

The development split contains eight hand-designed cases and 32 small random
graphs with fixed seeds. Their optimum sizes were cross-checked using the
official Dinic-based reference solver and an independent exhaustive oracle.

Reference answers reside at `data/<split>/*.out`, but are not mounted into the
candidate execution sandbox. Paths, provenance, seeds, and SHA-256 hashes are
frozen in `data/manifest.json`.

Evaluation inputs are generated from publicly available official sources.
"Held out" means reserved from development in this workflow; it does not imply
that the model could not have seen them during pretraining.

All 84 graphs are input instances for one programming problem. They are not
84 independent natural-language tasks.

## Reproducible local model configuration

The initial configuration selects the original hybrid Qwen3 4B explicitly as
`qwen3:4b-q4_K_M` with `Q4_K_M` quantization. Use this exact variant tag
and freeze its actual digest; a convenience alias can refer to a different
checkpoint.
Freeze the model digest, engine version, prompt files and hashes, output language,
sampling parameters, execution limits, dataset manifest, and generation seeds
before a decisive comparison.

The active format, `qwen3-official-raw-v1`, bypasses the Ollama server template.
It renders exactly one system message and one user message according to the
official Qwen3 one-turn form:

- `cheap`: append the official closed-empty-`<think>` prefix; output cap 2,048.
- `think`: leave the assistant generation prefix open; output cap 8,192.

The active configuration uses no soft `/no_think` or `/think` suffix.
Both modes use context size 16,384, temperature 0.6, `top_p=0.95`, and
`top_k=20`. Save the complete raw request and response, official-template and
rendered-prompt hashes, and actual token counts. Server-template capability
metadata remains provenance, not the active prompt renderer.

These are initial experimental settings, not an established optimal policy.
A missing API thinking field does not establish absence of reasoning.
A response truncated at its token cap remains a failed attempt with incurred
cost. Do not rescue or silently replace failed generations.

For a fresh environment, use `python3 scripts/bootstrap.py`; add
`--with-model` to install the local model runtime and download the configured
model. Bootstrap does not itself constitute a performance experiment.

## Experimental sequence

1. Read the fixed problem specification and examine the small greedy-trap input.
   Establish the distinction between valid output and maximum-cardinality output.
2. Confirm that input validation, reference answers, alternative optimum outputs,
   and the isolated grading harness work. Keep these setup checks separate from
   model results.
3. Finalize the prompt and mode settings using development data. Inspect raw
   generations and categorize specification, algorithmic, boundary-case, output,
   and performance failures.
4. With the same model, quantization, and language, generate programs using at
   least seeds 0, 1, and 2. Compare A: one `cheap` generation with B: one
   `think` generation.
5. Implement C: repair after public-example failure, and D: repair after a
   domain-based check fails. Reuse the same initial cheap candidates for C and D
   and match their allowed repair budgets. These methods are planned, not
   currently implemented.
6. Before a decisive run, freeze the comparison methods, allowed feedback, repair
   count, metrics, stopping/decision rules, and hypotheses in the experiment
   record. Changes after observing outcomes require a new clearly identified run.
7. Grade on `evaluation` only after settings are frozen. If its results guide
   a method change, obtain a fresh final set and reclassify the consumed inputs.
8. Analyze both successes and failures, including when a check misses an error
   and when additional reasoning fails to repair it. Use that evidence to select
   the next matching experiment.

## Measurements

- Report whether each generated program passes the entire selected evaluation
  suite, separately from its fraction of individual graph inputs passed.
- Record input/output token counts, additional calls, model inference time, and
  program/checker execution time. Include all reasoning output and failed calls.
- Record compilation failures, time limits, runtime errors, malformed output,
  and generation-token-limit failures explicitly.
- For an online check, report the fraction of accepted candidates that fail final
  grading and the fraction of correct candidates it rejects. Define the
  denominators and correctness criterion in the run record.
- Do not treat seeds or graph inputs from one task as independent programming
  problems. Broader claims require additional independent task specifications or
  a clearly limited claim about this one task.
- A finite passing suite is evidence on those cases, not a proof for all inputs.

The target comparison is higher correctness at comparable cost, or comparable
correctness at lower cost. Report the measured accuracy-cost tradeoff rather than
presuming that selective repair will improve it.

## Implemented and planned components

Implemented: pinned source acquisition, reproducible graph preparation,
reference-answer checks, local code generation, isolated compilation/execution,
gold-aware grading, and run artifact recording.

Planned: a domain-based online checker, automatic repair, and the C/D comparison.
The current `judge.py` uses gold answers and must not be presented as a gold-free
online optimality check. The initial small model provides a starting point for
the experimental procedure; setup alone supports no comparative model claim.
