# Preregistration — E-xxxx (id assigned by the engine): failure classes of non-thinking translation draws on stored development data

**In plain words:** In the previous run (E-0179), non-thinking Qwen3-4B draws never produced a faithful formal statement in 768 tries, while thinking-mode draws did. We do not know whether that is a fixable surface problem (a prompt or format mismatch, a few recurring mistakes) or whether faithful meaning really needs reasoning tokens. We read the stored draws and classify how they fail, with no new generation. A concentrated, mechanical failure pattern justifies designing a repaired non-thinking arm; a diffuse pattern lets us close the idea.

- Type: diagnostic
- Target claims: C-0322, C-0316, C-0320
- Code change: small
- Depends on: none
- Actions: win (failures are concentrated and mechanical) → design one repaired non-thinking arm on fresh development theorems only, with the 128 held-out theorems untouched; kill (failures are diffuse) → kill C-0322, record that reasoning tokens buy faithful meaning here, and keep thinking-mode retries.
- Retry because: the registered E-0179 test (held-out accuracy of a non-thinking policy) stopped at its power gate and cannot decide, and its development data already puts the gap far beyond the kill margin. This run is a different measurement, namely failure classes on the same stored draws, and it changes the expected decision between "repair" and "kill". Held-out is not rerun.
- Rival mechanism: (R1) a surface or template mismatch: the translator prompt was tuned for thinking mode, so non-thinking failures concentrate in a few mechanical classes (a dominant guard error class, a dominant omission class such as the missing ambient graph) and a repaired prompt could help. (R2) binding needs reasoning: wrong survivors spread over many classes with no dominant one. The two predict opposite top-class shares on the same 108 wrong survivors and the same 622 guard failures.
- Threshold basis: a draw-level share is clustered by theorem. With at least 12 theorems contributing wrong survivors and a per-theorem share SD of about 0.35, MDE ≈ 2.80·0.35/√12 ≈ 0.28, which is below the 0.30 gap between "concentrated" (top-class share ≥ 0.70) and "diffuse" (≤ 0.40). The SD and the number of contributing theorems are recomputed from the stored data in step 0; if fewer than 12 theorems contribute or the MDE exceeds 0.30, the result is labelled imprecise and nothing is promoted. Shares between 0.40 and 0.70 count as mixed and lead to the kill action only if the other row is also not concentrated.
- Size: 24 development theorems (2 wordings each, clustered within theorem), 1,728 stored draws, of which 768 non-thinking, 192 thinking and 768 forced-closed. The units are theorems; draws within a theorem are not independent. All numbers are descriptive with 95% theorem-clustered bootstrap intervals. The 128 held-out theorems are not read.
- Inputs: `E-0179/results/dev_an/candidates.jsonl` (1,728 rows: mode, key, status, guard_ok, survives, faithful, strict, lean_ok, tokens), `~/SJ/POSTECH/nlp_data/rloop_raw/E-0179/dev_all.jsonl` (raw model text per draw, with prompt and completion tokens), `E-0179/inputs/manifest.json` (reference statements and wordings, split field), `E-0179/code/grading.py`, `E-0179/code/fl.py`, `E-0179/code/fl_run.py`, `E-0179/code/analyze179.py`, `E-0179/code/teammate_d5cb40a/` (guard, unmodified).
- Start from: `E-0179/code/analyze179.py` (draw loading and keys) and `E-0179/code/grading.py` (`nf`, `split_matchings`, class function); new `an_fail.py` adds a guard-error classifier (re-running the guard to read its own error string) and a premise-level diff of a candidate against its reference.
- One-item command: `python E-0179/code/an_fail.py --raw ~/SJ/POSTECH/nlp_data/rloop_raw/E-0179/dev_all.jsonl --cands E-0179/results/dev_an/candidates.jsonl --manifest E-0179/inputs/manifest.json --n 1 --out /tmp/x.json` (new script, written in this run; smoke on 2 theorems first).
- Expected fields: per draw `{theorem_id, wording, mode, guard_error_class, survivor_diff_class, class_id, wrong_survivor}`; per theorem the wrong-survivor class counts and the within-theorem pairwise collision rate.
- Question (one sentence): Among non-thinking Qwen3-4B draws on the 24 development theorems, are the guard failures and the unfaithful survivors concentrated in one mechanical class (a fixable surface problem) or spread across many (consistent with needed reasoning)?

