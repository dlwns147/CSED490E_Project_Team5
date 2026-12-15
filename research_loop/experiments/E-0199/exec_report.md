# E-0199 exec report - matched twin theorems: does sharing an edge set add a translation penalty?

**Outcome.** Infeasible as designed, stopped at the stage-0 gate: only 18 evaluation premise-set clusters have a shared-edge theorem whose unshared twin can be written in the statement language (needed 28). Stage 1 was not run; no verdict on C-0359. The projected MDE from the 10 fit pairs is 0.038 (<= 0.10, would pass), but the clause arms are dominated by format failures (below), so that number is not trustworthy.

## Why the cluster gate fails
- The language (teammate schema_v2, `maxItems` 8 declarations in `symbols`) cannot declare a twin with more than 8 symbols; renaming a shared edge set adds one declaration per extra premise. Of 99 eval theorems with a shared edge set (broad definition: any premise touching an edge symbol; 28 of 31 clusters), 79 twins fit in 8 declarations, covering 18 clusters. Clusters reachable by declaration cap: 7 -> 15, 8 -> 18, 9 -> 22, 10 -> 26, 11 -> 28. With the stricter reading (matching/cover premises only) only 22 clusters share an edge set at all.
- Exact fix: raise the declaration cap of the statement language and guard to at least 11 (schema_v2 `maxItems`, teammate guard `symbols must contain 1-8`), or add at least 10 new matching theorems with at most 6 symbols whose shared-edge twins fit in 8, so that 28 clusters are reachable; also repair the clause prompt (below) before any stage-1 spend.

## What ran (CPU and 0.85 GPU-h; no results/raw symlink; raw draws in nlp_data/rloop_raw/E-0199 and results/gen)
- Code (code/): render.py (English rendered from the structured statement, one renderer for shared, unshared and clause texts), twins.py (twin builder + sampler: gold declarations in every prompt, whole arm plus one arm per premise and one for the goal, thinking mode T 0.6 / top_p 0.95 / top_k 20, 8192 cap, logprobs recorded), probe.py (grading by logical equivalence over a 3000-instance ensemble of the gold frame; no exact-match criterion), analyze_t29.py (D, Delta, bootstraps, failure bound, g model, log-loss gains, planted-Delta simulation), sanity199.py. E-0177/E-0169 code reused with citation (fp/dsl.py, gen_e0167.py, gpu_lane.sh, manifest).
- Smoke (job --smoke on 1 pair, 2 draws) and `precheck --smoke` OK. Sanity (results/sanity_test.json): reference clauses grade faithful 84/84; planted matching(M,M) alone unfaithful; matching(M,M) with M subset E equivalent; 20,000 simulated pairs recover planted Delta = 0.10 as 0.099.
- Stage 0: 10 fit theorems (8 clusters) with their twins, 32 draws per whole and per clause arm = 3,328 draws; 2.56e+06 whole-arm and 4.94e+06 clause-arm tokens (input + output, all charged).

## Stage-0 numbers (faithful by logical equivalence; malformed and truncated draws count as unfaithful; 95% cluster bootstrap over 8 clusters)
| arm | shared faithful | shared well-formed | unshared faithful | unshared well-formed |
|---|---|---|---|---|
| whole | 0.181 [0.100, 0.277] | 0.453 | 0.169 [0.096, 0.277] | 0.403 |
| premise clause | 0.145 [0.097, 0.229] | 0.153 | 0.160 [0.117, 0.219] | 0.176 |
| goal clause | 0.359 [0.254, 0.414] | 0.466 | 0.369 [0.262, 0.418] | 0.475 |
Clause-product gap D = product - whole (mean over pairs): shared -0.180 (product 0.0009, whole 0.181), unshared -0.169 (product 0.00005, whole 0.169). Delta (shared minus unshared gap) over the 10 fit pairs: -0.012, cluster sd 0.071, bootstrap 95% [-0.055, 0.027]. The clause product is near zero because 83-85% of premise-clause draws are malformed (typical failure: the model writes `"form"` instead of `"predicate"` or lists where scalars are required), so D is dominated by clause format failure, not by binding.
- Logit clues (mean log-probability of the answer tokens, well-formed draws): whole faithful -0.0006 vs unfaithful -0.0008; clause faithful -0.0166 vs unfaithful -0.0134; minimum answer log-probabilities are about -0.10 (whole) and -0.43 (clause) for both classes. Answer-token confidence does not separate faithful from unfaithful draws.
- Every registered metric (delta_point, delta_ci_low, delta_failure_bound_ci_low, unshared_gap_abs, g_hat, three logloss gains, delta_ci_high) is null: stage 1 did not run.

## Gaps
Clause prompts need an explicit example object per predicate; the English is re-rendered from the structured reference (same template family as the pool) rather than taken from the manifest text; finite-model equivalence only (no Lean). jobs.jsonl lost the rows of the first two stage-0 shards through an interleaved write (their GPU time, 0.133 and 0.163 h, is taken from the log epochs); jobs rc=1 recorded for two jobs whose lane exited 0 (wrapper exit status).

```exec-report
status: done
gpu_h_used: 0.85
results_dir: experiments/E-0199/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Stage 1 not run: only 18 of the 28 required eval clusters have a shared-edge theorem whose unshared twin fits the 8-declaration limit of the statement language; metrics are null", registered: "stage 1 with at least 28 eval clusters", ran: "stage 0 on the 10 fit pairs and the eligibility gate", affects_decision: false}
  - {what: "Metrics delta_point, delta_ci_low, delta_failure_bound_ci_low, unshared_gap_abs, g_hat, logloss_gain_vs_product_ci_low, logloss_gain_vs_const_ci_low, logloss_gain_vs_length_ci_low and delta_ci_high are null with one row each; they cannot reach 28 units", registered: "28 units per arm", ran: "not measured", affects_decision: false}
  - {what: "English is re-rendered from the structured reference by code/render.py for shared, unshared and clause texts, and the gold declarations (name: sort) are added to every prompt", registered: "same gold declarations and grader", ran: "same", affects_decision: false}
  - {what: "Pair-eligible theorem taken as one whose edge symbol appears in at least two premises of any kind (broad reading of edge-taking premises); stricter matching/cover-only reading gives 22 shared-edge clusters", registered: "at least 2 edge-taking premises", ran: "broad reading, then the 8-declaration limit", affects_decision: false}
changed_files_outside_experiment: []
summary: "Infeasible: 18 of 28 required eval clusters have a twin writable in 8 declarations; stage 0 on 10 fit pairs shows 83-85% malformed clause draws (whole faithful 0.18 shared / 0.17 unshared); no verdict on C-0359."
```
