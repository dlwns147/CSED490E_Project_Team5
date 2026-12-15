# Confirm: preference training on countermodel-refuted translations (E-0206 confirm tier, fixes applied)

- Id: E-0223
- Part / setting: Part B (training) for the Part P translator; checks are used offline only to build training pairs (CHARTER 3e); deployment is one sample, no check.
- Gap: E-0206 (hold, audit fail): Qwen3-4B preference (NLL + DPO on survivor / countermodel-refuted pairs) beat compute-matched SFT by +5.8 pt [2.3, 9.2] (faithful AND Lean-proved), but the registered training-token match failed (0.84x), DPO coefficient and negative gradient used different dropout draws, and three rows were scalars. This confirm run fixes all three on fresh theorems. Prior work: DPO (Rafailov et al. 2023); verifier-filtered negatives for autoformalization are not reported at matched compute.
- Estimand: on fresh matching theorems (generated with E-0167's generator, new seeds; reference classes disjoint from every E-0171 / E-0206 / E-0209 / E-0211 training or evaluation source), the per-theorem success (faithful AND Lean-proved) of PREF minus SFT-MATCHED.
- Model (theory): as E-0206 (preference moves mass away from refutable meaning changes, chiefly dropped ambient objects).
- Hypothesis: PREF - SFT-MATCHED >= 0.05 with the token ratio <= 1.10.
- Rival mechanism: E-0206's gain came from the dropout mismatch (implicit extra regularisation) or the token mismatch; with both fixed the gain is <= 0.02.
- Code change: small
- Inputs: experiments/E-0206/code/ (training, generation, processing, analysis; copy, never edit), experiments/E-0167/code/pool.py and gen.py (theorem generator), experiments/E-0171/code/grading.py and fl_prove.py (scorer), Qwen3-4B weights.
- Units: one fresh theorem (value = success rate over 2 wordings x 8 samples). Panel size from the E-0206 paired theorem SD (0.1945) to separate 2 from 5 points (review issue 3): n = 650 theorems (half-width ~1.5 pt), frozen and hashed before generation; if fewer than 600 can be generated, HOLD-bound.
- Units per arm: 600
- Arms (Qwen3-4B, E-0206's settings except the fixes): PREF = NLL + DPO on E-0206's pairs with ONE shared dropout draw for the DPO coefficient and the negative gradient (or dropout off in both), trained until its gradient-target tokens equal SFT-MATCHED's (+-2%); SFT-MATCHED = SFT on the same positives, same gradient-target tokens; SFT-SURV = E-0206's survivor SFT (reference); SFT-FLOP (review issue 1) = SFT on the same positives trained to PREF's total training FLOPs (incl. the reference-model scoring and rejected-completion passes; FLOPs measured per arm and reported); BASE = untrained Qwen3-4B; context row (not in the decision): gpt-oss-20b one-shot on the same theorems.
- Scorer: E-0171 grading.py typed normal form + Lean proof of the submitted statement (faithful AND Lean-verified).
- Sanity test (smoke): (0) training-token counter equal within 2% on a 20-step dry run; (1) a planted batch where the shared-dropout DPO term moves the negative's log-prob down; (2) 4 fresh theorems end to end in every arm; (3) per-unit rows for every decision metric (no scalar rows).
- Metric: gain (per theorem: PREF success - SFT-MATCHED success; the training contrast); gain_vs_frontier (review issue 2) = PREF success - the hull of {BASE, SFT-SURV, SFT-MATCHED, SFT-FLOP} per-sample-count points at PREF's mean inference tokens (all inference tokens charged); token_ratio per theorem as tokens_PREF_i / mean(tokens_SFT-MATCHED).
- Decision rule (with scripts/score.py's points and ci95): WIN iff gain >= 0.05 AND its 95% lower bound > 0.02 AND gain_vs_frontier > 0 AND token_ratio <= 1.10; KILL iff gain < 0.02 AND its 95% upper bound < 0.05 (KILL means E-0206's target gain did not reproduce; this design cannot say which pilot mismatch caused it); otherwise HOLD.
- Budget: 12 GPU-hours (gpu48 / RTXPro6000; 650 x 16 samples x 5 arms on Qwen3-4B + training).
- Actions: win -> verifier-filtered preference data is a training method for small translators: next, RL with the same verifier reward (method 2) and transfer to the Konig route's translator; kill -> E-0206's gain was an artifact; drop preference on refuted translations.

```predictions
- {role: win, metric: gain, group: pref, direction: above, threshold: 0.0499, p: 0.4}
- {role: win, metric: token_ratio, group: pref, direction: below, threshold: 1.1001, p: 0.7}
- {role: kill, metric: gain, group: pref, direction: below, threshold: 0.02, p: 0.3}
```

Review (Codex): all 3 blocking issues adopted (SFT-FLOP control with measured FLOPs; deployment frontier over all measured baselines; interval rules and a panel sized to separate 2 from 5 points).
Rule note: the prediction rows are the point parts of the decision rule above; its interval parts are applied with the ci95 that scripts/score.py prints for the same rows; the verdict is the conjunction stated in the rule (rows alone never decide).
