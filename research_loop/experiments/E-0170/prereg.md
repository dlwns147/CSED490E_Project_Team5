# Preregistration — premise-witness priority diagnostic on unseen theorems

**In plain words**: A model writes several formal versions of an English theorem, and we discard those a small graph disproves. We ask whether preferring a version whose every assumption is needed ever rescues a theorem that simpler choices get wrong. No rescue would end this idea here; several would justify a properly sized test.

- Type: diagnostic
- Target claims: C-0306
- Code change: small
- Depends on: none
- Actions: win → preregister a sized confirmation of the same rule on a new theorem family; kill → park premise-deletion ranking, and add another survivor selector only if symbol coverage leaves an observed headroom of at least 0.05
- Retry because: E-0167's gate could not pass for any data, its grader rejected 3 correct translations among 71 survivors, and it charged first survivor for all 8 samples. This run repairs these and uses unseen theorems.
- Rival mechanism: the rule's account is that wrong survivors leave a stated assumption unused, so priority rescues theorems. The rival, seen in development, is that wrong survivors omit the ambient graph and pass the witness test, so there are no rescues and switches are neutral or harmful.
- Threshold basis: 0.05 is the smallest gain taken to justify the rule. With 0 rescues in 64 theorems the exact one-sided 95% upper bound is 0.046; with 1 rescue it exceeds 0.05.
- Size: unit = theorem; 64 unseen admitted theorems (36 never-generated held-out and 28 admitted but unselected), 8 translations each. Discordance is unknown (0 of 12 changed in development). Chance of the exclusion if the true rescue probability is 0 / 0.01 / 0.02: 1 / 0.53 / 0.27. A signal needs a net gain of at least 4 of 64. This is not powered to confirm.
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/fl.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/fl_run.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/fl_prove.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/gen.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/pool.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/analyze167.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/gpu_lane.sh`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/teammate_d5cb40a/`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/inputs/manifest.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/results/pool_candidates.json`, `~/SJ/POSTECH/nlp_data/rloop_raw/E-0167/gen_dev.jsonl`, `~/SJ/POSTECH/nlp/poc/slurm/job.sh`, `~/SJ/POSTECH/nlp/poc/start_server.sh`, `~/SJ/POSTECH/nlp_data/mf2f/`, `~/SJ/POSTECH/nlp_data/elan/`
- Start from: copy E-0167 code. Write `code/analyze.py` from `analyze167.py` with the grades, selectors, stopping costs, candidate-specific Lean check and a `--only ID` flag. Build the 64-theorem manifest from the old held-out rows plus the unselected admitted rows of `pool_candidates.json`.
- One-item command: `~/venvs/bfcl/bin/python experiments/<this E-id>/code/analyze.py experiments/E-0167/inputs/manifest.json ~/SJ/POSTECH/nlp_data/rloop_raw/E-0167/gen_dev.jsonl "$(mktemp -d)" --only T056` (from `host/rloop`, as a CPU job)
- Expected fields: per candidate: finish reason, veto, all-witnessed, covers-all-names, strict grade, renamed-only flag, theorem-equivalence grade, old grade; per theorem and arm: submitted hash, Lean result, samples scanned, tokens
- Question (one sentence): Does premise-witness priority rescue any theorem, and does it rise above the first-survivor and symbol-coverage frontier at matched tokens?

## Machine-readable predictions
```predictions
- claim: C-0306
  metric: rescue_share_upper95
  group: premise_priority
  direction: below
  threshold: 0.05
  why: "A net gain of 0.05 is excluded on this panel."
  p: 0.55
- claim: C-0306
  metric: frontier_gain_ci_low
  group: premise_priority
  direction: above
  threshold: 0.0
  why: "The rule is above the baseline frontier at matched tokens."
  p: 0.07
- claim: C-0306
  metric: frontier_gain
  group: premise_priority
  direction: above
  threshold: 0.05
  why: "The observed gain is large enough to follow up."
  p: 0.06
- claim: C-0306
  metric: residual_headroom_upper95
  group: symbol_coverage
  direction: below
  threshold: 0.05
  why: "Symbol coverage leaves no worthwhile room for another survivor selector."
  p: 0.35
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0306 (premise-witness priority) | at least 4 net rescues in 64 | no rescues; any switches neutral or harmful |

