# Bipartite matching experiments

This subproject lives in CSED490E_Project_Team5/side/bipartite_matching.
The user wants to work through the complete experiment and verification cycle
using a computational-geometry/combinatorial-optimization problem, starting with
Kőnig theorem and related general matching lemmas. Preserve existing sibling files in side.
Use the parent repository and its current codex/side-work branch; do not create a nested repository.

Goal: reproduce the full side proof workflow on new domain problems at low total cost, including formalization, construction/search, certificates, independent checking, Lean, failure analysis, and method improvement. Code generation plus tests is supporting infrastructure, not the entire scope.
Primary experiments MUST include real local-model output consumed by the solver. Replicate the existing side statement-translation -> guarded symbolic search -> certificate -> Lean workflow; read docs/MODEL_REQUIRED_WORKFLOW.md before choosing the next experiment. CPU-only search is a control/backend, not the primary deliverable. Never replace a failed model output with the reference and count it as model success.
Explain meaningful steps to the user in Korean. Write ALL persisted documentation
in English, including future READMEs, plans, reports, and experiment notes.

- Read README.md and docs/EXPERIMENT_PLAN.md before experiment changes.
- Freeze source revisions, exact model tags/digests, prompts, seeds, and dataset hashes.
- data/public and data/dev support development. data/evaluation is final grading only.
- Public upstream data is not guaranteed unseen in model pretraining.
- The official checker uses gold answers. It is not a label-free online check.
- Run generated C++ only through scripts/judge.py (bubblewrap), never directly.
- Keep setup smoke tests separate from preregistered experiments. Preserve failed runs.
- Record all output tokens including thinking, computation time, failures, and configuration.
- One algorithm task with many graphs is still one task, not many independent LLM problems.
- If evaluation results guide changes, reclassify that set as development and use a fresh final set.
- Keep .venv, vendor, tools, models, data and runs out of Git. The user has authorized ongoing commits on codex/side-work: commit coherent, verified changes without asking again. Push only on an explicit request.
- Continue with bipartite matching unless the user broadens scope.

Current primary track: general Lean theorem proofs, not only graph-instance programs. Read docs/PROOF_TASKS.md and docs/PROOF_SETUP_VERIFICATION.md. Generated Lean must go through scripts/proof_check.py; never accept compiler exit status alone. Keep fixed declarations, Basic-only imports, full-term parsing, independent kernel replay, and axiom auditing. References are development artifacts and must not appear in candidate prompts. The general Kőnig theorem remains pending until an actual full proof passes.

Structured human-plan route: read docs/STRUCTURED_PROOF_PLANS.md. Keep the data-only typed rule language, exact conclusion checks, deterministic per-rule export, and unchanged final Lean audit. Human-authored plan controls are not model-discovery results. Local-model whole-plan generation and bounded deterministic search are implemented; read docs/WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md and docs/MATCHING_SEARCH.md. Model-guided selection during search remains future work.

The user delegates routine experiment choices and execution within this subproject. Continue bounded, preregistered comparisons autonomously, explain meaningful stages in Korean, retain failures and all costs, and commit coherent verified work. Keep model successes, human controls, and deterministic-search controls separate.


The statement-translation pipeline is implemented in statement_lang.py,
statement_model.py, and statement_pipeline.py. Read
docs/WEAK_DUALITY_STATEMENT_EXPERIMENT.md before the next trial. Pilot v1 used
six real model calls; two of four trajectories passed faithful translation,
bounded search and the unchanged Lean audit. No structural repair was triggered.
The frontend currently accepts only the canonical weak_duality equivalence
class. Do not present this as general translation equivalence, general Kőnig,
model discovery of the derivation, or a broad positive benchmark claim.
