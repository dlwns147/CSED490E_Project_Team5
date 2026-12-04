# General Matching Proof Experiment Plan

## Objective and scope

The largest objective is a no-training comparison of inference methods: obtain
exactly correct answers with fewer total tokens using a fixed local model.
Compare direct generation, hints, error feedback, and model translation plus
symbolic search as complete workflows. Do not select a winner in advance or
mistake a successful new adapter for demonstrated method superiority.

Produce correct general theorem proofs with a local language model at low total
generation, checking, and repair cost. Start with finite bipartite matching,
related structural lemmas, and Kőnig's matching-cover theorem.

The unit of work is a fixed theorem declaration. A large number of sampled graphs
does not establish a universal theorem. Graph instances and C++ algorithms remain
useful for intuition and counterexample discovery, but they are a separate track.

## Required model involvement

The user requires a real model contribution in the primary experiments and
replication of the existing side methods. Follow
[MODEL_REQUIRED_WORKFLOW.md](MODEL_REQUIRED_WORKFLOW.md). The next primary route
is English statement -> model-generated declarative statement -> structural
checks/repair -> symbolic search -> certificate -> Lean. CPU-only runs are
controls. Whole-proof JSON generation is a separate baseline, not this route.
Faithfulness of the model statement must be assessed separately from proof
verification, and failed model output must never be replaced silently.

## Adapting the existing side workflow

| Existing geometry workflow | General combinatorial proof counterpart | Current state |
| --- | --- | --- |
| Natural-language statement and model-generated formal DSL | Local model translates English into typed objects, hypotheses and goal | Model-statement frontend, structural guard and offline faithfulness audits implemented for weak_duality, matching_projections and three registered transfer lemmas |
| Geometric objects and construction constraints | Distinct left/right endpoints, finite edge sets, matchings, covers | Defined in Basic |
| Numerical figure construction | Small graph illustrations and witness construction | Existing graph tools; not a universal proof |
| Symbolic proof search and auxiliary points | Structured rule search over partitions, maps, paths, matchings and covers | Bounded deterministic search implemented; first found plan passed Lean |
| Exact certificate checking | Structured-plan validation plus final Lean kernel verification | Typed rule/premise checker and final Lean audit implemented |
| Lean rule library and deterministic export | Generic finite-set facts, reusable domain rules, plan-to-Lean export | Generic finite-set rule exporter implemented; eight reference proofs excluded from candidate runtime |
| Failure analysis | Parsing, elaboration, assumptions, target mismatch, resource failures | Recorded by the checker |
| Guided improvement and certified fallback | Bounded compiler feedback, lemma-assisted search, alternative proof routes | Three-repair controller and first experiment implemented; richer assistance/search pending |
| Correctness/cost comparison | Verified task success and all-attempt tokens/time | Logging implemented; initial weak-duality baseline/hint comparisons recorded |

There is no need to create Euclidean coordinates or geometric diagrams for a
combinatorial theorem. The corresponding constructive objects are finite graph
structures, paths, subsets, and witnesses.

## Development sequence and current priority

The direct-Lean, partition-hint, and three-repair weak-duality conditions are
completed development baselines, with no accepted model proof. The first
structured route is now implemented: typed symbolic plans, rule/premise checking,
and deterministic Lean export. Human-authored left-first and right-first plans
passed the unchanged Basic-only audit; missing-premise and corrupted-output
controls were rejected. See [STRUCTURED_PROOF_PLANS.md](STRUCTURED_PROOF_PLANS.md).

Whole-plan model generation was tested in two explicitly versioned conditions;
all four outputs failed JSON parsing. A separate bounded deterministic search
found a 17-node plan and passed Lean. See
[the model comparison](WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md) and
[the search control](MATCHING_SEARCH.md).

