# Preregistration — DPO on refuted translations vs survivor-only SFT (Qwen3-4B, bipartite matching lemmas)

**In plain words:** Qwen3-4B writes JSON formal statements for bipartite-graph theorems. We train on its own samples: SFT sees only countermodel survivors; DPO sees (survivor, countermodel-refuted) pairs of the same prompt. We test whether the refuted negatives add faithful, Lean-proved one-shot rate on held-out theorem structures, at the same tokens. Lean and countermodel search are used for training data and scoring only; at answer time there is no check.

- Type: discriminative
- Target claims: C-0365
- Code change: new
- Depends on: none
- Actions: win → run a second seed and a blind audit of changed outputs, then compare on the accuracy–tokens plane against first-survivor sampling; kill → train on survivors only (C-0314's PoC) and drop the refuted negatives.
- Retry because: none (first run of C-0365)
- Rival mechanism: Refuted samples are not in the dominant wrong class (it drops the ambient graph, stays true, and passes the veto), so DPO only re-normalises survivor mass as SFT does. It predicts a DPO−SFT gap near 0 and an unchanged ambient-drop share; the claim predicts a gap ≥ +0.05 and a smaller ambient-drop share under DPO.
- Threshold basis: With s_D = 0.15 per theorem (conservative; recomputed in smoke) and n = 150 theorems, MDE = 2.80·0.15/√150 = 0.034. +0.05 is the smallest gain that would justify keeping negatives, since it costs one extra pair-building pass. A paired upper bound below +0.02 means negatives are not worth keeping.
- Size: 120 train structures (16 draws each, pairs built from them) and 150 test structures (16 one-shot draws per arm), all fresh synthetic theorems, no structure in both splits. Units per arm: 150
- Inputs: `E-0170/code/build_manifest.py`, `E-0170/code/gen.py`, `E-0170/code/fl.py`, `E-0170/code/fl_prove.py`, `E-0170/code/fl_run.py`, `E-0170/code/analyze.py`, `~/SJ/POSTECH/nlp_data/rloop_raw/E-0170/gen_all.jsonl` (base rates), `~/SJ/POSTECH/nlp_data/rloop_raw/E-0177/s1_0of4.jsonl` (row format: text, finish, prompt_tokens, completion_tokens, id, arm, sample), `/SSD/huggingface` (Qwen3-4B weights, not checked)
- Start from: `E-0170/code/gen.py` (generation) and `fl_prove.py` (countermodel + Lean grade); new `train.py` for LoRA SFT / DPO.
- One-item command: none (new code; smoke runs 2 train theorems end to end and the 3 fixtures)
- Expected fields: `unit_id`, `split`, `arm` (base | sft | dpo | dpo_shuf), `draw`, `survivor`, `faithful_proved`, `ambient_drop`, `completion_tokens`, `finish`

**Arms** (same LoRA rank, same steps, same learning rate, 1 seed each): base; SFT on survivors; DPO on same-prompt pairs (β = 0.1); diagnostic DPO with negatives from another prompt (`dpo_shuf`). Measured baselines on the same test panel: base one-shot and first-survivor sampling at caps 1–8, plus their matched-token mixtures. Tokens charged = prompt + all completion tokens, thinking included.

**Known-answer test:** (a) DPO loss with policy = reference equals ln 2 = 0.693 (tolerance 0.01); (b) the grader accepts a reference translation and rejects a planted ambient-graph-free one that is not equivalent; (c) no structure appears in both splits.

**Power gate:** smoke computes s_D from base and SFT test outputs; if 2.80·s_D/√150 > 0.05 the run stops as infeasible (not as a kill).

```predictions
- claim: C-0365
  role: win
  metric: dpo_minus_sft_faithful_rate
  group: dpo
  direction: above
  threshold: 0.05
  why: "A gain of at least 5 points in one-shot faithful, Lean-proved rate over survivor-only SFT at matched steps."
  p: 0.3
- claim: C-0365
  role: win
  metric: dpo_minus_sft_faithful_rate_lo95
  group: dpo
  direction: above
  threshold: 0.0
  why: "The paired theorem-clustered 95% lower bound excludes zero."
  p: 0.3
- claim: C-0365
  role: win
  metric: dpo_over_sft_token_ratio
  group: dpo
  direction: below
  threshold: 1.1
  why: "One-shot token cost stays within 10% of the SFT arm."
  p: 0.8
- claim: C-0365
  role: win
  metric: n_fixture_pass_of_3
  group: dpo
  direction: above
  threshold: 2.5
  why: "Known-answer tests pass; otherwise the run is infeasible, not informative."
  p: 0.85
- claim: C-0365
  role: kill
  metric: dpo_minus_sft_faithful_rate_hi95
  group: dpo
  direction: below
  threshold: 0.02
  why: "The paired upper bound is below +0.02: refuted negatives add nothing worth keeping."
  p: 0.4
```
