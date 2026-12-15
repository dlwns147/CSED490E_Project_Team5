# A trained faithfulness verifier to select among autoformalization candidates (method 4 extended to formal statements)

- Id: E-0224
- Part / setting: Part P. Extends the project's learned-verifier win (labels only in training, verifier picks at answer time: SQL 62.2% vs 59.5%, tool calls 88.3% vs 83.9%, agents +7.1 pt) to selecting among candidate formal statements. No reference at answer time.
- Gap: candidate-only selectors on matching theorems: countermodel first survivor 0.969 ties Lean-first 0.972 (E-0211) but neither can see consistent-but-different statements; symbolic-equivalence majority (Li et al., NeurIPS 2024) and LLM judges (arXiv:2606.31002) are the published selectors; a small verifier trained on our labelled translations (E-0171 / E-0199 / E-0202 / E-0206 / E-0209 / E-0211: tens of thousands of (English, candidate, faithful?) rows) is untested.
- Estimand: on fresh matching theorems with 4 gpt-oss-20b candidates each, success (faithful AND Lean-proved) of VERIFIER-PICK minus the upper hull of candidate-only selectors at its mean charged tokens.
- Model (theory): a selector gains only on theorems with mixed candidate pools (>= 1 faithful and >= 1 unfaithful passing the guard); gain = P(mixed) x (r_verifier - r_baseline) where r is the probability of picking a faithful candidate in a mixed pool. Precondition: AUROC of the verifier on held-out pools.
- Hypothesis: the verifier's within-theorem AUROC >= 0.80 and VERIFIER-PICK beats the hull by >= 0.03.
- Rival mechanism: on gpt-oss-20b pools mixed pools are rare (E-0211: ~3% failures), so no selector has room; or the verifier learns surface features of the training generators that do not transfer to fresh theorems.
- Code change: new
- Inputs: labelled rows from experiments/E-0171, E-0199, E-0202, E-0206, E-0209, E-0211 results (English, candidate statement, faithfulness label from the offline grader); experiments/E-0167/code/pool.py and gen.py (fresh theorems); experiments/E-0211/code/ (gpt-oss-20b generation, guard, countermodel veto, Lean-first, majority); Qwen3-1.7B or Qwen3-4B (verifier backbone, LoRA classification head).
- Units: one fresh theorem (generated with new seeds; reference classes disjoint from every training row's), 4 gpt-oss-20b draws per wording, 2 wordings.
- Units per arm: 200
- Arms (all generation tokens charged; verifier forward tokens charged as input tokens; Lean CPU reported): VERIFIER-PICK (ours) = among guard-passing draws, the highest verifier score. Comparators: GUARD-k (k = 1..4), FIRST-SURVIVOR (countermodel veto, cap 4), MAJORITY-4 (symbolic-equivalence classes), LEAN-FIRST-4, LLM-JUDGE (gpt-oss-20b judges each candidate against the English, charged). Hull over comparators' per-draw points plus zero.
- Scorer: E-0171 grading.py (faithful by checked equivalence to the reference) AND Lean proof of the selected statement; references offline only.
- Sanity test (smoke): (0) training rows and fresh theorems share no reference class (hash check); (1) verifier AUROC on a held-out slice of the training pools (premise, reported); (2) 5 fresh theorems end to end in every arm; (3) per-unit rows only.
- Metric: gain_vs_hull per theorem (decision); reported: within-theorem AUROC on fresh pools, share of mixed pools, per-selector accuracy on mixed pools.
- Decision rule (prediction rows): WIN iff gain_vs_hull >= 0.03; KILL iff gain_vs_hull < 0.001; else HOLD. If the share of mixed pools is < 5%, report HOLD-bound (no selector can decide) with the counts.
- Budget: 5 GPU-hours (verifier training ~1 h on gpu48; generation 200 x 8 on gpt-oss-20b).
- Actions: win -> the verifier is the selector inside the Konig route and E-0220 / E-0221 (no reference at answer time); kill with high AUROC but no gain -> pools are rarely mixed for gpt-oss-20b: apply the verifier to weaker translators (Qwen3-4B) where pools are mixed; kill with low AUROC -> labels do not transfer: drop.

```predictions
- {role: win, metric: gain_vs_hull, group: ours, direction: above, threshold: 0.0299, p: 0.3}
- {role: kill, metric: gain_vs_hull, group: ours, direction: below, threshold: 0.001, p: 0.35}
```