The statement-translation route described in
[MODEL_REQUIRED_WORKFLOW.md](MODEL_REQUIRED_WORKFLOW.md) is implemented, with
actual model outputs consumed downstream and separate faithfulness assessment.
The [registered development pilot](../experiments/weak_duality_statement_v1/PROTOCOL.md)
compared cheap/thinking, real constrained output, and bounded structural-feedback
repair. Two thinking trajectories passed the complete route; the two cheap
trajectories failed structure or faithfulness. No repair was triggered. See
[the results](WEAK_DUALITY_STATEMENT_EXPERIMENT.md). The subsequent three-seed
comparisons and [three-lemma transfer](KONIG_TRANSFER_RESULTS.md) are now complete.
They remain small development/transfer studies, not a broad positive method claim.
Rule ranking and auxiliary constructions are secondary experiments under explicit
hypotheses. Preserve the audited target and final acceptance policy.

## Current task policy

The authoritative suite is `proofs/tasks.json`; the mathematical guide is
`PROOF_TASKS.md`. Every candidate imports only `MatchingProofs.Basic`, whose
generic dependency is `Mathlib.Data.Finset.Card`. The completed reference module
is neither provided to the model nor mounted for candidate checking.

The eleven reference-checked lemmas include the original eight (empty matchings
through weak duality and disjoint matching unions) plus three transfer
compositions. The general Kőnig goal is statement-checked only.
The equality-certificate task explicitly assumes weak duality; do not count it as
an independent proof of that premise.

The initial smoke/development/challenge labels organize work. They do not create
independent benchmark samples. Kőnig is a famous theorem and may have appeared in
model pretraining; these runs cannot establish novelty or uncontaminated recall.

## What counts as success

A generated proof succeeds only if it proves the frozen declaration with the
allowed imports and no unapproved axioms. Compilation without a kernel audit is
insufficient: `sorry` can compile, and a proof of a weakened statement is not a
proof of the task.

The final mathematical target is a checked theorem for every finite bipartite
edge set. A proposition definition, a singleton example, or a finite test suite is
not that result. Standard foundational axioms are explicitly reported.

## First experimental sequence

1. Reproduce all eight reference proofs through the actual candidate checker.
2. Run one cheap generation on a smoke task to validate generation, logging, and
   failure reporting. Treat this as setup, not a benchmark result.
3. Freeze task statements, source hashes, model digest, prompt format, limits,
   seeds, and repair policy before a comparison.
4. Compare cheap one-shot, think one-shot, and bounded compiler-feedback repair on
   the same development declarations. Use paired seeds and retain every attempt.
5. Review failure types. If the model confuses definitions, improve explicit
   context; if it misses domain structure, introduce a separately labelled
   lemma-assisted condition.
6. Move from smoke tasks to weak duality, then a substantial alternating-path or
   cover-exchange lemma.
7. Attempt the general theorem with an explicit dependency list. Report it as
   pending until the kernel verifies the full statement.

Initial setup completed steps 1 and 2. The first weak-duality development run
then froze its protocol and tried one cheap and one think generation at seed 0;
neither produced a verified model proof. See WEAK_DUALITY_EXPERIMENT_V1.md.
A subsequent partition-hint condition kept the per-mode settings fixed and
produced two candidates, both rejected by the Lean parser. See
WEAK_DUALITY_HINT_EXPERIMENT_V1.md for the paired token and verification comparison.
A bounded controller then continued each hinted trajectory with up to three
compiler-feedback repairs. All six new candidates failed parsing; full cumulative
costs are recorded in WEAK_DUALITY_REPAIR_EXPERIMENT_V1.md. Broader repeated-trial
comparisons and the general-theorem proof remain future work.

## Route toward the difficult theorem

The recommended research route is alternating paths:

- Define paths relative to a matching and prove endpoint/cardinality properties
  of flipping an augmenting path.
- Prove that a maximum matching admits no augmenting path.
- Define alternating reachability from unmatched left vertices.
- Construct the cover from unreachable left vertices and reachable right
  vertices, restricted to finite graph support.
- Prove every edge is covered and the cover size equals the matching size.
- Combine existence of a maximum matching with the construction.

