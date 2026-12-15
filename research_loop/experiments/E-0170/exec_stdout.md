# E-0170 exec report: premise-witness priority diagnostic on unseen theorems

Question: does premise-witness priority rescue any theorem that first-survivor selection (and symbol coverage) misses?
Ran: 64 unseen theorems (36 never-generated E-0167 held-out + 28 admitted-but-unselected pool rows; manifest inputs/manifest.json
sha256 936e22ab...7496, built by code/build_manifest.py from E-0167 inputs) x 8 Qwen3-4B thinking translations (E-0167 prompt/settings,
seeds tagged E0170 so they differ from E-0167/E-0169), 4 shards on Slurm RTX 3090 (profile gpu24, poc/slurm/job.sh docker route);
512 samples, 1,763,859 tokens (all charged), none truncated; the lean/search/countermodel/grading on profile cpu.
Code: copied from E-0167/code (fl.py, fl_run.py, fl_prove.py, gen.py, gpu_lane.sh, pool code; teammate d5cb40a unmodified in
code/teammate_d5cb40a/); new: grading.py, analyze.py, sanity170.py, regrade.py, build_manifest.py.
Grades: strict (normal form with names kept), equivalence (PI definition: strict, or equal after dropping an ambient object that
only occurs as the larger side of inclusions; otherwise exhaustive 2+2 + sampled 3+3 agreement; success also needs the candidate's own
Lean proof), old (isomorphism class, E-0167). Success = grade faithful and the submitted statement itself proved in Lean (8 distinct
candidate classes proved, all ok). Headline = equivalence grade (PI decision); strict and old reported beside it.
Checks: smoke on 2 unseen theorems (16 samples) passed; one-item T056 replay passed (5 survivors faithful by equivalence, 0 strict-faithful
with H dropped etc.); known-answer tests on T056 all pass (results/sanity_test.json): split form faithful and not all-witnessed; H-dropping
form strict-unfaithful, equivalence-faithful, all-witnessed, not covering; H/F swap flagged renamed-only; conclusion moved to F unfaithful;
priority on [split, dropped] picks dropped; coverage on [dropped, split] picks split; Clopper-Pearson 0/64 = 0.0457.
Gate: 64 of 64 theorems have all 8 generations (>= 59): passed.

