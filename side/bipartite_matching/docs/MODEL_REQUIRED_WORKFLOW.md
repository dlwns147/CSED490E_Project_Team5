# Model-Required Replication of the Side Workflow

Updated 2026-11-30 (Asia/Seoul), following the user's clarification.

## Requirement

The primary research experiments must include a real local-model contribution
to solving the original problem. The model's output must be consumed by the
downstream system and affect whether the original task is solved.

The CPU-only weak-duality search is an infrastructure control and an ablation.
It is not the primary research deliverable. Retain its code and results as the
symbolic backend and comparison point.

A failed model output must not be replaced by the human reference and counted as
a model-assisted success. Calling a model and then ignoring its output does not
meet this requirement.

## The existing method to replicate

The main geometry route in [side/README.md](../../README.md) and
[geo_translate.py](../../geo_translate.py) is:

Natural-language problem -> model-generated formal statement -> structural and
domain checks -> symbolic proof search -> certificate checking -> Lean.

The model translates the statement; it does not have to write the whole proof.
The existing implementation also tests grammar-constrained output, sampling,
thinking, and repairs using actual guard findings. Its grammar mode includes an
additional constrained model call, whose cost belongs in the total.

The matching experiments that asked the model to write a complete Lean body or
a complete JSON proof graph are useful baseline conditions, but they are not
this primary translation-based method.

The geometry experiments also include CPU-only engine studies and model-proposed
auxiliary points. Those are distinct conditions. The recorded auxiliary-point
arm did not improve coverage over random points, so it should not be presented
as an established successful method. Its matching counterpart requires its own
hypothesis and comparison.

## Mapping the stages to matching proofs

| Existing geometry stage | Matching counterpart | Status |
| --- | --- | --- |
| Natural-language geometry statement | English matching theorem | Available for the development task |
| Model translates objects, hypotheses and goal | Model produces a typed declarative matching statement | Implemented for weak_duality, matching_projections and three registered transfer lemmas |
| Grammar-constrained final output | Real constrained statement decoding | Implemented using a second real JSON-schema-constrained call; earlier whole-plan JSON used prompt instructions only |
| Guard feedback and bounded translator repair | Syntax/type/consistency feedback on the proposed statement | Original generator supports two; frozen continuation supports up to three new structural repairs with separate cumulative/new costs |
| Figure/auxiliary-object construction and CPU closure | Auxiliary sets/maps and matching-rule search | Bounded search accepts the compiled audited model context |
| Exact certificate checking | Typed derivation checker | Implemented |
| Lean export and final verification | Existing deterministic export and independent audit | Implemented |
| Faithfulness assessment before proof outcomes | Check preservation of the original assumptions and goal | Implemented as conservative offline canonical agreement, persisted before search |

Geometry's numeric figure construction has no literal coordinate counterpart
here. The transferable stage is constructing and checking domain objects; for
matching these are sets, maps, paths, matchings, and covers.

## Implemented primary workflow

Start with weak_duality as a development smoke task, then expand to related
lemmas and harder matching proofs. A single known theorem is not a benchmark.

1. Freeze the English task and a human-audited reference statement for evaluation.
2. Define a small declarative statement language with typed objects, predicates,
   quantifiers, hypotheses, and a goal. This is not a complete proof-plan language.
3. Ask the local model to translate the English statement into that language.
   The main natural-language arm must not receive the reference answer.
4. Parse and validate the actual output. Give structural errors to the model in
   a separately registered bounded-repair condition.
5. Compile the actual accepted statement to the search context and goal. The
   initial adapter supports the conservative equivalence class of weak_duality.
6. Assess whether the statement preserves the original task, independently of
   whether the prover can solve it.
7. Search for a derivation and export/check it in Lean. Count end-to-end success
   only when both statement faithfulness and final proof verification pass.

The representation must not force the reference mathematical answer by allowing
only one legal statement. Grammar should constrain syntax and types, not silently
supply the correct hypotheses or conclusion.

Do not fill missing assumptions from the reference, strengthen a translated
hypothesis, weaken the goal, or invoke the fixed human task regardless of the
model output. Keep unsupported translations and failures visible.