## Machine-readable predictions
```predictions
- claim: C-0322
  metric: guard_top_class_share
  group: nothink
  direction: above
  threshold: 0.70
  why: "One guard error class (for example the goal type error) holding at least 70% of the 622 non-thinking guard failures would point to a mechanical, repairable cause."
  p: 0.65
- claim: C-0322
  metric: survivor_top_class_share
  group: nothink
  direction: above
  threshold: 0.70
  why: "One omission class (for example the missing ambient graph) holding at least 70% of the 108 unfaithful survivors would mean the wrong meanings are one repairable mistake rather than diffuse binding errors."
  p: 0.40
- claim: C-0320
  metric: survivor_top_class_share
  group: nothink
  direction: below
  threshold: 0.40
  why: "A top-class share of at most 40% means wrong meanings are diffuse, so repeated drawing cannot help and reasoning tokens are the likely cause."
  p: 0.35
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| R1: the non-thinking deficit is mechanical (C-0322 stays alive) | guard top-class share ≥ 0.70 and survivor top-class share ≥ 0.70 | at most one of the two shares reaches 0.70 |
| R2: binding needs reasoning (C-0320 diffuse wrong meanings; C-0322 dies) | survivor top-class share ≤ 0.40 and the within-theorem collision rate of wrong survivors is low | survivor top-class share ≥ 0.70 |

## Design
- Manipulated variable: none (read-only analysis of stored draws); the comparison is across arms (non-thinking vs thinking vs forced-closed draws) on the same theorems.
- Controlled variables: guard, veto and grader exactly as stored (unmodified teammate code d5cb40a); no new generation.
- Strongest simple baseline: thinking-mode draws on the same theorems (47 survivors, 42 faithful), which give the class rates to compare with; a random-label permutation of class labels across draws gives the null for the collision rate.
- Model / data: Qwen3-4B draws on 24 dev theorems from the E-0172 panel (sets from `E-0179/inputs/manifest.json`, split = dev). This is a selected subset of one synthetic family and licenses no population claim.
- Seeds / independent items: 24 theorems; draw seeds are those stored.
- Known-answer / sanity test: (a) recounting the stored non-thinking draws must reproduce 768 draws, 622 guard failures, 38 vetoed, 108 survivors, 0 faithful, exactly (tolerance 0, since these are counts from stored rows); (b) a planted test: the diff function applied to a reference statement with its ambient-graph premise deleted must return "missing premise", with two roles swapped "binding swap", and the reference itself "identical". (c) Claude hand-audits 30 randomly chosen automatic survivor labels; agreement must be at least 80%, else the classes are redefined before any share is reported.

## Metrics
- Primary: top-class share of non-thinking guard failures; top-class share of non-thinking unfaithful survivors (with theorem-clustered 95% intervals and the number of contributing theorems).
- Secondary: within-theorem pairwise collision rate of wrong survivors against the permutation null; survivor precision by mode (non-thinking, thinking, forced-closed); input versus output tokens per arm, so a cached-prefix price can be read off later. Kept separate: guard failures, vetoed draws, wrong survivors.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| both top-class shares ≥ 0.70, gate met | the non-thinking deficit is mostly mechanical and plausibly repairable | none (C-0322 stays hypothesized) | design a repaired non-thinking arm on fresh dev theorems |
| survivor top-class share ≤ 0.40 | wrong meanings are diffuse; reasoning is the likely cause | propose kill C-0322 (reviewer must endorse; held-out registered test never ran); support for C-0320 | keep thinking-mode retries; stop the non-thinking line |
| shares between 0.40 and 0.70, or the gate failed | mixed or imprecise | none; park C-0322, no rerun | continue other T18 claims |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 hours of CPU and Claude time (about 600 stored draws need class labels; the guard re-run is seconds per draw).

## Pseudocode
```
load candidates.jsonl, dev_all.jsonl, manifest.json; join on key (theorem, wording, rep, sample)
step 0: recount (known-answer a); count contributing theorems and per-theorem SD (gate)
for each draw with guard_ok == false: re-run guard, record its error string -> guard_error_class
for each draw with survives and not faithful: diff(candidate, reference) via nf/split_matchings
    -> classes {missing premise (ambient), extra premise, binding swap, goal change, other}
known-answer (b); hand audit of 30 survivor labels (c)
per mode: top-class share with theorem-clustered bootstrap; wrong-survivor collision rate vs permutation null
write per_unit.jsonl (split: dev) and metrics.json
```
