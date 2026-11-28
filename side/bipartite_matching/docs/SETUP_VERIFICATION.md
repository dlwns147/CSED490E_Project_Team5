# Setup verification

This is an environment-validation record, not a comparative model benchmark.

## Scope and location

The lab is part of the existing repository at side/bipartite_matching.
The parent branch is codex/side-work. Existing sibling files in side were preserved.
The temporary standalone location was moved into this subdirectory; its empty nested
Git repository was removed and its virtual environment was recreated for the new path.

All project documentation in this lab is in English.

## Data and grading

- Source: https://github.com/yosupo06/library-checker-problems
- Pinned commit: 5994acc0f088a2fe84e8cc854a671053a9bfbaf6
- Public sample: 1; development inputs: 40; evaluation inputs: 43.
- All 84 inputs passed the official input validator.
- All 84 reference outputs passed the official output checker.
- All 40 development optimal values matched an independent exhaustive bitmask oracle.
- Repeated preparation produced the same manifest SHA-256:
  38111782a149ec5ccbd42f65866116189c6055eee6c0483649541a835af88b71.
- The reference program passed the isolated grader on development 40/40
  and evaluation 43/43.
- The intentionally wrong greedy program was rejected on 3 of 40 development
  inputs, including greedy_trap and augmenting_chain.
- Twelve infrastructure tests passed after relocation: alternative optima,
  malformed/suboptimal outputs, compilation failure, time/output limits, dataset
  hashes, filesystem/network isolation, and an output-symlink regression.

Reference reports:
- runs/setup-reference-dev/report.json
- runs/setup-reference-evaluation/report.json
- runs/setup-greedy-negative/report.json

The official checker reads the gold optimal size. It is a final grader, not a
label-free online verifier. Passing these inputs does not prove a program correct
for every possible graph.

## Local model setup

- GPU: NVIDIA GeForce RTX 4070 SUPER, 12 GiB.
- Runtime: Ollama 0.40.19, installed inside this lab.
- Final model: qwen3:4b-q4_K_M (original hybrid Qwen3 4B, Q4_K_M).
- Model digest:
  2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0.
- The model API advertises both false and true thinking controls.
- Context: 16,384; output budgets: cheap 2,048, think 8,192.
- Renderer: qwen3-official-raw-v1, the official single-system/single-user
  no-tool Qwen3 chat format. Cheap uses an empty closed thinking prefix.
- Sampling: temperature 0.6, top_p 0.95, top_k 20.
- The server listens only on 127.0.0.1:11435, with lab-local model storage,
  home and cache. No system startup service was installed.
- Requests use keep_alive=0 so the model is unloaded after generation.
- Model digests and the runtime/package hashes are checked against lock files.

A moving alias caused an installation issue: qwen3:4b pointed to the 2507
thinking-only model (digest 359d7dd4...), rather than the original hybrid checkpoint.
Three setup attempts with that model exhausted 2,048 tokens, including API-switch,
soft-switch, and official-prefix attempts. They are preserved under runs/setup-smoke-*.
The final configuration uses the exact original tag. This is a version-selection
correction; the failed setup attempts must not be pooled into a benchmark using
the final model.

Sources:
- https://ollama.com/library/qwen3/tags
- https://huggingface.co/Qwen/Qwen3-4B
- https://docs.ollama.com/api/generate

## First generation and grading connection

Run: setup-hybrid-cheap-s0
- Seed: 0.
- Input tokens: 426.
- Output tokens: 362.
- Ollama-reported duration: about 15.4 seconds, including loading.
- A C++ candidate was produced and retained without manual repair.
- Both public and development grading stopped at COMPILE_ERROR.
- The candidate used a vector of pairs as if it were an adjacency-list vector,
  and used a void DFS return value as a Boolean.
- This is an observed model-code failure, not a failure of the environment.
- No LLM candidate has been evaluated on the reserved evaluation split.

Artifacts:
- runs/setup-hybrid-cheap-s0/request.json
- runs/setup-hybrid-cheap-s0/response.json
- runs/setup-hybrid-cheap-s0/metadata.json
- runs/setup-hybrid-cheap-s0/candidate.cpp
- runs/setup-hybrid-cheap-s0-public/report.json
- runs/setup-hybrid-cheap-s0-dev/report.json

## Remaining experiment work

The setup can generate, compile, execute, and grade candidates while preserving
token/cost metadata. Automatic repair, a domain-informed online checker, and the
registered multi-seed cheap-versus-think comparison are not implemented or run yet.
The next instructional step is to inspect the first candidate and its compiler
feedback, then fix the experiment protocol before comparing methods.

## Sharing and reproduction

The English README provides bootstrap commands and the experiment walkthrough.
Python dependencies, upstream commit, model digest, runtime checksum, and package
hashes are recorded under requirements.txt and configs.
Data, models, vendor sources, binaries, virtual environments, and raw runs are
ignored by Git. The bootstrap script recreates them using the pinned sources.
Bootstrap was rerun successfully at the final location, including the model check.
