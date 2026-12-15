# E-0165 exec report — At equal total tokens, does mixing paraphrases increase faithful, Lean-proved selections?

**Question.** At equal total tokens, does mixing paraphrases increase faithful, Lean-proved selections?

**Outcome in two sentences.** The pool admission gate passed (103 >= 92 theorems), but the 12-theorem calibration showed s_D = 0 (not one of 12 calibration theorems had a faithful, guard-passing translation in either arm), so the registered power gate failed and the evaluation was not run: **underpowered, no verdict**. Qwen3-4B (bf16, vLLM, T 0.6 / top-p 0.95 / top-k 20, 2048 output tokens, teammate prompt) passes the teammate's structural guard on only a few percent of draws.

## What was run
- Shared theorem pool (built and admitted once, same manifest in E-0164 and E-0165; pool_sha256 804ac0344c4ab9ffd8e5f9263bf19a13097fd0619c3b2a5fb7ab5cd617079cec; results/pool/{candidates,admission,pool,manifest}.json; code/pool/build_pool.py + freeze.py, job 20261205-023118_f84af3_pool_freeze in E-0164). 344 candidate theorems = the teammate's five lemmas verbatim + 339 new ones (20+ hypothesis contexts x goals, English rendered in the teammate's style, reference in statement language v2). Admission per theorem: reference passes the teammate guard with no unused symbol; true on 3,000 finite-model instances (3x3 vertices) with the hypotheses satisfied on >=60; every hypothesis necessary (dropping it gives a finite-model counterexample); bounded search finds a derivation; Lean 4.15 + Mathlib accepts it with only standard axioms; one theorem per canonical statement. Counts: 166 redundant-hypothesis, 34 rarely-satisfied, 10 false, 13 search budget (7 facts, 6 attempts), 18 duplicate canonical statements, 103 admitted (>= 92: gate (a) passed). Frozen split by seeded shuffle (seed 20261205): 12 calibration + 80 evaluation (11 admitted spare).
- Model call stack: teammate raw Qwen3 cheap-mode prompt (code/fp/vllmclient.py: system + English + statement_language_v2 + schema_v2), vLLM from the project docker image on Slurm profile **gpu24** (RTX 3090, one profile for the whole experiment; smoke24 + 2 calibration shards). The first `gpu` (RTXPro6000) smoke job was cancelled while still pending after the PI allowed gpu24.
- CPU pipeline (profile cpu): guard (teammate statement_lang.parse_statement + unused-symbol erasure) -> canonical class key (alpha/order/sum-commutation/ge-le/eq-symmetry) -> finite-model check -> generalised bounded search (code/fp/prover.py; reproduces the teammate's five frozen tasks, all Lean-verified) -> Lean batch (code/fp/leanrun.py) -> reference label.
- Arms registered: original_resample (32 draws, T tokens), paraphrase (4 paraphrases by Qwen3-4B, mechanical preservation audit code/fp/paraaudit.py, rejected -> original wording; round robin 10 draws/slot to budget T minus paraphrase generation tokens), mixture, first_attempt.
- Known-answer test (results/sanity_test.json): passed.
- Smoke (2 theorems, original + paraphrase draws, full CPU pipeline): passed.

## Calibration results (12 theorems, results/summary_calibration.json, select_calibration.json)
- E-0165 arms on calibration (faithful, Lean-proved selection rate; tokens/theorem incl. input): paraphrase 0.00 (46092 tok, 30.0 draws, guard-pass 0.086, pool-hit 0.00); original_resample 0.00 (49058 tok, 32.0 draws, guard-pass 0.076, pool-hit 0.00); mixture 0.00 (46121 tok, 30.1 draws, guard-pass 0.086, pool-hit 0.00); first_attempt 0.00 (1532 tok, 1.0 draws, guard-pass 0.167, pool-hit 0.00).
- 864 translation draws: {'ok': 67, 'structure': 797}; guard failures {'image/set argument not an edge set': 287, 'more than 8 symbol declarations (types L, R declared as sets)': 77, "undeclared symbol (e.g. 'left', 'image', 'card')": 181, 'invalid JSON': 32, 'predicate fields wrong (wrong/missing field names)': 216, 'other: Goal comparison.left must be a 1-48 char': 3, 'other: cover.right requires a symbol of type ri': 1}. Guard-passing classes 12: 9 false, 3 Lean-proved, 0 faithful. Paraphrases accepted by the mechanical audit 48/48; paraphrase generation cost 2010 tok/theorem vs 49058 for the 32 original draws; q (guard pass) original 0.076, slots [0.067, 0.067, 0.108, 0.075]; f (faithful share) 0 everywhere.
- Gate: s_D = 0.00, 2.80 s_D/sqrt(80) = 0 <= 0.15 numerically but s_D = 0 -> underpowered by the prereg rule.

## Deviations
See the exec-report block. Nothing unrun is listed as decision-affecting: the evaluation and every row that depends on it are not run because the registered gate stopped it.

## Gaps
- arXiv:2410.20936 (symbolic equivalence + back-translation selector): not reproduced (needs a back-translation / embedding stage; with 0 faithful guard-passing candidates in calibration it could not change the stop).
- Teammate's quantized qwen3:4b-q4_K_M build (Ollama): not available here; HF weights used, as the prereg allows.

## Files
results/{pool,raw (symlinks to nlp_data/rloop_raw/E-0165),processed_calibration.json,select_calibration.json,summary_calibration.json,sanity_test.json,metrics.json,per_unit.jsonl,figures,logs_txt,jobs.jsonl}; code/{fp,pool,teammate,lane.sh,gen*.py,analyze*.py,final*.py,sanity*.py}.
GPU-hours measured (jobs.jsonl, profile gpu24 unless noted): 0.539 GPU-h (smoke 0.127, calibration 0.325, cancelled pending job 0.086); cap 4.

```exec-report
status: done
gpu_h_used: 0.539
results_dir: experiments/E-0165/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Underpowered stop: calibration s_D = 0, so the registered gate stops the evaluation", registered: "evaluate 80 theorems if the gate passes", ran: "calibration only (12 theorems)", affects_decision: false}
  - {what: "paired_diff_ci_low / paired_diff_ci_high and faithful rates are null (not measured); per_unit.jsonl has null eval rows", registered: "bootstrap over 80 theorems", ran: "not run", affects_decision: false}
  - {what: "Search is the generalised closure of the teammate's rules with a final linear-arithmetic step closed by omega; teammate bubblewrap sandbox / kernel replay not used; same budgets", registered: "copy of the teammate's bounded search and Lean export", ran: "code/fp/prover.py + leanrun.py (regression: reproduces the five frozen tasks)", affects_decision: false}
  - {what: "Implication certificates for the strength order are checked by a Python rule checker, not replayed in Lean; equal-signature statements stay separate classes", registered: "certify component implications / Lean equivalence", ran: "python certificate", affects_decision: false}
  - {what: "Slurm GPU profile gpu24 (RTX 3090) used for all sampling, one profile for the experiment, per PI", registered: "gpu", ran: "gpu24", affects_decision: false}
changed_files_outside_experiment: []
summary: "Pool admitted (103>=92); calibration 12 theorems: 0 faithful guard-passing translations in either arm, s_D = 0 -> underpowered, no verdict, evaluation not run."
```
