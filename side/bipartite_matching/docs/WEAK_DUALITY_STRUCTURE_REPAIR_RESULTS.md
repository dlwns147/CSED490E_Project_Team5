# Weak duality: structural feedback without translation examples

Completed 2026-11-30 (Asia/Seoul). This is a development continuation on one
known theorem, not held-out evaluation.

Bounded Python structural-error feedback recovered one faithful, Lean-verified
translation: thinking seed 1. Cheap mode remained 0/3; thinking improved from 0/3
to 1/3. Structural validity increased from 1/6 to 5/6. The improvement cost
13,446 additional tokens; the cumulative six-trajectory policy cost is 29,760.
This demonstrates one recoverable interface error, not token savings or general
method superiority.

## What ran

The [protocol](../experiments/weak_duality_structure_repair_v1/PROTOCOL.md)
and [frozen manifest](../experiments/weak_duality_structure_repair_v1/protocol.json)
were committed before new inference. Implementation commit: 113b6c0.
Preregistration commit: f3472f4. The comparison ran at that preregistered revision.

1. Reuse the exact six initial no-examples v2 responses; verify their requests,
   raw responses, usage, source hashes, model identity and guard findings.
2. For each of the five structural failures, send the previous final output and
   its actual Python structural error back to the same local model.
3. Keep the original mode, seed, base prompt, v2 language, sampling and per-call
   token cap. Allow at most three new calls and stop at first structural validity.
4. Audit whether the actual model statement preserves the original mathematics.
   This offline reference-based audit never supplies feedback to the model.
5. For faithful output only, compile its assumptions/goal, search in Python,
   check the certificate, export Lean and run the unchanged full proof audit.

The sixth initial response was already structurally valid but unfaithful. It
received zero new calls. Semantic failure after a valid repair also caused no
further repair: this condition supplies structural errors only.

The pinned model was qwen3:4b-q4_K_M, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
under Ollama 0.40.19. Context 16384; temperature 0.6, top_p 0.95, top_k 20;
seeds 0, 1, 2. Cheap cap 2048, thinking cap 8192 including thinking. No examples,
grammar formatter, mathematical/API guidance or training was added. Search
rules, acceptance policies and Lean sources remained unchanged.

## Comparison with the retained one-shot conditions

Each row represents three trajectories. Repair rows include their original
generation and every repair, including failures. The example and no-example
rows are retained historical controls, not newly generated calls.

| Condition | Mode | Final accepted | Structure valid | Calls | Input | Output incl. thinking | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Examples, one shot | Cheap | 0/3 | 3/3 | 3 | 4,446 | 433 | 4,879 |
| No examples, one shot | Cheap | 0/3 | 0/3 | 3 | 3,474 | 623 | 4,097 |
| No examples + structural repair | Cheap | 0/3 | 2/3 | 8 | 10,497 | 1,732 | 12,229 |
| Examples, one shot | Thinking | 0/3 | 2/3 | 3 | 4,434 | 6,362 | 10,796 |
| No examples, one shot | Thinking | 0/3 | 1/3 | 3 | 3,462 | 8,755 | 12,217 |
| No examples + structural repair | Thinking | 1/3 | 3/3 | 5 | 6,171 | 11,360 | 17,531 |

Compared with no-examples one-shot, cheap cumulative cost increased by 8,132
tokens with no proof gain; thinking increased by 5,314 tokens and gained one
accepted trajectory. No condition has established broad superiority. Cheap
failure must not be ranked as an effective solver merely because it is cheaper.

| Complete cohort | Structure valid | Faithful | Search found | Lean accepted |
| --- | ---: | ---: | ---: | ---: |
| Examples, one shot | 5/6 | 0/6 | 0/6 | 0/6 |
| No examples, one shot | 1/6 | 0/6 | 0/6 | 0/6 |
| No examples + structural repair | 5/6 | 1/6 | 1/6 | 1/6 |

The overall final success rate changed from 0/6 to 1/6 (16.7%); in thinking mode
it changed from 0/3 to 1/3 (33.3%). These are descriptive counts on decoding seeds
of one theorem, not estimates across independent mathematical problems.

## Incremental and cumulative cost

