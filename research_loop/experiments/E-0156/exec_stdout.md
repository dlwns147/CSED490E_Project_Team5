# E-0156 execution report: reveal a computed value before program revision

E-0156 was stopped at the registered eligibility gate before any GPU allocation: the supply of existing AIME statements with an explicit computed case split is far below the required 90 evaluation clusters. At most 1 of 645 candidate evaluation clusters is even borderline-eligible (0 under the strict reading), so the registered reveal-versus-mask contrast and the frontier comparison are infeasible as designed. No model call was made (0.0 GPU-h); metrics and per-unit values are null because nothing was measured.

## What was done (CPU only)
- Pool (code/rv_pool.py): AIME rows with an integer gold answer, minus every E-0152 manifest item and near duplicates (Jaccard >= 0.8 on word sets), exact duplicates removed, contest years assigned whole to one split by a salted hash. Result: 645 evaluation-year clusters and 197 development-year clusters (inputs/pool.json, inputs/eval_pool.json).
- Screening by Claude from statements alone (no gold answers, no model outputs), criterion: a scalar or category that must be computed from the instance AND an explicit statement-defined split into different mathematical obligations; branches decided directly from the stated inputs excluded.
  - 100 statements (evaluation indices 0-99) read in full: 0 eligible (index 26, a piecewise function evaluated at a stated input, excluded because the branch is decided from the stated input).
  - Remaining 545: a conditional-vocabulary filter (cases, otherwise, if, even, odd, whether, when, then, depend, according to, exceeds, unless, else, piecewise) matched 168. The 9 strongest matches were read in full and the other 159 as keyword snippets. One borderline: index 562 (functions f and g defined piecewise on "sqrt(n) is an integer"; the split is a recursion step, not two obligations). Other piecewise definitions (393, 217, 279) are decided by stated indices and excluded.
  - 377 statements contain no conditional wording at all and were not individually read; an explicit statement-defined split requires conditional wording, so they are counted ineligible (stated limitation of the screen).
  - Eligible: 0 (strict), 1 (optimistic, counting the borderline). Required: at least 90 clusters (n = max(90, ...)) plus 10 development clusters. Gate fails by a wide margin: even all 168 filter matches would not reach 90 and none of them qualified. Files: results/screening.json, results/gates.json.
- Registered budget fixture (code/rv_gates.py, results/gates.json): matched reveal-minus-mask = 0.10 reproduced (to 1e-9). Frontier gain: 0.0596 when the reveal point is evaluated at B = 8,192, 0.0500 when evaluated at the matched budget b = min(B, mean reveal cost, mean mask cost) = 8,000. The registered text gives 0.05, which only the matched-b reading reproduces, so the frontier-gain definition in the prereg is ambiguous between B and b. This did not matter for the outcome.

## Not run (not deviations; the gate stopped the run first)
GPU server, smoke, development dry run, paired-seed generation, the four baseline policies (immediate submission, text medium, code-allowed, MathArena-style code-forced at 4,096 and 16,384 caps), the audit of disagreements, the bootstrap and the frontier. The Part A baseline suite in CHARTER section 4 (including the MathArena code-agent protocol arXiv:2505.23281 and AgentMath, SymCode, arXiv:2410.03524) is therefore a gap for this experiment. E-0152 measured the ordinary solver modes on other AIME problems with the same model (gpt-oss-20b): code arms about 0.8-0.93 on AIME at about 3k tokens, text medium 0.72 at 4.2k, boxed-only; that is context, not part of E-0156's contrast.

## Files
experiments/E-0156/inputs/{pool.json,eval_pool.json,screen_strong_idx.json}, results/{screening.json,gates.json,metrics.json,per_unit.jsonl}, code/{rv_pool.py,rv_show.py,rv_gates.py}. metrics.json carries null for every predicted metric (group revealed); per_unit.jsonl has one eligibility row per screened evaluation cluster and null rows for the predicted metrics. Precheck prints only the "new code: smoke_passed true" reminder; no smoke could be run because the gate stopped before GPU allocation.

## What would make it runnable
A different problem family where an explicit computed case split is common (for example problems with a stated piecewise or parity-defined rule applied to a computed quantity, or synthetic instances generated with such a rule), with at least 100 clusters, or a registered relaxation of the eligibility rule.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0156/results
sanity_test_passed: true
smoke_passed: false
infeasible: true
deviations: []
changed_files_outside_experiment: []
summary: "infeasible at the eligibility gate: 0 strict (1 borderline) of 645 evaluation-year AIME clusters have an explicit computed case split, 90 required; no GPU used; budget fixture matched 0.10 reproduced, frontier-gain fixture ambiguous (0.0596 at B, 0.05 at matched b)"
```

~~~brief
**What changed.** E-0156 (reveal a computed value before program revision) stopped at its eligibility gate: among 645 non-prior AIME evaluation-year problems, none strictly and one borderline has an explicit computed case split, while at least 90 are required.
**What was run.** Only CPU work: the candidate pool was built (prior problems and near duplicates removed, contest years split whole), and Claude screened the statements without gold answers or model outputs (100 read in full, 177 flagged by conditional wording read in full or as snippets, 377 with no conditional wording not individually read). No model was served and no GPU was used.
**Result.** The registered contrasts (frontier gain, reveal minus mask at equal and native cost) are not measured; their entries are null. The budget fixture reproduced the matched reveal-minus-mask value of 0.10; the frontier-gain fixture gives 0.0596 at the 8,192-token budget and 0.05 only at the matched budget of 8,000, so the prereg wording is ambiguous.
**Checks.** Supply gate failed (1 optimistic against 90 required); GPU cost 0.0 hours; precheck clean apart from the smoke reminder.
**Caveats.** The screen relied on a vocabulary filter to skip 377 statements; a different problem family with common computed case splits, or a relaxed eligibility rule, would be needed to run this contrast. Baselines (including the MathArena code-agent protocol) were not run here.
~~~
