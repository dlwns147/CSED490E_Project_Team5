# Preregistration — Wrong-meaning collision across English wordings (C-0318)

**In plain words.** Qwen3-4B writes Lean statements for English theorems. We ask whether wrong translations from different wordings of a theorem coincide less often than wrong translations from one wording. A low ratio would mean rewording spreads wrong meanings out. A ratio near 1 would mean the errors are a fixed habit, and rewording cannot fix them.

- Type: discriminative
- Target claims: C-0318, C-0316
- Code change: small
- Depends on: none
- Actions: win → run the scaffold prereg (E-scaffold) on the same theorems and then a matched-token selection pilot with the winning perturbation; kill → close the paraphrase line (C-0303, C-0317) on evidence and move the track to the countermodel self-training line (C-0314) or reference-free detection
- Retry because: C-0303 and E-0169 stopped at a headroom gate on 12 fit theorems and E-0173 was refused at admission before any model call. This version removes the C-0317 vote, sizes the gate against the 0.60 boundary, and adds an explicit rival line.
- Rival mechanism: Validity-only (arXiv:2604.23135) and wording-invariant habit predict a cross-to-within ratio near 1.0 with the same top wrong class across wordings on most theorems, and guard-pass rate higher for paraphrases. C-0318 predicts a ratio at or below 0.60 with the top wrong class varying by wording, on the same theorem units.
- Threshold basis: The win margin 0.60 is a 40% drop in repeat rate, the smallest drop that would make a pipeline builder spread a fixed budget across paraphrases. Gate G0 simulates the noise at n = 111 theorems in about 31 premise-set clusters; the run proceeds only if 2.80 x cluster-bootstrap SE is at most 0.20 ratio units, so true ratios 0.40 and 0.90 are separable from 0.60.
- Size: 111 evaluation theorems from the merged manifest, 31 premise-set clusters. Per theorem: 16 original draws and 4 frozen paraphrases with 4 draws each. Eligible theorems need at least 2 wrong guard-passed draws in each of two variants, so the eligible count may be well below 111; G0 reports it from the fit replay. Expected noise is taken from the fit replay and the realized value is reported. Results apply to this template-built pool only.
- Inputs: `/tmp/fl_doazbvep/experiment/inputs/manifest.json`, `/tmp/fl_doazbvep/experiment/inputs/admission.json`, `/tmp/fl_doazbvep/experiment/results/paraphrase_freeze.json`, `/tmp/fl_doazbvep/experiment/results/per_unit.jsonl`, `/tmp/fl_doazbvep/experiment/code/gen.py`, `/tmp/fl_doazbvep/experiment/code/fp/`, `/tmp/fl_doazbvep/experiment/code/analyze169.py`, `~/SJ/POSTECH/nlp/poc/slurm/job.sh` (not listable from this bundle; the engine must check them)
- Start from: E-0169's `gen.py`, `gpu_lane.sh`, `fp/` and `analyze169.py`. Changes: add the equal-weight cross/within wrong-collision ratio, the label-permutation null, the clustered power simulation, and selection arms with token accounting.
- One-item command: `bash poc/slurm/job.sh host/rloop/experiments/E-0169/code/gpu_lane.sh E-0169 gen.py experiments/E-0169/inputs/manifest.json one.jsonl 0 1 --only P-C9-two_wd`
- Expected fields: per draw `id`, `phrasing`, `sample`, `seed`, `completion_tokens`, `finish`, `guard_pass`, `class_key`, `proved`, `faithful`
- Question (one sentence): Do wrong guard-passed translations from different English wordings share a meaning class at most 0.60 times as often as wrong translations from the same wording?