The initial adapter may require exact canonical structural agreement with the
audited task before proof. That is a conservative reference-based acceptance
test with limited coverage, not a general semantic-equivalence solver.

## Experimental conditions

Use finite, preregistered comparisons rather than launching every combination:

- **Direct proof baseline:** local model writes the proof, with the existing
  cheap/thinking, mathematical-hint, and bounded-error-feedback variants.
- **Primary side-style route:** local model translates the statement; the
  symbolic engine finds and records the proof; Lean verifies it.
- **Interface/repair comparison:** unrestricted versus truly grammar-constrained
  statement output, and bounded repairs using actual structural findings.
- **Diagnostic reference-assisted arm:** provide the audited formal statement
  to the model, as the geometry work did, to distinguish translation failures
  from prover limitations. Label the extra information explicitly.
- **Secondary construction arm:** if a new hypothesis warrants it, the model
  proposes auxiliary sets/maps/paths consumed by the prover. Compare with fixed
  or random proposals at matched search budgets.
- **CPU-only control:** human-audited formal input plus the same symbolic engine.
  Use it to measure the backend and the cost/value of model involvement.

Model-guided rule ranking is a possible later extension, not a substitute for
replicating the existing statement-translation route.

Match model, task, seeds, limits, engine and acceptance policy where possible.
Different hardware, model sizes, mathematical languages and datasets mean this
is a method replication in a new domain, not a numerical reproduction of the
geometry benchmark.

## Faithfulness and success

A Lean proof establishes the formal statement it was given. It does not prove
that an English problem was translated faithfully.

Report separate stages: parseable translation, structurally admissible statement,
faithful statement, symbolic proof found, and final Lean acceptance. Do not
collapse those into one success count.

Follow the existing side protocol's separation: judge translation faithfulness
against the English/reference statement before inspecting proof outcomes.
Initially this may require human/reference assessment. Clearly disclose it.
Sampled graphs can expose some false statements, but cannot establish universal
truth or complete translation faithfulness.

Online repair feedback should initially be limited to structural and domain
checks. If the reference statement or exact reference-mismatch information is
fed back, label the condition reference-assisted and do not compare it as an
unassisted natural-language translator.

Count all model calls, including any extra grammar-formatting call, thinking,
sampling and repairs. Report token usage, search and verification time, and
task-level end-to-end success. Preserve rejected outputs and avoid double-counting
shared initial generations.

A main-run success requires an attributable model output, faithful interpretation,
and a verified proof. The existing CPU-only success remains a separate result.

## Current evidence and boundaries

The 14 earlier direct-proof and whole-plan local-model calls produced no accepted model proof. The
human-plan controls and bounded CPU search passed Lean for weak_duality. These
establish useful components and historical baselines; those earlier results
alone do not demonstrate the model-translation pipeline described above.

The canonical task, rule checker and Lean gate remain the authority for this
development theorem. Any broader statement support or added trusted rule library
needs an explicit, reviewed extension rather than a silent relaxation.

The statement frontend, constrained runner, and lineage-preserving pipeline are
implemented. See [the frozen pilot protocol](../experiments/weak_duality_statement_v1/PROTOCOL.md).
The [completed pilot](WEAK_DUALITY_STATEMENT_EXPERIMENT.md) obtained two faithful,
Lean-accepted model translations out of four trajectories. All six calls cost
7,841 input and 6,181 output tokens. This demonstrates the connection on one
known theorem; no broader performance claim follows.

