# Preregistration — Route proof continuation on admitted gaps

Test whether a lexical gate buys more valid proofs than measured continuation rivals at equal gross tokens. Submit one proof per policy and grade offline.

- Type: discriminative
- Target claims: C-0363
- Code change: new
- Depends on: none
- Actions: win → compare against fresh uninterrupted caps on a second panel; kill → close lexical routing and retain the measured rival.
- Retry because: none
- Rival mechanism: The flag marks difficult proofs with little net repair and yields a nonpositive matched-cost advantage.
- Threshold basis: Positive validity at equal tokens changes the allocation choice. Plan to detect 2.4 percentage points, the draft's three-point gain less a 20% matched share of that gain for uniform extension. This is a planning effect.
- Size: 560 independent held-out problems, one seed schedule each, plus 64 disjoint dry problems. Review scenario SD 0.245 implies MDE ≈ 2.9 points for the raw paired gain at 560. For the 2.4-point frontier effect require conservative dry projection 2.80 × full-design bootstrap SE ≤0.024, including both sampling phases.
- Units per arm: 560
- Inputs: `~/SJ/POSTECH/nlp_data/proof/opc/generic.parquet`, `~/SJ/POSTECH/nlp_data/proof/opc/putnambench.parquet`, `E-0163/results/manifest.json`, `E-0163/code/inputs/sanity_set.json`, `/SSD/huggingface/openai/gpt-oss-20b`, `/SSD/huggingface/openai/gpt-oss-120b` (worker mounts).
- Start from: none
- One-item command: none
- Expected fields: Problem, split, seed, prefix hash, logprobs, gates, branch inclusion, proof ID, charges, finish reason, human inclusion and grading provenance.
- Question: Does lexical routing beat the live continuation frontier?

```predictions
- {claim: C-0363, role: win, metric: frontier_lcb, group: lexical, direction: above, threshold: 0, p: 0.20, why: "Lexical routing buys more valid proofs at equal tokens."}
- {claim: C-0363, role: kill, metric: frontier_ucb, group: lexical, direction: below, threshold: 0, p: 0.25, why: "A measured continuation mixture buys more valid proofs at equal tokens."}
```

## Design and metrics

- Deduplicate proof statements and exclude archived and fixture problems. Freeze splits, one 32k base policy, the five-phrase last-sentence rule over the last 256 thinking tokens, and a 4,096-token continuation limit with common final-answer allowance. Use mean sampled log probability over the last 128 thinking tokens and a dry cutoff targeting the lexical routing rate. Use a frozen tie rule.
- Generate closing for all. At natural boundaries generate quoted Wait on all flagged states and generic Wait on the union of both gates plus a simple random half of other eligible states. Give uniform and confidence rivals both generic-only and shared-action variants. Unreached boundaries retain closing. Weight sampled branches by inverse inclusion and compare at measured gross costs using all feasible two-policy mixtures.
- Smoke on 1–2 dry units. Verify exact boundary tokens, verbatim quotation in thinking, and charge reconciliation. A known-answer pair with one rescue on two problems gives 0.5 gain. Costs 10 and 30 match cost 20 with weight 0.5.
- The PI designates blinded human proof readers before generation. Reserve 64 dry bundles and up to 200 evaluation bundles, at most three proofs each, plus 80 second or adjudication reads, at most 872 reads. Audit statements, rubric and judge fixtures. Use the existing 120b grader offline as an auxiliary score. Oversample bundles with judge disagreements and assign positive sampling probabilities to concordant bundles. Correct paired scores with inverse-probability-weighted human residuals. Count missing or truncated submissions as invalid and adjudicate grader failures as missing scores.
- Report strict validity and gross tokens for each arm, including repeated context and failed policy calls. Refit costs and the frontier in a paired problem bootstrap respecting both sampling phases. Report net rescues, prevalence, invalidity discrimination, cap hits and the card's base gain and dose as secondary diagnostics.

## Decision and budget

| Outcome | Action |
|---|---|
| Win row | Advance to independent cap-frontier confirmation. |
| Kill row | Close the scoped policy claim. |
| Interval touches zero | Keep the claim hypothesized. |
| Precision projection fails | Stop after dry sizing and report the shortfall. |
| Capacity, branch, input or cost overlap fails | Return as infeasible. |

- Max GPU-hours: 16 total, at most 2 before release. Parallel problem shards, at most four active GPU-hours per shard. Report offline judge tokens and human time separately.

```text
freeze inputs and verify capacity; smoke; run dry split and lock cutoff
release only if precision and throughput pass; generate sampled branches
blind and grade bundles; bootstrap costs and corrected validity; apply verdict
```
