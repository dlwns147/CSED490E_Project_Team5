# Frozen-policy transfer across three Kőnig-related lemmas

The frozen fresh-resampling policy solved 5/18 task-mode-seed trajectories at
96,248 cumulative input+output tokens. One shot solved 3/18 at 50,775; structural
repair solved the same 3/18 at 102,160. All successes occurred in thinking mode.
Fresh resampling added two successes on one lemma and cost less than repair in
this cohort. One shot remains the lower-cost choice with lower observed success.

This reverses the repair-versus-fresh ordering observed on the earlier
weak_duality development experiment. It does not establish a universally best
method: these are three closely related, capability-selected lemmas, with three
seeds per mode, and repair/fresh retain different seed schedules.

## What the experiment tests

The project seeks exactly correct answers with fewer inference tokens, without
training the model. The current route assigns translation to the local model and
proof construction to a bounded Python rule engine. The question here was whether
the already frozen one-shot, error-feedback and fresh-sampling policies transfer
to new matching/cover statements. It was not a new direct-Lean or API-hint study.

The [task-selection record](KONIG_TRANSFER_TASK_SELECTION.md),
[prospective protocol](../experiments/konig_transfer_v1/PROTOCOL.md) and
[machine-readable results](../experiments/konig_transfer_v1/results.json) retain
the assumptions, exclusions, complete trajectory accounting and evidence.

## Selected mathematics

An edge joins a left vertex to a right vertex. A matching is a set of edges
that do not share endpoints. A vertex cover is a choice of vertices touching
every graph edge. Kőnig's theorem equates maximum matching size and minimum
vertex-cover size in a finite bipartite graph. These helper lemmas support the
counting and restriction part of that development; they do not construct an
optimal matching/cover or prove the general equality.

| Task | Assumptions | Required conclusion | Why it matters |
| --- | --- | --- | --- |
| submatching_projections | M is a matching in E; N is a subset of M | N has exactly as many distinct left endpoints as edges, and likewise on the right | Restrict a matching, then count its endpoints |
| submatching_cover_bound | N is a matching in E; M is a subset of N; CL and CR cover E | \|M\| is at most \|CL\| + \|CR\| | Apply the cover bound after restricting a matching |
| expanded_left_cover_bound | M is a matching in E; CL and CR cover E; CL is a subset of DL | \|M\| is at most \|DL\| + \|CR\| | Transport a counting bound to an enlarged left cover |

The old frontend recognized only two tasks. Before model inference, we therefore
added task registrations, exact theorem declarations, reference-based
faithfulness contracts and adapters compiling the actual translated clauses.
These are necessary task-specific engineering. We did not change the grammar,
prompt guide, mathematical inference rules, per-rule Lean exporter, search
algorithm, acceptance gates or resource limits.

A candidate enlarging both cover sides was excluded before model calls because
the human-input control exhausted the fixed 128-fact budget. This is a disclosed
capability selection, not a representative sample of hard Kőnig lemmas. We did
not increase the budget to include it.

## Stages and what each one establishes

1. **Human-input controls.** Correct statements for all three selected tasks
   passed Python search and Lean before the model experiment. This checks that
   the existing backend can handle these inputs. It is not model success.
2. **Real local translation.** Qwen3 receives an English theorem and the unchanged
   v2 language guide, then proposes objects, assumptions and a goal. It receives
   no reference statement, proof, worked example or new hint.
3. **Structural guard and the registered continuation policy.** Python checks
   the data format and supported constructs. Repair receives only the actual
   preceding answer and structural error. Fresh resampling receives only the
   original prompt with its registered next seed.
4. **Independent faithfulness audit.** A conservative offline comparison checks
   whether the actual model statement preserves the registered mathematics.
   Wrong or missing assumptions and altered goals are failures. This audit uses
   human reference contracts; it is not a reference-free online verifier or a
   general semantic-equivalence procedure. Its errors are never sent to the model.
5. **Python proof search and certificate checking.** The actual audited model
   clauses are compiled into facts and a goal. Existing rules search for a
   derivation, whose premises and conclusions are checked. No reference statement
   or human proof replaces a failed model output.
6. **Lean export and independent verification.** The searched certificate is
   converted rule by rule to Lean. The checker parses one proof term, compiles
   it against the exact target and independently replays it in the Lean kernel.
   Only Basic and generic dependencies are available; reference modules are absent.
7. **Complete accounting.** Every real initial/repair/resampling call counts,
   including failed answers and thinking tokens. Shared initial calls count once
   in each policy total and once in the actual combined spending.

The model decides the formal statement. Python searches the proof. Lean verifies
the resulting proof. This is the same division of work as the existing side
translation/search/certificate workflow, adapted to finite matching facts.

## Frozen settings and comparison unit

Implementation was committed as 3150659; registration as 5619f41 before inference.
The recorded timestamps are 2026-11-30, 16:49:16–17:02:56 Asia/Seoul;
the separately measured monotonic runtime is 810.66 seconds.
All 63 registered source/input hashes still match after completion.

