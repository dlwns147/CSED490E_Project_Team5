# Preregistration — Does correct length predict 64-draw losses?

For Part B, compare loss ranking at equal observed base rarity. Test transfer with a frozen rule on a second checkpoint pair.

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

## Design

- Checkpoints: `agentica-org/DeepScaleR-1.5B-Preview` → `l3lab/L1-Qwen-1.5B-Max`; `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` → `nvidia/DLER-R1-1.5B-Research`.
- Data: `HuggingFaceH4/MATH-500` levels 4–5, `HuggingFaceH4/aime_2024`, `MathArena/aime_2025`, `KbsdJames/Omni-MATH`. Deduplicate across panels and exclude normalized matches to `agentica-org/DeepScaleR-Preview-Dataset`. Hash-split by benchmark before generation.
- Controls: 64 independent seeds per arm per problem; temperature 0.6, top-p 0.95, 16,384 new tokens. Identical prompt within pair. L1 uses the 4,096-token instruction; DLER uses its native unbudgeted prompt and a 4,000-token normalization target. Run the trained arm after screening for base coverage.
- Sanity and audit: Tied scores give 0.5 AUROC and perfect separation gives 1, tolerance 1e-8. Smoke on two items. Before verdict, blindly audit parser disagreements, sole successes and cap hits against statements, gold answers and raw traces. Require the verdict to survive unresolved labels.

## Metrics

- Primary: Zero trained successes among base-covered problems. Pool lost–kept comparisons within benchmark and exact base count, weighted by eligible pair count. Rarity ties at 0.5. Freeze the candidate score as median correct output tokens divided by target. Use source-stratified paired problem bootstrap intervals; draws are nested.
- Verdict metrics: `qualified_pairs` counts audited pairs with ≥40 losses, ≥40 retentions, gain ≥0.05 and lower 95% bound >0. `precise_failed_pairs` counts audited pairs with the same class minima and upper 95% bound <0.02.
- Secondary: Absolute AUROC, 60%/20% enrichment, low-count gain and short correct mass. Repeat with base counts and length from one 32-draw half and eligibility from the other. Use a separate trained half for mean-length prediction of misses in the remaining half. Report pass@64 and offline-scored first-answer and plurality accuracy at k=1,2,4,8,16,32,64 on the common screened cohort, with paired intervals at matched total tokens against parent mixtures. Charge all prompt, generation and retry tokens for evaluated policies; report research screening cost separately.

## Decision and budget

| Outcome | Action |
|---|---|
| Both qualify | A reviews evidence for support. |
| Either precisely fails | A reviews evidence for refutation. |
| Valid pilot or evaluation lacks precision | Hold as imprecise. |
| Asset, trace or execution check fails | D redesigns as infeasible. |

- Budget: 16 GPU-hours per pair, 32 total only if L1 qualifies. Independent precision on both pairs is required for the five-point transfer decision. Stop at each pair’s cap. Shard main runs by problem.
- Pseudocode: Pin → smoke → screen and size L1 → evaluate and audit → if qualified, screen and size DLER → evaluate and audit → emit ranking and frontier metrics.