These are future formalization tasks, not silently available assumptions.
Alternatively, a minimum-cover exchange argument can use Hall's theorem.
That is a legitimate but stronger assistance condition because Hall has comparable
mathematical content; keep it separate from the Basic-only setting.

## Metrics and accounting

Report task-level verified success, attempts per task, all output tokens including
thinking as reported by the runtime, generation time, verification time, and wall
time. Include failures, exhausted budgets, and any repair/model-selection cost.
Keep success and cost as separate quantities; a cheap unverified answer does not
count as a correct solution.

For repeated attempts, show total cost per original task and the aggregate cost
per verified task across the entire comparison, including costs of unsuccessful
tasks. Do not report only the final successful attempt. Record prompt and source
hashes, exact toolchain/dependencies, model identity, seed, and assistance policy.

Never present eight related helper lemmas as a broad domain benchmark. To study
generalization later, add independently chosen theorem families and maintain an
untouched final set. If final outcomes guide development, relabel them as
development evidence.

## Storage and collaboration

Keep code, fixed statements, documentation, and reproducible controls under
`side/bipartite_matching`. Preserve the rest of `side`.
Large dependencies, model weights, and raw trial artifacts remain ignored.

All persisted documentation is English. Commit coherent verified changes on
`codex/side-work`; do not push without an explicit request.


## Matching-projections comparison

The [registered v1 comparison](../experiments/matching_projections_methods_v1/PROTOCOL.md)
extends the model-statement pipeline to both endpoint-cardinality equalities and
compares four methods on the same fixed theorem. Direct/no-hint, direct/math-hint,
free translation, and grammar translation each run cheap/thinking modes with
three seeds. No repairs or model training occur in this comparison. Maximum
30 calls, with all failures and formatter costs included. Compare earlier
weak_duality results descriptively because its language and seed count differ.


The comparison is now complete; see [results](MATCHING_PROJECTIONS_RESULTS.md).
All original 30 calls and failures are retained. A separate posthoc replay fixes
unused-universal-declaration false negatives without changing hypotheses/goals
or generating new model output. Future comparisons must preregister the audit
policy. The next method hypotheses concern generic Lean API guidance, statement
examples and structural feedback, rather than model training.


## Guidance comparison completed

The preregistered [guidance experiment](../experiments/matching_projections_guidance_v1/PROTOCOL.md)
tested mathematical outline plus generic Lean API/syntax examples for direct proof,
and two generic English-to-JSON examples for translation. Twelve calls used
27,275 total tokens and yielded eight accepted trajectories. Cheap examples
achieved 3/3 with 4,873 tokens; thinking examples achieved 3/3 with 11,186.
API guidance achieved 0/3 cheap and 2/3 thinking with 6,918 total input+output tokens in thinking mode.
See [the full report](MATCHING_PROJECTIONS_GUIDANCE_RESULTS.md).

The prospective unused_symbols_v2 policy removed nothing in the six new
translations; each also passed the raw strict audit. Keep the historical
posthoc-normalization distinction explicit. The generic prompts are now
development-selected. Next, freeze them for transfer to independently selected
matching lemmas and compare against direct/API-assisted alternatives before
drawing a broader conclusion. General Kőnig and model-guided auxiliary/search
selection remain separate future milestones.


## Fixed-example transfer to weak duality

The [registered transfer](../experiments/weak_duality_guidance_v1/PROTOCOL.md)
is complete: twelve calls, zero accepted, 18,768 input + 29,491 output = 48,259
tokens. Neither new API guidance nor the unchanged translation examples solved
weak_duality in either mode. Five translations passed structure but failed
faithfulness; one failed structure. None reached proof search. The human v2
search/Lean control passed separately. See [the full result](WEAK_DUALITY_GUIDANCE_RESULTS.md).

