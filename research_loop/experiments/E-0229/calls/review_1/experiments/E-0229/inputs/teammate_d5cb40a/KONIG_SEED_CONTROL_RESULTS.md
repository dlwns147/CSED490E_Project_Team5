# Seed-matched feedback control: results

Matching the repair seeds to the retained fresh-sampling schedule did not add a
correct result. Seed-matched repair accepted the same 3/18 cohorts as one shot
and fixed-seed repair. Its cumulative cost fell to 90,340 tokens from fixed
repair's 102,160, while structural validity rose from 15/18 to 17/18.

Fresh sampling still accepted 5/18. It now costs 5,908 more total tokens than
seed-matched repair when both modes are pooled, so it does not dominate the new
arm on both metrics. In thinking mode alone, fresh is both more successful and
cheaper: 5/9 at 58,202 versus 3/9 at 67,232. One shot remains cheaper than either
repair policy with the same observed 3/18 success.

This is a development diagnostic using known tasks and retained controls. It
does not establish a universal ranking or isolate diagnostic wording from the
previous-answer context and extra input length in the feedback package.

## Why this was the next comparison

The [previous three-lemma study](KONIG_TRANSFER_RESULTS.md) found that fresh
sampling added two successes while structural repair added none. However,
repair repeated each initial seed while fresh used different seeds each round.
Changing the repair schedule addresses that known difference without redesigning
the prompt, parser or proof engine.

The [preregistered protocol](../experiments/konig_seed_control_v1/PROTOCOL.md)
fixed this intervention before any new outputs. The implementation commit was
f29a4e1 and registration commit 395f8e5. All historical outputs remain unchanged.

The mathematics is the same three-task set:

- submatching_projections: a subset of a matching has as many distinct endpoints
  on each side as edges.
- submatching_cover_bound: the size of a subset of a matching is bounded by the
  graph's vertex-cover size.
- expanded_left_cover_bound: enlarging the left cover retains the matching-size
  upper bound.

These closely related, capability-selected lemmas support counting arguments
toward Kőnig's theorem. This experiment does not prove the general theorem.

## What ran, stage by stage

1. **Retain the exact starting points.** All 18 initial responses from the prior
   experiment were reused. The completed one-shot, fixed-repair and fresh
   outcomes are retained controls, not additional inference.
2. **Select by the unchanged stopping rule.** Nine initials had structural
   errors: six cheap and three thinking. Only those receive new calls. The
   other nine already have valid structure and stop, including mathematically
   wrong answers. This selection was fixed before the new arm.
3. **Apply matched seeds and real error feedback.** New repair round j uses
   1000 + 10 * initial_seed + j, exactly the retained fresh schedule. It receives
   the original task/guide, preceding actual answer and actual Python structural
   error. No semantic/reference/Lean feedback or extra example is supplied.
4. **Check the actual output.** Python checks structure, then the unchanged
   conservative offline reference audit checks theorem preservation. A valid
   JSON statement that swaps graph and matching roles still fails.
5. **Search and verify when eligible.** The existing pipeline consumes only a
   faithful actual model statement, searches a certificate, exports Lean and
   checks the exact target and kernel proof. No new output passed faithfulness
   here, so no new search or Lean call occurred. The three accepted policy
   outcomes reuse the already checked initial successes.
6. **Count all costs.** Every real new attempt, including thinking and failure,
   is charged. Cumulative policy costs include the initial once; actual new
   spending excludes all historical calls.

The primary denominator is 18 paired task-mode-seed cohorts. The nine eligible
failures are reported separately. The combined ledger has 72 dependent policy
rows (54 retained plus 18 new-arm views), not 72 independent problems.

## Fixed settings and implementation boundary

The pinned runtime remains qwen3:4b-q4_K_M, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, official raw template, context 16384, temperature 0.6,
top_p 0.95 and top_k 20. Output caps remain 2048 cheap and 8192 thinking,
including thinking tokens. Each call has a 1800-second timeout.

Only the repair controller's optional explicit seed schedule and new comparison
runner were added. Default repair behavior still repeats the original seed.
The previous answer/error construction, extraction, parser, guide, schemas,
task adapters, mathematical rules, search and final Lean gates are unchanged.
Search stays at 5000 bindings, 128 facts, 20 rounds and 10 seconds.
The audit remains unused_symbols_v2; semantic failures do not trigger repair.

The new arm allowed at most 27 calls and 110,592 output tokens. Actual use was
13 calls and 21,266 output tokens. All 70 newly frozen paths and all 684 retained
raw artifact hashes matched after completion.

