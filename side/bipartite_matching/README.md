# Kőnig Theorem Proof Experiments

This subproject studies **correct general mathematical proofs at low LLM inference
and repair cost**, beginning with Kőnig's theorem and related lemmas in
combinatorial optimization. It lives in the existing Team 5 repository under
`side/bipartite_matching`, on `codex/side-work`.

The current task is to prove statements about arbitrary finite bipartite graphs
in Lean. Existing graph datasets and C++ grading tools remain available as a
supporting [programming track](docs/PROGRAMMING_TRACK.md). They do not constitute
proofs of the general theorem.

All persisted documentation is English. Existing sibling files in `side` are
preserved. Large dependencies, models, generated data, and trial logs are ignored
by Git.

The primary research route [replicates the existing side translation workflow](docs/MODEL_REQUIRED_WORKFLOW.md):
English theorem -> real model-produced statement -> structural guard ->
independent translation-faithfulness audit -> symbolic search -> certificate ->
Lean. The statement frontend and pipeline are implemented; the CPU-only search
remains a backend/control. Direct Lean and whole-proof JSON generation remain
historical comparison conditions.
The [first statement-translation pilot](docs/WEAK_DUALITY_STATEMENT_EXPERIMENT.md)
passed the full route in both thinking conditions: 2 of 4 trajectories, six
model calls totaling 7,841 input and 6,181 output tokens. This is a one-theorem
development result, not a broad benchmark.

The [matching-projections API-guidance and translation-example comparison](docs/MATCHING_PROJECTIONS_GUIDANCE_RESULTS.md)
completed twelve additional model calls with no training or repairs. Example-assisted
translation passed 3/3 in cheap mode (4,873 total tokens) and 3/3 in thinking mode
(11,186); math-plus-API direct proof passed 0/3 cheap and 2/3 thinking (6,918).
All costs include failures and guidance input. All six new translations passed
the original strict faithfulness audit without normalization. This is a
development result on the same theorem, not a general method ranking.

The subsequent [fixed-example weak-duality transfer](docs/WEAK_DUALITY_GUIDANCE_RESULTS.md)
kept those translation examples byte-identical and compared them with new
task-specific API guidance. All twelve new trajectories failed (48,259 total
tokens). Example-assisted translation passed structure in five of six runs but
none preserved the task; no model translation reached search. API failures were
syntax/elaboration errors and two exhausted thinking budgets. The separately
labelled human v2 backend control still passed Lean. A lower-cost failed method
is not a successful solver.

The [matched v2 no-examples control](docs/WEAK_DUALITY_NOEXAMPLES_V2_RESULTS.md)
then removed only the whole example appendix from six otherwise identical
requests. Both modes remained 0/3; structure acceptance fell from 5/6 to 1/6.
New spending was 16,314 tokens versus the retained example cohort's 15,675:
1,944 fewer input tokens were outweighed by 2,583 more output tokens.
This control did not establish example removal as a remedy. The following
structural-feedback continuation preserves the independent faithfulness and
final Lean gates.


The [bounded structural-feedback continuation](docs/WEAK_DUALITY_STRUCTURE_REPAIR_RESULTS.md)
then reused all six no-examples responses and made seven new repair calls.
Final success was 0/3 cheap and 1/3 thinking; structure acceptance rose from 1/6
to 5/6. One schema-key correction preserved the theorem and reached Python search
and the full Lean audit. Four structurally valid outputs remained unfaithful.
New spending was 13,446 tokens; cumulative policy cost was 29,760 including the
initial calls once. This establishes one recoverable interface error, not token
savings. See the [broader project alignment review](docs/PROJECT_ALIGNMENT_REVIEW.md)
for the distinction between development diagnostics and general research claims.


The [fresh-sampling control](docs/WEAK_DUALITY_FRESH_RESAMPLE_RESULTS.md)
kept the same maximum calls/output allowance and reused the same initial outputs,
but supplied no previous answer or error and used registered fresh seeds.
Thirteen new calls cost 27,604 tokens. Final success was 0/3 in both modes at
43,918 cumulative tokens, versus feedback's 1/6 at 29,760. A predeclared view
capped at the same seven new call opportunities still yielded 0/6 at 31,378.
No fresh candidate passed faithfulness, so none reached proof search or Lean.
These complete-policy results favor the observed feedback arm; they do not
isolate feedback text from the seed policy or establish broad superiority.