| Cost scope | Calls | Input | Output | Total |
| --- | ---: | ---: | ---: | ---: |
| Reused initial no-examples calls | 6 | 6,936 | 9,378 | 16,314 |
| Newly incurred repairs | 7 | 9,732 | 3,714 | 13,446 |
| Complete repair policy | 13 | 16,668 | 13,092 | 29,760 |

Only seven of the allowed fifteen new calls were needed. Cheap mode used five
new calls (8,132 tokens); thinking used two (5,314). No call hit its output cap,
failed at infrastructure level or had unknown usage. No actual feedback was
clipped. All thinking and failed calls count.

Do not add the no-examples baseline again to the repair total: those initial
calls are shared. The retained examples plus the complete repair policy comprise
19 unique calls costing 45,435 tokens, of which only 13,446 were newly incurred.

The successful trajectory alone cost 6,865 cumulative tokens, including 2,293
for its repair. Reporting only that success would omit failed seeds: the complete
thinking arm spent 17,531 per accepted trajectory, and both modes together spent
29,760 for one accepted trajectory. These are development-cohort accounting
ratios, not expected costs on unseen theorems.

The live continuation loop took about 53.00 seconds, including checking.
Cumulative model-call wall time, including the historical initial calls, was
139.26 seconds. New model calls took about 47.39 seconds. The final Lean check
took 5.46 seconds. The existing backend report's generation_wall_seconds field
covers the continuation controller only; use the comparison ledger's cumulative
model timing for cumulative comparisons.

## Paired trajectories and failure mechanisms

| Mode, seed | Examples total | No-examples initial | Repairs | New tokens | Cumulative tokens | Final outcome |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Cheap 0 | 1,656 | 1,373 | 3 | 4,872 | 6,245 | Structure rejected |
| Cheap 1 | 1,590 | 1,362 | 1 | 1,630 | 2,992 | Faithfulness rejected |
| Cheap 2 | 1,633 | 1,362 | 1 | 1,630 | 2,992 | Faithfulness rejected |
| Thinking 0 | 3,579 | 2,993 | 1 | 3,021 | 6,014 | Faithfulness rejected |
| Thinking 1 | 3,876 | 4,572 | 1 | 2,293 | 6,865 | Accepted by Lean |
| Thinking 2 | 3,341 | 4,652 | 0 | 0 | 4,652 | Faithfulness rejected |

Cheap seed 0 returned the same candidate byte-for-byte in all three repairs.
Its single-item conjunction repeatedly failed the 2-4 comparison requirement.
Because the latest answer/error and fixed seed were unchanged, all three repair
requests were identical. This is an observed limitation of the registered
policy; the run was not adaptively changed to avoid those costs.

Cheap seeds 1 and 2 added another inequality to satisfy the conjunction-length
check. They produced identical structurally valid outputs, containing reversed
weak duality and an invented second inequality. Passing a structural constraint
can change the theorem rather than fix its representation.

Thinking seed 0 added the missing matching field but kept the wrong graph
relationship: the matching predicate referred to M as its own graph while the
cover referred to E. Thinking seed 2 already had this kind of semantic mismatch
and correctly received no structural feedback.

Unused universal declarations L and R were removed by the registered
unused_symbols_v2 audit in cheap seeds 1/2 and thinking seed 0. Their mathematical
errors remained and they were rejected. No symbols were removed in the success.

## The successful repair, step by step

Thinking seed 1 initially represented the correct objects, matching and cover,
and the intended inequality, but used an unsupported goal key:

```json
{"predicate": "card_le", "left": ["M"], "right": ["CL", "CR"]}
```

The actual Python error returned to the model was:

> Goal comparison requires exactly: left, relation, right.

The new model response changed the goal to:

```json
{"relation": "le", "left": ["M"], "right": ["CL", "CR"]}
```

The matching premise still linked M to graph E; the cover premise still covered
E. The final statement passed strict faithfulness without unused-symbol removal.
This was an actual model-generated correction, not a posthoc human edit or
substitution of the reference.

