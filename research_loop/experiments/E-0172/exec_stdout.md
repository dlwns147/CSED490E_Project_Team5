# E-0172 exec report: countermodel repair versus fresh draw after the first veto

Question: after the first disproved sample, does showing the model a concrete countermodel buy more faithful Lean-proved submissions than another draw, at the same token cap?
Panel: 24 dev + 128 evaluation pairwise non-isomorphic theorems of the teammate's matching language (d5cb40a), each in 2 wordings, built by code/panel.py (204 admitted of 216 candidates: veto-free,
search-found, Lean-proved, both wordings the same class); manifest inputs/manifest.json sha256 e3f2f1d7...88d3. Code copied from E-0170 (fl.py, fl_run.py, fl_prove.py, grading.py, gen.py, gpu_lane.sh,
teammate d5cb40a unmodified), new: panel.py, wit.py (witness extraction and re-evaluation), gen172.py, an172.py, sanity172.py.
Design as run: 4 independent replicates per theorem and wording, 6 fresh Qwen3-4B thinking draws each (E-0167 prompt, 8192 cap, T 0.6, top_p 0.95, top_k 20; seeds tagged E0172); the trigger is the
first structure-valid vetoed sample before any survivor; at trigger position n both arms use sample n+1 (fresh arm: the fresh draw; repair arm: one repair call with the original prompt, the previous
final statement and the concrete assignment making all its assumptions true and its conclusion false, no reference shown) and then the same continuation samples n+2, ...; token cap B = mean tokens of
first survivor at 4 draws on the evaluation split run (dev-locked value 10,379; evaluation recomputed 9,962; caps 2 and 8 reported); every input and output token charged; a call exceeding the cap
yields no submission. Success = equivalence-faithful survivor proved in Lean (strict beside it). Evaluation: 1,024 units, 6,144 fresh draws (22.76M tokens) and 359 repair calls (2.12M tokens), Slurm RTX 3090
(profile gpu24, docker route, 6 + 2 shards), Lean/countermodel/grading on cpu.
Checks: smoke (2 theorems end to end) passed; known-answer tests (results/sanity_test.json): T056 grader tests pass, a planted false statement returns a valid witness, every witness re-evaluates
(0 failures on 70 dev and 359 evaluation repair requests), a true statement has no witness, a planted 0.07 paired gain is recovered, the cap blocks an overlong call.
Gate (dev, 24 theorems, 192 units): trigger rate 0.385 (>= 0.25), paired SD 0.086 -> MDE at 128 theorems 0.021 (<= 0.07): passed; evaluation trigger rate 0.388, SD 0.088.

