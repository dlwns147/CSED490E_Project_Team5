# Preregistration — Label-free finish-short RL versus frozen decoding (pilot)

- Type: poc
- Target claims: C-0264
- Code change: new
- Depends on: none
- Inputs: host/rloop/experiments/E-0102/results/manifest.json, host/rloop/experiments/E-0102/results/graded.jsonl, host/rloop/experiments/E-0144/results/manifest_eval.json, host/rloop/experiments/E-0144/code/fin_step.py, host/rloop/experiments/E-0144/code/fin_gen.py, host/rloop/experiments/E-0144/code/fin_common.py, host/rloop/experiments/E-0102/code/e0102_grade.py
- Start from: E-0144 fin_step.py (loop it over fresh on-policy batches) and fin_gen.py (add forced-close and temperature arms)
- One-item command: none (new loop; smoke is one step on 2 problems x 8 rollouts plus one forced-close request)
- Expected fields: per attempt: arm, problem, family, split, seed, n_gen, finish_reason, think_closed, F_pub, correct
- Question (one sentence): Does a briefly trained label-free finish-short policy beat the calibration-chosen frozen decoding policy on held-out families?
- Rival mechanism: Training only moves termination, which frozen forced closing does equally well, so the matched U difference is about 0. The training account predicts a positive difference on the same problems.
- Threshold basis: 3.0 U is about 3 accuracy points or 6k tokens. An earlier model simulation predicted 4.4 to 4.9 U for a finish-rate gain of 0.10 (E-0144 results/stage0.json; a prediction, not a measurement). A rough, uncomputed guess puts the minimum detectable effect at 3 to 5 U, so gate G1 computes it.
- Actions: win → run the completion-preserving shuffled-shortness control and a second training seed; kill → use frozen decoding at this budget and stop this reward at this dose
- Size: Independent units are the 19 held-out families (problems within a family are correlated, so the family-clustered bootstrap, not the 53 problems, sets the precision), with 8 seeds per arm. Resolving the 3.0 U threshold needs 2.80 × SE ≤ 3.0 U, i.e. SE ≤ about 1.07 U, which is not shown. Gate G1 stops only if 2.80 × SE exceeds 4.4 U, so a G1 pass still allows a minimum detectable effect up to 4.4 U, above the 3.0 U threshold. As written, this size does not resolve the threshold; the claim depends on G1 and the realized SE.

## Machine-readable predictions
```predictions
- claim: C-0264
  role: win
  metric: u_excess
  group: trained_minus_frozen
  direction: above
  threshold: 3.0
  p: 0.12
  why: "the gain is large enough to change which policy is deployed"
- claim: C-0264
  role: win
  metric: u_excess_lb95
  group: trained_minus_frozen
  direction: above
  threshold: 0.0
  p: 0.12
  why: "the gain is resolved under family clustering"
- claim: C-0264
  role: kill
  metric: u_excess_ub95
  group: trained_minus_frozen
  direction: below
  threshold: 3.0
  p: 0.55
  why: "a gain of deployment size is excluded"
```

## Design
- **Model:** Qwen3-4B, thinking mode, 16,384-token cap, top-p 0.95, top-k 20, temperature 0.6 unless an arm says otherwise.
- **Splits (families disjoint, checked at start):** train on the E-0102 manifest problems (hash buckets 2-4); calibrate on the 45 `dev_new` problems (15 families) of manifest_eval; evaluate on its 53 bucket-1 problems (19 families). Bucket 0 is untouched.
- **Training:** 6 steps, each 32 problems × 8 fresh rollouts. Reward r = F_pub × (1 − n_gen/32768), where F_pub means a closed thinking block, a normal stop and a non-empty boxed answer. Advantage is r minus the group mean, with no std or per-length normalization. LoRA rank 16, AdamW, lr 1e-5, on-policy, no clipping, no importance weights. One training seed.
- **Frozen class (calibration, 4 seeds):** temperature 0.6; temperature 0.3; forced close at 8k and at 12k tokens (append the closing tag and continue within the cap, all tokens charged).
- **Choice rule:** among frozen points with calibration mean tokens at most the trained policy's plus 500, take the highest accuracy; if there is none, take the cheapest. Freeze it before evaluation.
- **Strongest simple baseline:** that chosen point. Always also report the default temperature-0.6 point.
- **Evaluation:** both arms, 53 problems × 8 seeds.
- **Gate G1 (CPU, before GPU):** from E-0102 graded rows, estimate the paired per-problem U noise at 8 seeds and compute 2.80 × SE with the 19-family structure. If it exceeds 4.4 U, stop as infeasible. This uses buckets 2-4 as a proxy for bucket 1; recompute the realized value afterwards.
- **Known-answer test:** a planted +5 U per-problem shift is recovered within its interval, and identical arms give 0.
- **Grading:** offline only. Audit up to 20 disagreeing pairs for grader, gold and specification errors before any attribution.

## Metrics
- **Primary:** paired U difference with a family-clustered bootstrap 95% interval.
- **Secondary:** accuracy and tokens as separate paired points, active parameters × tokens, F_pub, think closure, cap hits, pre- and post-closure tokens over all attempts, finish reasons.
- **Training cost:** report GPU-hours and training tokens separately, with the number of problems needed to break even. U above is inference only.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All win rows, no audit artifact | Pilot gain on one training seed | stays hypothesized | control and second seed |
| Kill row | No gain of deployment size at this dose | parked | frozen decoding |
| Neither | Imprecise | none | decide on redesign |
| G1 or smoke fails | Infeasible | none | redesign |

## Size
53 problems in 19 families, 8 seeds per arm. The noise per problem is not yet measured; G1 computes it.

## Budget
- Max GPU-hours: 16 (rough estimate: training 7, calibration 2, evaluation 2, margin 5)
- Max wall-clock: 24 h

## Pseudocode
```
check splits; run G1; smoke (2 problems)
for step in 1..6: generate -> reward -> one gradient step -> save
generate calibration (trained + 4 frozen); choose the frozen point
generate evaluation (trained, chosen, default); grade offline; bootstrap
```
