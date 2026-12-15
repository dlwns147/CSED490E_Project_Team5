# Start packet — E-0206 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: poc
- Target claims: C-0365
- Code change: new
- Depends on: E-0171
- Actions: win → repeat on a second theorem family and a second seed; kill → use rejection-sampled supervised data only.
- Retry because: none
- Rival mechanism: extra optimizer compute, not the negatives, explains any gain, so the twice-epoch SFT control matches DPO; or the negatives rarely contain the dominant wrong class, so DPO equals SFT.
- Threshold basis: 5 points is the smallest one-shot gain that makes builders keep negatives. The gate 2.80·s_D/√n ≤ 0.05 uses the paired s_D of this exact contrast on 24 development structures.
- Size: unit = theorem (128 evaluation, 2 wordings; E-0171 split). The draws per theorem m ∈ {4, 8, 16} is chosen on development as the smallest m meeting the gate; if m = 16 fails, infeasible and no evaluation. E-0171 gave s_D = 0.2386 and MDE 5.9 points at m = 4 for a different contrast.
- Inputs: E-0171/inputs/manifest.json, E-0171/inputs/specs.json, E-0171/results/candidates.jsonl (teacher traces and splits), E-0171/results/gate_dev.json, E-0171/code/build_train.py, ~/SJ/POSTECH/nlp/poc/sft_lora.py; the base model under /SSD/huggingface (not checked here).
- Start from: E-0171 build_train.py and sft_lora.py; add a DPO term (β = 0.1, reference = base weights, SFT-NLL coefficient 1.0).
- One-item command: none (stage 0 smokes 2 pairs and 10 steps)
- Expected fields: per theorem and arm: one-shot output, faithful flag, Lean outcome, tokens, wrong class.
```predictions
- claim: C-0365
  role: win
  metric: gain_vs_sft_double_point
  group: preference
  direction: above
  threshold: 0.05
  why: "At least 5 points over the compute-matched SFT control."
  p: 0.15
- claim: C-0365
  role: win
  metric: gain_vs_sft_double_lcb
  group: preference
  direction: above
  threshold: 0.0
  why: "The clustered lower bound excludes no gain."
  p: 0.12
- claim: C-0365
  role: win
  metric: token_ratio_vs_sft
  group: preference
  direction: below
  threshold: 1.10
  why: "One-shot tokens within 10% of the supervised arm."
  p: 0.8
- claim: C-0365
  role: kill
  metric: gain_vs_sft_double_ucb
  group: preference
  direction: below
  threshold: 0.02
  why: "Negatives add nothing decision-relevant."
  p: 0.5
```

## Code the prereg names (outline)

- `~/SJ/POSTECH/nlp/poc/sft_lora.py` (87 lines)
  13: class TailTrainer(Trainer):
  15: def __init__(self, *a, **k):
  19: def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
  31: def arg(name, default):
  35: def main():
  53: def collate(batch):
