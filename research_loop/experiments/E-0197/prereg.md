# Preregistration — First-step completion reward at matched divergence

Compare one AdamW and one stochastic gradient descent (SGD) update on MathConstruct without answer-time checking. Test whether a low frozen forecast identifies a large fresh completion-reward gap.

- Type: discriminative
- Target claims: C-0357
- Code change: new
- Depends on: none
- Retry because: The rejected C-0352 design required precision at a 0.4-point band edge. This pilot fixes the loss and sizes for a 1.4-point contrast.
- Actions: win → advance SGD to independent frontier confirmation only if the pilot beats the measured frontier; kill → drop the low-forecast rule for screening SGD in this setting.
- Rival mechanism: Equal forward divergence buys equal reward, so \(B=D_A-.65D_S>0\) when SGD gains reward. The geometry forecast predicts \(B<0\).
- Threshold basis: .65 bisects .30 and 1. A 35% reward deficit is the pilot threshold for prioritizing an optimizer. At a planning SGD gain of .04, either prediction lies .014 from the boundary.
- Size: Freeze 48 fit, 32 calibration, 24 sizing and 160 evaluation problems by disjoint generator families. Size using 8 fresh draws per mechanism policy per sizing problem. Select the smallest of 2, 4 or 8 draws per policy that passes. Resample families and draws to project paired SD and throughput. Before evaluation require \(2.80s_D/\sqrt{160}\), tightened for simultaneous bounds and using the upper sizing SD estimate, ≤.014 for B and ≤.02 for \(D_S-.02\). Use family-cluster variance on the 160-problem mean scale. Check that projected KL intervals fit the match tolerance and that the run fits budget. Otherwise stop as infeasible.
- Units per arm: 160
- Inputs: `~/SJ/POSTECH/nlp_data/construct/instances.jsonl`, `~/SJ/POSTECH/nlp_data/construct/mathconstruct`. Materialize `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c`.
- Start from: none
- One-item command: none
- Expected fields: problem, family, split, seed, policy, tokens, sequence log densities, conditional KL, finish/cap/error, reward, offline grade, usage and job/update provenance.

```predictions
- claim: C-0357
  role: win
  metric: gap_win_lcb
  group: mathconstruct
  direction: above
  threshold: 0
  why: "A valid comparison bounds the AdamW gain below 65% of the SGD gain."
  p: 0.30
- claim: C-0357
  role: kill
  metric: gap_kill_lcb
  group: mathconstruct
  direction: above
  threshold: 0
  why: "A valid comparison bounds the AdamW gain above 65% of the SGD gain."
  p: 0.20
```

## Design

- Manipulated: One AdamW or SGD step. Controls are frozen and reward-tuned AdamW.
- Controlled: One seed, rank-8 query/value adapters, full-support temperature 1, non-thinking, 1,024 generated-token cap. Reward 1 for emitting configured end-of-sequence by the cap, else 0. Fit 8 rollouts per problem with REINFORCE, leave-one-out group baseline, mean across trajectories of advantage times summed token log probability. Use the same gradient for both steps. Zero decay and AdamW epsilon \(10^{-8}\).
- Calibration: Estimate \(R\) from held-out reward and Fisher directional derivatives. Calibrate each scalar step size to .02 nats per attempt using forward KL. Freeze checkpoints and \(R\). Require \(0<R\le .30\). Tune incumbent AdamW on calibration completion reward over .01, .02 and .04 nats, ties to lower KL.
- Sanity: At a Bernoulli start of .5 and logit shift \(a\), recover KL \(=\log\cosh(a/2)\) and gain \(=\sigma(a)-.5\) within \(10^{-6}\). Smoke on two real problems, checking one initially zero adapter-factor gradient, epsilon and actual writeback.

## Metrics

- Primary: Estimate forward KL by summing conditional token divergences on fresh frozen traces. Require simultaneous KL intervals within ±10% of .02. Estimate gains on the balanced frozen/AdamW/SGD trajectory mixture using reward centered on the calibration mean times \((p_d-p_0)/p_{\rm mix}\). Scale by \(\sqrt{.02/K_d}\). Bootstrap families jointly for KL, gains and B. Require \(L(D_S)>.02\) using simultaneous 95% bounds. Report the original forecast-band contrasts descriptively.
- Secondary: Report on-policy offline accuracy and all-stage tokens amortized over 160 uses, plus active-parameter tokens. Audit grader, specifications and gold on blinded disagreements. Compare paired intervals against frozen, tuned AdamW and their matched-cost mixtures. Require higher accuracy at matched tokens or fewer tokens within one accuracy point.

| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Valid and \(L(-B)>0\) | Large gap | Pilot win only | A |
| Valid and \(L(B)>0\) | Large gap falsified in this pilot | Pilot kill only | A |
| Preflight or KL fails | Infeasible | None | A |
| Valid calibration and KL, gain or contrast unresolved | Imprecise | None | A |

## Budget and pseudocode

- Max GPU-hours: 2. Max wall-clock: 4 hours after allocation.
- Smoke → fit → calibrate and freeze → size → parallel evaluation shards → audit → family bootstrap. Use logged `rloop job` runs. Set both verdict metrics to zero when prerequisites fail.
