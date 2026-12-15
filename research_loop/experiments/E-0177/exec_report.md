# E-0177 exec report - do wrong translation meanings concentrate on one class? (original wording, cross-fitted)

**Outcome.** Stage 1 ran (111 evaluation theorems x 32 original-wording draws = 3,552 draws, Qwen3-4B thinking, 4 gpu24 shards). G0 passed (29 eligible clusters >= 22) so stage 2 was not needed. No prereg win or kill row is met; the Y interval contains 0.5 under exact keys, so the outcome is **imprecise** for C-0316 and the V-gain row is not met. 3.223 GPU-h of the 10 cap.

## Setup
Code copied from E-0169 (gen.py original only, fp/ with the new `--no-lean` flag in process.py), new code/analyze177.py (Y, V(m), N_eff, bootstraps), code/sanity177.py. Treatments: as-is = canonical keys, faithful = canonical match; merged = faithful = equivalent to the reference (finite-model equivalence without Lean, method recorded as finite-model), wrong classes merged by finite-model signature. Halves: draws ranked by sha256(theorem|draw index), lowest 16 = A. Fit theorems reported descriptively from E-0169's stored 16 original draws (same seeds as draws 0-15).
Known-answer: all 12 fit references classify faithful; planted populations match the exact multinomial expectation (Y 0.636 vs 0.641, V8 0.216 vs 0.210, V32 0.212 vs 0.192 concentrated; 0.157/0.164, 0.371/0.374, 0.714/0.721 diffuse; all within 0.03). Smoke (1 theorem x 4 draws) passed: 3,041 completion tokens per draw, cost in GPU-h in jobs.jsonl.

## Results (results/summary.json, per_theorem.json, processed_stage1.json = all draws and classes, census)
| quantity | exact keys | equivalence (merged) |
|---|---|---|
| eligible theorems / clusters | 57 / 29 | 65 / 29 |
| Y (wrong-less A = 0), 95% cluster CI | 0.404 [0.275, 0.550] | 0.338 [0.225, 0.473] |
| Y (drop wrong-less A) | 0.469 [0.327, 0.622] | 0.431 [0.308, 0.571] |
| V(4) / V(8) / V(16) / V(32) eligible | 0.392 / 0.458 / 0.482 / 0.474 | 0.473 / 0.534 / 0.564 / 0.569 |
| V(32) CI | 0.327-0.603 | 0.414-0.708 |
| V(32) - V(8) | 0.016 [-0.043, 0.080] | 0.036 [-0.019, 0.093] |
| median N_eff of wrong mass | 2.02 | 1.62 |
| guard pass / faithful share / top-wrong share (mean over 111) | 0.378 / 0.151 / 0.169 | 0.378 / 0.200 / 0.148 |
Tokens: 2524 completion, 3757 total per draw; V(m) costs m x that (V(8) about 28k, V(32) about 112k). Finish reasons {'stop': 3548, 'length': 4}; draw status {'ok': 1344, 'structure': 2206, 'truncated_in_think': 2}. Faithful rates by family are in summary.json (by_family_merged): from 0.00 (C3, C8, C29) to 0.72 (C18); guard pass 0.06 to 0.97. Fit (descriptive, 16 draws): eligible 1 (exact) / 3 (equiv) of 12.
Registered rows: Y_ci_low (as-is 0.275, merged 0.225) not above 0.5; Y_ci_high (as-is 0.550) not below 0.5; V32 ci_low 0.414 not above 0.7 (as-is 0.327); V-gain ci_low -0.019 (as-is -0.043) not above 0. Metrics.json holds the as-is (primary) values for the exact-key rows and the merged V values.

## Hand audit (rule 14, limited)
results/audit_Y1_theorems.json lists the 3 most frequent classes for 10 theorems with Y = 1. In every one the top wrong class is a statement that keeps the matching hypothesis as matching(M,M) / matching(N,N) (the ambient graph dropped from the matching premise, so the matching is no longer inside the covered graph) and is graded unfaithful; the faithful class matching(E,M) is a minority. Class labels and the guard behave as intended on these. This is a read of 10 theorems, not a full audit.

