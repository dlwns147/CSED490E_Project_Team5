# E-0171 exec report: countermodel-veto self-training versus valid-sample self-training

**Question.** Does training Qwen3-4B on its own countermodel-surviving translations add faithful one-shot accuracy beyond training on its own merely well-formed translations?

**Summary.** All planned stages ran (theorem generation, teacher sampling, two LoRA students, dev gate, evaluation on 128 theorems, gpt-oss-20b). The dev gate passed (s_D 0.239, MDE 0.059 <= 0.10). On 128 unseen-structure evaluation theorems the veto student reaches 0.244 faithful-and-Lean-verified one-shot (valid-sample student 0.223, untrained 0.215): gain over the valid-sample student +0.021 [-0.021, +0.066]. Neither win row is met; the kill row on `gain_vs_valid_ci_high < 0.10` is met (0.066), the frontier kill row is not (0.054 >= 0). One training seed.

## What ran (all numbers in results/summary.json, summary_eval.json, summary_dev.json, gate.json, oss20b.json, train_stats via summary.json["train_data"])
- Profile for every generation/training job: gpu48 (RTX6000ADA/L40S, one 48 GB card). Qwen3-4B, vLLM with LoRA enabled for every job, thinking mode, 8192 output cap, T 0.6, top_p 0.95, top_k 20 (E-0170 settings, code/gen171.py copies E-0170 gen.py prompt).
- Theorems (code/theorems.py, seed 171): 1,480 candidate specs, 1,448 admitted (veto-free, found by search, Lean-proved); frozen manifest inputs/manifest.json: 400 train (chain / chain+distractor topologies; bound, endpoint-image and projection goals), 24 dev, 128 eval (families absent from training: tree-bound 29, tree-imgbound 36, tree-proj 33, pair-proj 30), 552 distinct isomorphism classes, none an E-0167 pool class. Two wordings each (wording 2 never in training).
- Teacher: 8 samples x 400 training theorems (wording 1) = 3,200 samples, 11.83M tokens. Valid 58.3%, survivor 33.2%, faithful share of survivor samples 94.1%.
- Training data: 346 sources with both a valid sample and a survivor; one uniformly drawn target per arm (draw seed 0); both arms 346 examples, 3 epochs, 66 optimizer steps (16 examples), LoRA r16/alpha32, lr 1e-4 cosine, seed 0, same permutation. Target tokens 881,698 (valid) vs 904,926 (veto), ratio 1.026. Faithful (equivalence) share of targets 0.595 (valid) vs 0.948 (veto); predicted gap lambda*(q_S-q_V) = 0.353*lambda (0.035 at lambda 0.1, 0.18 at 0.5). 21.7% of sources drew the same sample in both arms. Final training loss 0.0894 (valid) vs 0.0881 (veto); KL(student||base) per completion token on 96 base dev samples 0.0280 (valid) vs 0.0278 (veto).
- Dev gate (24 theorems, both students, 2 wordings x 2 draws): s_D = 0.239, 2.80 s_D/sqrt(128) = 0.059 <= 0.10: evaluation run. Dev success base 0.229, valid 0.208, veto 0.281.
- Evaluation: 128 theorems x 2 wordings x 2 draws per student (one-shot); base untrained 8 samples per theorem-wording (one-shot = samples 0,1; first-survivor streams caps 1-8 from sample 0); gpt-oss-20b 2 draws x 2 wordings (reasoning effort medium, T 1.0, 16,384 cap).
- Success = equivalence grade faithful (PI definition) AND Lean-proved statement of the candidate's own canonical class. Strict (exact-match-style) grade reported beside it.

## Results (128 evaluation theorems, equivalence grade; one training seed)
| Arm | success | tokens/theorem (prompt+completion) | survival (valid, no countermodel) | faithful share of survivors | strict success |
|---|---|---|---|---|---|
| untrained one-shot | 0.215 | 3,716 | 0.229 | 0.940 | 0.113 |
| valid-sample student | 0.223 | 3,711 | 0.238 | 0.934 | 0.125 |
| veto (survivor) student | 0.244 | 3,812 | 0.264 | 0.926 | 0.135 |
| gpt-oss-20b one-shot | 0.711 [0.670, 0.752] | 2,550 | 0.727 | n/a | n/a |

Untrained first-survivor frontier (tokens, success): FS1 3,753 / 0.234; FS2 6,500 / 0.348; FS3 8,788 / 0.406; FS4 10,864 / 0.473; FS5 12,681 / 0.512; FS6 14,246 / 0.539; FS7 15,652 / 0.562; FS8 16,941 / 0.570 (hull with the origin gives matched-cost mixtures).

| Registered row | observed | threshold | met |
|---|---|---|---|
| gain_vs_valid (win) | +0.0215 | > 0.10 | no |
| gain_vs_valid_ci_low (win) | -0.0215 | > 0 | no |
| frontier_gain_ci_low (win) | -0.0428 | > 0 | no |
| gain_vs_valid_ci_high (kill) | 0.0664 | < 0.10 | yes |
| frontier_gain_ci_high (kill) | 0.0539 | < 0 | no |
Frontier gain of the veto student +0.007 [-0.043, +0.054]; of the valid student -0.009 [-0.065, +0.043].