Results (64 theorems, results/summary.json), Lean-verified faithful rate (mean tokens per theorem; stop at first qualifying sample):
| arm | equivalence | strict | old |
|---|---|---|---|
| one-shot | 0.328 (3,398) | 0.313 | 0.297 |
| first survivor, 8 samples | 0.938 (10,952) | 0.922 | 0.906 |
| symbol coverage, 8 samples | 0.922 (11,085) | 0.922 | 0.906 |
| premise priority, 8 samples | 0.938 (10,952) | 0.922 | 0.906 |
First survivor with 1..8 samples: 0.328, 0.484, 0.625, 0.766, 0.813, 0.828, 0.875, 0.938 at 3.4k, 5.6k, 7.3k, 8.6k, 9.3k, 9.9k, 10.5k, 11.0k tokens;
premise priority equals first survivor at every budget (identical picks); coverage is slightly lower and more expensive at every budget.
Priority vs first survivor at 8: 0 rescues, 0 regressions, 0 ambiguous potential rescues (all three grades).
Prereg metrics (equivalence grade): rescue_share_upper95 = 0.0457 (< 0.05 -> kill row condition met); frontier_gain = 0.000,
frontier_gain_ci_low = 0.000 (10,000 theorem bootstraps), frontier_gain_ci_high = 0.000; residual_headroom_upper95 (symbol coverage) = 0.072
(1 of 64 theorems: coverage fails while another survivor succeeds; not below 0.05).
Failure modes over 512 samples: 199 structure errors, 138 vetoed by countermodel, 174 faithful survivors (equivalence), 1 unfaithful survivor (T027);
4 theorems have no successful pick under any rule (T016, T045, T059, T067). Survivors by equivalence: 166 normal-form faithful, 8 via ambient-object drop,
1 unfaithful; 8 survivors do not name all symbols (coverage fails), 1 not all-witnessed.
Re-grade of E-0167 / E-0168 dev outputs by equivalence (extra, results/regrade_e0167_e0168.json; those experiments' files untouched):
E-0167 dev prefix 8 first survivor / premise priority: old 0.833 -> equivalence 0.917 (11 of 12 theorems; T050 never faithful);
one-shot 0.583 -> 0.667; first structure-valid 0.667 -> 0.750; capped stop 0.833 -> 0.917; survivors faithful: old 61 of 71, equivalence 71 of 71
(10 samples gained); changed picks priority vs first survivor still 0. E-0168 dev: default, question, direct, one-more-translation all 0.917 (old) -> 1.000 (equivalence);
strict: 0.917 / 1.000 / 1.000 / 0.917. Conclusions of E-0167/E-0168 (no switches) are unchanged by the re-grade.
Deviations: headline grade is the PI's equivalence definition instead of the prereg's strict grade (strict reported beside it; picks and metrics were
also computed under strict and old: same rescue bound 0.0457); candidate-specific Lean check by canonical class (renaming-invariant) rather than per text;
search budgets enlarged as in E-0167. No larger-model arm; one synthetic family (limits as in the prereg).
GPU-h measured: 0.78 (profile gpu24; includes 2-theorem smoke). Raw: nlp_data/rloop_raw/E-0170.

```exec-report
status: done
gpu_h_used: 0.78
results_dir: experiments/E-0170/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "headline faithfulness grade", registered: "strict grade primary", ran: "PI equivalence grade primary; the registered strict grade is reported beside it and gives identical values for every registered row (rescue bound 0.0457, frontier gain 0.000, headroom 0.072, 0 rescues and 0 regressions), so the decision is unchanged", affects_decision: false}
  - {what: "Lean check granularity", registered: "candidate-specific Lean check", ran: "per canonical statement class of each candidate (renaming-invariant), 8 distinct classes proved", affects_decision: false}
  - {what: "search budgets", registered: "teammate budgets", ran: "max_facts 1500, attempts 100000, 20 s (as E-0167)", affects_decision: false}
changed_files_outside_experiment: []
summary: "64 unseen theorems x 8 samples: priority equals first survivor on every theorem (0 rescues, 0 regressions); rescue upper bound 0.0457 < 0.05; frontier gain 0.000; symbol-coverage headroom bound 0.072"
```

~~~brief
**What changed.** E-0170 (premise-witness priority on 64 unseen theorems) ran: priority picked exactly the same statements as first survivor on all 64 theorems, so the exact one-sided 95% upper bound on a rescue share is 0.046, below 0.05.
**What was run.** Qwen3-4B thinking mode, 8 translations per theorem (512 samples, 1.76 million tokens), countermodel veto, premise-witness and symbol-coverage rules, graded by logical equivalence to the reference (strict and exact-match grades beside it), each submitted statement proved in Lean.
**Result.** Lean-verified faithful rate with 8 samples: first survivor 0.938, premise priority 0.938, symbol coverage 0.922 (about 11k tokens per theorem); one-shot 0.328 at 3.4k tokens. Frontier gain 0.000 (95% interval 0.000 to 0.000); symbol-coverage headroom bound 0.072 (1 of 64 theorems). Re-grading the E-0167 and E-0168 dev outputs by equivalence raises their rates by about 0.08 (0.833 to 0.917 in E-0167), with no change in switches.
**Checks.** Smoke, one-item replay and the known-answer tests on T056 passed; all 64 theorems had all 8 generations (gate passed).
**Caveats.** One synthetic theorem family with admission that favours the rule; equivalence grade is the headline per the PI decision (strict gives the same bound); no larger-model arm; 4 theorems have no successful pick under any rule.
~~~
