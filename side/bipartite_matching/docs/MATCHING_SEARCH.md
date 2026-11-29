# Algorithmic Proof Search for Weak Duality

## Meaning of "search"

A proof-search algorithm chooses applicable inference rules, derives new facts,
and keeps their justifications until it reaches a requested conclusion. It is
not enumerating concrete graphs or testing whether the theorem happens to hold
on examples.

For example, from `MR ⊆ M` and `M ⊆ E`, subset transitivity gives
`MR ⊆ E`. A later rule combines that fact with the cover hypothesis and
negative left-cover membership to prove that the right endpoints of MR lie in CR.
The algorithm must find the necessary premises before that rule can apply.

[matching_search.py](../scripts/matching_search.py) now implements this stage
using the existing symbolic language and rule checker. The first recorded
algorithm-generated plan passed the unchanged Lean gate.

## The search state and candidate vocabulary

Start from the fixed roots E, M, CL, CR, hM, hC. The current policy considers four
auxiliary sets:

- Edges of M whose left endpoint is in CL.
- Edges of M whose left endpoint is not in CL.
- Edges of M whose right endpoint is in CR.
- Edges of M whose right endpoint is not in CR.

These are symbolic definitions over arbitrary finite sets. The engine does not
load either human plan or reference proof, and it does not call a language model.

The four candidate constructions are deliberate human domain knowledge. This
first experiment explores how to compose the available rules; it is not an
unrestricted search over all mathematical definitions.

## How the loop works

1. Take a snapshot of all currently known typed terms and facts.
2. Enumerate candidate bindings for each of the 13 rules. Type/kind pools avoid
   some impossible combinations; the existing rule inference function checks
   the remaining side conditions.
3. Skip previously tried bindings. Reject inapplicable ones. If an application
   derives a new conclusion, retain it with the rule and premise references.
4. Repeat with the enlarged knowledge set.
5. On deriving the exact goal, trace its dependencies backward and retain only
   the necessary ancestor nodes.
6. Revalidate that extracted plan, export it to Lean, and apply the unchanged
   exact-statement kernel gate.

Thus a candidate rule application is not a whole candidate proof. Many rejected
bindings are expected during enumeration and are not software failures.

The engine shares inference-rule code with the Python checker; that is not an
independent mathematical soundness argument. The independently replayed Lean
proof remains the final authority.

## Bounds and stopping

The search is deterministic for its configured rule/side order. It deduplicates
equal conclusions and repeated bindings. To prevent unlimited arithmetic
growth, add_bounds only combines inequalities whose two sides are single
cardinality expressions. Filters are limited to the four constructions above.

Default limits are 5,000 attempted bindings, 128 new conclusions excluding the
six roots, 20 snapshot rounds, and 10 wall seconds.

- `FOUND`: a Python-valid plan reaches the exact goal; Lean has not necessarily
  verified it yet.
- `ACCEPTED`: the optional final Lean gate succeeded.
- `SATURATED`: the allowed bounded construction/rule closure produced no new facts.
- `BUDGET_EXHAUSTED`: a configured resource limit stopped search.

The last two statuses do not disprove the mathematical theorem. The search does
not guarantee the shortest proof or completeness outside its stated fragment.

## Observed control results

The implementation and [protocol](../experiments/weak_duality_search_v1/PROTOCOL.md)
were committed as `b725a93` before these recorded controls.

| Control | Attempts | New conclusions | Rounds | Result |
| --- | ---: | ---: | ---: | --- |
| Full rule set | 550 | 52 | 7 | Found a 17-node plan; Lean ACCEPTED |
| cover_image disabled | 398 | 35 | 7 | SATURATED, no plan |
| Attempt budget = 1 | 1 | 1 | 1 | BUDGET_EXHAUSTED, no plan |

The full search classified 496 bindings as inapplicable and two as duplicate
conclusions. Its 52 admitted conclusions include set definitions, not just
propositions. Only 17 were ancestors of the goal.

Search took 0.003629 seconds; the existing Lean verification took 5.719214 seconds.
The outer run took 5.736045 seconds. These are one-machine development-control
timings, not a broad performance benchmark.

The accepted plan uses the left-cover partition, restricted endpoint
injectivity, image containment, cardinality bounds, partition equality, and
addition. Its first node IDs contain gaps after extraction because unnecessary
search discoveries were removed.

The two negative controls emitted no plan and invoked no Lean checker.
All 12 CPU unit controls passed, including reverse-side enumeration, deterministic
output, resource limits, valid ancestor extraction, and absence of file reads
inside the search function.

The compact [results record](../experiments/weak_duality_search_v1/results.json)
binds source, plan, and Lean output hashes. The audit confirmed exact target type,
kernel replay, and only the allowed foundational axioms.

## Relation to the model experiments

The [four local-model plan attempts](WEAK_DUALITY_PLAN_MODEL_EXPERIMENT.md)
all failed JSON parsing. This algorithmic control does not repair those outputs
and is not counted as model success.

The search condition uses zero local-model input/output tokens, but it relies on
human/assistant engineering of the rule library, candidate constructions, and
search policy. That engineering cost is not captured by a zero-token figure.

The important architectural change is that Python now both **finds** a derivation
and **records** it, while the existing checker/exporter/Lean pipeline validates
the result. This supplies the counterpart of the original geometry workflow's
domain-specific search stage.

## Reproduce

From the existing lab directory:

```bash
cd /home/maz2r/projects/CSED490E_Project_Team5/side/bipartite_matching
.venv/bin/python scripts/matching_search.py --run-id my-search-01 --check
```

Use a fresh ID. Search artifacts are saved under `runs/search/<id>/`; the
exported proof and Lean reports use `runs/plans/<id>/` and
`runs/proofs/<id>-check/`.

Negative controls:

```bash
.venv/bin/python scripts/matching_search.py --run-id my-search-no-cover-01 --disabled-rule cover_image --check
.venv/bin/python scripts/matching_search.py --run-id my-search-budget-01 --max-attempts 1 --check
```

Their nonzero exit status is expected. To run fast controls:

```bash
.venv/bin/python -m unittest discover -s tests -p 'test_matching_search.py' -v
```

## Role in the model-required workflow

The user requires real model involvement in primary research experiments. This
CPU-only implementation is now the backend/control for
[the existing side-style translation route](MODEL_REQUIRED_WORKFLOW.md). Its
success is not the final research direction. The statement frontend now consumes
model-translated statements, assesses their faithfulness, and supplies the
compiled context and goal to this search backend. The original zero-model
control and its recorded source hashes remain historical results.

## What can improve next

A model can rank applicable rule choices or propose useful auxiliary objects,
while Python maintains references and checks every step. Such a guided-search
experiment needs its own budget and comparison to this deterministic baseline.

For more difficult matching theorems, extend the vocabulary to alternating paths,
path flipping, reachability and cover constructions. Choosing those objects and
pruning unhelpful rule combinations is where domain expertise can improve the
search. General Kőnig remains a pending theorem; this pilot proves weak duality.


## Matching-projections task extension

The search now accepts an explicit task. The original weak_duality vocabulary,
counts and historical result remain unchanged. matching_projections uses the
generic matching_injective, image_card and and_intro rules, with bounded
enumeration of atomic equality conjunctions. It discovers a five-node certificate
in six attempts over three rounds and exports through the unchanged Lean gate.
See [the walkthrough](MATCHING_PROJECTIONS_WALKTHROUGH.md) and
[model comparison](MATCHING_PROJECTIONS_RESULTS.md). CPU controls remain separate
from actual model-statement results.