Results (128 evaluation theorems, equivalence grade; theorem = unit, mean over 2 wordings and 4 replicates; results/eval_an/summary.json):
| cap (tokens) | fresh draw success (tokens) | repair success (tokens) | end-to-end gain [95% CI] | frontier gain [95% CI] |
|---|---|---|---|---|
| primary 9,962 | 0.337 (7,870) | 0.298 (7,997) | -0.039 [-0.055, -0.024] | -0.084 [-0.104, -0.066] |
| cap 2 = 6,370 | 0.215 (5,685) | 0.204 (5,699) | -0.011 [-0.019, -0.004] | -0.075 [-0.090, -0.061] |
| cap 8 = 12,419 | 0.385 (9,094) | 0.345 (9,348) | -0.040 [-0.057, -0.023] | -0.089 [-0.113, -0.068] |
Strict grade: primary 0.292 vs 0.254 (gain -0.038 [-0.053, -0.023]); the sign and size are the same. First-survivor frontier (samples 1..6, no cap): 0.176 at 3.7k, 0.313 at 6.4k, 0.397 at 8.4k, 0.449 at 10.0k, 0.499 at 11.3k, 0.546 at 12.4k tokens.
Triggered units (397 of 1,024; 359 with a repair sample): repair call survives the veto in 11.4% (fresh draw: 23.4%); faithful survivor 9.2% (fresh 18.7%); mean tokens 5,919 per repair call (fresh 3,507); the repair keeps the
vetoed statement's class in 77.7% of cases (a fresh draw: 16.4%): anchoring. The vetoed sample itself was equivalence-faithful in 0 cases (the veto never discards a faithful statement here).
Failure modes over the 6,144 fresh draws: 3,423 structure-guard failures, 1,126 vetoed, 1,136 faithful survivors, 452 unfaithful survivors, 7 unclosed thinking; repair calls: 304 vetoed again, 41 survivors, 9 guard failures, 5 unclosed.
Both readings of the registered rows: win rows (gain >= 0.07; ci_low > 0; frontier_gain_ci_low > 0) are not met; the kill row (end_to_end_gain_ci_high < 0.07) is met (-0.024).
Deviations: 6 fresh draws per unit (the caps need at most 4 draws), so 38 of the 397 triggered units had trigger position > 3 and no repair call; they follow the same path in both arms (difference 0), a bound of at most +0.037 on the
gain even if every one had been rescued, which does not reach the 0.07 line; the primary cap is recomputed on the evaluation units (9,962; dev-locked 10,379) and both are reported; 3+3 and other checker settings as E-0170; 2 wordings are
treated as clustered within theorem; matched-cost mixtures are the hull of the first-survivor points with the fresh arm; the 40-pair discordant audit was not done (grades are deterministic; 30 wordings audited by Claude, 30 of 30 agree, results/hand_audit.json).
Raw: nlp_data/rloop_raw/E-0172. GPU-h: 6.94 (engine records for jobs from 05:05 to 06:15 were wrong; those hours are estimated from job log start and end times: dev 0.99, evaluation draws 4.80, repair 0.81, smoke 0.18).

