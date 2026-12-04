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
The frontend supports conservative canonical equivalence classes for
weak_duality (v1/v2), matching_projections (v2), and the three registered transfer tasks (v2). Do not present this as general translation equivalence, general Kőnig,
model discovery of the derivation, or a broad positive benchmark claim.


Research objective: without training or fine-tuning, compare complete model
inference workflows by exact correctness and all-attempt input/output tokens.
Direct proof, hints, repair, and translation plus symbolic search are candidate
methods; no route is a predetermined winner. Keep method ranking separate from
infrastructure milestones. See the registered matching_projections four-route,
two-mode, three-seed comparison. Report engineering and offline reference-audit
assistance explicitly; neither consumes model inference tokens, but neither is
free infrastructure.


Matching-projections comparison is complete: 24 trajectories, 30 calls, 31,066
input and 52,419 output tokens; no training. Read
docs/MATCHING_PROJECTIONS_RESULTS.md. Strict v1 accepted thinking translation
and grammar seeds2 only (1/3 each). A separately frozen posthoc replay erased
only unused universal Finset declarations and accepted seeds1+2 (2/3 each).
Raw outputs and original results remain unchanged. unused_symbols_v2 is an
explicit optional audit policy; strict_v1 remains default. Freeze the policy
before future generations. Never count replay's reused generation costs twice
or treat the adaptive audit correction as an independently confirmed method gain.


Guidance comparison is complete; read docs/MATCHING_PROJECTIONS_GUIDANCE_RESULTS.md.
Twelve fresh model calls used 17,070 input + 10,205 output tokens. API-assisted
direct proof accepted 0/3 cheap and 2/3 think; example-assisted statement
translation accepted 3/3 in each mode (4,873 cheap and 11,186 think total tokens).
All six examples outputs pass raw strict faithfulness with no removed symbols.
Do not attribute their gain to normalization or call 3/3 on one theorem a broad
benchmark. Generic guidance was selected using prior development failures.
Preserve original protocols/results. Future transfer studies should freeze
guidance before inspecting new outcomes, retain competing direct/API baselines,
and keep all-attempt inference costs and human/engineering assistance explicit.


Weak-duality fixed-example transfer is complete; read
docs/WEAK_DUALITY_GUIDANCE_RESULTS.md before the next experiment. The exact
statement_examples_v1.txt bytes were preserved in all six translation calls.
All twelve new trajectories failed: API cheap/thinking 0/3 each (5,806/26,778
total tokens), examples cheap/thinking 0/3 each (4,879/10,796).
Total new usage: 18,768 input + 29,491 output = 48,259; both 8192-token failures count.
Five translations failed faithfulness, one failed structure; none reached
search/Lean. Human v2 backend control passed and is not a model success.
No production code or checker changed. Keep these negative results and
predictions intact. Proposed next diagnostic: matched v2/no-examples arm,
same seeds and prospective audit policy, before attributing failure to examples
or changing guidance. Both tasks are development tasks, not held-out evidence.


Weak-duality v2 no-examples control is complete; read
docs/WEAK_DUALITY_NOEXAMPLES_V2_RESULTS.md. Six new calls removed exactly the
example appendix (worked examples plus accompanying reminders/header), with
all other actual request fields matching the retained example cohort.
Both modes remain 0/3. Structure acceptance fell from 5/6 to 1/6; no candidate
reached search or Lean. New cost: 6,936 input + 9,378 output = 16,314 tokens
(cheap 4,097; think 12,217), versus prior examples 15,675 total. Combined
comparison cost 31,989 is not new spending. Only one new output was structurally
valid; it was unfaithful. Thinking seed 1 had correct-looking mathematical
content but an unsupported goal key, not an accepted result. No output was
repaired or rescored, and production sources stayed unchanged. Next proposed
condition targets structure via bounded guard feedback or charged formatting,
with the same independent faithfulness/Lean gates. Preserve all failures and
do not treat cheaper failure as method superiority.


Weak-duality no-examples structural continuation is complete; read
docs/WEAK_DUALITY_STRUCTURE_REPAIR_RESULTS.md and docs/PROJECT_ALIGNMENT_REVIEW.md.
The six initial outputs were reused exactly; five were eligible for at most
three new structural repairs, stopping at first structural validity. Seven new
calls cost 9,732 input + 3,714 output = 13,446 tokens. Cumulative policy cost:
13 calls, 16,668 input + 13,092 output = 29,760; never count shared initial calls
twice. Final results: cheap 0/3 (12,229 total), thinking 1/3 (17,531 total).
Structure validity rose from 1/6 to 5/6; only thinking seed 1 preserved the theorem
and passed search and Lean (17-node certificate). Four structurally valid outputs
remained unfaithful; cheap seed 0 repeated the same failure through three repairs.
No semantic/reference/Lean feedback was sent. All original gates stayed unchanged.

