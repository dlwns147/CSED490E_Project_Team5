# Missing fact + think-on-failure for Lean proving on miniF2F (method 1 extended to formal proofs)

- Id: E-0222
- Part / setting: Part P (Lean is the accepted check). Extends the project's two answer-time wins to formal proving: (a) the missing fact (label-free context that supplies exact API usage: +3.5 to +22.6 pt, small models up to +44 pt; FINDINGS 10-17) and (b) cheap first, think only on a visible failure (always-think accuracy at 30-78% of the tokens). Lean is a perfect, free check, so (b) is exact here.
- Gap: E-0220's development smoke failed on invented Mathlib lemma names (ELABORATION_FAILED); earlier X4 runs found invented Mathlib names carry low token log-probability (AUROC 0.81), the same failure the API fact fixed for OR-Tools. Prover work retrieves premises (LeanDojo / ReProver, Yang et al. NeurIPS 2023; DeepSeek-Prover-V2; Goedel-Prover-V2) for trained provers; the label-free name card for a general reasoning model inside a think-on-failure cascade, measured on the accuracy-tokens frontier, is not reported.
- Estimand: on miniF2F test (244 statements, Lean 4 / Mathlib as in poc/run_lean.py), proved share of CASCADE+FACT minus the upper hull of the comparators at its mean charged tokens per statement.
- Model (theory): P(proved) = P(proof idea right) x P(elaborates | idea right). A name card raises the second factor (invented-name failures) at a small fixed input cost; think-on-failure spends thinking tokens only where the cheap attempt fails, so expected tokens = c_cheap + (1 - p_cheap) * c_think. The cascade beats always-think iff p_cheap is high enough and the card does not lower p(idea right).
- Hypothesis: the name card cuts elaboration failures from invented names by >= half, and CASCADE+FACT reaches the always-think proved share at <= 60% of its tokens, a gain >= 0.03 over the hull at matched tokens.
- Rival mechanism: failures are proof-idea failures, not names; the card adds input tokens without lifting proved share, and always-think or k cheap samples (pass@k) match the cascade at its cost.
- Code change: new
- Inputs: ~/SJ/POSTECH/nlp/poc/run_lean.py (miniF2F harness, Lean 4 + Mathlib in $POC_DATA/mf2f, grading by compile), results/x3/minif2f.json (statements), earlier miniF2F rows if present (development only: valid split); /SSD/huggingface/openai/gpt-oss-20b; Goedel-Prover-V2-8B (/SSD/huggingface) as the specialist baseline.
- Units: one miniF2F test statement (244). Development: miniF2F valid (244) only, for the card builder and prompts (frozen before any test run).
- Units per arm: 244
- Arms (gpt-oss-20b unless noted; every token charged incl. the card; Lean CPU reported): CASCADE+FACT (ours) = name card retrieved label-free from the statement (Mathlib declarations whose names / types match the statement's constants, by a fixed lexical + type search over the Mathlib index; top-k names with signatures, k frozen on valid) -> up to 4 cheap (low-effort) attempts, stop at the first Lean-accepted -> on failure up to 2 high-effort attempts with the same card. Comparators: CHEAP-k (k = 1..8, low effort, no card), THINK-k (k = 1..4, high effort, no card), CASCADE (same cascade, no card), CHEAP+FACT-k (card, no thinking), and the specialist Goedel-Prover-V2-8B pass@k (k = 1..8; its own settings). Hull over all comparator per-attempt points plus zero.
- Scorer: Lean compiles the statement-preserving proof (theorem statement unchanged, no sorry / admit / new axioms), as in poc/run_lean.py.
- Sanity test (smoke, valid split only): (0) card builder returns real Mathlib names for 5 planted statements and never a name absent from the index; (1) a planted invented name fails elaboration and a planted sorry is rejected; (2) 4 valid statements end to end through every arm with token ledgers; (3) earlier X4 numbers on 10 stored valid rows reproduce within grading.
- Metric: gain_vs_hull per statement (decision, hull recomputed per bootstrap resample); reported: invented-name failure share per arm, p_cheap, tokens per stage, specialist comparison.
- Decision rule (prediction rows): WIN iff gain_vs_hull >= 0.03; KILL iff gain_vs_hull < 0.001; else HOLD. Paired statement bootstrap 95% interval reported. 3 points = 7 statements.
- Budget: 6 GPU-hours (Slurm RTXPro6000 / gpu-server assigned GPUs); Lean CPU on Slurm CPU partitions.
- Actions: win -> the name card + Lean cascade becomes the prover inside E-0220 / E-0221 routes and the Konig work; kill with name failures down but no proved gain -> proof ideas are the limit: move to plan-level hints (method 3 library); kill with no name effect -> drop the card.

```predictions
- {role: win, metric: gain_vs_hull, group: ours, direction: above, threshold: 0.0299, p: 0.35}
- {role: kill, metric: gain_vs_hull, group: ours, direction: below, threshold: 0.001, p: 0.3}
```