By family (veto minus valid, theorem-clustered 95% CI): tree-bound -0.052 [-0.129, +0.026] (n 29); tree-imgbound +0.014 [-0.035, +0.063] (36); tree-proj +0.106 [-0.008, +0.220] (33); pair-proj +0.008 [-0.083, +0.100] (30). By wording: wording 1 (seen): base 0.289 / valid 0.344 / veto 0.344; wording 2 (unseen): 0.141 / 0.102 / 0.145.
Survival vs faithfulness: the veto student's survival rose (0.264 vs 0.238 valid, 0.229 base) and its faithful share among survivors slightly fell (0.926 vs 0.934 / 0.940); unfaithful survivors 2.0% / 1.6% / 1.4% of outputs. Structure failures dominate all arms (54-56% of outputs unparsable); truncation 1.6% (veto), 1.2% (valid), 0 (base).
Cost: teacher sampling 1.76 GPU-h, training 1.50 GPU-h (2 arms), dev 0.26, evaluation 1.97, gpt-oss-20b 0.36; with smoke tests about 6.2 GPU-h in total (cap 14). Deployed theorems needed to repay teacher + training (training tokens counted 3x forward) against the base frontier: veto student 132,781 theorems (saving 178 tokens/theorem at its success level); valid student never (it sits below the frontier).

## Checks
- Known-answer (code/sanity171.py, results/sanity_test.json): E-0170 T056 grading tests pass; a planted 0.10 paired gain recovered (estimate 0.0996 [0.074, 0.127]); false statements (matching premise dropped) vetoed 60/60 under the strict replay (code/veto_strict.py, results/veto_fixtures.json: all 60 parse and are rejected with an explicit countermodel, 0 exceptions, 0 not vetoed); all references unvetoed, Lean-ok; vl.veto equals fl.analyse veto on 10 statements.
- Wording audit: independent regex parser reads both wordings of all 552 theorems back to the gold statement, 0 mismatches (results/wording_audit_programmatic.json); I read 30 wording/gold pairs by hand: no inconsistency.
- Grader audit by hand: 40 of the 127 cells where the two students' success differs were read (reference vs successful candidate): every success was either identical to the reference or the reference with an unused ambient edge set dropped / matching(E,M) written as M subset E with matching(M,M) (equivalent); no grading error found.
- Smoke: scoring path smoke job (`--smoke`, results/smoke_check.json passed), earlier smoke of 2 theorems through generation, grading, Lean, a 10-step training run and serving an adapter.

## Deviations
- Only 35 distinct tree-bound classes were admitted, so evaluation family counts are 29/36/33/30 instead of equal strata (total 128, dev 24): no registered row changes (affects_decision false).
- The `gpu48` profile hit node n63 (GPU needs reset, docker CDI failure at container start); until the profile excluded n63, jobs were handed to the engine with `--sbatch-script` excluding n63 (teacher, training, smoke, dev jobs). The engine could not measure them (sacct permission denied; rows say rc 1 / gpus 0): their success was judged by log, GPU-h estimated from log wall times (code/gpuh.py, results/gpu_hours.json). Evaluation and gpt-oss jobs ran under `--profile gpu48` and are engine-measured. No effect on any registered row.
- The first attempt's results were restored from attempts/attempt-1 after an engine restart; no finished job was rerun.
- gpt-oss-20b: temperature 1.0, medium reasoning effort, 16,384 token cap, 2 draws x 2 wordings (a model-specific setting; tokens include reasoning). It is a comparison row, not part of the registered rows.
- Dev gate analysis ran with 100 bootstrap draws (only s_D is used).
- Hand audit read 40 of 127 disagreement cells (prereg: up to 40).
- The student numerics: vLLM serves the LoRA adapters unmerged on the same server as the base model.

## Files
results/metrics.json, per_unit.jsonl, summary.json (per arm, per family, per wording, cost, training logs), summary_eval.json, summary_dev.json, gate.json, candidates.jsonl (one row per sample, all stages), oss20b.json, figures/ (3), logs_txt/, raw -> ~/SJ/POSTECH/nlp_data/rloop_raw/E-0171 (raw generations, adapters valid/ veto/, training logs). Code in code/ (theorems.py, gen171.py, proc171.py, build_train.py, train171.py, analyze171.py, finish171.py, gpuh.py, sanity171.py, audit_wordings.py, figs171.py, lanes). Reused read-only from E-0170/E-0167 (fl.py, fl_prove.py, grading.py, teammate code @ d5cb40a) and E-0147/poc/sft_lora.py (training recipe).


## Audit fixes (round 1)
- Fix 1: veto fixtures replayed strictly on CPU (exceptions no longer count as vetoes): 60/60 genuine vetoes; fixture-level outcomes in results/veto_fixtures.json.
- Fix 2: accuracy-tokens figure regenerated with the registered frontier (upper hull of untrained points incl. the zero-token policy), answer-time check named (countermodel veto on the candidate alone), student markers described as point estimates (code/figs171.py, results/figures/accuracy_tokens.png).