This establishes a recoverable schema-key error, not general superiority or token
savings. Next useful control: fresh resampling at a matched budget, then frozen
frontend evaluation on independently chosen theorem families. Three seeds on one
repeatedly tuned theorem are development diagnostics, not problem-level evidence.
Keep all attempts, output tokens and human-engineered assistance explicit. Raw
initial artifacts are needed to replay the continuation; Git stores compact
results and accepted evidence, not the ignored full archive.


Weak-duality fresh sampling control is complete; read
docs/WEAK_DUALITY_FRESH_RESAMPLE_RESULTS.md. Same six initial responses and five
eligible structural failures, same maximum three new calls and per-mode output caps, same
stop-first-structure-valid rule. New requests have the original base prompt with
only seed changed to 1000 + 10 * initial_seed + round; no previous answer/error.
This matches maximum calls/output allowance, not realized token cost, and the
seed policy differs from the prior fixed-seed repair policy.

Fresh used 13 new calls, 15,038 input + 12,566 output = 27,604 new tokens.
Cumulative: 19 calls, 21,974 input + 21,944 output = 43,918. Both modes accepted
0/3 (cheap 16,498; thinking 27,420); structure 3/6, no faithful outputs, no new
search/Lean calls. Prior repair accepted 1/6 at 29,760. The preregistered historical
call-cap prefix [3,1,1,1,1,0] used seven new calls, accepted 0/6 at 31,378 cumulative
(cheap 10,956; thinking 20,422). This derived view costs no additional inference;
never add it to actual spending. All three fresh predictions were refuted.

Evidence favors the observed repair policy on this development cohort, not a
pure causal feedback-text claim or general superiority. Distinct fresh seeds
still produced repeated identical invalid answers. Future causal feedback
comparison needs the same per-round seed schedule; broader evaluation needs a
frozen frontend and independently selected theorem families. Preserve all
negative results, shared-initial accounting and unchanged acceptance gates.


Frozen-policy three-lemma transfer is complete; read docs/KONIG_TRANSFER_RESULTS.md,
docs/KONIG_TRANSFER_FAILURE_ANALYSIS.md and experiments/konig_transfer_v1/results.json.
Tasks: submatching_projections, submatching_cover_bound, expanded_left_cover_bound.
Task-only registrations/audits/adapters were added before model calls; the v2
guide, schema, core inference rules, search, exporter, checker and budgets stayed
unchanged. All 63 preregistered hashes still match. Human-input controls passed
for all three; they are not model successes. The both-sides expanded-cover
candidate was excluded before inference for exhausting the 128-fact budget.

There are 18 paired initial cohorts and 54 dependent policy rows. One shot:
3/18 at 50,775 cumulative tokens. Structural repair: same 3/18 at 102,160.
Fresh resampling: 5/18 at 96,248. Thinking counts are 3/9, 3/9 and 5/9; cheap
is 0/9 in every policy. Five separate model-generation runs passed actual Lean
checks; six accepted rows reuse initial results. All accepted raw translations
pass strict faithfulness with no removed symbols. General Konig remains pending.

Unique actual usage is 55 calls, 67,682 input + 79,951 output = 147,633 tokens.
Never sum policy costs without removing the two duplicate initial totals.
Repair adds zero successful cohorts; fresh adds two on submatching_cover_bound.
The prior weak-duality ordering does not transfer. Structurally valid missing
premises terminate before continuations under this frozen policy; do not silently
retry them or feed reference/semantic errors. Repair and fresh retain distinct
seed schedules, so the comparison does not isolate feedback text causally.
These three related capability-selected tasks are not a broad hard benchmark.
If their failures guide new prompts/adapters, treat them as development data
and preregister fresh tasks for subsequent evaluation. Preserve original evidence.


Seed-matched feedback control is complete; read docs/KONIG_SEED_CONTROL_RESULTS.md
and experiments/konig_seed_control_v1/results.json. The optional repair_seeds
controller argument preserves default fixed-seed behavior. The new arm reused
all eighteen exact transfer initials, continued only nine structural failures,
and matched the prior fresh seed schedule. No prompt guide, parser, mathematical
rule, search or Lean gate changed.