Same per-round seed controls the request setting. Different prompts need not
follow identical random draws, and runtime nondeterminism is not ruled out.
The treatment includes prior-answer context, the diagnostic and their token
costs. Retained controls and the known task set limit broad causal claims.

## Full success and cumulative policy costs

All failed attempts and thinking tokens are included. Cumulative calls below
include each policy's initial calls once; they are not all newly executed.

| Policy | Exact success | Structure valid | Input | Output | Total tokens | Calls |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| One shot (retained) | 3/18 | 9/18 | 20,946 | 29,829 | 50,775 | 18 |
| Fixed-seed repair (retained) | 3/18 | 15/18 | 42,039 | 60,121 | 102,160 | 33 |
| Fresh resampling (retained) | 5/18 | 12/18 | 46,589 | 49,659 | 96,248 | 40 |
| Seed-matched repair (new arm) | 3/18 | 17/18 | 39,245 | 51,095 | 90,340 | 31 |

Seed matching saved 11,820 tokens relative to fixed repair without changing
success. All three successes predate both repair arms. Relative to one shot,
seed-matched repair spent 39,565 extra tokens and added zero successes.

Mode-specific results are essential because no cheap condition succeeded:

| Policy | Mode | Exact success | Input | Output | Total tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| One shot (retained) | cheap | 0/9 | 10,491 | 2,202 | 12,693 |
| One shot (retained) | think | 3/9 | 10,455 | 27,627 | 38,082 |
| Fixed-seed repair (retained) | cheap | 0/9 | 19,158 | 3,916 | 23,074 |
| Fixed-seed repair (retained) | think | 3/9 | 22,881 | 56,205 | 79,086 |
| Fresh resampling (retained) | cheap | 0/9 | 31,488 | 6,558 | 38,046 |
| Fresh resampling (retained) | think | 5/9 | 15,101 | 43,101 | 58,202 |
| Seed-matched repair (new arm) | cheap | 0/9 | 19,158 | 3,950 | 23,108 |
| Seed-matched repair (new arm) | think | 3/9 | 20,087 | 47,145 | 67,232 |

The pooled new repair total is below fresh's total because cheap fresh calls
consume substantial failed-sampling cost. In thinking mode, fresh uses 9,030
fewer tokens than seed-matched repair and solves two more cohorts. Do not
substitute one aggregation for the other when claiming a cost advantage.

Each task cell is accepted/6, followed by cumulative total tokens:

| Task | One shot | Fixed repair | Fresh | Seed-matched repair |
| --- | ---: | ---: | ---: | ---: |
| submatching_projections | 2/6; 21,106 | 2/6; 38,728 | 2/6; 33,490 | 2/6; 34,692 |
| submatching_cover_bound | 1/6; 14,773 | 1/6; 43,366 | 3/6; 35,190 | 1/6; 35,554 |
| expanded_left_cover_bound | 0/6; 14,896 | 0/6; 20,066 | 0/6; 27,568 | 0/6; 20,094 |

All four policies reach the same two of three tasks. Fresh's gain is improved
consistency on submatching_cover_bound, not a new theorem family.

## First retry: matched starting point and seed

The preregistered first-new-call view uses only the nine eligible initials.
It compares the same initial failure and the same first-retry seed for fresh
and seed-matched repair. Structure-valid first calls are terminal, so the
recorded final pipeline result supplies their exact-success label without any
extra generation or verification.

| Policy | First-call structure valid | First-call exact success | Input | Output | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fixed-seed repair (retained) | 6/9 | 0/9 | 12,809 | 11,240 | 24,049 |
| Fresh resampling (retained) | 2/9 | 2/9 | 10,485 | 9,080 | 19,565 |
| Seed-matched repair (new arm) | 7/9 | 0/9 | 12,809 | 11,227 | 24,036 |

These are prefixes of the recorded trajectories, not additional inference.
Seed-matched repair gets valid format in 7/9 but correct mathematics in 0/9.
Fresh gets valid format in only 2/9, and both are exact successes.
The matched repair prefix costs 24,036 tokens versus fresh's 19,565.

A concrete pair is submatching_cover_bound, thinking initial seed 0, retry seed
1001. Fresh writes matching(edges=E, matching=N), preserving the premise that N
is a matching inside graph E. Seed-matched repair instead writes
matching(edges=N, matching=N). It fills the missing field and passes structure,
but loses the relation between N and the graph covered by CL/CR. The requested
size bound alone cannot repair that missing premise.

