**Kill on the registered rule.** The veto-trained student had 125 faithful, Lean-proved outputs in 512 draws (24.41%). The valid-sample student had 114/512 (22.27%). The paired gain was **2.15 percentage points**. Its 95% theorem-bootstrap interval was **−2.15 to +6.64 points**. The observed advantage is inside the noise, and the upper bound excludes the preregistered worthwhile gain of 10 points.

| Registered comparison | Gain | 95% theorem-bootstrap interval | Decision |
|---|---:|---:|---|
| Veto student minus valid-sample student | +2.15 points | −2.15 to +6.64 | Upper bound triggers kill |
| Veto student minus untrained frontier at matched tokens | +0.73 points | −4.28 to +5.39 | Neither frontier row met |

**Independent interval check.** In `per_unit.jsonl`, the paired theorem differences of −0.50, −0.25, 0, +0.25, +0.50 and +0.75 occurred 6, 25, 62, 25, 7 and 3 times. These give a mean of 0.02148 and a paired standard error of 0.02219. The approximate 95% paired *t* interval is −2.24 to +6.54 points, yielding the same decision. For the frontier, the recorded bootstrap recomputes the token-matched comparison in each replicate. The untrained one-shot mean was 110/512 (21.48%), and the frontier reached 23.68% at the veto student’s mean token count.

**Coverage and controls.** All 128 evaluation theorems contributed both wordings and both draws for each student. The untrained stream had all 2,048 requested draws, and gpt-oss-20b had 512 outputs across the same 128 theorems. The development precision gate passed on 24 theorems with an estimated minimum detectable effect of 5.91 points. The registered rival was implemented correctly. Both students trained on the same 346 source IDs selected from 400 training theorems, with seed 0, three epochs, and 66 optimizer steps. Target tokens differed by 2.63%, within the 5% tolerance. The generator deduplicated classes before splitting. I found zero evaluation reference classes among the training candidate classes. Development completions were used for a post-training diagnostic.

**Scoring and provenance.** The production evaluation job read the processed generation shards. Applying its faithful-equivalence and Lean-success rule to the candidate records reproduces the arm totals. The original normal-form shortcut ignored symbol types and awarded false positives. The typed regrade changed two development labels and one evaluation base-stream label. Both registered evaluation intervals stayed unchanged. The later blinded Codex review covered 40 student disagreements and 30 wording/gold pairs. Crediting its one additional veto success raises the gain to 2.34 points, with the upper bound still at 6.64. This review occurred after the arm totals existed and used a different reviewer from the preregistered Claude review.

The primary generation, training, scoring and analysis runs have logs and successful ledger entries, including log-backed corrections for teacher and training jobs initially recorded with `rc 1`. Failed attempts have identifiable replacements. The later typed regrade and review sensitivity analysis lack corresponding `rc 0` job-and-log entries. That provenance gap affects the supplementary checks. The primary kill row is independently recoverable from the logged evaluation.

```audit
pass: true
verdict: kill
interval: "Veto minus valid +2.15 percentage points, 95% theorem-bootstrap interval [-2.15, +6.64]. Veto minus frontier +0.73 points, interval [-4.28, +5.39]."
blocking: []
nonblocking:
  - "The original scorer ignored symbol types in normal-form matches. The typed correction leaves both registered evaluation intervals unchanged."
  - "The blinded review used Codex after arm totals existed. Its one disputed success leaves the kill threshold satisfied."
  - "The later typed regrade and review sensitivity analysis lack corresponding rc 0 ledger entries and logs."
```