The constrained request uses the official Ollama JSON-schema format interface:
[structured outputs](https://docs.ollama.com/capabilities/structured-outputs) and
[generate API](https://docs.ollama.com/api/generate). The schema is also included
in the prompt. Both free drafting and constrained formatting are model calls,
so both costs belong to the same trajectory.


## Matching-projections extension

The [four-route comparison](MATCHING_PROJECTIONS_RESULTS.md) now evaluates
direct Lean, mathematical hints, free translation and grammar translation on
matching_projections with three seeds per mode. The overall research objective
is a no-training correctness/cost comparison; no workflow is a predetermined
winner. V2 statements support endpoint images and conjunctions. The optional
unused_symbols_v2 policy removes only unused universal finite-set binders;
its initial posthoc replay is reported separately from the strict results.


## Bounded continuation result

The [no-examples structural-feedback experiment](WEAK_DUALITY_STRUCTURE_REPAIR_RESULTS.md)
reuses actual initial responses and returns only Python structural errors to the
model, stopping at the first valid statement. Seven new calls recovered one
faithful, Lean-accepted translation in thinking mode. Cumulative success was 1/6
at 29,760 tokens, with 13,446 newly spent. Format validity alone reached 5/6.
The mathematical audit remained separate and never supplied repair feedback.
The next method question is whether such feedback beats fresh sampling at a
matched budget; this single-theorem diagnostic does not answer that question.


## Fresh-sampling control result

The [matched maximum-budget fresh control](WEAK_DUALITY_FRESH_RESAMPLE_RESULTS.md)
reused the same initial outputs, supplied no earlier output/error, and varied
seeds on a registered schedule. It accepted zero of six at 43,918 cumulative
tokens. Its historical seven-new-call prefix also accepted zero at 31,378,
compared with repair's one success at 29,760. No fresh translation passed the
independent faithfulness audit, so no fresh search or Lean call occurred.
Fresh input was shorter but output/attempt costs outweighed that saving.
The evidence concerns these complete policies on a development theorem; seed
schedules differ, and neither generality nor a pure feedback-text effect follows.

## Frozen-policy transfer across three lemmas

The [prospective transfer](KONIG_TRANSFER_RESULTS.md) uses actual model translations
of submatching_projections, submatching_cover_bound and expanded_left_cover_bound.
Only new task contracts, registrations and actual-statement adapters were needed;
the grammar/guide, mathematical rules, search algorithm and final checker stayed
fixed. Human controls establish backend feasibility, not model success.

Across eighteen paired task-mode-seed cohorts, one shot and structural repair
each accept 3/18; fresh resampling accepts 5/18. Cumulative costs are 50,775,
102,160 and 96,248 tokens respectively. All five separately generated successful
outputs pass actual search and Lean. Six further accepted policy rows reuse
initial results; unique inference spending is 147,633 tokens over 55 real calls.

Repair improves data-format validity but adds no faithful translation. Fresh
adds two valid translations of submatching_cover_bound; the expanded-left-cover
task remains unsolved by the model despite a successful human backend control.
The structural-only stopping rule does not continue after structurally valid
mistranslations. That boundary and the conservative offline reference audit
remain visible. The observed reversal from the earlier weak-duality result
motivates broader evaluation; it does not prove universal superiority.


## Seed-matched feedback diagnostic

The [follow-up](KONIG_SEED_CONTROL_RESULTS.md) keeps the same model-required
translation/search/Lean route and matches repair's retry seeds to the retained
fresh policy. It changes only the repair schedule; it does not expand the guard
or feed mathematical reference errors.

The 13 new calls consume 39,565 tokens and add no faithful translation. Matched
repair remains 3/18 at 90,340 cumulative tokens; all accepted outcomes are
reused initials, and no new search or Lean run occurs. Structure validity reaches
17/18. Fresh remains 5/18 at 96,248 pooled, and is cheaper as well as more
accurate within thinking mode. This strengthens the observed distinction between
format compliance and theorem preservation on these known tasks, without
establishing general superiority or isolating error wording from context.


## Common preservation checklist

The [matched one-shot study](KONIG_PRESERVATION_RESULTS.md) adds ordinary guidance
inside the model's single translation call. It does not change the data language,
guard, search rules or Lean verification. Actual model outputs still determine
the facts and goal consumed by the backend.

Guidance yields 2/18 full successes at 50,307 tokens versus the original 3/18 at 50,775.
The two new proofs cover submatching_cover_bound and expanded_left_cover_bound;
both pass actual search and independent Lean checks. All three original
successful cohorts regress. This reinforces the need to record paired losses
as well as gains. The common checklist remains optional and developmental;
no reference answer or semantic audit error was supplied to the model.