## Fix round 1 (audit: logic) -- locked cap, path reachability, discordant-submission audit
1. Cap: the primary cap is now the development-locked value 10,379.2 tokens (mean first-survivor tokens at 4 draws on the 24 development theorems), not the evaluation-derived 9,962 (round 0 files: results/eval_an_round0_evalcap/). Replay at the locked cap (results/eval_an_locked/summary.json; metrics.json and per_unit.jsonl rebuilt from it).
2. Reachability (code/fix172.py, results/reach.json): at the locked cap, the 38 triggered units without a repair call all have cumulative tokens through the trigger sample at or above the cap, so a repair call could not have started inside the cap: 0 reachable; the 83 untriggered units whose 6-draw pool had no survivor all already consume at least the cap: 0 reachable; no triggered unit (fresh or repair path) ends with an exhausted pool below the cap. No generation was needed, and no unit's fresh path was assigned to both arms to fill a reachable gap.
3. Discordant submissions (code/audit172.py, results/audit_summary.json): 81 of 1,024 units have different submitted statements in the two arms at the locked cap; their 78 distinct submissions were audited. Sound labels: 57 faithful (55 by normal-form equality after unused-symbol erasure, 2 by ambient-object drop), 1 unfaithful by an exact witness (the grader's finite agreement was refuted). 20 stay UNRESOLVED (17 the grader called unfaithful and an exact comparator (all 2+2 graphs, exact projection of ambient symbols) finds no witness for; 3 finite-model agreement only): equivalence of these is not proved, so they are counted both ways.
Registered rows, before (round 0: evaluation-derived cap 9,962) and after (locked cap 10,379), equivalence grade, 128 theorems:
| row | before | after | after with audited labels: sound-only / unresolved as faithful / repair best case / repair worst case |
|---|---|---|---|
| fresh success | 0.337 | 0.345 | 0.331 / 0.361 / - / - |
| repair success | 0.298 | 0.305 | 0.292 / 0.313 / - / - |
| end_to_end_gain (win row: >= 0.07) | -0.039 | -0.040 | -0.039 / -0.048 / -0.018 / -0.069 |
| end_to_end_gain_ci_low (win row: > 0) | -0.055 | -0.056 | -0.054 / -0.064 / -0.037 / -0.093 |
| end_to_end_gain_ci_high (kill row: < 0.07) | -0.024 | -0.024 | -0.024 / -0.032 / +0.003 / -0.048 |
| frontier_gain_ci_low (win row: > 0) | -0.104 | -0.108 | not recomputed per labelling (frontier gain -0.087 at the locked cap with current labels) |
Strict grade at the locked cap: 0.298 vs 0.259 (gain -0.039 [-0.054, -0.024]). Caps 2 and 8 unchanged. Decision unchanged under every labelling: win rows not met, kill row met (upper bound of the gain at most +0.003, well below 0.07).
The earlier 'primary cap recomputed on evaluation units' deviation is removed (the locked cap is now used).


Crash fix note: the two cancelled audit jobs named 'audit' and 'audit2' (rc 1: I cancelled them as too slow before the per-statement deduplication and the 3+3 skip for large private spaces) were rerun once each under the same names with the final audit command (code/audit172.py, cap 10379.2083; no method change). The first rerun failed (rc 1) because the round-0 folder had been renamed to eval_an_round0_evalcap and the Lean cache path pointed there; the path was pointed at the identical file in eval_an_locked/ (cmp: same) and both reruns ended rc 0 (521 s each). Results reproduce fix 1 exactly: 81 discordant units; labels 57 sound faithful / 1 exact witness / 20 unresolved; gains -0.040, -0.039, -0.048, -0.018, -0.069 (current, sound-only, unresolved as faithful, repair best case, repair worst case).
```exec-report
status: done
gpu_h_used: 6.94
results_dir: experiments/E-0172/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "fresh draws per unit", registered: "continue until survivor or cap", ran: "6 fresh draws per unit; at the locked cap none of the 38 omitted repairs and none of the exhausted paths is reachable (cumulative tokens at or above the cap)", affects_decision: false}
  - {what: "discordant-pair audit", registered: "up to 40 pairs", ran: "all 78 distinct submissions of the 81 discordant units audited by normal form, exact witness or unresolved (20 unresolved, counted both ways; gain stays -0.018 to -0.069)", affects_decision: false}
  - {what: "GPU-h accounting", registered: "engine measured", ran: "log-based estimate for jobs in the 05:05-06:15 engine fault window", affects_decision: false}
changed_files_outside_experiment: []
summary: "fix 1: replay at the dev-locked cap 10,379: gain -0.040 [-0.056, -0.024], frontier gain -0.087; no omitted or exhausted path is reachable at the cap; 81 discordant units audited (20 unresolved labels counted both ways: gain between -0.069 and -0.018, upper bound at most +0.003); win rows not met, kill row met"
```

~~~brief
**What changed.** E-0172 was replayed at the cap locked on the development split (10,379 tokens): repair after the first veto is still worse than a fresh draw (gain -0.040, 95% interval -0.056 to -0.024), and no registered row changes.
**What was run.** CPU only, no new generation: replay at the locked cap, a check of whether the omitted repairs and exhausted paths could be reached within that cap (none can), and an audit of the 81 units whose two arms submitted different statements (78 distinct statements).
**Result.** With the audited labels the gain lies between -0.069 and -0.018 (upper interval end +0.003) whichever way the 20 unresolved statements are counted; success is 0.345 for a fresh draw and 0.305 for repair at the locked cap. Win rows not met; the kill row (upper bound below 0.07) is met under every labelling.
**Checks.** Known-answer tests as before; reachability computed from stored token counts; 57 of the audited submissions are faithful by a sound normal form, 1 refuted by an exact witness.
**Caveats.** 20 submissions cannot be proved equivalent or not (counted both ways); the frontier gain was not recomputed for each labelling; one synthetic family; GPU-h estimated from logs for part of the run.
~~~