The [frozen-policy transfer study](docs/KONIG_TRANSFER_RESULTS.md) then tested
three new related lemmas, preserving the v2 guide, inference rules and budgets.
One shot accepted 3/18 at 50,775 total tokens; structural repair accepted the
same 3/18 at 102,160; fresh resampling accepted 5/18 at 96,248. All successes
were thinking outputs (3/9, 3/9, 5/9); every cheap trajectory failed. Repair
improved format validity but added no faithful translation. Fresh added two
successes on the submatching cover bound, reversing the earlier weak-duality
ordering. Five actual model outputs passed search and the full Lean gate;
six additional accepted policy rows reuse initial successes. Actual combined
spending was 55 calls and 147,633 tokens, counting shared initials once.
This is capability-selected transfer over three related tasks, not a broad
benchmark or a completed general Kőnig proof.

The [seed-matched feedback control](docs/KONIG_SEED_CONTROL_RESULTS.md) then
reused those exact initials and matched repair seeds to the retained fresh arm.
It made 13 new calls for 39,565 tokens. Final success stayed 3/18, while structure
validity rose to 17/18 and cumulative policy cost fell to 90,340 from fixed
repair's 102,160. No new output passed faithfulness or reached search/Lean.
Fresh retained 5/18 at 96,248; in thinking mode it was both more accurate and
cheaper (5/9 at 58,202 versus matched repair's 3/9 at 67,232). This known-task
diagnostic controls the seed schedule, not previous-answer context or input
length in the feedback package.

The [common preservation checklist experiment](docs/KONIG_PRESERVATION_RESULTS.md)
matched eighteen one-shot task/mode/seed requests and added only a shared
appendix. Guided success was 2/18 at 50,307 tokens, versus the retained original
3/18 at 50,775. Extra input was 4,248; output fell by 4,716. Two previously
failed cases now passed actual search and Lean, but all three prior successful
cases regressed. The first expanded-left-cover model proof is now verified,
while projection lost all successes. This is a known-task development result;
the optional guide is not adopted as the default.

## Start here

The environment is already installed on this machine. In a WSL terminal:

```bash
cd /home/maz2r/projects/CSED490E_Project_Team5/side/bipartite_matching
source .venv/bin/activate
python scripts/lean_env.py lake build
python scripts/proof_check.py list
```

Read [PROOF_TASKS.md](docs/PROOF_TASKS.md) for the mathematical definitions,
statements, and proof dependencies. Read [EXPERIMENT_PLAN.md](docs/EXPERIMENT_PLAN.md)
for the research sequence and comparisons.

Read [SIDE_WORKFLOW_ROADMAP.md](docs/SIDE_WORKFLOW_ROADMAP.md) for the comparison
with the original geometry engine and the next implementation milestone:
structured finite-set proof plans, bounded search, and deterministic Lean export.
The first structured plan checker and deterministic exporter are implemented;
see [STRUCTURED_PROOF_PLANS.md](docs/STRUCTURED_PROOF_PLANS.md) for the human-authored
weak-duality controls, commands, and results. The [model-plan comparison](docs/WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md)
records four rejected JSON candidates. The [bounded Python search](docs/MATCHING_SEARCH.md)
found a derivation that passed Lean.

Start the first theorem with [the weak-duality walkthrough](docs/WEAK_DUALITY_WALKTHROUGH.md).
The [first two local-model attempts](docs/WEAK_DUALITY_EXPERIMENT_V1.md) are recorded
with their actual failures, costs, and a successful reference control.
The [partition-hint comparison](docs/WEAK_DUALITY_HINT_EXPERIMENT_V1.md) records
the next two attempts: both produced candidates, both failed Lean parsing, and
input/output token changes are reported separately.
The [three-repair continuation](docs/WEAK_DUALITY_REPAIR_EXPERIMENT_V1.md) records
six additional model calls, all rejected at parsing, with initial and repair
costs counted separately.

## Comparing methods without model training

The research objective is to find accurate answers at low total inference cost
using fixed model weights. Direct proof generation, mathematical hints, error
feedback, and model translation plus symbolic search are candidate workflows.
The symbolic route is an implemented method to evaluate, not a predetermined
winner. Count failures and extra calls, and keep input/output tokens separate.

The matching_projections task requires both endpoint-cardinality
equalities. Its [registered comparison](experiments/matching_projections_methods_v1/PROTOCOL.md)
compared direct Lean, hinted Lean, free translation, and grammar translation in
cheap/thinking modes with seeds 0, 1 and 2. V2 statements add endpoint images
and conjunctions; the old weak_duality v1 artifacts remain preserved.
The [completed results](docs/MATCHING_PROJECTIONS_RESULTS.md) report all 24
trajectories and a separate posthoc normalization replay. Thinking translation
and grammar translation each reached 1/3 under the original strict policy and
2/3 after unused-binder normalization. Free translation used fewer tokens.
These are development observations on one theorem, not a general winner.
See [the walkthrough](docs/MATCHING_PROJECTIONS_WALKTHROUGH.md) for each stage.

~~~bash
python scripts/statement_model.py --task matching_projections --mode think --seed 0 --run-id my-projection-01
python scripts/statement_pipeline.py --task matching_projections --generation-run-id my-projection-01 --run-id my-projection-01-proof --audit-policy unused_symbols_v2
~~~

## Primary model-to-Lean workflow

Read the [statement pilot protocol](experiments/weak_duality_statement_v1/PROTOCOL.md)
before changing its task, prompts, or acceptance criteria. The model translates
the statement; Python finds the proof. These are different responsibilities.

~~~bash
python scripts/statement_model.py --mode cheap --seed 0 --grammar --max-repairs 2 --run-id my-statement-cheap-01
python scripts/statement_pipeline.py --generation-run-id my-statement-cheap-01 --run-id my-statement-cheap-01-proof
~~~

Use fresh IDs for each trajectory. The first command records every real draft,
grammar-formatting call, structural finding, and token count. The second binds
the actual response to the candidate, audits preservation of the English task
before search, checks the discovered derivation, and runs the unchanged Lean
audit. Wrong or unsupported translations stop without a reference fallback.
The generic JSON grammar permits incorrect mathematics; it does not encode the
answer. Reference-based faithfulness assessment is offline evaluation, not
feedback to the model.

The following direct-proof and supplied-plan routes are baselines and controls.

## 1. Formalize the mathematics

`lean/MatchingProofs/Basic.lean` defines a finite edge set, a matching, a vertex
cover, maximum/minimum optimality, and the proposition `KonigGoal`.

The main goal is an equal-size pair: for every finite bipartite graph, there exist
a matching M and a cover (CL, CR) such that `|M| = |CL| + |CR|`. The
weak-duality lemma implies that this matching is maximum and this cover minimum.

`proofs/tasks.json` freezes each exact Lean declaration, English explanation,
allowed imports, and initial split. In the direct-proof baseline the model fills
only a proof body; the primary route instead translates the English statement.

## 2. Verify the reference environment

Eight onboarding/development lemmas have checked reference proofs. The general
Kőnig theorem is a **pending challenge**, not a proved result.

```bash
python scripts/proof_check.py reference-suite --run-prefix my-reference-check
```

This runs every reference through the same isolation and independent kernel audit
used for generated proofs. Use a new run prefix each time; previous results are
never overwritten. Reference proofs are not included in model prompts.

## 3. Generate one proof locally

Start with `empty_matching`, then `matching_subset` and `weak_duality`.

```bash
python scripts/proof_model.py --task empty_matching --mode cheap --seed 0 --run-id my-empty-cheap-s0
```

The command starts the managed local Ollama server when needed and uses the
pinned original hybrid Qwen3 4B Q4_K_M model. It supplies the definitions and
exact declaration, requests a `by ...` proof, and saves the full request,
response, thinking, token counts, and timings.

The default cheap output cap is 2,048 tokens; think mode permits 8,192.
Generation alone is not acceptance. A token-limited or malformed response is
retained as a failed attempt.

For a separately labelled proof-outline-assisted condition, supply a UTF-8 hint:

```bash
python scripts/proof_model.py --task weak_duality --mode cheap --seed 0 --hint-file prompts/weak_duality_partition_hint.txt --run-id my-weak-hint-cheap-s0
```

The hint is saved verbatim as `hint.txt` with its hash and assistance metadata.
Omitting `--hint-file` preserves the original prompt exactly. The partition hint
supplies mathematical strategy without a Lean proof or library-lemma names.
It changes the assistance condition, not the fixed theorem or acceptance rules.

## 4. Check the generated proof

```bash
python scripts/proof_check.py check --task empty_matching --source runs/proofs/my-empty-cheap-s0/candidate.leanproof --run-id my-empty-cheap-s0-check
```

The checker performs three separate stages:

1. Parse exactly one complete Lean term, rejecting appended declarations.
2. Compile it against the fixed statement with Basic-only imports.
3. In a fresh process, read its module data without importing candidate code,
   replay declarations through the Lean kernel, compare the exact target type,
   and audit axiom dependencies.

Each stage runs in bubblewrap without host home, reference proofs, graph data, or
network access. Only generic dependency libraries and the trusted Basic module are
available. Limits are 30 CPU seconds, 45 wall seconds, and 3 GiB address space per
stage. Preliminary feature restrictions are conservative; they are not a
substitute for the kernel audit.

The permitted foundational axioms are `propext`, `Classical.choice`, and
`Quot.sound`. Unfinished proofs, additional axioms, altered goals, and target
reference imports are rejected. This does not eliminate the need to review
whether the fixed mathematical statement expresses the intended problem.

## 5. Inspect the outcome before changing the method

`runs/proofs/<run-id>/report.json` separates parsing, elaboration, kernel-audit,
resource, and infrastructure failures. Generation metadata lives in its own run
directory. Keep failed attempts and count their cost.

The first setup model attempt failed Lean elaboration. That is a recorded model
failure, not evidence that the environment failed. All eight reference proofs
passed the isolated replay path. See [PROOF_SETUP_VERIFICATION.md](docs/PROOF_SETUP_VERIFICATION.md).

Bounded repair is available for a previously generated and checked candidate:

```bash
python scripts/proof_repair.py --task weak_duality --mode cheap --initial-generation wd-hint-v1-cheap-s0 --initial-check wd-hint-v1-cheap-s0-check --hint-file prompts/weak_duality_partition_hint.txt --run-prefix my-weak-repair-cheap --max-repairs 3 --seed 0
```

The controller checks the prior proof/report binding, keeps the original hint
and model settings, and supplies the last checked proof with the actual failing
verifier output. It checks each new body and stops on acceptance or after at most
three new generations. If a generation yields no candidate, its cost is retained;
the next allowed round uses the last checked proof with an explicit failure notice.

Feedback is capped at 3,000 UTF-8 bytes. The proof excerpt is at most 1,800 bytes
and diagnostics at most 900 bytes, reduced if needed to fit the headers. Truncated
excerpts are marked; complete artifacts and hashes remain available. The initial
hinted generation is reused and counted once in cumulative costs. A separate
incremental total counts only the new repair calls.

For one manually controlled repair call, `scripts/proof_model.py` also accepts
`--feedback-file`; the bounded controller is preferred for repeatable trajectories.
Alternating-path proof search remains a planned extension.

## 6. Validate a structured proof plan

The first structured route uses a supplied symbolic derivation instead of a
model-generated Lean body. Its left-first and right-first human plans passed the
same exact-statement kernel audit.

```bash
python scripts/plan_check.py proofs/plans/weak_duality.json
python scripts/lean_export.py --plan proofs/plans/weak_duality.json --run-id my-wd-plan-01 --check
```

Python derives every intermediate conclusion from allowed rules. The exporter
renders individual steps using generic finite-set lemmas. These human controls
measure infrastructure correctness, not model proof discovery.

Local-model plan generation is now available with `scripts/plan_model.py`; the
initial v1/v2 comparison produced no accepted model proof. Python can also search
for a plan directly:

```bash
python scripts/matching_search.py --run-id my-search-01 --check
```

This bounded forward search found a 17-node weak-duality plan that passed Lean.
Read [MATCHING_SEARCH.md](docs/MATCHING_SEARCH.md) for its candidate vocabulary,
limits, controls, and distinction from model-generated proofs.

## Reproduce the environment on a fresh checkout

Use WSL Ubuntu x86_64:

```bash
python3 scripts/bootstrap.py --with-model
source .venv/bin/activate
python scripts/bootstrap_lean.py
python scripts/lean_env.py lake build
python -m unittest discover -s tests -p 'test_proof*.py'
```

The first bootstrap prepares the Python environment, bubblewrap, existing graph
tools, and local model. The Lean bootstrap installs Lean 4.15.0 under `tools`,
uses the committed Lake dependency manifest, obtains the required Mathlib cache,
and builds the trusted library. It does not modify shell profiles or global Lean
installations.

Use `python scripts/lean_env.py lake ...` to select the exact local toolchain.
The CLI is configured; VS Code Lean extension installation/configuration is a
separate editor convenience.

Lean is pinned to 4.15.0, matching the version documented by the existing geometry
work. Mathlib is pinned to `9837ca9d65d9de6fad1ef4381750ca688774e608`.
The release archive has a recorded reproducibility SHA-256; its old GitHub release
does not expose an independently authenticated digest. See
`configs/lean-release.json` and `lean/lake-manifest.json`.

## File map

| Path | Purpose |
| --- | --- |
| `lean/MatchingProofs/Basic.lean` | Definitions available to candidates |
| `lean/MatchingProofs/Reference.lean` | Eight independently checked reference lemmas |
| `lean/ProofAudit.lean` | Trusted full-term parser and independent kernel replay |
| `proofs/tasks.json` | Frozen theorem statements and assistance policy |
| `proofs/references/` | Reference proof bodies; excluded from candidate context |
| `scripts/bootstrap_lean.py` | Reproduce the pinned Lean environment |
| `scripts/lean_env.py` | Run the project-local Lean/Lake |
| `scripts/proof_model.py` | Generate a proof and record model cost |
| `scripts/proof_check.py` | Isolate, compile, audit, and record a proof attempt |
| `scripts/proof_repair.py` | Up to three feedback repairs with lineage and cumulative costs |
| `scripts/proof_plan.py`, `scripts/plan_check.py` | Typed symbolic plans and rule-premise validation |
| `scripts/lean_export.py` | Deterministic rule-by-rule Lean export and optional existing kernel gate |
| `scripts/plan_model.py` | Local-model JSON plans with versioned rule guidance and full usage accounting |
| `scripts/matching_search.py` | Bounded deterministic rule search and derivation extraction |
| `scripts/statement_lang.py`, `statements/` | Typed declarative input, structural guard, and separate offline faithfulness audit |
| `scripts/statement_model.py` | Real local translation, constrained reformatting, and bounded structural repair |
| `scripts/statement_repair.py`, `scripts/run_statement_repair_comparison.py` | Frozen initial-response continuation with at most three structural repairs and cumulative/new cost comparison |
| `scripts/statement_resample.py`, `scripts/run_statement_resample_comparison.py` | Feedback-free fresh seeds with matched maximum budgets and historical call-prefix analysis |
| `scripts/run_konig_preservation.py`, `experiments/konig_preservation_v1/` | Matched one-shot common preservation guidance with paired gains/regressions |
| `scripts/run_konig_seed_control.py`, `experiments/konig_seed_control_v1/` | Retained-cohort seed-matched feedback control with separate new spending |
| `scripts/run_konig_transfer.py`, `experiments/konig_transfer_v1/` | Preregistered three-task transfer with paired policies and unique-cost accounting |
| `scripts/statement_pipeline.py` | Actual-response lineage, statement compilation, search and unchanged Lean audit |
| `proofs/plans/` | Human-authored left-first and right-first weak-duality controls |
| `docs/STRUCTURED_PROOF_PLANS.md` | Plan language, walkthrough, reproduction, and observed results |
| `tests/test_proof*.py` | Generation and proof-audit regression controls |
| `docs/PROOF_TASKS.md` | Mathematical walkthrough and routes toward Kőnig |
| `docs/EXPERIMENT_PLAN.md` | Research design and milestones |
| `docs/SIDE_WORKFLOW_ROADMAP.md` | Original-side correspondence and planned structured-proof development |
| `docs/PROOF_SETUP_VERIFICATION.md` | Observed checks and limitations |
| `runs/proofs/` | Ignored raw proof experiment artifacts |

The user authorizes coherent verified commits on the current side branch. Pushing
requires an explicit request.


The [fixed-guide new-seed replication](docs/KONIG_PRESERVATION_REPLICATION_RESULTS.md)
runs both arms anew with seeds 3/4/5: original 3/18 at 54,489 tokens, guide 0/18
at 53,852. New usage is 36 calls and 108,341 tokens. All three faithful original
statements pass search and Lean; no guided statement is faithful. Across seeds
0-5 the descriptive totals are original 6/36 at 105,264 and guide 2/36 at 104,159.
Keep the guide experimental. This is same-task seed robustness, not unseen-task
generalization; general Konig remains pending.
