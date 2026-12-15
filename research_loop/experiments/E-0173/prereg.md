# Preregistration — Meaning-class mass profile and phrasing-breadth vote for formal translation

**In plain words.** A small model (Qwen3-4B) translates English theorems into Lean statements, and Lean then proves them. A translation is faithful if it means the same as the reference. We measure how the probability is split between the faithful meaning and wrong meanings, whether rewording the English spreads the wrong meanings out, and whether a vote that rewards meanings seen under many wordings picks faithful statements more often than resampling the original wording at equal tokens.

- Type: poc
- Target claims: C-0316, C-0317
- Code change: small
- Depends on: none
- Actions: win → confirm with gpt-oss-20b on the same 111 theorems and on a non-template theorem set (CombiBench-style additions); kill → park C-0317, and if the top-wrong-share diagnostic also fails, kill C-0316 and ask the scout for a task set where one draw is rarely faithful and wrong meanings are phrasing-invariant
- Retry because: C-0303 (paraphrase sampling) is parked after E-0169 stopped at gate G1 on the 12-theorem fit split (4 of 12 theorems with a faithful proved draw, need 6), so no evaluation was run. G1 gated headroom that this run now measures (D0) instead of using it as a stop; the new contrast is the breadth vote and the class-mass profile, neither of which E-0169 evaluated. Fit-split draws and the frozen paraphrases (results/paraphrase_freeze.json) are reused.
- Rival mechanism: For C-0316 and C-0317, a validity-only explanation (arXiv:2604.23135) says wording changes mainly code-generation validity: the guard-pass rate rises with paraphrases but, among guard-passed draws, the faithful share and top-wrong share are unchanged (|Δ| < 0.05) and the breadth vote picks the same class as pooled plurality. Our mechanism predicts the opposite on the same draws: among guard-passed draws the top-wrong share falls by at least 0.10 and the breadth vote changes picks toward the faithful class. A second rival is phrasing-invariant model habits: wrong classes appear in every phrasing, so breadth equals pooled count and the gain is zero.
- Threshold basis: E-0169 computed the minimum detectable effect on this unit as 0.114 at paired s_D = 0.377 and n = 111 theorems. The win margin 0.12 sits just above that noise floor. The fit-split paraphrase gain was +0.176 (12 theorems, interval −0.009 to 0.386), so 0.12 is below the point estimate and above the noise. The kill margin matches the win margin so the outcomes do not overlap.
- Size: 111 evaluation theorems (merged manifest inputs/manifest.json, 31 premise-set clusters; bootstrap clusters by premise set) plus the 12 fit theorems for the descriptive fit plane. Per theorem: 16 original draws, 4 frozen paraphrases (36 of 48 slots usable), 16 paraphrase-slot draws. Per-theorem success averaged over 1,000 random draw orders. Expected noise s_D = 0.38 from E-0169 (assumption until calibration; the run reports the realized value). Results apply to this template-built single-domain pool only.
- Inputs: `/tmp/fl_doazbvep/experiment/inputs/manifest.json`, `/tmp/fl_doazbvep/experiment/inputs/admission.json`, `/tmp/fl_doazbvep/experiment/results/paraphrase_freeze.json`, `/tmp/fl_doazbvep/experiment/results/per_unit.jsonl`, `/tmp/fl_doazbvep/experiment/code/gen.py`, `/tmp/fl_doazbvep/experiment/code/fp/`, `/tmp/fl_doazbvep/experiment/code/analyze169.py`, `~/SJ/POSTECH/nlp/poc/slurm/job.sh`
- Start from: E-0169's `code/gen.py`, `gpu_lane.sh`, `fp/` (guard, class keys, search, Lean export) and `analyze169.py`. Changes: remove gate G1 as a stop (report it as D0); add the class-share table per theorem and phrasing, the breadth-vote selector and the guard-passed-only share comparison; skip generation for the 12 fit theorems (reuse stored draws).
- One-item command: on a Slurm gpu24 node, `bash poc/slurm/job.sh host/rloop/experiments/E-0169/code/gpu_lane.sh E-0169 gen.py experiments/E-0169/inputs/manifest.json one.jsonl 0 1 --only P-C9-two_wd` (the E-0169 one-item command; the new experiment reuses it unchanged)
- Expected fields: per draw `id`, `sample`, `seed`, `text`, `finish`, `prompt_tokens`, `completion_tokens`, `phrasing`, `guard_pass`, `class_key`, `proved`, `faithful`
- Budget: about 10 GPU-h on 2 to 4 gpu24 shards (the fit split took 1.02 GPU-h for 12 theorems), cap 12 GPU-h; Lean on Slurm CPU.
- Question (one sentence): On 111 theorems, are wrong meanings concentrated enough to defeat single-wording plurality, and does a breadth vote across paraphrases pick faithful statements at least 0.12 more often than original resampling at equal tokens?

