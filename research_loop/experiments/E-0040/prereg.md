# Preregistration — E-0040: DISCORD-2 (zero GPU)

- Type: discriminative
- Target claims: C-0044, C-0053, C-0049, C-0035
- Replaces E-0039. Script poc/discord.py sha256 e476061d39223fb4…; its docstring is the complete design.

```
DISCORD-2 (rloop E-0040, registered 2026-12-02 before any outcome is read; replaces E-0039 (Codex pre-flight STOP: C-0053 direction
inverted; MathConstruct OWN-EF rows store no tool outputs); operator-delegate minimal core of loop iteration 6, whose S1
repeatedly failed to lock; claims C-0044 (difficulty-only null), C-0053 (anti-informative effort), C-0049 (visible vs silent), C-0035).
Zero GPU: stored attempt rows of E-0035 (Euler 170 x seeds 1-6; OR 2,596 x seeds 1,2,5 with or_reader; MathConstruct 276 x OWN-EF 1-12).

Model.  Within a problem i, take every unordered pair of distinct stored attempts (j, k) whose recorded correctness differs (a discordant
pair: exactly one is right).  Difficulty p_i is held fixed inside the pair, so a signal s that only reflects difficulty picks the right
attempt with probability 1/2 (C-0044: (X_j, X_k) independent of (Y_j, Y_k) given i and exchangeable attempts).  For signal s with a
direction fixed now, the pair score is 1 if the right attempt has the preferred value, 0 if the wrong one has it, 1/2 on a tie;
r_s(i) = mean over the problem's discordant pairs;  r_s = mean over problems with >= 1 discordant pair (problem-weighted).
Signals and preferred direction (fixed before reading outcomes):
  TOK   fewer output tokens                     (non-defining: not fixed by the failure type)
  CALL  more tool calls                          (non-defining; C-0053's shortcut mode has wrong attempts using FEWER calls, so it predicts
        r > 1/2; its falsifier: 'more calls = right' rate <= 1/2)
  FIN   finish == 'submitted'                    (visible-failure signal, C-0049)
  PROV  the final answer value appears in the attempt's own printed tool output (Euler / OR: or_reader / ma_effort value found among the
        numbers printed in `outs`).  MathConstruct OWN-EF rows store no `outs`, so PROV is NOT measured there (reported n/a).  (visible)
Inference: percentile bootstrap over problems (MathConstruct clustered by source problem), B = 20000, simultaneous over 4 signals x 3
families = 12 cells (quantiles 0.05/24, 1 - 0.05/24).  Recorded labels (the E-0035 scope).
Decisions:
  C-0044 (difficulty-only) is FALSIFIED on a family if TOK or CALL has a simultaneous interval excluding 1/2; it SURVIVES on a family if both
         intervals lie inside [0.45, 0.55]; otherwise IMPRECISE for that family.
  C-0053 (shortcut mode): SUPPORTED on a family if the CALL interval lies entirely above 1/2; REFUTED if its upper limit is <= 1/2
         (the claim's own falsifier); otherwise IMPRECISE.
  FIN / PROV: reported per family (the visible stratum, descriptive for C-0049).
Descriptive (no decision): number of discordant pairs and problems; the K = 2 selection utility of choosing between attempts 1 and 2 by each
signal (ties -> attempt 1, paying both) vs ONE, problem-clustered 95% interval.
Known-answer test (`ka`, must PASS; `run` refuses otherwise): synthetic families with planted within-pair accuracy 0.5 and 0.62 (truth by
construction), analysed by the registered estimator and simultaneous intervals; PASS iff the intervals jointly cover the planted values in
>= 184 / 200 replicates.  usage: python discord.py ka | run.  ka writes host/rloop/experiments/E-0040/ka_result.json; run writes nothing.
```