Do not treat the earlier matching-projections example successes as a method that
has generalized to weak_duality. Retain all failures and capped generations.
The old weak-duality v1 thinking success is descriptive context, since schema,
audit policy and seed count differ. The next proposed diagnostic is a frozen,
same-seed v2 no-examples arm to isolate the example contribution before changing
the representation guide or introducing repairs.


## Matched v2 no-examples control completed

The [registered no-examples control](../experiments/weak_duality_noexamples_v2/PROTOCOL.md)
completed six new calls. Each actual request differed from the retained
same-mode/same-seed examples request only by deleting the whole example appendix,
including its accompanying reminders. Model, v2 schema, budgets and prospective
audit policy remained fixed. Both modes again accepted 0/3; structure acceptance
fell from 5/6 to 1/6. See [the results](WEAK_DUALITY_NOEXAMPLES_V2_RESULTS.md).

New spending was 6,936 input + 9,378 output = 16,314 tokens, 639 more than the
retained examples cohort. Cheap cost fell 16.0%, thinking cost rose 13.2%; both
remain failure costs. Example removal alone was insufficient. Next, consider a
separately registered structural-feedback or constrained-formatting condition,
counting every additional call and keeping semantic faithfulness separate.
One thinking output looked mathematically aligned but used the wrong goal key;
that inspection is not a registered proof success or permission to silently
repair outputs.


## Structural-feedback continuation completed

The [registered continuation](../experiments/weak_duality_structure_repair_v1/PROTOCOL.md)
reused the six frozen no-examples v2 responses. Five structural failures were
eligible for at most three new repairs; the already valid but unfaithful output
received none. Seven new calls cost 13,446 tokens, giving cumulative cost 29,760.
Cheap remained 0/3 and thinking reached 1/3. Structure validity rose to 5/6,
but four valid statements failed faithfulness. See the
[full result](WEAK_DUALITY_STRUCTURE_REPAIR_RESULTS.md).

The successful model repair changed an unsupported goal key while preserving
the intended theorem. Python found a 17-node certificate and the unchanged Lean
audit accepted it. Other repairs merely satisfied syntax or retained incorrect
matching-graph relationships. The human reference was not supplied as feedback.

This is a useful translation-interface diagnostic, not a broad method result.
Following the [project alignment review](PROJECT_ALIGNMENT_REVIEW.md), the next
bounded comparison should test feedback against fresh sampling at a matched
budget before attributing the improvement to error information. Then freeze the
frontend and use independently chosen held-out theorem families. More prompt
variants on weak_duality alone are insufficient; general Konig remains pending.


## Fresh-sampling control completed

The [registered fresh control](../experiments/weak_duality_fresh_resample_v1/PROTOCOL.md)
compared the repair policy with no-feedback generation under the same maximum
new calls/output allowance and structural stopping rule. Fresh calls used only
the unchanged base prompt and a fixed schedule of distinct new seeds. Thirteen
new calls cost 27,604 tokens; cumulative cost was 43,918 with zero accepted
trajectories. Repair's retained result was one of six at 29,760. See the
[full results](WEAK_DUALITY_FRESH_RESAMPLE_RESULTS.md).

The predeclared historical-call-cap view restricted each fresh trajectory to
the number of calls used by repair: seven new calls in total, zero accepted,
31,378 cumulative tokens. It is a derived prefix, not extra inference spending.
Actual token totals differ even when call opportunities and output caps match.
All fresh candidates failed before proof search or Lean; three were structurally
valid but unfaithful. All three preregistered fresh predictions were refuted.

The observed repair policy is better on aggregate success/cost here. This is
still a one-theorem development result, and the policies differ in seed schedule
as well as feedback. A causal feedback-text comparison would align per-round
seeds. Broader claims now require a frozen frontend and independently chosen
theorem families, not further unbounded tuning of weak_duality. Keep existing
reference-based faithfulness and human-engineered search assistance explicit.

## Frozen-policy three-lemma transfer completed

