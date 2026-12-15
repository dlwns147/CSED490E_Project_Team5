# Start packet — E-0198 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0358
- Code change: new
- Depends on: none
- Actions: win → design a length-conditioned penalty exemption against rarity-conditioned protection at matched tokens; kill → drop this median-based exemption rule.
- Retry because: none
- Rival mechanism: Rarity alone ties problems at equal base count and benchmark. Length filtering predicts more misses as short correct mass falls. Training context or prompt response can also affect checkpoint losses.
- Threshold basis: +0.05 AUROC is the planning gain that earns an intervention test; an upper bound below +0.02 rules out even a two-point gain.
- Size: Per pair, disjoint 150-problem sizing panel and up to 450 evaluation problems. On the pilot, bootstrap paired whole problems within source; estimate SD at projected evaluation sizes by resampling pilot problem clusters with replacement. Select the smallest prespecified size in {300, 375, 450} with MDE = 2.80 × bootstrap SD ≤0.05 and projected ≥40 losses and ≥40 retentions. Use observed pilot class and cell counts; hold if informative cells are too sparse.
- Inputs: None local. Stage and pin the public model and dataset snapshots before sampling.
- Start from: none
- One-item command: none
- Expected fields: problem, split, checkpoint revision, seed, answer, offline label, input/output tokens, sampled log probabilities, finish reason, truncation, tool-use and retry provenance.
```predictions
- claim: C-0358
  role: win
  metric: qualified_pairs
  group: length_vs_rarity
  direction: above
  threshold: 1.5
  why: "Both pairs show a decision-relevant ranking gain."
  p: 0.15
- claim: C-0358
  role: kill
  metric: precise_failed_pairs
  group: length_vs_rarity
  direction: above
  threshold: 0.5
  why: "At least one pair rules out a two-point gain."
  p: 0.35
```
