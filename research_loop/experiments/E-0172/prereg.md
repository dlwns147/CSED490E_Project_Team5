# Preregistration — countermodel repair versus fresh draw after the first veto

**In plain words**: When a small graph disproves a model's formal statement, we can show the model that graph and ask for a correction, or simply let it try again. We compare the two at the same total token limit.

- Type: poc
- Target claims: C-0315
- Code change: new
- Depends on: none
- Actions: win → confirm on a second family and compare with the trained translator of C-0314; kill → keep plain resampling and drop countermodel feedback
- Retry because: none
- Rival mechanism: anchoring, or merely getting a second attempt. Anchoring predicts repair does no better than a fresh draw on the same triggered theorems and tends to keep the previous misreading; it may raise survival without raising faithfulness.
- Threshold basis: 0.07 end to end is the smallest gain taken to justify a feedback turn (about 0.14 on triggered theorems if half trigger). With 128 theorems and an assumed s_D of 0.28 (not measured), MDE = 2.80 × 0.28 / √128 = 0.069.
- Size: unit = theorem; 128 non-isomorphic evaluation theorems, 2 wordings, 4 paired continuation replicates, averaged within theorem. Precision gate on 24 development theorems: require 2.80 × s_D / √128 ≤ 0.07 and an expected trigger rate of at least 0.25; otherwise report infeasible.
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0170/code/`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/pool.py`, `~/SJ/POSTECH/nlp/poc/start_server.sh`, `~/SJ/POSTECH/nlp/poc/slurm/job.sh`
- Start from: E-0170 code. New: generator with two wordings (same specification as the C-0314 design, built by this run; the two panels are not assumed identical), witness extraction in `fl.analyse`, repair prompt and sequential policy.
- One-item command: none
- Expected fields: per theorem, wording, replicate and arm: trigger position, witness, every call's tokens and finish reason, veto, grades, Lean result, submitted statement
- Question (one sentence): After the first veto, does countermodel feedback buy more faithful Lean-proved submissions than another draw?

## Machine-readable predictions
```predictions
- claim: C-0315
  role: win
  metric: end_to_end_gain
  group: repair
  vs: fresh
  direction: above
  threshold: 0.07
  why: "The feedback turn gives a worthwhile gain."
  p: 0.2
- claim: C-0315
  role: win
  metric: end_to_end_gain_ci_low
  group: repair
  direction: above
  threshold: 0.0
  why: "The paired gain is resolved."
  p: 0.25
- claim: C-0315
  role: win
  metric: frontier_gain_ci_low
  group: repair
  direction: above
  threshold: 0.0
  why: "Repair lies above the first-survivor frontier at matched tokens."
  p: 0.2
- claim: C-0315
  role: kill
  metric: end_to_end_gain_ci_high
  group: repair
  direction: below
  threshold: 0.07
  why: "A worthwhile repair gain is excluded."
  p: 0.45
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0315 (repair helps) | repair beats fresh draw by at least 0.07 end to end | no gain, or more survivors without more faithful submissions |

## Design
- Panel: 24 development and 128 evaluation theorems, admitted as veto-free, search-found and Lean-proved, without a premise-necessity requirement.
- Policy: sample until a survivor. At the first disproved sample before any survivor, branch once: one repair turn, or one fresh draw. Both branches then continue with identical fresh seeds until a survivor or the cap. Untriggered theorems follow the same path in both arms and count as zero difference.
- Token cap: primary B = mean tokens of first survivor at cap 4 on development theorems; caps 2 and 8 reported. Every input and output token is charged; a call that would exceed the cap yields no submission.
- Repair prompt: the original prompt, the previous final statement, and the concrete assignment making all its assumptions true and its conclusion false. No reference statement or grade is shown.
- Witness check: re-evaluate every stored assignment; a non-reproducing witness is a blocking error.
- Strongest baseline: the fresh-draw arm, plus first survivor at caps 1–8 and their mixtures. All are with-check.
- Grading, wording audit and unresolved labels: equivalence grade primary, strict beside it, unresolved reported both ways; Claude hand-audits up to 40 discordant pairs and 30 wordings with their gold statements.
- Known-answer tests: T056 grader tests pass; a planted false statement returns a valid witness; a planted 0.07 paired gain is recovered.
- Smoke: 2 theorems end to end.

## Metrics
- Primary: end_to_end_gain with 95% theorem-clustered interval, and frontier_gain.
- Secondary: the same difference on triggered theorems, trigger rate, survival after repair, faithful share, tokens, truncation, no faithful survivor, missed faithful survivor, proof-search failure on faithful statements.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| all win rows met | feedback adds value on this family | supported only after audit | confirmation |
| kill row met | gain of 0.07 excluded | refuted in this scope | keep resampling |
| neither | imprecise | unchanged | report counts |
| trigger, precision or sanity gate fails | infeasible | unchanged | report why |

## Budget
- Max GPU-hours: 8
- Max wall-clock: 24 h

## Pseudocode
```
generate and admit panel; freeze
tests; smoke
development: sample, branch, grade; set cap, apply precision gate
evaluation: shared prefix, branch pairs, shared continuation seeds
Lean, grading, hand audit, frontier, bootstrap
```
