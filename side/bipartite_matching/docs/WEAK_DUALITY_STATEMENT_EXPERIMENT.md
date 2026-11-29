# Weak-Duality Statement Translation Pilot v1: Results

Observed 2026-11-29 (Asia/Seoul). This is a development integration pilot on one
known theorem and one seed per mode, not a broad benchmark or novelty claim.

## Outcome

Two of four model-translation trajectories passed the full route:
English theorem -> real local-model statement -> structural validation ->
offline faithfulness audit -> symbolic search -> certificate -> Lean kernel audit.
Both successful trajectories used thinking mode. The model translated the
statement; the Python engine found the proof.

All six actual model calls cost **7,841 input tokens and 6,181 output tokens**,
including the two constrained-formatting calls and all failures. No structural
repair was used, because both formatted statements passed the structural guard
on their first round. Translation faithfulness was checked before proof outcomes
and was never supplied as model repair feedback.

## Why the direction changed

Earlier conditions asked the model to produce a complete Lean proof or a complete
JSON proof graph. A later CPU-only control searched for a proof without model
involvement. Those remain useful comparisons, but neither is the primary
translation-based route in the original geometry work.

The implementation now follows the method in
[side/geo_translate.py](../../geo_translate.py) and
[side/README.md](../../README.md): the model expresses the problem in a small
declarative language; guarded symbolic search finds a derivation; a separate
checker and Lean verify it. In grammar mode, a free draft is followed by a second
real constrained model call, and both costs count.

The domain adaptation is explicit. Matching uses typed finite sets and predicates
instead of points and geometric constructions. Its online guard checks structure,
sorts, references and prohibited assumed goals. It does not reproduce geometry's
numerical diagram-realizability check. Its initial offline faithfulness test is
conservative agreement with the audited weak-duality statement, not a general
natural-language equivalence solver.

## Frozen design and validation

- [Protocol](../experiments/weak_duality_statement_v1/PROTOCOL.md) and
  [input hashes](../experiments/weak_duality_statement_v1/protocol.json).
- Implementation commit: 79330d78dd81c4923963a62fcdaf61bc395db733.
- Preregistration commit: 955d1c8; all model calls used this clean code state.
- Model: pinned Qwen3 4B Q4_K_M, official raw Qwen3 template, local Ollama 0.40.19.
- Seed 0 in every independently generated trajectory. Cheap cap 2,048 output
  tokens; thinking cap 8,192. Schema formatter is a separate nonthinking,
  temperature-zero call capped at 1,024 tokens.
- Model input: English task, definitions and a generic statement language/schema.
  No reference JSON, Lean target, reference proof, partition hint, proof plan,
  or faithfulness-mismatch feedback.
- The generic grammar permits wrong statements. It constrains representation,
  not the mathematical answer.
- Structural repair limit: two additional rounds in grammar arms only.
  The registered maximum was 14 calls; actual usage was six.
- 186 relevant CPU unit/regression tests passed, including 47 new statement
  tests. A new human-reference statement control also passed actual search and
  Lean. Its cost and success are excluded from model results.
- The fixed theorem, Basic-only imports, certificate checker, full-term parser,
  isolated compilation, independent kernel replay and axiom policy are unchanged.

## Per-trajectory results

Input and output tokens include every call in that row. Output counts include
thinking as reported by the runtime.

| Condition | Model calls | Input tokens | Output tokens | Structure | Faithfulness | Lean |
| --- | ---: | ---: | ---: | --- | --- | --- |
| Free output, cheap | 1 | 1,247 | 193 | Rejected | Not evaluated by pipeline | Not run |
| Free output, think | 1 | 1,243 | 2,724 | Passed | Passed | ACCEPTED |
| Grammar + structural-repair allowance, cheap | 2 | 2,697 | 386 | Passed | Rejected | Not run |
| Grammar + structural-repair allowance, think | 2 | 2,654 | 2,878 | Passed | Passed | ACCEPTED |
| Total | 6 | 7,841 | 6,181 | 3/4 | 2/4 | 2/4 |

The free cheap candidate used an unsupported symbol type, "matching", instead of
the set type "edges". Inspection also found a reversed inequality. The grammar
formatter corrected the type but retained the wrong conclusion,
|CL| + |CR| <= |M|, and retained the extra L/R finite-set declarations. The offline audit
rejected it before search. Its first reported mismatch is the extra declarations;
the reversed inequality is an independent substantive error.

Both thinking candidates expressed the intended matching and cover assumptions
and |M| <= |CL| + |CR|. Each candidate was linked to its actual completed model
response by hashes; the compiler built normalized search roots from that data.
No failed output was replaced by the human reference.

For each successful candidate, the engine attempted 550 rule bindings over seven
rounds, admitted 52 new conclusions, and extracted a 17-node proof. Search took
about 0.004 seconds; Lean verification took 4.705 and 4.776 seconds respectively.
Both audits reported exact target agreement and independent kernel replay, with
only propext, Quot.sound and Classical.choice as foundational axioms.