New spending: 13 calls, 18,299 input + 21,266 output = 39,565 tokens.
Cumulative matched-repair policy: 3/18 at 90,340, structure 17/18. All three
successes reuse accepted initials; no new faithful statement, search or Lean
run. Thinking matched repair is 3/9 at 67,232 versus fresh 5/9 at 58,202.
Pooled fresh costs 96,248, above matched 90,340, so do not claim pooled dominance.
One shot remains 3/18 at 50,775. Across both studies unique spending is 68 calls
and 187,198 tokens; do not sum dependent policy totals.

First-new-call endpoint: matched repair 7/9 structurally valid but 0/9 exact
success; fresh 2/9 valid and 2/9 successful. Matching(N,N) loses the
graph-membership premise. Same seeds did not recover this semantic gap. This is
a posthoc known-task diagnostic of the full feedback package (prior answer +
error + input length), not isolated diagnostic wording or held-out generalization.
The next registered intervention may target assumption/goal preservation, using
these tasks as development data and fresh tasks for later evaluation. Preserve
failed outputs.


Common preservation guidance is complete; read docs/KONIG_PRESERVATION_RESULTS.md
and experiments/konig_preservation_v1/results.json. A 1,272-byte common checklist
was added to 18 fresh one-shot requests, matching all baseline non-prompt fields,
seeds and output caps. Every request adds 236 input tokens. Default generation
has no appendix; preservation_file is optional and separate from examples.

New spending: 18 calls, 25,194 input + 25,113 output = 50,307. Original one shot:
3/18 at 50,775; guided: 2/18 at 50,307, structure 10/18. Pairing gives 2 gains,
3 regressions, zero shared successes, 13 shared failures. The two guided successes
(sc-think1 and ec-think0) pass strict raw faithfulness, actual search and Lean
with 20/18-node certificates. The first expanded-left-cover model proof now
exists. Task coverage remains 2/3 with different targets; do not claim a free
combined solver from the union. All cheap guided outputs fail.

The guide increases input by 4,248 and reduces output by 4,716; net 468 fewer
tokens is not an overall improvement with lower success. Keep the version experimental,
preserve failures and all predictions, and do not promote it to the default.
Known tasks and prior-failure-informed guidance make this development evidence.
Semantic-contract rejections do not establish every altered statement is false;
the projection matching(M,M) case may still imply its conclusion. Do not relax
the frozen audit after outcomes.

Primary controls are matched one-shot; earlier repair/fresh multi-call policies
are descriptive context only. Strict historical continuation source validation
was not weakened after statement_model.py changed. Future guided continuation
must preserve and explicitly validate guidance, not silently omit it.
Combined unique spending for transfer+seedcontrol+guidance: 86 calls, 237,505 tokens.
General Konig remains pending.
Post-run runner hardening follows result commit 37e9125. A returned pipeline
INFRASTRUCTURE_ERROR must save the evaluated row/cost and halt before another
model call. No such event occurred in the registered study, and no scores were
changed. Executed source is preserved by registration commit 2595e37 and its
hashes; the current runner/test differ deliberately. Do not rewrite the protocol
or treat current source as the exact version that produced these results.


Fixed-guidance seed replication is complete; read
docs/KONIG_PRESERVATION_REPLICATION_RESULTS.md and
experiments/konig_preservation_replication_v1/results.json. Both arms were new:
seeds 3/4/5, eighteen conditions each, 36 calls and 108,341 tokens
(46,140 input, 62,201 output). Original: 3/18 at 54,489; guide: 0/18 at 53,852.
Pairing gives zero gains, three losses, zero shared successes and fifteen
shared failures. The three original successes (sp-think4, sp-think5, sc-think3)
pass raw faithfulness, actual search and full Lean with 7/7/20-node certificates.
Guide structure validity of 10/18 does not imply faithfulness: none are faithful.
Cheap remains 0/9 in both arms. No prompt, schema, parser, rule, search or checker
changed. Registration 4b515db freezes 124 sources and 36 requests; implementation
67d34b2 adds the runner and eleven CPU tests.

Pooled seeds 0-5: original 6/36 at 105,264; guide 2/36 at 104,159. This is
secondary known-task development evidence. Current new spending of 108,341 must
not be confused with pooled spending of 209,423. Four-study unique spending
(transfer + seed control + guide + replication) is 122 calls and 345,846 tokens,
excluding earlier weak-duality studies.
Keep the original prompt baseline; do not promote this guide. Three related
tasks repeated over seeds are not independent theorem-level evidence.
Wrong-target statements may be true: expanded-cover cheap guide seed 5 requests
a cover-size monotonicity consequence instead of the matching bound. Do not
label every preservation rejection a false theorem. No posthoc relaxed scoring.
The finite replication is finished. Next work needs independently chosen tasks
with frozen methods or a separately registered representation intervention,
rather than unbounded seed/prompt tuning. General Konig remains pending.
