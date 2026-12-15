# Preregistration — Symbol-scaffold versus wording decorrelation (C-0319)

**In plain words.** We keep the English theorem fixed and vary the list of Lean symbol names given to Qwen3-4B, then compare how much that spreads wrong translations against what rewording does on the same theorems. The outcome tells a pipeline builder whether to diversify Mathlib hints or the English.

- Type: discriminative
- Target claims: C-0319, C-0318
- Code change: small
- Depends on: new experiment E-wording (promote) — the wording-ratio prereg above, queued first; this run reuses its original and paraphrase draws and its gate result
- Actions: win → run a matched-token selection pilot with scaffold diversification; kill → carry wording diversification, or neither, into the selection pilot and drop scaffold diversification
- Retry because: none
- Rival mechanism: C-0318 (wording-specific reading errors) predicts the wording contrast exceeds the scaffold contrast, so D < 0. Scaffold-anchored mapping errors (wrong meanings from how English concepts map to Lean symbols, for example omitting the ambient graph, C-0310) predict D > 0 on the same theorems.
- Threshold basis: For wrong-class probability vectors p and q, a within-minus-cross contrast estimates half the squared Euclidean distance between p and q, so D compares the two distances. The action margin is 0.20 ratio units, matching the wording gate; G0 for this contrast is computed separately from the fit replay and the run proceeds only if 2.80 x cluster-bootstrap SE of D is at most that margin.
- Size: common eligible theorems from the wording run (those with at least 2 wrong guard-passed draws in two scaffold variants and in two wordings), each equal weight, 31 premise-set clusters. One 16-draw scaffold arm is added: four frozen symbol-list variants with 4 draws each.
- Inputs: the E-wording outputs (draws, class keys, G0 result), plus `/tmp/fl_doazbvep/experiment/inputs/manifest.json` and `~/SJ/POSTECH/nlp/poc/slurm/job.sh`. Scaffold variants are built by this experiment before generation.
- Start from: the E-wording runner; add a `--scaffold` flag that swaps the symbol-hint line.
- One-item command: the E-wording one-item command with `--scaffold 0`
- Expected fields: per draw `scaffold_id`, `class_key`, `guard_pass`, `proved`, `faithful`, `completion_tokens`
- Question (one sentence): On the same theorems, is the drop in wrong-meaning repeat rate across symbol scaffolds larger than across English wordings?

```predictions
- claim: C-0319
  role: win
  metric: D_scaffold_minus_wording_ci_low
  group: scaffold
  vs: wording
  direction: above
  threshold: 0.0
  why: "The scaffold contrast exceeds the wording contrast with the whole interval above zero, so scaffold diversity spreads wrong meanings more."
  p: 0.3
- claim: C-0319
  role: kill
  metric: D_scaffold_minus_wording_ci_high
  group: scaffold
  vs: wording
  direction: below
  threshold: 0.0
  why: "Wording decorrelates at least as much as the scaffold, which matches C-0318 and removes the case for scaffold diversification."
  p: 0.3
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0319 scaffold-anchored errors | D > 0 | D <= 0 |
| C-0318 wording-specific errors | D < 0 | D >= 0 |

## Design
- Manipulated variable: the symbol-hint list (four frozen variants), English fixed.
- Controlled variables: model, thinking mode, decoder, guard, theorem set, draw count. Variants are source-only, matched in length and specificity, and contain no target declarations, theorem-specific answers or reference-derived hints; they are hand-audited on the 12 fit theorems for meaning neutrality before generation (CPU, under 1 hour).
- Strongest simple baseline: one frozen scaffold with matched-token resampling, and original-wording resampling with proof-filtered plurality.
- Known-answer test: planted synthetic class counts with known D = +0.10 and −0.10 must be recovered within 0.05.

## Metrics
- Primary: D = (within minus cross collision for scaffolds) minus (same for wordings), equal theorem weights, cluster bootstrap.
- Secondary: faithful Lean-proved coverage and selection, no pick counted as failure, tokens with every stage charged, guard-pass rate by scaffold, and a disagreement audit before any mechanism claim.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| D CI above 0 and above 0.20 | Scaffold diversity spreads wrong meanings more | C-0319 toward supported after audit | Matched-token pilot with scaffold diversification |
| D CI below 0 | Wording spreads more | C-0318 favored, C-0319 refuted | Matched-token pilot with wording |
| D CI contains 0 | Imprecise | none | Stop; do not enlarge without a new reason |
| G0 fails | Infeasible | none | Drop the scaffold arm |
| Scaffold variants fail the neutrality audit | Infeasible; variants change meaning | none | Rewrite variants once |

## Budget
- Max GPU-hours: about 4.7 on gpu24 shards, an extrapolation from E-0169; cap 6. Max wall-clock: one day after E-wording.

## Pseudocode
```
G0 for D from fit replay; neutrality audit of variants on 12 fit theorems
generate 16 scaffold draws per common eligible theorem; guard; class keys; Lean proof
D = mean_theorem[(within_s - cross_s) - (within_w - cross_w)], bootstrap over premise-set clusters
report faithful coverage, selection and tokens against baselines
```