The [registered study](../experiments/konig_transfer_v1/PROTOCOL.md) selected
submatching_projections, submatching_cover_bound and expanded_left_cover_bound
before generation. Task-only adapters preserved the existing v2 syntax and
mathematical inference rules. A both-side enlargement candidate failed its
human-input budget control and was prospectively excluded.

[Results](KONIG_TRANSFER_RESULTS.md): one shot 3/18 at 50,775 total tokens;
structural repair 3/18 at 102,160; fresh resampling 5/18 at 96,248.
Five actual faithful model outputs passed search and Lean; the policies share
initial successes. Actual unique spending is 55 calls and 147,633 tokens.
Cheap mode failed throughout. Fresh's two additional successes reverse the
weak-duality repair advantage, while all policies reach the same two of three tasks.

The next priority is to test whether the observed complete-policy ordering
survives a matched per-round seed schedule and new problems. Assumption/goal
preservation is a separate candidate intervention: structural validity alone
did not prevent altered mathematics. Such changes need separate registration,
and this observed suite becomes development data if used to design them.
No new settings were tried after inspecting this run. Alternating paths,
augmentation and optimality construction remain outside the frozen language.


## Seed-matched feedback diagnostic completed

The [registered follow-up](../experiments/konig_seed_control_v1/PROTOCOL.md)
controls the repair/fresh seed-schedule difference using the exact eighteen
retained initial responses. Only the nine structural failures receive new
seed-matched repair calls. The [results](KONIG_SEED_CONTROL_RESULTS.md) show
zero additional successes: 3/18 at 90,340 cumulative tokens, versus retained
fresh 5/18 at 96,248. In thinking mode fresh is both more successful and cheaper.
New spending was 13 calls and 39,565 tokens. Structure improved to 17/18 without
a new faithful translation. All three accepted outcomes are initial reuses.

The seed-control question is now tested on this development cohort. The next
candidate intervention targets preservation of assumptions, object roles and
the conclusion, with separately registered common guidance and matched seeds.
Keep fresh sampling as a comparison; do not send reference-semantic judgments
as if they were a freely available online guard. Any design informed by these
outputs needs independently selected tasks for later generalization claims.


## Common preservation guidance completed

The [registered one-shot intervention](../experiments/konig_preservation_v1/PROTOCOL.md)
adds a common checklist for object roles, assumptions and conclusions while
matching the original eighteen seeds, model/options and output caps. It makes
eighteen new calls, with all added input charged. [Results](KONIG_PRESERVATION_RESULTS.md):
2/18 at 50,307 tokens versus 3/18 at 50,775; two paired gains and three regressions.
Both new faithful translations pass actual search and Lean, including the first
expanded-left-cover model proof. Cheap remains 0/9.

The checklist is retained as an experimental arm, not made the default.
Next evidence could come from a separately registered replication on new seeds,
followed by independently selected tasks with the guide fixed. Any combined
prompt strategy needs an explicit budget and selection rule; the union of
successful stored answers is not itself a deployable result. No extra calls
or posthoc audit changes belong to this completed registration.


## Fixed-guide new-seed replication completed

The [registered replication](../experiments/konig_preservation_replication_v1/PROTOCOL.md)
kept both prompts byte-identical and used previously unused seeds 3/4/5 for both
new arms. [Results](KONIG_PRESERVATION_REPLICATION_RESULTS.md): original 3/18 at
54,489 tokens, guide 0/18 at 53,852. New spending was 36 calls and 108,341 tokens;
there was no extra repair or sampling. There are three paired losses and no
guided gain. All three faithful original statements pass search and Lean; the
guide's ten structurally valid outputs all fail preservation.

Across the two seed blocks, original 6/36 at 105,264 and guide 2/36 at 104,159 is
a secondary descriptive comparison, not new-task generalization. This completes
the bounded seed-robustness question. Keep the original prompt baseline and
the guide experimental. The next study should freeze methods on independently
chosen tasks, or explicitly preregister a representation intervention; avoid
unbounded wording/seed tuning and retrospective combined-prompt selection.