| Condition | Model API time (s) | Generation/setup wall time (s) | Lean time (s) |
| --- | ---: | ---: | ---: |
| Free cheap | 5.928 | 9.829 | Not run |
| Free think | 27.617 | 27.625 | 4.705 |
| Grammar cheap | 9.243 | 9.257 | Not run |
| Grammar think | 33.866 | 33.878 | 4.776 |

Generation/setup took 80.588 seconds in total; backend processing took 9.539
seconds. Startup/cache effects can influence these timings. One-time environment
installation, reference development, and engineering work are not included as
inference cost; they are necessary infrastructure, not model reasoning.

## Historical comparison

These are adaptive development conditions with different prompts, representations,
and assistance. The table is descriptive; it does not isolate a causal method
effect. In particular, the current system gives the symbolic engine reusable
rules and a limited construction vocabulary instead of asking the model to
invent the entire proof.

| Historical condition | Calls | Input tokens | Output tokens | Accepted model proofs |
| --- | ---: | ---: | ---: | ---: |
| Direct Lean, no hint | 2 | 1,462 | 8,517 | 0 |
| Partition hint, no repair | 2 | 1,904 | 7,687 | 0 |
| Partition hint + repairs, including initial hinted calls | 8 | 9,802 | 25,423 | 0 |
| Whole-plan JSON v1 | 2 | 3,182 | 3,524 | 0 |
| Whole-plan JSON v2 | 2 | 3,482 | 1,966 | 0 |

There were **14 distinct historical calls**, totaling 17,928 input and 39,430
output tokens with no accepted model proof. Do not add the hint-only row again
when using the cumulative repair row. Across those historical calls and this
pilot, the accounting is 20 distinct calls, 25,769 input and 45,611 output tokens.

The previous CPU-only search succeeded with zero model tokens. It already had the
formal statement as input. The new pilot adds a checked model translation of the
English input; it does not demonstrate that the model accelerates symbolic search.
Both successful new trajectories used the same search effort.

## Prediction verdict and limits

- Predicted at least two structurally valid trajectories: observed three.
- Predicted at least one faithful, Lean-accepted grammar trajectory: observed one.
- Predicted any faithful translation would be proved within budget: observed two
  of two, each accepted by Lean.
- End-to-end connection: demonstrated on weak duality.
- Benefit of structural repair: untested in actual runs; no repair was triggered.
- Benefit of grammar for final success: no improvement observed in these paired
  one-seed trajectories; only the cheap candidate's syntax/type was repaired.
- Broad superiority, generalization, and proof of general Kőnig: not established.

The faithfulness gate accepts only alpha-renaming, order changes and commutation
of the cover-cardinality sum for this task. It may reject mathematically
equivalent encodings or redundant premises. It uses an audited reference policy
offline; it is not a label-free translation verifier.

## Next bounded experiment

Keep the primary model-to-symbolic-to-Lean route. Before claiming a method gain,
register at least three seeds and additional theorem inputs. Extend the typed
statement/goal language and checked rules explicitly for related tasks such as
matching_projections, cover_monotone and disjoint_matching_union; the current
adapter only supports weak_duality and must not silently accept other targets.

Compare free translation, grammar-only and grammar-plus-structural-repair in
separate arms if attributing their effects. Keep exact-reference mismatch
feedback out of the unassisted arms. A reference-assisted diagnostic can be
separately registered, following the existing side experiments.

Model-proposed auxiliary sets or search ranking remain secondary hypotheses.
They need their own matched-budget comparison, especially because the current
weak-duality backend is already fast. A broader result must include original-task
faithfulness, all failures and cumulative tokens, and independent Lean acceptance.

## Artifacts and reproduction

Small, committed results with source/artifact hashes:
[results.json](../experiments/weak_duality_statement_v1/results.json).

Raw requests, final responses, thinking and candidate statements remain ignored
under runs/statements/wd-stmt-v1-*. Pipeline reports and pre-search faithfulness
verdicts are under runs/statement_pipeline/*-proof; proof certificates and audit
reports are under runs/plans/ and runs/proofs/.

Use fresh IDs; existing artifacts are never overwritten:

~~~bash
python scripts/statement_model.py --mode think --seed 0 --run-id my-free-think-01
python scripts/statement_pipeline.py --generation-run-id my-free-think-01 --run-id my-free-think-01-proof

python scripts/statement_model.py --mode think --seed 0 --grammar --max-repairs 2 --run-id my-grammar-think-01
python scripts/statement_pipeline.py --generation-run-id my-grammar-think-01 --run-id my-grammar-think-01-proof
~~~

The first command in each pair only translates and structurally checks. The
second binds the real output, audits faithfulness, searches, checks the derivation,
exports Lean and runs the kernel gate. Export alone never counts as success.
