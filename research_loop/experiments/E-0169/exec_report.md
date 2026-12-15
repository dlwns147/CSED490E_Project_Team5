# E-0169 exec report - paraphrase sampling and strength-order selection with a working translator

**Outcome.** Stopped by registered gate G1 on the fit split (12 theorems): only 4 of 12 have a faithful, Lean-proved draw among 16 original draws (need >= 6). The 111 evaluation theorems were not generated; no verdict for C-0303 or C-0302 (infeasible). Total measured GPU time 1.02 GPU-h of the 12 cap (profile gpu24, RTX 3090, one profile for the whole experiment).

## What was run
- Manifest (inputs/manifest.json, sha256 d1cfc407...): 12 fit (E-0165 calibration) + 111 evaluation theorems (80 E-0165 evaluation + 11 admitted spares + 36 E-0167 held-out, 16 duplicates removed by canonical statement; >= 100 gate passed), 31 premise-set clusters. Every reference was re-admitted through one pipeline: teammate guard (d5cb40a), finite model, bounded search with E-0167's budgets (1500 facts, 100000 bindings, 20 s) and Lean 4.15 + Mathlib (code/build_manifest.py, results admission via inputs/admission.json). E-0167 files were only read.
- Translator: E-0167's setting (code/gen.py + gen_e0167.py copies): Qwen3-4B thinking mode, symbol-name line, 8192 cap, T 0.6 / top-p 0.95 / top-k 20, vLLM max-model-len 20480, Slurm gpu24 through poc/slurm/job.sh. Samples are separate from E-0170's.
- Grading (PI 12-05): faithful iff logically equivalent to the reference; method recorded per class: exact (canonical match), lean (same finite-model behaviour and both component-wise implications replayed in Lean), model+proof, model-projection+proof (dropped unused ambient object, witness-based finite-model check, then Lean-proved). Exact-match is reported beside it.
- Paraphrases: 4 fixed instructions, thinking mode, audit (code/fp/paraaudit.py) + <= 50% word-4-gram overlap. Two revisions on the fit split (v1/v2 compared in revision 1, v3 in revision 2); v3 frozen (results/paraphrase_freeze.json): 36 of 48 slots usable. Hand read of the 36: 0 meaning changes found (first ~520 characters of each plus the audit of comparison words), G2 passed.
- Lean-replayed implications for the strength order (code/implications.py): 3 pairs, all accepted; uncertified pairs remove nothing.
- Fit generation: 12 theorems x (16 original + 4 paraphrase generations + 16 paraphrase-slot draws), 2 shards; all CPU steps through `--profile cpu`.

## Fit-split results (descriptive, 12 theorems; results/summary_fit.json, fit_descriptive/summary.json)
Gates: G1 fail (4 < 6); G2 pass (36 of 48 usable, hand read clean); G3 would pass (MDE 0.114 at s_D 0.377, n = 111).
Guard pass 30% of original draws, failure kinds: wrong predicate field names, images of non-edge sets, malformed goal comparisons. Faithful (equivalence) classes: 6 exact + 5 lean + 1 projection of 36.
Probability of a faithful Lean-proved pick (mean over 1000 draw orders; tokens per theorem incl. input):
| arm | equivalence | exact | tokens |
|---|---|---|---|
| first attempt | 0.089 | 0.016 | 4,333 |
| original resample 8 (= proved plurality = strength order = vacuity-filtered) | 0.256 | 0.074 | 32,212 |
| paraphrase (B = 8 draws) | 0.432 | 0.290 | 32,033 |
| first Lean-proved draw, cap 16 | 0.327 | 0.083 | 55,058 |
| original resample 16 | 0.333 | 0.083 | 69,100 |
Strength order changed no pick on the fit split (2 dominated classes, 0 vacuous proved). Matched-cost mixture (first attempt <-> original 16 at the cost of original 8): 0.194 (equivalence). Paraphrase minus original at 8: +0.176 (bootstrap CI -0.009 to 0.386 over 12 theorems; descriptive only; the prereg's win rows were not evaluated).

## Extra (labelled): E-0164 / E-0165 calibration re-graded by equivalence
results/regrade_e0164_e0165.json: E-0164 6 classes, E-0165 12 classes; 0 exact, 0 additionally equivalent. E-0164/E-0165 files untouched.

## Deviations / gaps
See the exec-report block. arXiv:2410.20936 not reproduced (gap). Hand read limited to the first ~520 characters of each usable paraphrase.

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
