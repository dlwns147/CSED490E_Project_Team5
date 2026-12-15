# Preregistration — Paraphrase sampling and strength-order selection with a working translator

**In plain words.** A small model turns English theorems into formal statements that Lean then proves. We test whether rewording the theorem (C-0303), or discarding logically weaker proved statements before voting (C-0302), picks the intended statement more often. Two earlier runs could not test either idea because almost no translation was usable.

- Type: poc
- Target claims: C-0302, C-0303
- Code change: new
- Depends on: none
- Actions: win → confirm the winning method with a second model on a new, non-template theorem set; kill → drop the killed method, and if both are killed end this thread and ask the scout for a harder task set where one draw is rarely faithful
- Retry because: E-0164 and E-0165 were infeasible. Repairs: (1) the E-0167 translator setting, which gave 61 faithful of 192 draws; (2) a paraphrase step that must visibly change the wording; (3) Lean-checked implications; (4) the zero-variance gate is replaced; (5) more evaluation theorems (up to 127, was 80).
- Rival mechanism: For C-0303, translation errors come from the model's formal-language habits, so each theorem's faithful probability is the same under every wording; the paraphrase arm then rescues no theorem that the original misses and is slightly worse because it pays for paraphrasing. For C-0302, the wrong proved statements that win votes are tautologies or are rare; a plain tautology filter then matches strength order, or neither changes any pick.
- Threshold basis: 0.10 is the smallest gain taken to justify an extra stage (a judgement, taken from the claims). Noise: with n = 120 and a design effect of 1.3 for clustering, MDE = 2.80·s_D·1.14/√n is 0.07 at s_D = 0.25 and 0.11 at s_D = 0.39. Both s_D values are assumptions until calibration.
- Size: Up to 127 evaluation theorems (80 unused E-0165 evaluation + 11 admitted spares + 36 never-generated E-0167 held-out), de-duplicated by canonical statement; at least 100 required. 12 E-0165 calibration theorems are the fit split. The bootstrap clusters theorems with the same premise set. Per-theorem success is averaged over 1,000 random draw orders, which reduces draw noise without more tokens. These are template-built theorems in one domain, so results apply to this pool only.
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0165/results/pool/pool.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0165/results/pool/candidates.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0165/results/pool/manifest.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0165/code/`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/inputs/manifest.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/`, `~/SJ/POSTECH/nlp/poc/slurm/job.sh`, `~/SJ/POSTECH/nlp/poc/start_server.sh`
- Start from: copy `E-0167/code/gen.py`, `gpu_lane.sh` and `teammate_d5cb40a/` (thinking-mode translator), and `E-0165/code/fp/` plus `analyze165.py` (guard, class keys, search, Lean, selectors). New: merged manifest (theorem entries with `id`, `english`, `names`, reference), paraphrase variants, Lean export of implications, draw-order resampling.
- One-item command: after the copy and manifest build, on a Slurm GPU node: `bash poc/slurm/job.sh host/rloop/experiments/E-0169/code/gpu_lane.sh E-0169 gen.py experiments/E-0169/inputs/manifest.json /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0169/one.jsonl 0 1 --only P-C9-two_wd`
- Expected fields: per draw `id`, `sample`, `seed`, `text`, `finish`, `prompt_tokens`, `completion_tokens`
- Question (one sentence): With a translator that works, does paraphrasing or strength-order selection raise the rate of faithful, Lean-proved picks by at least 0.10?

