# Preregistration — Do wrong translation meanings concentrate on one class? (original wording only, cross-fitted, redesign)

**In plain words.** We sample many English-to-Lean translations of each theorem with Qwen3-4B using the original wording only, and sort the drawn statements into meaning classes against the stored reference, without running Lean. We test whether one wrong meaning is as common as the faithful one, using half of the draws to choose the wrong class and the other half to measure it. This tells a builder of autoformalize-then-prove pipelines whether majority voting over equivalent meanings can work for this model, or whether wrong answers repeat so reliably that voting cannot fix them.

- Type: discriminative
- Target claims: C-0316, C-0320
- Code change: small
- Depends on: none
- Actions: win → ask the reviewer for a `retry_ok` on the parked paraphrase-collision idea and run only its paraphrase arm, using these original-wording draws as the within-wording reference; kill → record that majority voting over meaning classes is adequate for Qwen3-4B on this pool, leave the parked paraphrase and scaffold ideas parked, and move the thread to selection cost at matched tokens
- Retry because: the previous registration of this design never ran: the engine refused it at admission because it also named two parked ideas as targets, and no compute was spent; the repair is that only the two live hypotheses are targets, input paths now point at the durable E-0169 copy, theorems with no wrong draw in half A count as Y = 0 instead of being dropped (the old rule biased Y upward), and the sanity target is computed from the exact multinomial expectation instead of typed constants
- Rival mechanism: C-0320 says wrong draws spread over at least 5 effective classes, so the cross-fitted rate Y is small (about 0.1–0.25) and the vote success V(m) keeps climbing, with V(32) − V(8) of at least +0.15 on the eligible theorems. C-0316 says the opposite on the same theorems: Y about 0.75 and V(32) − V(8) of at most +0.05.
- Threshold basis: for a proportion over n_c clusters the detectable effect is MDE ≈ 2.80·s/√n_c with s ≤ 0.5, so the gate needs n_c ≥ 22 for MDE ≤ 0.30, which is about half the distance between the two rivals' predictions (0.1–0.25 versus 0.75). At n_c = 22 and a true Y of 0.75, SE ≈ 0.092 and the 95% lower bound is about 0.57, above 0.5; a true Y of 0.65 or less is reported as imprecise. The V-gain row uses a lower bound above 0, because MDE for a gain at n_c = 22 is about 0.18, so a gain of 0.15 cannot be bounded away from smaller values. The 0.70 kill margin for V(32) is the falsifier already stated in C-0316.
- Size: unit = theorem, resampled by its premise-set cluster (31 clusters among the 111 eval theorems). Eligible theorems have at least one faithful guard-passed draw in half A. The number of eligible clusters is unknown until stage 1 and is gated by G0 (at least 22). Draws: 32 per theorem at stage 1 (16 per half), 64 at stage 2 (32 per half). The 12 fit theorems are reported descriptively and kept out of the confirmatory set. Expected noise: s ≤ 0.5 per cluster for Y; I put the probability that G0 passes at about 0.4 after stage 1 and about 0.6 after stage 2.
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/inputs/manifest.json` (123 theorems, 111 eval, 12 fit, reference statements), `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/inputs/admission.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/code/gen.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/code/gen_e0167.py`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/code/fp/` (process.py, dsl.py, prover.py, leanrun.py, vllmclient.py), `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/code/analyze169.py` (the `boot` bootstrap), `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/code/teammate/` (guard, statement model, matching search), `~/SJ/POSTECH/nlp/poc/slurm/job.sh`. Stored E-0169 draws are not needed. Copy the code into this experiment's own `code/` directory before editing; never edit the E-0169 copy or the teammate's branch.
- Start from: E-0169 `code/gen.py` (original draws only, never `--para`) plus `code/fp/process.py` with a new `--no-lean` flag that skips the Lean step; a new analysis script computes Y, V(m), N_eff and the planted-count test.
- One-item command: `python code/gen.py ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/inputs/manifest.json /tmp/x.jsonl 0 4 --only P-C9-two_wd` followed by `python code/fp/process.py <pool.json> /tmp/x.out.json <raw.jsonl.gz> --no-lean` (run from this experiment's directory after copying the E-0169 code into `code/`; the `--no-lean` flag is the small code change)
- Expected fields: per draw `theorem_id`, `draw_idx`, `half` (A or B), `guard_pass`, `class_key`, `class_key_merged`, `faithful`, `completion_tokens`, `finish_reason`, `truncated`; per theorem `eligible`, `w_A`, `Y`, `V_m` for m in {4, 8, 16, 32 (, 64)}, `N_eff`
- Question (one sentence): Among Qwen3-4B translations of the same theorem in the original wording, is one wrong meaning class at least as common as the faithful one on most theorems that have a faithful draw?

```predictions
- claim: C-0316
  role: win
  metric: Y_ci_low_keys_asis
  group: cross_fit
  direction: above
  threshold: 0.5
  why: "The lower end of the cluster-bootstrap 95% interval for the cross-fitted rate Y, with class keys as-is, is above 0.5, so one wrong class is at least as common as the faithful one on most eligible theorems."
  p: 0.3
- claim: C-0316
  role: win
  metric: Y_ci_low_keys_merged
  group: cross_fit
  direction: above
  threshold: 0.5
  why: "The same lower bound survives merging unresolved equivalent classes, so the result is not an artifact of class-key fragmentation."
  p: 0.25
- claim: C-0316
  role: kill
  metric: Y_ci_high_keys_asis
  group: cross_fit
  direction: below
  threshold: 0.5
  why: "The upper end of the interval for Y is below 0.5, so wrong mass is not concentrated on a recurring class at the rate the hypothesis needs."
  p: 0.3
- claim: C-0316
  role: kill
  metric: V32_plurality_ci_low
  group: vote
  direction: above
  threshold: 0.7
  why: "The faithful class is the strict plurality among 32 draws on more than 70% of eligible theorems with the whole interval above 0.7, which is the falsifier stated in the claim."
  p: 0.08
- claim: C-0320
  role: win
  metric: V_gain_32_vs_8_ci_low
  group: vote
  direction: above
  threshold: 0.0
  why: "The plurality success rate rises between 8 and 32 draws with the whole interval above zero, so spending tokens on more draws pays, as diffuse wrong mass predicts."
  p: 0.35
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0316 concentrated wrong mass | Y ≈ 0.75 (interval lower end above 0.5); V(m) plateaus, V(32) − V(8) ≤ +0.05 | Y interval upper end below 0.5, or V(32) − V(8) ≥ +0.15 |
| C-0320 diffuse wrong mass (rival) | Y ≈ 0.1–0.25 (interval upper end below 0.5); N_eff ≥ 5 on the median eligible theorem; V(m) keeps climbing | Y interval lower end above 0.5 under both class-key treatments |

## Design
- Manipulated variable: none. This is a measurement of the class-mass distribution; the draw count rises from 32 to 64 per theorem only if G0 fails at stage 1.
- Controlled variables: model (Qwen3-4B thinking mode), decoder (temperature 0.6, top_p 0.95, top_k 20, 8192 output tokens, as E-0167), prompt, guard, original English wording only, class-key and reference-match code as in E-0169, and a fixed half assignment per draw by hash of (theorem id, draw index).
- Estimands:
  - Y_i = 1 if the share of w_A in half B exceeds the faithful share in half B, 0.5 on a tie, 0 otherwise, where w_A is the most common wrong class in half A (ties broken by lexicographic class key). Eligible theorems with no wrong guard-passed draw in half A have no competing wrong class and count Y_i = 0. Theorems where neither F nor w_A appears in half B count 0.5 (a tie at zero). The headline reports both this convention and a variant that drops theorems without a wrong class in half A, so the size of the convention is visible.
  - V_i(m) = 1 if the faithful class is the strict plurality among the guard-passed draws of a random m-subset (a tie or no pick counts as failure), averaged over 200 random subsets per theorem and over eligible theorems; also reported on all 111 theorems.
  - V_gain_32_vs_8 = V(32) − V(8) with the cluster bootstrap; N_eff from unbiased within-theorem pair collisions.
- Stopping rule: after stage 1 (32 draws), compute G0 = number of clusters with at least one eligible theorem. If G0 ≥ 22, analyse stage 1. If not, run stage 2 (draws 32–63) when the projected cost fits the cap and recompute G0 on all 64 draws; if G0 is still below 22, report **imprecise** with descriptive numbers only. The decision to continue depends only on the eligible-cluster count, never on Y or V.
- Strongest simple baseline (for the accuracy–tokens plane): plain proof-free majority vote over guard-passed meaning classes at matched draws, V(m) at m in {4, 8, 16, 32}, with tokens = m × mean completion tokens per draw, every draw charged including truncated ones. No judge, checker or Lean is used.
- Model / data: Qwen3-4B, 111 eval theorems (31 premise-set clusters); 12 fit theorems descriptive.
- Known-answer / sanity test: (a) the reference statement of each fit theorem, rendered as a draw, must classify as faithful and its class key must match the reference key (all 12 pass). (b) Planted class-mass populations: one concentrated (π_F = 0.25, top wrong 0.35, four more wrong classes at 0.10 each) and one diffuse (π_F = 0.30, five wrong classes at 0.14 each), 2,000 synthetic theorems each; the analysis code's Y and V(8), V(32) must match the exact multinomial expectation computed by a separate formula within 0.03.
- Smoke before scaling (new analysis code): 1 theorem × 4 draws through generation, guard, class key, label, half split, Y and V; check the known-answer test and the per-unit output before the full run.

## Metrics
- Primary (diagnostic): the fraction Y with a premise-set-cluster bootstrap (10,000 resamples, reusing `boot` from `analyze169.py`) under both class-key treatments and both Y conventions; V(m) curve and V(32) − V(8).
- Secondary: guard-pass rate; truncation rate and finish reasons; mean completion tokens per draw; N_eff per theorem; V over all 111 theorems with no pick counted as failure; Y and V on the 12 fit theorems separately.
- Hand audit (rule 14): before any mechanism statement, read 10 theorems on which Y and V disagree with the plurality of the reference class, and check the class labels and the guard.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Both C-0316 win rows met, no kill row met | Wrong meanings repeat; plain voting is limited by mode collapse | C-0316 toward supported after audit; C-0320 toward refuted | P: ask for `retry_ok` on the parked paraphrase-collision idea, paraphrase arm only |
| Y interval upper end below 0.5 | Wrong mass is not concentrated at the needed rate | C-0316 refuted pending audit; C-0320 favoured | A, then drop the decorrelation line |
| V(32) lower end above 0.7 | The faithful class already wins the vote | C-0316 killed; C-0320 favoured | A, then selection-cost work |
| Y interval contains 0.5, no kill row met | Imprecise (ran, too wide to decide) | none | Stop; no enlargement without a new reason |
| G0 below 22 after 64 draws | Imprecise (ran, too few eligible clusters) | none | Park the idea and escalate to the PI |
| Smoke or known-answer test fails | Infeasible (could not run as designed) | none | Repair once |

## Budget
- Max GPU-hours: 10 (stage 1 cap 5, stage 2 cap 5). The cost per draw is unmeasured; the smoke run records it before scaling. Run on small-model Slurm cards (profile gpu24) in independent shards submitted together.
- Max wall-clock: one day.

## Pseudocode
```
smoke: 1 theorem x 4 draws; known-answer (reference classifies faithful for 12 fit theorems; planted Y and V match exact multinomial values)
stage 1: draws 0..31 per eval theorem, sharded, guard -> class key (as-is and merged) -> reference label (no Lean)
  assign half A/B by hash(theorem, draw); G0 = #clusters with an eligible theorem
  if G0 < 22 and cost fits: stage 2 draws 32..63; recompute G0; if still < 22: report imprecise
for each eligible theorem: w_A from A (none -> Y=0); Y from B; V(m) for m in {4,8,16,32,(64)}; N_eff
cluster bootstrap Y and V; both class-key treatments; both Y conventions; fit split reported separately
report accuracy-tokens plane for V(m) and traces (tokens, truncation, finish reasons)
```