**Arms (all on the same draws, every stage charged: translator, paraphraser, proof search tokens).** first attempt; original resample 8 and 16 (proof-filtered plurality); first Lean-proved draw (cap 16); pooled paraphrase plurality at 8 draws; paraphrase breadth vote at 8 draws; matched-cost mixture of first attempt and original 16. Primary metric: faithful, Lean-proved pick rate over all 111 theorems (a theorem with no pick counts as failure), reported with mean tokens per theorem beside each arm.

**Diagnostics (no thresholds, reported for every theorem).**
- D0 headroom: fraction of theorems with a faithful proved draw among 16 original draws, and among all 32 draws; the maximum selector gain is that fraction minus the baseline pick rate.
- D1 mass profile: faithful share, top-wrong share and number of classes per theorem and wording.
- D2 stage split: generated vs proved vs selected faithful, separately per arm.
- D3 validity: guard-pass rate and shares among guard-passed draws only.
- D4 grader audit: a second read of 20 random paraphrases beyond the first 520 characters and of 20 grader disagreements between exact match and equivalence.

**Sanity test (known answer).** On the 12 fit theorems the code must reproduce the E-0169 fit table within 0.01: original resample 8 gives 0.256 and paraphrase 8 gives 0.432 (the stored value is written to 3 decimals, so the tolerance is 0.01).

```predictions
- claim: C-0317
  role: win
  metric: faithful_proved_selection_rate
  group: breadth_vote
  vs: original_resample_8
  direction: above
  threshold: 0.12
  why: "A phrasing-balanced vote buys a decision-relevant gain over resampling the same wording at equal tokens."
  p: 0.3
- claim: C-0317
  role: win
  metric: paired_diff_ci_low
  group: breadth_vote
  vs: original_resample_8
  direction: above
  threshold: 0.0
  why: "The gain is resolved across premise-set clusters."
  p: 0.25
- claim: C-0317
  role: kill
  metric: paired_diff_ci_high
  group: breadth_vote
  vs: original_resample_8
  direction: below
  threshold: 0.12
  why: "A gain of 0.12 over original-wording resampling is excluded."
  p: 0.5
- claim: C-0316
  role: win
  metric: top_wrong_share_at_least_faithful_fraction
  group: original
  direction: above
  threshold: 0.5
  why: "Wrong meanings out-mass the faithful class on at least half of the theorems that have a faithful draw."
  p: 0.45
- claim: C-0316
  role: kill
  metric: faithful_strict_plurality_fraction
  group: original
  direction: above
  threshold: 0.7
  why: "If the faithful class is already the plurality on most theorems, majority selection does not fail by concentration."
  p: 0.2
```

**Decision rule.**

| Outcome | Interpretation | Status change | Next |
|---|---|---|---|
| Breadth vote ≥ +0.12 with CI low > 0, and D3 shows shares move among guard-passed draws | Concentrated, phrasing-specific wrong mass is decorrelated | C-0316 and C-0317 toward supported (after audit) | Confirm with gpt-oss-20b and a non-template set |
| Gain only in guard-pass rate, shares unchanged | Validity explanation (arXiv:2604.23135) | C-0317 killed, C-0316 refuted | Park paraphrase ideas; look at proof search as the bottleneck |
| Breadth vote ≈ pooled plurality, wrong classes present in all phrasings | Phrasing-invariant model habit | C-0317 killed, C-0316 supported on D1 only | Move to a reference-free signal |
| CI too wide to decide (upper ≥ 0.12 and lower ≤ 0) | Imprecise, not falsified | No change | One redesign with more theorems |
| D0 below 0.25 of theorems | Headroom too small for any selector | Report as imprecise for C-0317 | Choose an easier theorem pool |

**Pseudocode.** For each theorem and phrasing, draw translations, apply the guard, group by class key, check Lean proof. Class share table feeds D1. Selectors: plurality over proved classes (original, pooled), breadth vote (count distinct phrasings containing the class among proved draws, tie by pooled count). Bootstrap over premise-set clusters, 1,000 draw-order resamples per theorem.
