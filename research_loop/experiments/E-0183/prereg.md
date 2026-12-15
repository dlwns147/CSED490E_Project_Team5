# Preregistration — Premise-conditioned witness search versus the existing generator

**In plain words.** The veto can only remove a wrong translation if the instance generator finds a case where its premises hold and its goal fails. We compare a generator that builds instances satisfying the candidate's premises with the existing generator, at equal CPU time. This shows whether better refutation coverage ever changes which translation is submitted.

- Type: poc
- Target claims: C-0327, C-0326
- Code change: new
- Depends on: none (run only if prereg 1 step 0 reports unresolved witnesses that could flip a selection)
- Actions: win → replace the generator inside the veto and rerun prereg 1 policies with it; kill → keep the existing generator and report that its coverage is not the limit.
- Retry because: E-0174 and E-0177 both ended without a decision on C-0326 (E-0177 cross-fitted Y 0.404 [0.275, 0.550]; V(32)−V(8) CI [−0.043, 0.080] on the as-is arm), and neither measured verified witnesses per CPU second. The new contrast is a premise-first constructor against the existing mixed generator at equal CPU time, which decides whether refutation coverage limits selection.
- Rival mechanism: the existing mixed generator already finds equally many witnesses at equal CPU time, so yield per CPU second is within 10% and no submission changes.
- Threshold basis: 25% relative yield is about the smallest gain that would justify changing a generator; the 10% kill band is the expected run-to-run variation at 8 draws per theorem, which is measured by repeating the existing generator with new seeds.
- Size: unresolved candidate statements from prereg 1 across the 111 theorems; the number is set at run time, and fewer than 3 flipped theorems is recorded as imprecise, not killed.
- Inputs: experiment/code/fp/dsl.py; experiment/code/fp/process.py; experiment/results/answer_time_classes.json; experiment/results/per_unit.jsonl
- Start from: experiment/code/fp/dsl.py generator branches; add a premise-first constructor.
- One-item command: none
- Expected fields: per candidate: witnesses found, CPU seconds including failed searches, validation under actual semantics, submitted class under each generator.
- Question (one sentence): At equal CPU time, does premise-conditioned search find more verified witnesses than the existing generator and change any submitted translation?

```predictions
- claim: C-0327
  role: win
  metric: verified_witnesses_per_cpu_second
  group: premise_conditioned
  vs: existing_generator
  relative: true
  direction: above
  threshold: 0.25
  why: "at least 25% more verified refuting witnesses at equal CPU time"
  p: 0.4
- claim: C-0327
  role: kill
  metric: verified_witnesses_per_cpu_second
  group: premise_conditioned
  vs: existing_generator
  relative: true
  direction: below
  threshold: 0.10
  why: "less than 10% more witnesses means the existing generator already has the coverage"
  p: 0.3
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0327 premise-conditioned search beats random instances | yield up at least 25%; some submissions change | yield within 10%; no submission changes |

## Design
- Manipulated variable: instance generator.
- Controlled variables: stored draws, selector, CPU budget including failed searches.
- Strongest simple baseline: the existing mixed random-and-superset generator at the same CPU time.
- Model / data: stored candidate statements; no model calls.
- Seeds / independent items: unresolved candidates from prereg 1; generator seeds repeated 5 times.
- Known-answer / sanity test: the matching(M,M) example with M outside E must be refuted by both generators when given that instance.

## Metrics
- Primary: verified witnesses per CPU second.
- Secondary: theorems whose submission changes; witnesses failing validation.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Win met | generator coverage is a limit | C-0327 promoted | rerun prereg 1 with it |
| Kill met | coverage is not the limit | C-0327 refuted | P |
| Neither | imprecise | unchanged | park |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 CPU-hours

## Pseudocode
```
for candidate in unresolved: run existing generator for T seconds; run premise-first search for T seconds
validate witnesses under the candidate's own semantics; recompute the submission
```
