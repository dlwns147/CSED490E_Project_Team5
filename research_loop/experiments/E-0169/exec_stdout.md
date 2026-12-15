Executor report for E-0169.

```exec-report
status: done
gpu_h_used: 1.02
results_dir: experiments/E-0169/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Registered gate G1 failed on the fit split (4 of 12 theorems < 6), so the evaluation split was not generated", registered: "evaluate up to 127 theorems if G1-G3 pass", ran: "fit split only", affects_decision: false}
  - {what: "metrics.json and evaluation rows of per_unit.jsonl are null; fit rows under separate metric names", registered: "cluster bootstrap on evaluation theorems", ran: "not run", affects_decision: false}
  - {what: "Evaluation set is 111 theorems (not 127): 16 duplicates by canonical statement among 127 entries", registered: "up to 127, at least 100", ran: "111", affects_decision: false}
  - {what: "Search is the generalised closure of the teammate rules with a final omega step; no bubblewrap sandbox", registered: "copy of teammate search and Lean export", ran: "code/fp/prover.py with E-0167 budgets", affects_decision: false}
  - {what: "Equivalence grading by PI decision (exact match reported beside it); projection check is finite-model evidence plus proof, not a Lean replay", registered: "strict canonical match with Lean equivalence for unresolved", ran: "equivalence grading", affects_decision: false}
changed_files_outside_experiment: []
summary: "Fit split stopped at G1 (4 of 12 theorems with a faithful proved draw, need 6); evaluation not run, no verdict; fit-split descriptive plane written."
```

~~~brief
**What changed.** E-0169 (paraphrase sampling and strength-order selection with the thinking-mode translator) stopped at its registered fit-split gate: only 4 of 12 fit theorems had a faithful, Lean-proved draw among 16 original draws (need 6), so the 111 evaluation theorems were not generated and neither claim got a verdict.
**What was run.** A merged pool (12 fit + 111 evaluation theorems, all references re-proved in Lean), the E-0167 Qwen3-4B thinking translator on Slurm gpu24, four fixed paraphrase rewrites (frozen after two revisions: 36 of 48 slots usable, hand read clean), Lean-replayed implications for the strength order, and grading by logical equivalence with exact match beside it. Only the fit split was generated (16 original draws, 4 paraphrases, 16 paraphrase-slot draws per theorem).
**Result.** Guard pass about 30% of draws; faithful proved pick probability at 8 draws (about 32,000 tokens per theorem): original resampling 0.256 by equivalence (0.074 exact), paraphrase 0.432 (0.290), first proved draw (cap 16, 55,000 tokens) 0.327, first attempt 0.089; strength order changed no pick. These fit numbers are descriptive on 12 theorems (paraphrase minus original +0.176, CI -0.009 to 0.386). Prereg rows are not evaluated. 1.02 GPU-h of 12.
**Checks.** Known-answer tests passed (8-draw rate 0.9423 vs 0.9424 expected; planted weaker class: strength order picks the faithful one, plurality does not, uncertified pair removes nothing; copy paraphrase rejected); smoke passed. Extra re-grade of E-0164 and E-0165 calibration by equivalence: 0 faithful.
**Caveats.** The stop is on 12 fit theorems; exact-match grading understated faithfulness by about 3x here; the paraphrase hand read covered the first ~520 characters of each usable text; arXiv:2410.20936 not reproduced.
~~~
