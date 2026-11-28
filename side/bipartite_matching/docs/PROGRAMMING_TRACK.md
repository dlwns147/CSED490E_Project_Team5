> Supporting programming track. General theorem experiments start in the main README.

# Bipartite Matching Experiments

The intended scope is the complete proof-oriented workflow used by the parent side
project: formalization, construction/search, proof certificates, independent
checking, Lean verification, failure analysis, and cost-aware method improvement.
The current code-generation and grading tools are only the initial infrastructure.
Lean and the matching-certificate checker have not yet been implemented.
See [the experiment plan](EXPERIMENT_PLAN.md) for the stage-by-stage mapping.

Goal: obtain correct maximum bipartite matching programs from an LLM at low
generation and reasoning cost. This experiment belongs to the existing Team 5
project and is developed on the parent repository's `codex/side-work` branch.
The code and documents live under `side/bipartite_matching`; its Python
environment, model files, data, and run artifacts are kept within this directory.
There is no nested Git repository for the experiment.

The experiment cycle is: understand the problem, construct and validate input
graphs, generate a candidate program, run checks, grade the candidate, inspect
failures and costs, and design the next comparison. The initial environment
supports generation and grading. Automatic repair and domain-based online checks
are planned extensions, not implemented features.

## 1. Open the experiment

In a WSL Ubuntu terminal:

```bash
cd /home/maz2r/projects/CSED490E_Project_Team5/side/bipartite_matching
source .venv/bin/activate
code .
```

Select this directory's `.venv/bin/python` as the VS Code Python interpreter.

For a fresh checkout, bootstrap the data and grading environment before activating
the virtual environment:

```bash
python3 scripts/bootstrap.py
source .venv/bin/activate
```

To include the local model runtime and model download:

```bash
python3 scripts/bootstrap.py --with-model
```

Bootstrap downloads dependencies and prepares the environment; it is separate
from generating model answers or running a performance comparison.

## 2. What each file does

| Location | Purpose |
|---|---|
| `prompts/matching.txt` | Problem statement and the official public example supplied to the model |
| `data/public` | One official public example |
| `data/dev` | Forty small graphs for developing prompts and checks |
| `data/evaluation` | Forty-three official inputs reserved for final candidate grading |
| `data/manifest.json` | Input and answer hashes, provenance, generation seeds, and splits |
| `vendor/library-checker-problems` | Pinned official problem, generators, reference solution, and checker |
| `scripts/bootstrap.py` | Prepare a fresh data/grading environment; optionally install the local model |
| `scripts/local_model.py` | Start/stop the local model server, download a model, and generate code |
| `scripts/judge.py` | Compile and execute C++ in isolation, then grade using reference answers |
| `scripts/prepare_data.py` | Reproduce the data and cross-check small-graph optimum values |
| `scripts/doctor.py` | Inspect environment versions and data integrity |
| `configs/model.json` | Model, sampling settings, context size, generation caps, and prompt format |
| `configs/qwen3-official-chat-template.txt` | Audited official Qwen3 template used to define the raw one-turn rendering |
| `configs/environment.json`, `configs/model-lock.json` | Recorded environment versions and model identity |
| `examples/greedy_wrong.cpp` | A deliberately incorrect greedy solution that can return a nonmaximum matching |
| `runs` | Requests, complete responses, token/time metadata, candidate code, and grading reports |
| `docs/EXPERIMENT_PLAN.md` | Experimental sequence, comparisons, and evaluation rules |
| `docs/SETUP_VERIFICATION.md` | Setup checks, observed results, and limitations |

The recorded environment uses Python 3.12.3, g++ 13.3.0, and Ollama 0.40.19.
The configured model is the original hybrid Qwen3 4B, selected explicitly as
`qwen3:4b-q4_K_M` with `Q4_K_M` quantization, on an RTX 4070 SUPER.
The explicit variant tag avoids using a convenience alias that can resolve to
a different checkpoint; each run also records the actual model digest.
Python dependency versions are pinned in `requirements.txt`. Consult
`docs/SETUP_VERIFICATION.md` for the actual checks and observations; environment
setup does not establish a model-performance result.

## 3. Understand the problem

The input consists of `L` left vertices, `R` right vertices, and `M` edges
between the two sides. Select as many edges as possible, using each vertex at most
once. Output the matching size `K` and its `K` edges. Different maximum
matchings are all valid answers.

Start with a small development input:

```bash
cat data/dev/greedy_trap.in
cat data/dev/greedy_trap.out
```

Choosing edge `(0,0)` first can leave a greedy procedure with a matching of size
one. Choosing `(0,1)` and `(1,0)` gives size two. Successful execution and a
valid matching do not establish optimality.