## Machine-readable predictions
```predictions
- claim: C-0303
  role: win
  metric: faithful_proved_selection_rate
  group: paraphrase
  vs: original_resample
  direction: above
  threshold: 0.10
  why: "Paraphrasing buys a decision-relevant gain at matched tokens."
  p: 0.07
- claim: C-0303
  role: win
  metric: paired_diff_ci_low
  group: paraphrase
  direction: above
  threshold: 0.0
  why: "The gain over original-wording resampling is resolved across theorem clusters."
  p: 0.15
- claim: C-0303
  role: win
  metric: faithful_proved_selection_rate
  group: paraphrase
  vs: first_proved_stop
  direction: above
  threshold: 0.0
  why: "The method must also beat the cheaper stop-at-first-proved baseline."
  p: 0.35
- claim: C-0303
  role: kill
  metric: paired_diff_ci_high
  group: paraphrase
  direction: below
  threshold: 0.10
  why: "A gain of 0.10 over original-wording resampling is excluded."
  p: 0.75
- claim: C-0302
  role: win
  metric: faithful_proved_selection_rate
  group: strength_order
  vs: proved_plurality
  direction: above
  threshold: 0.10
  why: "Strength order buys a decision-relevant gain on identical samples."
  p: 0.07
- claim: C-0302
  role: win
  metric: paired_diff_ci_low
  group: strength_order
  direction: above
  threshold: 0.0
  why: "The gain over proved plurality is resolved across theorem clusters."
  p: 0.4
- claim: C-0302
  role: win
  metric: faithful_proved_selection_rate
  group: strength_order
  vs: vacuity_filtered_plurality
  direction: above
  threshold: 0.0
  why: "Strength order must do more than discard tautologies."
  p: 0.3
- claim: C-0302
  role: kill
  metric: paired_diff_ci_high
  group: strength_order
  direction: below
  threshold: 0.10
  why: "A gain of 0.10 over proved plurality is excluded."
  p: 0.82
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0303 paraphrase sampling | Gain ≥ 0.10; theorems with no faithful original draw get faithful draws under some paraphrase | Gain near 0 or negative; the same theorems miss under all wordings |
| C-0302 strength order | Gain ≥ 0.10; faithful statements that lose the vote are recovered, and not only by removing tautologies | h < 0.10, or the tautology filter does as well |

My own prediction from E-0167's 12 development theorems: both gains are below 0.10 (h about 0.08 or less; hit rate at 8 original draws about 0.80).

## Design
- **Manipulated variables.** Wording (original only vs 4 paraphrases). Selector on identical original draws (proved plurality vs strength order vs tautology-filtered plurality).
- **Translator (all arms).** Qwen3-4B, exactly the E-0167 prompt and sampling: thinking on, symbol-name line, 8192 output cap, T 0.6, top-p 0.95, top-k 20, `--max-model-len 20480`. Symbol names are extracted from the English and checked against the reference list. Weights as in E-0167.
- **Draws per theorem.** 16 original, plus 4 per paraphrase (16).
- **Token budget.** Primary B = realized input+output tokens of 8 original draws (about 29k). Secondary: 2, 4 and 16 draws. The paraphrase arm pays for paraphrase generation, then draws round-robin and stops before the first draw that would exceed B.
- **Paraphrases.** Four fixed, different rewrite instructions: conclusion stated first; definitions of matching and cover reworded; plain-language register; hypotheses reordered in concise style. Generated from the English only. A paraphrase is used if it passes the preservation audit and at most 50% of its word 4-grams occur in the original; otherwise the original is used and the tokens stay charged. Instructions, audit synonym lists and the generation mode may be revised at most twice on the fit split, looking only at paraphrase texts, then frozen by hash.
- **Pool admission before generation.** Every merged reference must be proved by one common search + Lean pipeline (E-0167's larger search budgets).
- **Selectors.** C-0303 uses proved plurality in both arms. For C-0302, every implication that removes a candidate is replayed in Lean; an uncertified one removes nothing. The tautology filter drops proved statements whose goal comparisons all have identical sides.
- **Strongest simple baselines.** Stop at the first Lean-proved draw (cap 16), first attempt, and matched-cost mixtures of these with original resampling.
- **Labels (evaluation first).** Strict = canonical match to the original reference. Same finite-model behaviour but different form: try Lean equivalence of hypotheses and conclusion; what stays unresolved is also counted the other way. Claude hand-reads, blind to arm, up to 20 theorems where arms differ before any claim is read.
- **Gates on the fit split (12 theorems).** G1: at least 6 theorems have a faithful proved draw among 16 original draws, else stop (infeasible). G2: at least 36 of 48 paraphrase slots are usable, and a hand read finds at least 85% of the usable ones keep the meaning; else C-0303 is infeasible and only C-0302 runs. G3: compute MDE with s_D floored at 0.25; if above 0.15, stop (underpowered).
- **Seeds / independent items.** See Size.
- **Known-answer test.** (a) 2,000 synthetic theorems with per-draw faithful probability 0.3 and no wrong proved class: the 8-draw rate must equal 1 − 0.7^8 = 0.94 within 0.02. (b) A planted weaker class that outvotes the faithful one: strength order picks the faithful one, plurality does not. (c) A planted copy paraphrase is rejected by the 4-gram check.
- **Smoke.** Two fit theorems end to end before scaling. Then up to 8 independent shards.

## Metrics
- **Primary.** Per-theorem probability of a faithful, Lean-proved pick at B (8 draws); paired difference with a cluster bootstrap, 10,000 resamples. `paired_diff_ci_*` for `paraphrase` is against `original_resample`; for `strength_order` against `proved_plurality`.
- **Secondary.** Accuracy and tokens per arm at all budgets; h; per-wording faithful probability; theorems rescued or lost; observed vs model-predicted gain; guard-failure kinds; finish reasons and truncation; Lean failures; Lean CPU time.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All three win rows of a claim met | Method promising on this pool | none (pilot) | P: confirm design |
| Kill row met under both strict and loose labels | A 0.10 gain is excluded here | that claim refuted if audited | A |
| Neither, or strict and loose labels disagree | Imprecise | none | A |
| Gate G1 or G3 fails | Infeasible or underpowered | none | A; a third run needs reviewer approval |
| Gate G2 fails | Paraphrase manipulation infeasible | C-0303 none | A; C-0302 still decided |

## Budget
- Max GPU-hours: 12 (estimate 8.5: E-0167 used 0.36 GPU-h per 192 draws; at most 4,448 translation draws)
- Max wall-clock: 36 h

## Pseudocode
```
build merged pool; dedup; admit references through search + Lean; require >= 100 eval
sanity tests; smoke 2 fit theorems
fit: 16 original draws, paraphrases, 4 draws each; gates G1-G3; freeze (hash)
eval shards: same generation
guard -> class key -> search -> Lean -> label; Lean-check implications
for 1000 draw orders, each budget: run arms; average per theorem
hand audit (blind); cluster bootstrap; write metrics.json, per_unit.jsonl (split = fit | eval)
```