- Model: qwen3:4b-q4_K_M; digest
  2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0;
  Ollama 0.40.19, official raw template.
- Context 16,384; temperature 0.6; top_p 0.95; top_k 20.
- Cheap output cap 2,048; thinking cap 8,192 including thinking; 1,800 seconds
  per call. No training or constrained-formatting call.
- Initial seeds 0, 1, 2; three tasks and two modes give 18 initial cohorts.
- One shot uses the initial answer only. Both continuation policies allow at
  most three new calls only after structural rejection, stopping at the first
  structurally valid answer even if faithfulness later fails.
- Repair retains the initial seed each round. Fresh uses
  1000 + 10 * initial_seed + round. This compares complete policies, not the
  causal effect of feedback text alone.
- Search: 5,000 attempted bindings, 128 new facts, 20 rounds, 10 seconds.
  Audit: unused_symbols_v2. No accepted model output needed symbol removal.

The 54 policy rows are dependent views of 18 shared-initial cohorts, not 54
independent theorem problems. Task coverage is 2/3 for all policies: fresh
improves consistency within one already solved task, not the number of task
families reached.

## Success and full policy cost

Both modes are included below. Input includes guides and repair messages.
Output includes all thinking, unsuccessful drafts and successful final answers.
Calls are the cumulative number attributable to each policy, including its
initial calls once.

| Policy | Accepted trajectories | Input | Output | Total tokens | Calls |
| --- | ---: | ---: | ---: | ---: | ---: |
| One shot | 3/18 (16.7%) | 20,946 | 29,829 | 50,775 | 18 |
| Structural repair | 3/18 (16.7%) | 42,039 | 60,121 | 102,160 | 33 |
| Fresh resampling | 5/18 (27.8%) | 46,589 | 49,659 | 96,248 | 40 |

The split by mode makes the tradeoff clearer:

| Policy | Mode | Accepted | Input | Output | Total tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| One shot | cheap | 0/9 | 10,491 | 2,202 | 12,693 |
| One shot | think | 3/9 | 10,455 | 27,627 | 38,082 |
| Structural repair | cheap | 0/9 | 19,158 | 3,916 | 23,074 |
| Structural repair | think | 3/9 | 22,881 | 56,205 | 79,086 |
| Fresh resampling | cheap | 0/9 | 31,488 | 6,558 | 38,046 |
| Fresh resampling | think | 5/9 | 15,101 | 43,101 | 58,202 |

Thinking fresh resampling improves 3/9 to 5/9 versus one shot for 20,120 additional
tokens. It uses 20,884 fewer tokens than thinking repair while adding two
successes. Cheap mode never solves a task; its lower cost does not make it an
effective solver.

Each cell below is accepted/6 followed by cumulative total tokens (three seeds
in each of two modes):

| Task | One shot | Structural repair | Fresh resampling |
| --- | ---: | ---: | ---: |
| submatching_projections | 2/6; 21,106 | 2/6; 38,728 | 2/6; 33,490 |
| submatching_cover_bound | 1/6; 14,773 | 1/6; 43,366 | 3/6; 35,190 |
| expanded_left_cover_bound | 0/6; 14,896 | 0/6; 20,066 | 0/6; 27,568 |

## Where attempts succeeded or failed

| Policy | Structurally valid | Faithful translation | Full Lean success |
| --- | ---: | ---: | ---: |
| One shot | 9/18 | 3/18 | 3/18 |
| Structural repair | 15/18 | 3/18 | 3/18 |
| Fresh resampling | 12/18 | 5/18 | 5/18 |

Structural repair improves valid-format output from 9/18 to 15/18, but adds no
faithful translation. The guard can explain a format violation without ensuring
that the model repairs it while preserving the original theorem.

For submatching_projections, thinking seeds 1 and 2 succeed immediately. Their
successes are reused by both continuations. Thinking seed 0 keeps returning the
same invalid goal structure across three repairs; fresh eventually produces a
structurally valid but mathematically wrong statement. All policies finish 2/6.

For submatching_cover_bound, thinking seed 2 succeeds immediately. Thinking
seeds 0 and 1 fail initially and after three structural repairs, but each succeeds
on its first fresh sample. This accounts for the entire 3/6 versus 1/6 advantage.

For expanded_left_cover_bound, all policies fail. Thinking outputs are already
structurally valid: seeds 0 and 2 omit the matching assumption, while seed 1 says
M is a matching in M instead of in E. All three retain CL subset DL. They
receive no continuation under the frozen structural-only policy. Cheap repairs
make the format valid by altering or duplicating mathematical content; the
faithfulness audit rejects it.

See [the detailed failure analysis](KONIG_TRANSFER_FAILURE_ANALYSIS.md) for
actual run IDs, candidate snippets and structural-error behavior.