Python then searched for a derivation of |M| <= |CL| + |CR|. It found a 17-node
certificate after 550 rule-binding attempts, 52 accepted facts and seven rounds
(about 0.00283 seconds). The rule checker and deterministic exporter produced the
Lean proof. The model supplied the translated statement and correction; Python
performed proof search.

The full Lean gate accepted parsing, elaboration, exact target type and fresh
independent kernel replay. The axiom set was propext, Quot.sound and
Classical.choice. The reference proof module was unavailable to the candidate.
The search report's lean_verified=false describes the search-only stage; the
subsequent pipeline report records lean_verified=true and final ACCEPTED.

Inspect the exact accepted [model statement](../experiments/weak_duality_structure_repair_v1/evidence/think-s1-statement.json)
and exported [Lean proof body](../experiments/weak_duality_structure_repair_v1/evidence/think-s1-proof.leanproof).
These are archived observed outputs, not inputs or new reference assistance.

## Project-aligned interpretation

This is meaningful as a mechanism diagnostic: an observable schema error blocked
a mathematically aligned translation, and one feedback call recovered a complete
verified result. It also reveals a more important limit: structural compliance
does not ensure faithful mathematics. Four of five structurally valid final
outputs still failed the original task.

The [repository alignment review](PROJECT_ALIGNMENT_REVIEW.md) compares this
work with experiments outside side. Their common objective is exact correctness
at low all-attempt cost. Existing work already tests visible-error repair and
fresh retries; repair sometimes improves accuracy without its predicted token
savings. Prior Lean compiler-feedback experiments also underperformed fresh
second attempts, subject to their recorded prompt-format caveat. Our structural
DSL feedback acts at a different stage, but is not automatically a new result.

The broader project prioritizes output tokens. Its preregistered secondary mean
utility, 100 * accepted_fraction - 0.5 * mean_output_tokens / 1000, is:

| Condition | Mode | Mean cumulative output | Mean utility |
| --- | --- | ---: | ---: |
| Examples | Cheap | 144.33 | -0.0722 |
| No examples | Cheap | 207.67 | -0.1038 |
| Structural repair | Cheap | 577.33 | -0.2887 |
| Examples | Thinking | 2,120.67 | -1.0603 |
| No examples | Thinking | 2,918.33 | -1.4592 |
| Structural repair | Thinking | 3,786.67 | 31.4400 |

The positive thinking score follows from one success; it is not statistically
established general superiority. Human-engineered language rules, conservative
reference-based faithfulness auditing and the symbolic backend are disclosed
assistance, even when they consume zero model tokens.

All three registered predictions were observed: at least four valid statements
(actual five), at least one thinking success (actual one), and lower cumulative
cheap cost. These weak diagnostic predictions are not a research benchmark.

The next useful experiment is a budget-matched fresh-sampling policy, frozen
before new generations, to distinguish feedback benefit from more opportunities.
Then freeze the frontend and evaluate independently chosen held-out theorem
families with fair direct/API baselines and problem-level uncertainty. Further
variants on this repeatedly tuned single theorem alone cannot establish the
main research claim. General Konig and stronger proof-search tasks remain open.

## Validation, artifacts and reproduction

Sixteen new focused tests and sixty related CPU tests passed before inference.
An independent read-only audit verified all 117 frozen source hashes, all six
initial snapshots, all seven exact repair requests, actual-response binding,
stop conditions and raw cumulative/incremental usage. Existing backend sources,
initial outputs and historical comparison records were unchanged.

The [tracked results](../experiments/weak_duality_structure_repair_v1/results.json)
include per-round feedback findings, candidate/response hashes, exact token
accounting, final statements, accepted Lean evidence and hashes of raw artifacts.
Full prompts, responses and thinking remain in ignored runs/statements; the
comparison ledger is runs/comparisons/weak-duality-structure-repair-v1/ledger.json.

The continuation CLI requires those original raw baseline artifacts; a fresh
Git checkout contains compact evidence, not the ignored full run archive.
Preserve or transfer the raw archive to reproduce the exact continuation.
Existing run IDs intentionally cannot be overwritten; a future repetition needs
a new protocol/IDs and separately accounted calls.

All persisted documentation is English. Work remains under side/bipartite_matching
on codex/side-work; sibling files are preserved and no push was performed.
