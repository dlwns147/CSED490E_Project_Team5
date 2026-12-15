# Preregistration — Preference training on refuted translations vs survivor-only SFT at matched compute

**In plain words:** We train Qwen3-4B on its own translations that survive a small-graph counterexample search, once with plain supervised fine-tuning and once with preference training that also pushes down refuted translations of the same prompts. Both models then translate held-out theorems in one shot with no checker. It tells builders whether keeping refuted samples as negatives is worth it.

- Type: poc
- Target claims: C-0365
- Code change: new
- Depends on: E-0171
- Actions: win → repeat on a second theorem family and a second seed; kill → use rejection-sampled supervised data only.
- Retry because: none
- Rival mechanism: extra optimizer compute, not the negatives, explains any gain, so the twice-epoch SFT control matches DPO; or the negatives rarely contain the dominant wrong class, so DPO equals SFT.
- Threshold basis: 5 points is the smallest one-shot gain that makes builders keep negatives. The gate 2.80·s_D/√n ≤ 0.05 uses the paired s_D of this exact contrast on 24 development structures.
- Size: unit = theorem (128 evaluation, 2 wordings; E-0171 split). The draws per theorem m ∈ {4, 8, 16} is chosen on development as the smallest m meeting the gate; if m = 16 fails, infeasible and no evaluation. E-0171 gave s_D = 0.2386 and MDE 5.9 points at m = 4 for a different contrast.
- Units per arm: 128
- Inputs: E-0171/inputs/manifest.json, E-0171/inputs/specs.json, E-0171/results/candidates.jsonl (teacher traces and splits), E-0171/results/gate_dev.json, E-0171/code/build_train.py, ~/SJ/POSTECH/nlp/poc/sft_lora.py; the base model under /SSD/huggingface (not checked here).
- Start from: E-0171 build_train.py and sft_lora.py; add a DPO term (β = 0.1, reference = base weights, SFT-NLL coefficient 1.0).
- One-item command: none (stage 0 smokes 2 pairs and 10 steps)
- Expected fields: per theorem and arm: one-shot output, faithful flag, Lean outcome, tokens, wrong class.
- Question: Does DPO on (survivor, refuted) pairs beat SFT on the same positives at matched compute?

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

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0365 negatives help | pref ≥ SFT + 0.05, LCB > 0, dominant wrong class shrinks more | UCB < +0.02 |

## Design
- Manipulated: loss. Arms: sft_survivors (E-0171's checkpoint, reused), sft_double (same positives, twice the epochs; compute control), preference (same positives and NLL plus DPO).
- Controlled: the identical retained positives (one per source), a same-prompt negative drawn uniformly from validated-witness-refuted teacher samples, one seed, and one-shot decoding with zero retries. Training tokens of preference and sft_double within 10%.
- Stage 0: share of pairs whose negative drops the ambient graph. If below 15%, infeasible. Paired s_D on development structures.
- Sanity: a planted negative-only batch must lower the negative's likelihood.

## Metrics
- Primary: one-shot faithful, Lean-proved rate (paired difference). Secondary: dominant-class share, tokens, blind audit of at least 20% of changed outputs.

## Decision rule
| Outcome | Interpretation | Status | Next |
|---|---|---|---|
| win rows met | negatives help beyond compute | C-0365 promote | second family |
| kill met | no gain | C-0365 killed | SFT only |
| gate fails | imprecise | unchanged | more draws |

## Budget
- Max GPU-hours: 20. Max wall-clock: 12 hours.

## Pseudocode
```
build pairs; train preference and sft_double; dev gate picks m
evaluate three arms one-shot; paired structure-cluster bootstrap
```