- [Official problem](https://judge.yosupo.jp/problem/bipartitematching)
- [Official source repository](https://github.com/yosupo06/library-checker-problems)

## 4. Check the environment

```bash
python scripts/doctor.py
```

This checks versions and dataset hashes. It does not generate model answers or
run GPU inference. The data and grading tools can be used while the model server
is stopped.

## 5. Generate one program locally

```bash
python scripts/local_model.py generate --mode cheap --seed 0 --run-id user-cheap-s0
```

The command starts the managed server if needed. It sends the problem prompt and
a fixed system instruction to the local model; development/evaluation inputs and
their reference answers are not included. No API key is required.

Artifacts are saved in `runs/user-cheap-s0`. Existing run IDs are rejected rather
than overwritten. `candidate.cpp` is generated but not automatically executed.

The active configuration is `prompt_format: qwen3-official-raw-v1`. It renders
one system message and one user message using the official Qwen3 one-turn form,
then sends the complete prompt with `raw=true` so the Ollama server template is
bypassed:

| Mode | Output-token cap | Assistant generation prefix |
|---|---:|---|
| `cheap` | 2,048 | Official non-thinking form: an already closed, empty `<think>` block |
| `think` | 8,192 | Official thinking-enabled form: the assistant prefix is left open |

The active renderer does not append `/no_think` or `/think` instructions.
Both modes use a 16,384-token context, temperature 0.6, `top_p=0.95`, and
`top_k=20`. The full raw prompt and its hash, official-template hash, model
digest, server-template metadata, and requested mode are recorded per run.
Server-template metadata is retained for provenance even though that template is
bypassed. An absent API `thinking` field alone is not evidence that no reasoning
occurred; retain and inspect the complete response and actual token usage.

A response cut off by its output-token limit is recorded as a failure and does
not produce `candidate.cpp`. The raw response and cost metadata remain available.
Do not discard failed runs or report only successful generations.
`keep_alive=0` requests that the model be unloaded after generation.

## 6. Grade the generated code on development data

After generation succeeds:

```bash
python scripts/judge.py --source runs/user-cheap-s0/candidate.cpp --split dev --run-id user-cheap-s0-dev
```

Compilation uses C++17 with `-O2 -pipe -fsplit-stack`. Each input is executed in
a fresh bubblewrap sandbox without network access or host home/data directory
mounts. The parent grading process retains the reference answers and checks the
candidate's output.

Default execution limits per input are 5 CPU seconds, 10 wall-clock seconds,
1 GiB address space, 256 MiB stack, and 8 MiB output. Compilation has separate
limits. These are the local experiment's conditions; they are not identical to
the official online judge's hardware and environment.

The report is saved as `runs/user-cheap-s0-dev/report.json`. It distinguishes
`ACCEPTED`, `WRONG_ANSWER`, `TIME_LIMIT`, `RUNTIME_ERROR`,
`OUTPUT_LIMIT`, and `COMPILE_ERROR`. A grading command exits with code 1 when
the candidate fails; this does not by itself mean the grader is broken.

Use `--split evaluation` only after freezing the experimental settings.
If evaluation feedback guides a prompt or checker change, reclassify those inputs
as development data and obtain a fresh final evaluation set.

## 7. Compare a larger reasoning budget

```bash
python scripts/local_model.py generate --mode think --seed 0 --run-id user-think-s0
python scripts/judge.py --source runs/user-think-s0/candidate.cpp --split dev --run-id user-think-s0-dev
```

Use seed 0 first to understand the full generation-and-grading cycle. For a
formal comparison, freeze the settings and repeat with multiple seeds.
The next extension will compare repair triggered by public-example failures with
repair triggered by domain-based checks. Neither the automatic repair loop nor
a gold-free optimality checker is implemented yet.

Read candidate code, failure categories, and generation costs together.
A higher input pass rate does not necessarily mean a higher fraction of programs
that solve the entire task.

## 8. Manage the local server

```bash
python scripts/local_model.py status
python scripts/local_model.py stop
python scripts/local_model.py start
```

The server listens on `127.0.0.1:11435`. Model files are stored in this
experiment's `models` directory and the runtime in `tools/ollama`.
No system service or automatic startup entry is registered.

To download the initial model again if it is missing:

```bash
python scripts/local_model.py pull qwen3:4b-q4_K_M
```

## 9. Recheck the data and grading harness

```bash
python scripts/prepare_data.py
python tests/test_harness.py
```

`prepare_data.py` expects the official generated files to exist.
If those files are missing, first run:

```bash
python vendor/library-checker-problems/generate.py -p bipartitematching
```

The upstream revision is pinned in `configs/environment.json` and checked by
the preparation script. Development data consists of eight hand-designed
structures and 32 small random graphs with fixed seeds. Each optimum size must
agree between the official reference solution and an independent exhaustive
oracle. Data drift is detected by hashes; do not silently replace frozen
evaluation data.

## 10. Interpret results correctly

- The official checker reads the gold optimum size. It is a gold-aware grader,
  not a gold-free online check.
- Official evaluation inputs are public upstream. Their absence from model
  pretraining is not guaranteed.
- There are 84 graph inputs for one bipartite matching programming task, not
  84 independent LLM tasks.
- Count token cost per generation and repair call. Do not divide it by the
  number of test inputs to make generation appear cheaper.
- Passing a finite test suite is not a proof of correctness for every valid input.
- The virtual environment, generated data, models, tool binaries, and raw run
  artifacts are excluded from Git. Code and documents belong to the parent
  repository.