## Design
- Model: gain over first survivor = P(rescue) − P(regression) ≤ P(rescue) ≤ P(first survivor wrong and some survivor among 8 faithful).
- Manipulated: selection rule on identical ordered samples: first survivor; premise-witness priority (first all-witnessed survivor, else first survivor); symbol coverage (first survivor using every named set after unused symbols are erased, else first survivor).
- Controlled: Qwen3-4B, E-0167 prompt and sampling settings, sample indices 0–7.
- Tokens: each rule stops at its first qualifying sample; a fallback is charged for every sample scanned.
- Strongest baseline: the frontier of one-shot, first survivor with 1–8 samples, symbol coverage with 1–8 samples, and their matched-cost mixtures. Priority uses 8 samples at most. The equal-8-sample contrast with first survivor is reported as the mechanism diagnostic.
- Strict grade (primary), keeping set names:
  - Normalise both statements: erase unused symbols; rewrite `matching(E,M)`, E≠M, as `subset(M,E)` and `matching(M,M)`; deduplicate assumptions; ignore order and comparison orientation.
  - Equal normal forms are faithful.
  - Otherwise, a graph assignment where the joint assumptions or the conclusion differ (all 2+2, then sampled 3+3) means unfaithful.
  - Anything else is unresolved; a written equivalence argument may resolve it.
  - The old renaming-based match never makes a statement faithful.
- Ambiguous labels: unresolved statements, and strict-unfaithful ones that match after a consistent renaming of all sets (the same theorem mathematically), are counted as potential rescues for the exclusion and against the method for the signal.
- Theorem-equivalence grade (secondary): as strict, after removing from the reference each inclusion into a set that is absent from the candidate and appears in the reference only as the larger side of inclusions.
- Success = strict-faithful and the submitted statement itself is proved in Lean.
- Split: the 12 old theorems are `dev` (replay and sanity only); the 64 unseen are `heldout`.
- Gate: at least 59 unseen theorems with all 8 generations; below that the exclusion cannot occur, so report infeasible.
- Known-answer tests, built on T056:
  - The split form is faithful and not all-witnessed.
  - The H-dropping form is strict-unfaithful, equivalence-faithful, all-witnessed and not covering.
  - Swapping H and F everywhere is flagged renamed-only.
  - Moving the conclusion from T to F is unfaithful and not renamed-only.
  - Priority on [split, dropped] picks dropped; coverage on [dropped, split] picks split.
  - The upper bound for 0 events in 64 is 0.046 ± 0.001.
- Smoke: run the one-item command, then generate 2 unseen theorems and inspect the rows before releasing the other shards.
- Limits: one synthetic family, not a random sample; admission requires every reference assumption to be needed, which favours the rule; set names come from the generator; no larger-model arm.

## Metrics
- Primary: rescue_share_upper95 = exact (Clopper–Pearson) one-sided 95% upper bound on the share of theorems where priority succeeds and first survivor at 8 samples fails, ambiguous cases included. Because priority costs at least as much as first survivor, this also bounds its gain over the frontier.
- frontier_gain: priority success minus frontier success at priority's mean tokens. frontier_gain_ci_low: 2.5th percentile of 10,000 paired theorem bootstraps, recomputing the frontier each time.
- residual_headroom_upper95: the same exact bound on the share where symbol coverage fails but some survivor succeeds.
- Secondary: rescues, regressions, accuracy–tokens points, all three grades, truncation, failure kinds.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| rescue bound < 0.05 | a 5-point gain is excluded at one-sided 95% on this panel | park, not refuted | stop this rule |
| frontier gain ≥ 0.05 and its lower end > 0 | signal | unchanged | sized confirmation |
| neither | imprecise | unchanged | report counts; no third run without a new contrast |
| gate or known-answer test fails | infeasible | unchanged | report why |

## Budget
- Max GPU-hours: 2 (512 translations, about 1.8M tokens, in 4 shards)
- Max wall-clock: 12 h

## Pseudocode
```
build the 64-theorem manifest; check no id is in dev
known-answer tests; one-item T056 replay with Lean
smoke 2 unseen theorems; generate the rest, 8 samples each
veto, witnesses, coverage, grades; apply rules at budgets 1..8
Lean-check distinct submissions; adjudicate unresolved labels
frontier, bounds, bootstrap; per_unit.jsonl; metrics.json
```
