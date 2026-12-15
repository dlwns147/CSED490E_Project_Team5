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
- Translator (review issue 1): Qwen3-4B (8 draws per wording) is the decision translator, because its pools are mixed (E-0171: one-shot 0.215, first survivor 0.570 at 16.9k) while gpt-oss-20b's ceiling over Lean-first is ~0.028 (E-0211); gpt-oss-20b (4 draws) is reported as a secondary panel. Pilot (40 disjoint fresh theorems): score every eligible draw, estimate attainable gain (best draw per pool vs the matched-cost frontier) and paired discordance, size the main run (written to results/sizing.json before evaluation); both wordings aggregated within theorem.
- Units: one fresh theorem (generated with new seeds; reference classes disjoint from every training row's); size from the pilot (default 200, cap 600).
- Units per arm: 200
- Arms (all generation tokens charged; verifier forward tokens charged as input tokens; Lean CPU reported): VERIFIER-PICK (ours) = among guard-passing draws, the highest verifier score. Comparators (review issue 2: draw caps extended so the candidate-only selectors bracket VERIFIER-PICK's fully charged mean cost, measured in the smoke): GUARD-k, FIRST-SURVIVOR (veto) and LEAN-FIRST up to cap 16, MAJORITY-k (k = 4, 8, 16), LLM-JUDGE (charged). Hull over arm-level (mean cost, success) points plus zero, rebuilt in every paired theorem bootstrap resample.
- Scorer: E-0171 grading.py (faithful by checked equivalence to the reference) AND Lean proof of the selected statement; references offline only.
- Sanity test (smoke): (0) training rows and fresh theorems share no reference class (hash check); (1) verifier AUROC on a held-out slice of the training pools (premise, reported); (2) 5 fresh theorems end to end in every arm; (3) per-unit rows only.
- Metric: gain_vs_hull per theorem (decision); reported: within-theorem AUROC on fresh pools, share of mixed pools, per-selector accuracy on mixed pools.
- Decision rule (with scripts/score.py's points and ci95): WIN iff gain_vs_hull >= 0.03 AND its 95% lower bound > 0; KILL iff its 95% upper bound < 0.03; otherwise HOLD. If the pilot's attainable gain is < 0.03, report HOLD-bound before the main run.
- Budget: 5 GPU-hours (verifier training ~1 h on gpu48; generation 200 x 8 on gpt-oss-20b).
- Actions (review issue 3): win -> NOT adoption yet: a held-out Konig evaluation (the frozen verifier vs the incumbent selector on the same Konig-route candidate pools and budget, scoring faithfulness, certificate discovery and Lean acceptance together) decides adoption; kill with high AUROC but no gain -> pools are rarely mixed for gpt-oss-20b: apply the verifier to weaker translators (Qwen3-4B) where pools are mixed; kill with low AUROC -> labels do not transfer: drop.

```predictions
- {role: win, metric: gain_vs_hull, group: ours, direction: above, threshold: 0.0299, p: 0.3}
- {role: kill, metric: gain_vs_hull, group: ours, direction: below, threshold: 0.001, p: 0.35}
```

Review (Codex): all 3 blocking issues adopted (Qwen3-4B pools as the decision panel with a sizing pilot; selectors extended to bracket the verifier's cost, frontier per resample; a WIN triggers a held-out Konig evaluation, not adoption).
Rule note: the prediction rows are the point parts of the decision rule above; its interval parts are applied with the ci95 that scripts/score.py prints for the same rows; the verdict is the conjunction stated in the rule (rows alone never decide).