```predictions
- claim: C-0318
  role: win
  metric: cross_to_within_collision_ratio_ci_high
  group: paraphrase
  direction: below
  threshold: 0.60
  why: "The whole 95% interval lies below a 40% drop in repeat rate, so rewording measurably spreads wrong meanings among guard-passed draws."
  p: 0.2
- claim: C-0318
  role: kill
  metric: cross_to_within_collision_ratio_ci_low
  group: paraphrase
  direction: above
  threshold: 0.60
  why: "A 40% drop in repeat rate is excluded under both treatments of unresolved class-equivalence pairs, so wrong meanings are a habit that rewording does not spread."
  p: 0.45
- claim: C-0316
  role: kill
  metric: faithful_strict_plurality_fraction_ci_low
  group: original
  direction: above
  threshold: 0.7
  why: "If the faithful class is already the strict plurality on most theorems, wrong mass does not concentrate enough to defeat plurality."
  p: 0.2
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0318 wording-specific errors | ratio at most 0.60, below the permutation null, top wrong class varies | ratio near 1, top wrong class repeats |
| Validity-only | guard-pass higher for paraphrases, shares among guard-passed draws unchanged | not applicable |
| C-0316 concentration | top-wrong share at least the faithful share on at least half of theorems with a faithful draw | faithful class is the strict plurality on most |

## Design
- Manipulated variable: English wording (original vs four frozen, audited paraphrases).
- Controlled variables: Qwen3-4B, thinking mode, decoder, structural guard, scaffold line, Lean version, draw counts.
- Strongest simple baseline: original-wording resampling with Lean proof-filtered plurality at matched total tokens, plus the matched-cost mixture of first attempt and original 16.
- Model / data: Qwen3-4B on 111 theorems; 12 fit theorems reused from stored draws.
- Known-answer test: on the 12 fit theorems the code reproduces the E-0169 table (original resample 8 = 0.256, paraphrase 8 = 0.432) within 0.01. A planted-correlation test builds synthetic class counts with a known ratio of 0.5 and the estimator must recover 0.50 within 0.05.

## Metrics
- Primary: equal-weight cross-to-within wrong-collision ratio among guard-passed wrong draws, cluster bootstrap 95% interval, and the position against the label-permutation null. The result is described as a contrast among guard-passed wrong draws, not a population of all wrong draws.
- Secondary: guard-pass rate by wording (D3), faithful Lean-proved coverage, faithful selection with no pick counted as failure, failure kinds, and tokens per theorem with translator, paraphraser and proof search charged. A disagreement audit of source faithfulness and class equivalence precedes any mechanism claim.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Ratio CI entirely below 0.60 and below the null | Wording spreads guard-passed wrong meanings | C-0318 toward supported after audit | Run E-scaffold, then matched-token selection pilot |
| Ratio CI low above 0.60 under both equivalence treatments | Errors are a habit; 40% drop excluded | C-0318 refuted | Close paraphrase line; consider C-0314 |
| Interval contains 0.60 | Imprecise, not falsified | none | One redesign with more theorems or a larger eligible pool |
| Gate G0 fails | Infeasible as designed | none | Redesign the pool; no generation run |
| Ratio drops but faithful selection is flat at matched tokens | Wrong pool changes, selection does not benefit | none | Do not carry paraphrasing forward as a method |

## Budget
- Max GPU-hours: 10 on 2 to 4 gpu24 shards, scaled from E-0169's 1.02 GPU-h for 12 theorems; this is an extrapolation. G0 and the smoke run cost 0 GPU. Cap 12 GPU-h.
- Max wall-clock: one day.

## Pseudocode
```
G0: from the fit replay, simulate clustered class counts at true ratios 0.40 and 0.90; require 2.80*SE <= 0.20 else stop (infeasible)
smoke: one theorem end to end (generate -> guard -> class key -> Lean proof -> grade)
generate 16 original + 4x4 paraphrase draws per theorem; guard; class keys; Lean proof
per eligible theorem: within = mean pair collision same wording, cross = mean pair collision different wording
ratio = mean_theorem(cross) / mean_theorem(within), equal weights; bootstrap over premise-set clusters; permute wording labels within theorem for the null
report faithful coverage, selection and tokens against baselines
```
