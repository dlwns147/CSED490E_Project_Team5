# E-0181 exec report: is non-thinking translation failure a grader artifact, one repairable class, or diffuse?

Question: among the 108 non-thinking E-0179 draws that pass the countermodel veto, how many are logically equivalent to the reference, and could repairing
the largest wrong class reach the required precision? CPU only (0 GPU-h); stored E-0179 draws (24 dev theorems, 1,728 draws); the 128 held-out theorems were not read.
Code (experiments/E-0181/code): an_equiv.py (new; the engine's one-item command named E-0179/code/an_equiv.py, which did not exist: written here instead),
a181.py, kat181.py; fl.py, fl_run.py, grading.py, an172.py, analyze179.py and teammate d5cb40a copied from E-0179 unmodified.
Equivalence method (PI rule, finite-model form): exhaustive evaluation over ALL graphs with 2 left and 2 right vertices and every assignment of the symbols
(goal symbols exhaustively; every other symbol, i.e. an ambient object the conclusion does not use, projected out existentially by enumerating all its values).
Premise relation = relation of the projected premise conjunctions; conclusion relation = relation of the goals; equivalent = both '='. No Lean equivalence proof
was attempted: surviving non-equivalent statements differ on explicit small graphs, so none needs one; equivalent ones were also all Lean-proved in E-0179 (thinking arm).
Exact (normal-form, strict) grade reported beside it. 3+3 enumeration was not done (deviation, see below).
Checks: known-answer tests passed (results/sanity_test.json): recount reproduces 768 / 622 / 38 / 108 / 0 (non-thinking) and 192 / 47 / 42 (thinking) exactly; the reference is equivalent to
itself; deleting a premise the conclusion mentions gives premises 'weaker', not equivalent; dropping an unused ambient graph is equivalent; a swapped inclusion is not equivalent; a moved conclusion
is not equivalent. Hand audit by Claude of 30 survivors (15 equivalent or in the top class, 15 others, seeded draw; results/hand_audit.json): 30 of 30 labels agree (>= 80% required),
read before any share was printed.

Results (results/summary.json):
| arm | draws | survivors | equivalent survivors | equivalent share | exact-grade faithful | tokens in / out per survivor draw |
|---|---|---|---|---|---|---|
| non-thinking | 768 | 108 (14.1%) | 0 | 0.000 (95% [0, 0]) | 0 | 1,173 / 217 |
| thinking | 192 | 47 | 45 | 0.957 [0.907, 1.000] | 42 | |
| forced after 800 tokens | 384 | 44 | 21 | 0.477 | 18 | |
| forced after 1600 tokens | 384 | 67 | 51 | 0.761 | 40 | |
Non-thinking wrong survivors by class (premise relation | conclusion relation): weaker|weaker 89, weaker|incomparable 19. Every one of the 108 has strictly weaker premises than the
reference (swapped matching/graph role or a missing inclusion), and 89 have a trivial conclusion of the form |X| = |X| or a different projection. The 108 survivors come from only 6 of 24 theorems
(P096 32, P165 32, P213 24, P048 13, P130 6, P024 1), because 622 of 768 non-thinking draws fail the structure guard. The corrected grade changes thinking from 42 to 45 equivalent survivors
(ambient-object drops), so the stored non-thinking zero is NOT a grader artifact (R3 rejected for this family).
Required precision (stored counts; A_t = thinking first-survivor accuracy at 4 draws under corrected labels = 0.625; s_n = 0.1406): f_req = (A_t - 0.06) / (1 - (1 - s_n)^r_max).
r_max by the registered rule depends on token accounting: charging all tokens (E-0179 convention) gives r_max = 3 and f_req = 1.55 (> 1, unreachable); charging output tokens only gives r_max = 11 and f_req = 0.697;
the prereg's quoted values are f_req = 0.620 at r_max = 16 and 0.804 at r_max = 8. Ceiling (equivalent plus the largest wrong class, theorem-clustered 95% interval): 0.824 [0.533, 1.000], so ceiling minus f_req = +0.128
(upper 0.303) under output-only accounting, +0.020 at r_max = 8, +0.204 at r_max = 16; f_now minus f_req = -0.697.
Registered decision: fewer than 12 theorems contribute survivors (6), so the outcome is IMPRECISE and nothing is promoted, although the numeric win row (ceiling minus f_req >= 0) and the numeric kill row differ with the
accounting. Under all-token accounting the requirement is unreachable (kill-direction); under output-only accounting a one-class repair could in principle reach it, but the 'repairable class' is a swapped
matching/graph role with a degenerate conclusion on only 6 theorems, so the ceiling is dominated by a few theorems.
Deviations: 3+3 not enumerated (a sound 3+3 projection of ambient objects is impossible by sampling; 2+2 is exhaustive); conclusion relation is taken on the goals alone (the prereg's relation on premise structures
is always '=' for surviving true statements); ambient symbols are projected existentially (needed to label correct ambient drops equivalent, as the prereg's own planted test requires); one-item script written in E-0181/code.
All leave the registered outcome unchanged (imprecise) or are required by it; token accounting for r_max is reported both ways.
metrics.json carries the output-only (r_max = 11) values; per_unit.jsonl rows are weighted so their mean equals the pooled ratio.
GPU-h: 0. Raw inputs: nlp_data/rloop_raw/E-0179/dev_all.jsonl (read only).

Fix round (crash): three early jobs exited non-zero and stay in jobs.jsonl: oneitem (missing helper module wit.py in the copied code), kat (fixture selection found no matching dev theorem, StopIteration)
and kat3 (pass false: 'swapped_roles_not_equiv' false). Diagnosis of kat3: the fixture swapped the names of the two ambient objects H and F (matching(F,H), T<=H) while the conclusion mentions only T;
that statement is the reference with its bound variables renamed (both project to 'T is injective on both sides'), so it IS equivalent and the checker was right. The fixture was changed (not the checker) to swap
the inclusion direction between F and T (F<=T instead of T<=F), which changes the meaning (premises weaker). Before: kat3 pass false; after: kat4 and the final rerun kat_final pass true on all recount and planted tests.
Nothing else is affected: the 266-survivor labelling (full2) and the analysis ran with the unchanged final checker; no label, share or decision changed.

## Fix round 2 (audit: logic) -- changes and registered rows before / after
1. Token accounting: the registered f_req uses the stored total (input plus output) token counts: r_max = 3, f_req = 1.547 (unreachable, above 1). The output-only accounting (r_max 11, f_req 0.697) and the prereg-quoted r = 8 and 16 values
(0.804, 0.620) are now secondary rows. The minimum-theorem gate (at least 12 contributing theorems; 6 here) is applied BEFORE any outcome is assigned, for every accounting, including the unreachable branch.
2. Comparison: an_equiv.py now runs the registered comparison. Structures: every 2+2 graph exhaustively, exact in all symbols (ambient symbols projected out existentially by full enumeration), plus 3+3 graphs with the shared (goal) symbols sampled and every other symbol enumerated exactly for each sampled point (budget 3e7 evaluations per statement; skipped for statements whose private space is too large; no sampled-witness shortcuts), so every difference found is a sound witness; witnesses are kept in survivors_v2.json (first structure per relation direction, 2+2 or 3+3). Premise relation is over all structures; the conclusion relation is the relation of the goals on the structures where the REFERENCE premises hold (registered); the goals-alone relation on all structures is kept as a stricter secondary reading ('goal' reading, results/goal/). 3+3 is not exhaustive over goal-symbol assignments (sampled), 2+2 is exhaustive: stated limit.
3. Hand audit: results/hand_audit_v2.json: Claude judged BOTH relation labels (premise, conclusion) of 30 pairs (15 non-thinking survivors, 15 survivors of other arms; seeded draw; the registered 'top class vs others' split is degenerate because every non-equivalent survivor lies in one class) from the reference and candidate text before the automated labels were shown: premise relation 30 of 30 agree, conclusion relation 30 of 30 agree, equivalence 30 of 30.
Before (round 1, 2+2 universe, goals-alone relation, output-only accounting) vs after (round 2, registered comparison, total tokens):
| row | before | after (registered reading) | after (goals-alone reading) |
|---|---|---|---|
| non-thinking equivalent survivors | 0 of 108 | 0 of 108 | 0 of 108 |
| non-thinking classes (premise rel / conclusion rel) | weaker|weaker 89, weaker|incomparable 19 | weaker|= 108 | weaker|weaker 89, weaker|incomparable 19 |
| f_now | 0.000 | 0.000 [0, 0] | 0.000 |
| f_ceiling (equiv + largest wrong class) | 0.824 [0.533, 1.000] | 1.000 [1.000, 1.000] | 0.824 [0.533, 1.000] |
| thinking equivalent survivors | 45 of 47 | 46 of 47 | 45 of 47 |
| forced-closed 800 / 1600 tokens | 21 of 44, 51 of 67 | 39 of 44, 65 of 67 | 21 of 44, 51 of 67 |
| f_req (primary) | 0.697 (output-only, r_max 11) | 1.547 (total tokens, r_max 3; unreachable) | 1.547 |
| ceiling minus f_req, point (win row) | +0.128 | -0.547 | -0.722 |
| ceiling minus f_req, upper 95% (kill row) | +0.303 | -0.547 | -0.547 |
| f_now minus f_req (third row) | -0.697 | -1.547 | -1.547 |
| contributing theorems | 6 | 6 | 6 |
| registered outcome | imprecise | IMPRECISE: gate (6 < 12) applied first; the numeric rule alone would read kill (total tokens) | same |
Secondary accountings, gate applied first (all imprecise): output-only f_req 0.697 -> ceiling minus f_req +0.303 (registered reading) or +0.128 (goals-alone); r = 8: +0.196 or +0.020; r = 16: +0.380 or +0.204 (numeric rules would read 'one repairable class'). Under the registered reading all 108 survivors share one class (premises strictly weaker: swapped matching and graph role or a dropped inclusion; the conclusion is a true statement on the reference-premise structures, so the registered conclusion relation is '=' for every surviving true statement), hence a ceiling of 1.0 that carries no information about repairability beyond 'one swapped-role pattern'; 13 of the non-thinking survivors in forced arms with equal premises and a trivial goal count as equivalent under the registered reading and not under the goals-alone reading.
metrics.json carries the total-token registered values (ceiling minus f_req -0.547 point and upper bound; equivalent share minus f_req -1.547); the numeric kill row is therefore met, but the registered gate makes the outcome imprecise.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0181/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "one-item script location", registered: "E-0179/code/an_equiv.py", ran: "experiments/E-0181/code/an_equiv.py (script did not exist there)", affects_decision: false}
  - {what: "3+3 structures", registered: "all bipartite graphs up to 3+3", ran: "2+2 exhaustive plus 3+3 sampled at the shared symbols with exact enumeration of every other symbol per point (sound witnesses, not exhaustive over goal-symbol assignments)", affects_decision: false}
  - {what: "token accounting for r_max", registered: "stored counts", ran: "total tokens primary (r_max 3, f_req 1.547); output-only and r=8/16 secondary; gate applied before any outcome", affects_decision: false}
changed_files_outside_experiment: []
summary: "fix 2: registered comparison and total-token accounting; 0 of 108 non-thinking survivors equivalent (all in one class: weaker premises, conclusion '=' on reference-premise structures), ceiling 1.0; f_req 1.547 unreachable; gate (6 of 24 theorems < 12) makes the outcome imprecise; both relation labels hand-verified 30 of 30"
```

~~~brief
**What changed.** The audit's three issues are fixed: total-token accounting is primary (f_req 1.547, unreachable), the gate on contributing theorems (6 of 24, need 12) now precedes every outcome, the comparison follows the registered reference-premise design with exact evaluation and kept witnesses, and both relation labels were independently verified (30 of 30).
**What was run.** CPU only: re-labelled 266 stored survivors (85 distinct statements) by exact small-graph comparison (all 2+2 graphs, plus 3+3 points), regenerated metrics, per-unit rows and the report with every registered row before and after.
**Result.** Still 0 of 108 non-thinking survivors are equivalent; under the registered reading they all form one class (weaker premises, conclusion equal on reference-premise structures), so the ceiling is 1.0 against a required 1.547 (total tokens): ceiling minus requirement -0.547, both for the point and the upper bound. Thinking 46 of 47 equivalent, forced-closed 39 of 44 and 65 of 67. The outcome stays imprecise because of the gate; the numeric kill row alone would be met.
**Checks.** Known-answer tests and the recount pass; premise relation, conclusion relation and equivalence agree on 30 of 30 hand-audited pairs.
**Caveats.** 3+3 is sampled at the goal symbols, not exhaustive; the registered conclusion relation cannot separate true conclusions, so a goals-alone reading is reported beside it; dev theorems only.
~~~
