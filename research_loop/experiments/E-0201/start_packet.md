# Start packet — E-0201 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0363
- Code change: new
- Depends on: none
- Actions: win → compare against fresh uninterrupted caps on a second panel; kill → close lexical routing and retain the measured rival.
- Retry because: none
- Rival mechanism: The flag marks difficult proofs with little net repair and yields a nonpositive matched-cost advantage.
- Threshold basis: Positive validity at equal tokens changes the allocation choice. Plan to detect 2.4 percentage points, the draft's three-point gain less a 20% matched share of that gain for uniform extension. This is a planning effect.
- Size: 560 independent held-out problems, one seed schedule each, plus 64 disjoint dry problems. Review scenario SD 0.245 implies MDE ≈ 2.9 points for the raw paired gain at 560. For the 2.4-point frontier effect require conservative dry projection 2.80 × full-design bootstrap SE ≤0.024, including both sampling phases.
- Inputs: `~/SJ/POSTECH/nlp_data/proof/opc/generic.parquet`, `~/SJ/POSTECH/nlp_data/proof/opc/putnambench.parquet`, `E-0163/results/manifest.json`, `E-0163/code/inputs/sanity_set.json`, `/SSD/huggingface/openai/gpt-oss-20b`, `/SSD/huggingface/openai/gpt-oss-120b` (worker mounts).
- Start from: none
- One-item command: none
- Expected fields: Problem, split, seed, prefix hash, logprobs, gates, branch inclusion, proof ID, charges, finish reason, human inclusion and grading provenance.
```predictions
- {claim: C-0363, role: win, metric: frontier_lcb, group: lexical, direction: above, threshold: 0, p: 0.20, why: "Lexical routing buys more valid proofs at equal tokens."}
- {claim: C-0363, role: kill, metric: frontier_ucb, group: lexical, direction: below, threshold: 0, p: 0.25, why: "A measured continuation mixture buys more valid proofs at equal tokens."}
```
