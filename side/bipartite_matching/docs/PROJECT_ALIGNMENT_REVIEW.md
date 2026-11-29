# Project alignment and limits of the matching proof pilot

Reviewed on 2026-11-30 (Asia/Seoul), using the checked-out repository's records.
This is a comparison with existing project evidence, not an external literature
review or a new experimental result. It does not change any registered run.

## Assessment

The current work is meaningful as a **development experiment about a specific
failure stage**: can a fixed local model correct an invalid formal translation
using observable structural errors, and does the additional inference buy a
faithful, kernel-checked theorem at an acceptable cumulative token cost?

This matches the project's accuracy-versus-cost question. It does **not yet**
establish a broadly effective method, novelty, or superiority over the
project's other approaches. The matching work has repeatedly examined two
related helper theorems, and the current controlled comparison concerns one
known development theorem. Three decoding seeds do not create three
independent mathematical problems.

## What the broader project is trying to establish

[PROJECT.md](../../../PROJECT.md), section 1, asks for exactly right answers
from LLMs at the lowest cost. It permits proofs and optimization problems and
asks where to spend a budget: thinking, sampling, search, other models, or
tools. Its primary reported cost is output tokens; the project utility is
100 times correctness minus 0.5 times thousands of output tokens.

Section 4 requires numerical predictions and a decision rule before a decisive
run, accuracy together with cost, raw-output inspection, and at least three
seeds with 95% intervals over problems for positive claims. It also asks for
fair standard-benchmark baselines and an explicit account of the hardest open
gap. More prompt variants, more seeds, or more plumbing alone are not a
research contribution.

Our input-plus-output accounting answers the user's full-inference-cost
question. Keep the two components separate and retain output tokens explicitly
so results can also be interpreted using the project's metric. Token counts
are not a measurement of electricity, elapsed GPU time, or human engineering
effort.

## Existing experiments outside side

| Project evidence | What it tested and recorded | Implication for this pilot |
| --- | --- | --- |
| [HO6 and HO7](../../../docs/prereg/PREREG_HO.md), sections beginning at lines 425 and 462 | A model receives its failed program and visible execution/checker evidence; a repaired answer is checked before further escalation. Costs include the original attempt and subsequent calls. HO7 reported accuracy improvements, but its predicted large token saving was refuted. | Structural-error feedback is an instance of the project's existing check-and-repair question. Improvement and token saving are separate claims. |
| [HO-TR](../../../docs/prereg/PREREG_HO.md), section beginning at line 1052 | Repair of a failed thinking attempt was compared with a fresh thinking retry across 16 model/benchmark cells and three seeds. The predicted cost savings were refuted. | Compare feedback with an equally funded fresh attempt; comparison only with a single attempt confounds feedback with additional chances. |
| [PROOF-R](../../../docs/prereg/PREREG_PROOF.md), lines 128-158 | On miniF2F first-attempt failures, compiler-error repair solved 11 of 107 Goedel cases versus 22 for a fresh second attempt, and 5 of 112 DeepSeek cases versus 13 fresh. The report explicitly notes that the Goedel revision prompt did not use its native self-correction format. | Lean error feedback has already been explored here and was not automatically beneficial. The current structural-DSL error stage is narrower and different; it needs evidence rather than an assumed advantage. |
| [Proof examples](../../../docs/prereg/PREREG_PROOF.md), lines 112-126 | Similar verified proof examples did not improve total solved statements for the tested general models. | A worked example is a candidate aid, not an established universal remedy or a novel method by itself. |
| [Project agent results](../../../PROJECT.md), section 2 | An inflated gain was withdrawn when native function-calling improved the baseline; a public specialized checkpoint outperformed the proposed method. | Baselines must use appropriate interfaces and prompting. A weak convenient baseline cannot establish a good method. |

The executable repair loop is [poc/run_repair.py](../../../poc/run_repair.py).
Its prompt includes the task, previous program, and failure evidence.
[poc/analyze_ho7.py](../../../poc/analyze_ho7.py) aggregates seeds and bootstraps
over problems. These are concrete methodological precedents, rather than a
requirement to reuse the same source files or to train a model.

The root proof study used 244 miniF2F statements and examined sampling and
thinking frontiers, including specialized provers. Its results are broader
than our two-helper-theorem development work. Their recorded percentages are
not directly comparable to our success fractions because tasks, models,
interfaces, and assistance differ.

## What the matching experiment can and cannot show

The [matched no-examples result](WEAK_DUALITY_NOEXAMPLES_V2_RESULTS.md) used
local qwen3:4b-q4_K_M, seeds 0, 1, and 2, and fixed cheap/thinking budgets.
Five of six candidates failed structure; the remaining candidate failed
faithfulness by dropping the relationship between the matching and the graph.
None reached search or Lean.

That localizes a real bottleneck: generating a representation that both follows
the language and preserves the mathematics. A structural repair can fix an
encoding error without fixing a changed assumption. Therefore the success
criterion must remain the full chain:

English task -> actual model translation -> structure -> faithfulness ->
Python proof search -> checked certificate -> Lean kernel acceptance.

Only observable structural errors belong in the requested feedback. The
reference statement and its mismatch verdict must not become an unreported
answer source. A structurally valid or Lean-provable mistranslation is not a
correct answer to the original question.

The canonical faithfulness audit uses a trusted task specification. The proof
search uses human-designed rules and a deliberately restricted language.
Those are useful controlled components, but success would not establish
general automatic understanding of arbitrary English theorems. Human reference
controls establish backend feasibility and remain separate from model success.

Current trials can support a statement such as: "Under this frozen interface,
these seeds repaired this failure stage at this cost." They cannot yet support
"this is the cheapest accurate method for combinatorial proofs." Repeated
development on the same statements, task-specific assistance, a small local
model, and a tiny problem population all limit that inference. Merely increasing
model size would not resolve the research question.

## A bounded next research progression

1. Complete the requested maximum-three-repair experiment without changing its
   acceptance gates. Report stage transitions, accepted trajectories, all
   original-plus-repair input/output costs, and failures. Treat zero successes
   as failure even when token spending is lower.
2. Before claiming feedback helps, preregister a fresh-resampling control with
   the same model, initial cohort, allowed extra calls, output caps, and
   stopping/acceptance policy. Report actual cumulative costs; equal caps do
   not guarantee equal realized cost. Any cost-frontier comparison must use
   only candidates actually generated under its stated budget.
3. State the hard gap precisely: preserving graph/matching/cover assumptions
   while producing a checkable formal statement. Freeze the frontend and
   assistance using development problems, then evaluate on an independently
   chosen, held-out collection of related theorem families. Do not choose
   held-out statements after inspecting model outcomes or silently broaden
   search rules to solve them.
4. Compare direct Lean generation, translation plus search, structural repair,
   and fresh resampling under disclosed assistance and budgets. A pretrained
   proof-specialized model used only for inference is compatible with the
   no-training objective if resources permit. Read and record the nearest
   related work before claiming a new method.
5. Report paired accuracy/cost comparisons and uncertainty across problems,
   not only seeds. Separate structure, faithfulness, search, and kernel
   failures. If repair only improves schema acceptance, call it interface
   improvement rather than mathematical reasoning improvement.

The immediate experiment is justified as a controlled diagnostic. The next
substantive question is whether the method resolves a recurring faithfulness
or inference-cost bottleneck on unseen problems against strong, fairly funded
alternatives. An endless sequence of hints on weak_duality would not answer
that question.
