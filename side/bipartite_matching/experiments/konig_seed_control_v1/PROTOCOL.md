# Seed-matched structural-feedback control

## Question and classification

The completed three-lemma transfer study favored fresh resampling over
structural repair: 5/18 versus 3/18 accepted, at 96,248 versus 102,160
cumulative input+output tokens. The repair policy reused the initial seed in
each round, while fresh sampling used different registered seeds.

This follow-up changes only the repair seed schedule to match the retained
fresh policy. It tests the feedback package (previous answer plus actual
structural diagnostic and its input cost) under a common per-round seed
schedule. It does not isolate diagnostic wording from previous-answer context
or extra prompt length. A matching seed is a request control, not a guarantee
of identical random draws across different prompts.

This is a posthoc development diagnostic on already observed tasks and retained
controls. Registration occurs before any new seed-matched repair output, but
does not turn the known tasks or controls into a held-out benchmark. Preserve
all historical results and exact raw responses.

## Fixed tasks and retained initial responses

Use all eighteen original initial cohorts from konig-transfer-v1:

- submatching_projections: restrict a matching, then count its endpoint images.
- submatching_cover_bound: bound a subset of a matching by a vertex cover.
- expanded_left_cover_bound: enlarge the left cover and retain the size bound.

Each has cheap/thinking modes and initial seeds 0, 1, 2. Reuse the exact
initial model response, generation metadata and pipeline result. Do not
regenerate, modify or select initials based on which continuation succeeded.

Nine initials are structurally rejected and eligible for up to three new
repair calls: six cheap and three thinking. The other nine are already
structurally valid, either accepted or unfaithful, and terminate immediately
with zero new inference and zero new verification. Include all eighteen
cohorts in the primary denominator and report the nine eligible cohorts
separately.

The historical one-shot, fixed-seed repair and fresh policies are retained
comparisons, not new model runs. Verify their result/ledger hashes, raw
artifacts, response binding, seeds and token counts before new inference.

## Intervention and unchanged components

For each eligible cohort with original seed s, the new repair schedule is:

- Round 1: 1000 + 10*s + 1.
- Round 2: 1000 + 10*s + 2.
- Round 3: 1000 + 10*s + 3.

These are exactly the retained fresh-sampling seeds. The repair request keeps
the original task and v2 guide plus the previous actual answer and actual
Python structural error, using the unchanged truncation rules. No reference
statement/proof, semantic judgment, Lean error, new hint or worked example is
sent to the model. Stop at the first structurally valid answer, even if the
offline faithfulness audit rejects it. A capped/no-final generation terminates
with its full incurred usage. Do not continue after a semantic failure.

An optional explicit repair_seeds argument is added to the existing controller.
The default retains fixed-initial-seed behavior. The only intended generation
change in this arm is the request seed; metadata records the selected schedule.
No changes to extraction, parser/schema, feedback construction, task adapters,
mathematical inference rules, search algorithm, per-rule export or Lean checks.

Use the pinned qwen3:4b-q4_K_M model, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, official raw template, context 16384, temperature 0.6,
top_p 0.95 and top_k 20. Cheap output cap is 2048; thinking is 8192 including
thinking. Each call has an 1800-second timeout. No training, model selection,
grammar-formatting call or extra unregistered attempt.

The actual translated statement must pass the unchanged unused_symbols_v2
faithfulness policy and compile to the actual search context and goal.
Search stays at 5000 attempted bindings, 128 new facts, 20 rounds and 10 seconds.
Acceptance requires the checked searched certificate, exact Lean target,
independent kernel replay and permitted axioms with no reference modules.
A human reference must never replace the model output.

## Budget and execution order

Maximum new spending is 27 model calls and 110,592 output tokens:
6 cheap cohorts * 3 * 2048 + 3 thinking cohorts * 3 * 8192.
These are caps, not expected usage or equal realized token budgets.

Use the original cohort order: task order above, seed 0/1/2, cheap then thinking.
Only the new seed_matched_repair arm executes. Historical rows are copied
with explicit provenance and zero new spending in this study.

Before inference, commit the controller extension, runner, focused CPU tests
and this document. Then freeze current sources, task/model identities, exact
retained artifacts, cohorts, fresh run IDs and seed schedules in protocol.json,
and commit the registration. Never overwrite existing run IDs.

An infrastructure interruption preserves every raw artifact and stops the
registered run; reconcile costs before reporting and do not silently rerun
used IDs.

## Outcomes and accounting

Primary outcome: final exact success of seed_matched_repair versus retained
fresh_resample, per task/mode/initial-seed pair and across all eighteen cohorts.
Also compare with the fixed-seed repair and one-shot policies.

Report:

- Success/18 overall, success/9 per mode, success/6 per task, and success among
  the nine initially eligible cohorts.
- First-new-call structural validity and exact success among the nine eligible
  cohorts. A structurally valid first call is terminal, so its existing pipeline
  result supplies the exact-success endpoint; no extra model or proof calls.
- Paired outcome gains/losses and both task-level coverage and seed-level counts.
- Cumulative policy calls, input, output including thinking, and total tokens
  over every failed and successful attempt.
- New spending for this study only, consisting solely of newly incurred
  seed-matched repair calls. Initial responses and all retained controls cost
  zero new tokens here.
- For comparison, each hypothetical policy's cumulative cost includes its own
  shared initial once. Do not add policy totals as actual spending.
- Historical unique spending (55 calls; 147,633 tokens) separately from new
  spending; their sum is the unique combined total across both studies.
- Structure, faithfulness, search and Lean stages; repeated candidates and
  actual-error feedback behavior; original/reused versus newly verified proofs.
- Model and verifier elapsed time, with known/unknown usage distinguished.

Report the existing descriptive utility
100 * accepted_fraction - 0.5 * mean_output_tokens / 1000.
All stage and cost reporting must retain failed outcomes. No posthoc alternate
stopping rule, semantic repair, extra samples or rewritten prompt is permitted.

## Preregistered predictions

1. Seed-matched repair thinking accepts at least 4/9 cohorts, at least one
   additional success beyond the three shared successful initials.
2. Seed-matched repair thinking cumulative input+output is below the retained
   fixed-seed repair total of 79,086.
3. Seed-matched repair is structurally valid in at least 12/18 cohorts,
   matching or exceeding the retained fresh-sampling count.

Retain and explain refuted predictions. These thresholds do not change
selection, stopping or the acceptance policy.

## Interpretation and next steps

Matching seeds removes one known policy difference. The intervention still
includes the previous answer, diagnostic, input length and adaptive history;
runtime nondeterminism and the small known task set also limit causal claims.
An observed result is evidence about this complete feedback package on this
development cohort, not a universal method ranking or a proof of general Konig.

If the outcome motivates a new prompt or rule, use these tasks as development
data and independently select new tasks before the next prospective evaluation.
Keep all persisted documentation English and explain meaningful progress to the
user in Korean. Commit coherent results on codex/side-work; do not push.