Thinking initial seed 1 reaches the same wrong matching(N,N) clause after its
third matched repair, while fresh succeeds on its first retry at seed 1011.
These two pairs account for the entire exact-success gap.
See [the failure analysis](KONIG_SEED_CONTROL_FAILURE_ANALYSIS.md) for candidate
links and the other repeated/padded outputs.

## Paired outcomes and proof provenance

Against one shot and fixed repair, the new arm has zero new-only successes,
zero control-only successes, three shared successes and fifteen shared failures.
Against fresh it has zero new-only successes, two fresh-only successes, three
shared successes and thirteen shared failures.

Among the nine eligible cases, seed-matched repair has eight structurally valid
but unfaithful final statements and one structural failure. None reaches
symbolic search or Lean. The new policy's three accepted results are the
unchanged initial projection seeds 1/2 and cover-bound seed 2. Their historical
exact-type/kernel checks remain valid and were not rerun. Human references were
never substituted.

## Actual incremental spending

| Spending scope | Calls | Input | Output | Total tokens |
| --- | ---: | ---: | ---: | ---: |
| New seed-matched calls only | 13 | 18,299 | 21,266 | 39,565 |
| Historical transfer experiment, unique calls | 55 | 67,682 | 79,951 | 147,633 |
| Both studies combined, unique calls | 68 | 85,981 | 101,217 | 187,198 |

The new hypothetical policy total is 50,775 retained initial tokens plus 39,565
new tokens, giving 90,340. It is not the amount newly spent in this follow-up.
Never sum the four dependent policy totals as actual spending.

New model calls took 202.78 measured seconds. The runner's monotonic duration
was 203.10 seconds; recorded wall-clock timestamps on 2026-11-30
(20:50:21–20:53:50 Asia/Seoul) span 209.52 seconds. Both observations are retained
without inferring a cause for the difference. New search and Lean time is zero.

The preregistered descriptive project utility remains
100 * accepted_fraction - 0.5 * mean_output_tokens / 1000:

| Policy | Mean output tokens per cohort | Utility |
| --- | ---: | ---: |
| One shot (retained) | 1657.17 | 15.838 |
| Fixed-seed repair (retained) | 3340.06 | 14.997 |
| Fresh resampling (retained) | 2758.83 | 26.398 |
| Seed-matched repair (new arm) | 2838.61 | 15.247 |

It ranks fresh above one shot above seed-matched repair above fixed repair in
this sample. These weights are a descriptive project metric, not a universal
deployment preference.

## Predictions, checks and artifacts

The new-output predictions were fixed before inference:

- Thinking accepts at least 4/9: refuted; it remains 3/9, all shared initials.
- Thinking cumulative cost is below 79,086: supported, 67,232.
- Structure validity is at least 12/18: supported, 17/18.

The 161-test frontend/seed group and 13 runner CPU tests passed before inference.
The 161 already includes eight new controller tests; do not count them twice.
Tests cover unchanged defaults, explicit request seeds, actual-error feedback,
cost preservation, terminal stopping and infrastructure interruption. All 18
raw initials passed preflight. See the exact commands and invariant record in
[validation.json](../experiments/konig_seed_control_v1/validation.json).

Independent post-run review reconstructed all 13 actual requests from their
real preceding answers/errors, verified all nine preregistered first-request
hashes and reconciled raw token usage. No feedback was truncated. All registered
budgets and retained-artifact checks passed.

[results.json](../experiments/konig_seed_control_v1/results.json) preserves the
72 policy rows, paired outcomes, first-call endpoints, new raw-call records,
all round candidates/errors and artifact hashes. Nine exact new final
statements are tracked in the [evidence directory](../experiments/konig_seed_control_v1/evidence/).
Historical proof evidence remains under the prior transfer experiment. Full
prompts/responses/thinking stay in ignored local runs. There is no new accepted
proof to archive in this follow-up.

## Consequence for the next experiment

Changing the seed schedule reduced repair cost and improved format validity,
but did not recover faithful translation. The unequal seed schedule alone did
not account for the observed success gap in this diagnostic.

The next useful intervention targets preservation of assumptions, object roles
and conclusions, for example a separately registered generic translation
checklist compared with the unchanged guide at matched seeds. Any such design
uses this suite as development data. It should be evaluated on independently
selected tasks before claiming general benefit, while retaining fresh sampling
as a comparison and charging all prompt/attempt costs. Offline reference
faithfulness audits remain evaluation assistance, not semantic hints supplied
to the model. General Kőnig remains pending.
