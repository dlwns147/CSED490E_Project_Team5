# Start packet — E-0193 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: poc
- Target claims: C-0347
- Code change: new
- Depends on: none
- Actions: win → add gold-answer RLVR, TTRL majority-vote and ShorterBetter arms and a second seed on bucket 0; kill → park C-0347 and keep the frozen policy as the Part B reference
- Retry because: E-0147 failed its audit on a fixed-price endpoint with no margin and no live frozen policy. This version fixes the cost denominator (N = 100,000), a kill-power gate, and one frozen runner configuration.
- Rival mechanism: the update only slides along the frozen frontier by adding finishers (finish-only arm saves the same tokens, accuracy falls in proportion on long-trace problems). The shortness reward predicts conditional finisher length falling beyond what finish rate explains.
- Threshold basis: 3 points because base accuracy is about 10–20% and a larger loss is a large relative loss; 15% because a smaller saving would not repay retraining. Both are set from deployment, not from the MDE. Noise comes from the stage-0 smoke study.
- Size: held-out bucket 1, about 53 problems × 8 attempts per arm, clustered by source family. Stage 0 counts families, measures paired SDs on dev families (upper 90% bound), and bootstraps paired accuracy and cost records at planned sizes.
- Inputs: ~/SJ/POSTECH/nlp_data/construct/instances.jsonl; E-0112/results/deps/model_sha256_ref_E0102.txt; E-0112/results/deps/mathconstruct_parsing.py.txt; E-0112/results/deps/e0102_grade.py.txt; E-0112/code/e0112_gen.py; E-0112/code/e0112_grade.py; Qwen3-4B under /SSD/huggingface (GPU server; revision hash recorded at stage 0)
- Start from: E-0112/code/e0112_gen.py (generation, stop-thinking forced close) and e0112_grade.py. New: LoRA trainer, comparator selection, paired analysis.
- One-item command: none (new code; the executor runs 1–2 units through the real runner and the fixtures first)
- Expected fields: problem, family, split, arm, seed, tokens_serving, tokens_failed, finish_reason, parsed, correct, reward
```predictions
- claim: C-0347
  role: win
  metric: acc_diff_lower95
  group: trained_short
  direction: above
  threshold: -0.03
  why: "paired family-clustered lower bound of trained minus frozen_selected accuracy excludes a loss of 3 points"
  p: 0.45
- claim: C-0347
  role: win
  metric: ktok_rel_diff_upper95
  group: trained_short
  direction: below
  threshold: -0.15
  why: "upper bound of the relative charged-token difference per served problem (N=100,000) shows at least 15% saving"
  p: 0.3
- claim: C-0347
  role: kill
  metric: kill_slack_min_upper95
  group: trained_short
  direction: below
  threshold: 0
  why: "one-sided 97.5% upper bound of the smaller of (accuracy slack/0.03, saving slack/0.15) is negative, so one requirement is ruled out"
  p: 0.35
```