Five separate model-generation runs reached the backend and all five passed.
They produce two deterministic proof bodies: 7-node endpoint proofs with
22 search attempts, and 20-node cover-bound proofs with 962 attempts. Eleven
accepted policy rows consist of those five actual Lean checks and six reused
success rows. They are not eleven separately discovered proofs.
Every accepted output passed strict faithfulness without normalization; exact
target matching, independent kernel replay and axiom checks passed. Axioms were
only propext, Quot.sound and Classical.choice. No faithful input failed search
or Lean. The third task's successful human control does not change its zero
model-success result.

## Actual spending without shared-initial duplication

| Newly incurred component | Calls | Input | Output | Total |
| --- | ---: | ---: | ---: | ---: |
| Initial translations, counted once | 18 | 20,946 | 29,829 | 50,775 |
| Additional structural repairs | 15 | 21,093 | 30,292 | 51,385 |
| Additional fresh samples | 22 | 25,643 | 19,830 | 45,473 |
| Actual experiment total | 55 | 67,682 | 79,951 | 147,633 |

Adding the three policy totals directly would give 249,183 and double-count
two extra copies of the 50,775 initial cost. Actual inference took 787.14 seconds;
the five actual Lean checks took 22.49 seconds. The recorded start/end
timestamps span 820.16 seconds, differing from the monotonic elapsed value
810.66; these observations are retained separately rather than silently
reconciled. These times are runtime
measurements, not complete development or hardware costs. Human controls,
engineering and test work are separate from inference-token spending.

The preregistered descriptive project utility is
100 * accepted_fraction - 0.5 * mean_output_tokens / 1000.
It counts all output attempts and is reported without changing the primary
success/cost tables:

| Policy, both modes | Mean output tokens per trajectory | Utility |
| --- | ---: | ---: |
| One shot | 1657.17 | 15.838 |
| Structural repair | 3340.06 | 14.997 |
| Fresh resampling | 2758.83 | 26.398 |

This particular utility ranks fresh above one shot above repair in this sample.
The weights do not establish universal deployment preferences.

## Comparison with previous evidence and predictions

On the previous weak_duality development cohort, structural repair solved 1/6
at 29,760 tokens, versus fresh 0/6 at 43,918 and one shot 0/6 at 16,314.
Here repair adds no successes and fresh adds two. We cannot convert this into
a cross-dataset percentage improvement because the tasks and denominator differ.
It shows why a conclusion drawn from one theorem did not justify selecting
feedback as the general winner.

All preregistered predictions are retained:

- Thinking repair accepts at least 3/9: supported, exactly 3/9. All three were
  initial successes; this is not evidence that repair helped.
- Thinking repair accepts more than fresh: refuted, 3/9 versus 5/9.
- Cheap total cost is below thinking for each policy: supported, with zero
  cheap successes in every policy.

## Verification and retained artifacts

Pre-inference checks passed: 22 new transfer CPU tests, the existing 140-test
frontend group and 71-test backend group, plus three human-input search/Lean
controls. Fourteen critical files and seventeen core function/class ASTs were
unchanged relative to a6726da; all nine old task definitions were preserved.
See [validation.json](../experiments/konig_transfer_v1/validation.json).

Post-run audits reconcile raw request/response usage, shared initial snapshots,
seed schedules, actual candidate binding, certificate/export provenance and
the five exact-target kernel checks. The result file retains all 54 rows,
55 actual call records, all round candidates/errors, and hashes for raw artifacts.
The [evidence directory](../experiments/konig_transfer_v1/evidence/) stores exact
final statements for 36 generation trajectories and the five accepted
certificates, contexts, exported proofs and verification reports. Full raw
prompts, responses and thinking remain in ignored runs and are not in Git.

To recheck one retained searched proof with the existing checker, from this lab
directory use a new unused run ID:

```bash
.venv/bin/python scripts/proof_check.py check \
  --task submatching_cover_bound \
  --source experiments/konig_transfer_v1/evidence/ktv1-sc-think-s0-fresh/candidate.leanproof \
  --run-id replay-ktv1-sc-think-s0-fresh
```

Replaying Lean makes no model call. Re-running the complete experiment requires
a separately registered set of fresh IDs; the completed protocol must not be
overwritten.

## What follows from this result

Within this frozen cohort, fresh resampling is preferable to structural repair
on observed success and total/output tokens. One shot remains a cheaper policy
with fewer successes. The unresolved failure is often faithful translation,
not Lean verification once a correct supported statement reaches the engine.

A next study could compare feedback and fresh sampling with the same per-round
seed schedule, or separately register assistance aimed at preserving assumptions
and goals. Any prompt or guard redesign informed by these outputs makes this
suite development data; select new tasks for the next prospective evaluation.
Task-specific offline reference audits and human-built rules must remain explicit.
Harder alternating-path and optimality lemmas require capabilities outside the
frozen v2 language; they need a separate implementation and evaluation rather
than a silent expansion of this experiment. General Kőnig remains pending.