## Gaps
No Lean runs (as registered): finite-model equivalence only, so some wrong classes are unproved and some equivalence labels rest on finite evidence. Stage 2 not run (G0 passed).


## Audit fix round 1 (no new generation; stored draws; pre-fix outputs in results_before_fix1_logic/)
1. **Signature truncation removed.** The merged treatment no longer concatenates and truncates signatures. Answer-time classes (code/sigclass.py, results/answer_time_classes.json) use the full finite-model signature pair (hypothesis bits, goal bits) of the statement renamed to canonical symbol names, evaluated on a fixed 3,000-instance ensemble of its frame under the sort-preserving renaming with the smallest signature (consistent alignment; no class exceeded the 5,000-renaming cap).
2. **Vote without the reference.** Vote classes are formed and the top class is chosen from the draws alone (canonical key for the exact treatment, answer-time class for the merged one); faithfulness (reference-aligned) is attached afterwards only to grade the winner. Success = a unique strict plurality class that is faithful.
3. **Merge audit** (results/merge_audit.json): 255 answer-time vote classes, 21 with two or more canonical keys; 0 classes mix faithful and unfaithful members; 20 pool a faithful key with finite-model-equivalent variants (for example `matching(M,M), M<=E` with `matching(E,M)`), 1 pools two unfaithful keys. I read the eight largest against their English and reference statements: each is a genuine equivalence (a matching of M inside M together with M subset of E is the same as a matching in E).
4. **Figure and guide** regenerated by code/make_figure177.py from summary.json: the cohorts are labelled (exact-key eligible n=57, answer-time eligible n=65, all 111); the guide now states the answer-time Y interval [0.243, 0.484] has upper end 0.484 (below 0.5, but the registered kill row uses the exact-key interval, upper end 0.550). Paired vote gain V(32)-V(8): exact keys 0.016 [-0.043, 0.080]; answer-time 0.037 [-0.024, 0.099].

Registered rows before and after:
| registered row | before fix | after fix | status |
|---|---|---|---|
| Y_ci_low_keys_asis (win, >0.5) | 0.275 | 0.275 | not met |
| Y_ci_low_keys_merged (win, >0.5) | 0.225 | 0.243 | not met |
| Y_ci_high_keys_asis (kill, <0.5) | 0.550 | 0.550 | not met |
| V32_plurality_ci_low (kill, >0.7; answer-time classes) | 0.414 | 0.396 | not met |
| V_gain_32_vs_8_ci_low (win, >0; answer-time classes) | -0.019 | -0.024 | not met |
After the fix the answer-time V(8) / V(32) on eligible theorems are 0.516 / 0.554 (before 0.534 / 0.569); Y (answer-time) 0.354 (before 0.338). No row changed status; the exact-key numbers did not change. Known-answer tests were rerun and pass.

```exec-report
status: done
gpu_h_used: 3.223
results_dir: experiments/E-0177/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "Fit-split descriptive numbers come from E-0169's stored 16 original draws (same seeds as draws 0-15), not newly generated 32", registered: "12 fit theorems reported descriptively", ran: "stored draws", affects_decision: false}
  - {what: "Equivalence grading without Lean uses finite-model equivalence (method finite-model) per the no-Lean registration", registered: "no Lean", ran: "finite-model equivalence", affects_decision: false}
  - {what: "metrics.json: Y_ci_low_keys_merged and V32 use the merged treatment, the as-is rows use exact keys", registered: "as named in predictions", ran: "same", affects_decision: false}
changed_files_outside_experiment: []
summary: "After audit fix 1 (answer-time reference-free classes, full signatures): same status. Stage 1 (3,552 draws) ran, G0 passed (29 clusters); Y 0.40 [0.28,0.55] exact / 0.34 [0.23,0.47] equivalence, V32-V8 +0.02/+0.04 (CI includes 0); no registered row met; imprecise."
```
