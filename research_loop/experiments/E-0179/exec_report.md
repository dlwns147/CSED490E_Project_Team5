# E-0179 exec report: non-thinking resampling vs thinking retries (development stage only; registered precision gate failed -> held-out not run)

Question: does a non-thinking first-survivor policy with a dev-locked cap stay within 6 points of the thinking-retry frontier at half the tokens?
Ran: E-0172 panel manifest (copied, sha256 e3f2f1d7...88d3; 24 dev + 128 eval theorems x 2 wordings) with code copied from E-0170/E-0172
(fl.py, fl_run.py, fl_prove.py, grading.py, an172.py, teammate d5cb40a unmodified) plus new gen179.py (modes), analyze179.py, sanity179.py.
Dev draws on Slurm RTX 3090 (profile gpu24, 3 shards), checks on cpu: per theorem and wording thinking x4, non-thinking x16 (empty think block
pre-filled, 2048 cap), thinking forced closed after 800 and after 1600 tokens x8 each (Qwen3 early-stop sentence, answer cap 2048; new input
tokens and all output charged). 1,728 draws. Seeds tagged E0179 (separate from E-0172/E-0170). Success = equivalence-faithful survivor proved in Lean
(strict and old grades beside it). Veto CPU time reported beside tokens.
Checks: smoke (2 theorems, all modes) passed; known-answer test (results/sanity_test.json): replay of stored E-0170 draws gives 20/64 one-shot and 59/64
first survivor within 8 (strict, expected 20 and 59), a hand-built wrong statement is vetoed, mode text layouts parse.

Dev results (24 theorems; accuracy = theorem mean of faithful Lean-proved first survivor; mean tokens per theorem; results/dev_summary.json):
| arm | equivalence | strict | old | tokens |
|---|---|---|---|---|
| thinking, 1 draw | 0.333 | 0.313 | 0.250 | 3,640 |
| thinking, up to 4 draws (frontier top) | 0.604 | 0.563 | 0.479 | 9,232 |
| non-thinking, 1 draw | 0.000 | 0.000 | 0.000 | 1,523 |
| non-thinking, up to 16 draws | 0.000 | 0.000 | 0.000 | 20,591 |
| forced after 800 tokens, up to 8 draws | 0.229 | 0.208 | 0.188 | 14,651 |
| forced after 1600 tokens, up to 8 draws | 0.375 | 0.333 | 0.313 | 16,468 |
Draw level: non-thinking 768 draws -> 622 guard failures (mostly goal type errors), 38 vetoed, 108 survivors, 0 faithful; thinking 192 draws -> 97 guard
failures, 48 vetoed, 42 faithful, 5 unfaithful survivors; forced800 384 -> 314 guard failures, 18 faithful; forced1600 384 -> 253 guard failures, 40 faithful.
No call hit the cap without closing (finish length 0 after continuation). Thinking at equal tokens: frontier accuracy 0.333 at the non-thinking cap-1 cost;
every forced arm lies below the thinking frontier at its token cost (0.229 vs 0.369 and 0.375 vs about 0.60 at similar tokens).
Locked caps (dev rule not met by any non-thinking or forced arm): non-thinking 1, forced800 2, forced1600 1 (results/dev_an/summary.json lock; forecast by per-theorem
survival and faithful rates is 0.00 at every cap for non-thinking). CPU: veto 68 s total for all distinct statement classes (0.57 s per class; 0.06 s per theorem
for non-thinking, 1.10 s for thinking arm at its cap), Lean 10 s.
Gate: dev paired SD s_D = 0.390 (non-thinking cap 1 vs thinking cap 4) -> MDE at n=128 = 2.80*0.390/sqrt(128) = 0.096 > 0.06 -> registered gate fails ("redesign");
the held-out stage was not run. Required n for MDE 0.06: about 331 theorems; the panel has 204 admitted, so the enlargement needs a new generator.
Note: the dev accuracy gap (-0.60, 95% theorem bootstrap [-0.75, -0.46]) is already beyond the -0.15 kill margin, but it is dev data and not the registered test.
Deviations: forced-thinking budgets fixed at 800 and 1600 tokens (about 25% and 50% of the mean thinking trace, 3.4k tokens) instead of computed from the dev trace;
a forced call whose thinking closed before the budget but whose answer was cut by the budget is continued without the forcing sentence (affects no registered row);
engine job records show 0 s / 0 GPU-h for these Slurm jobs (accounting fault), so GPU-h are estimated from job log start/end times. Held-out not run
because of the gate (registered stop), no other unrun part.
GPU-h (estimated from logs): about 0.65 (smoke 0.05, dev shards 0.15 + 0.25 + 0.18, plus start-up). Raw: nlp_data/rloop_raw/E-0179.
