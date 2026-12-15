# Preregistration — Shared difficulty and restart recovery

Fit the time-to-completion model on paired development attempts, then test its recovery prediction and the replayed restart’s matched-cost gain on held-out problems. The fixed archived contrast screens the mechanism before any live restart is considered.

- Type: discriminative
- Target claims: C-0346
- Code change: new
- Depends on: none
- Actions: win → retire marginal-only restart forecasts for this pool; kill → discard the shared-difficulty account and review whether the matched-cost result warrants revisiting the graveyard conditions.
- Retry because: none. This estimates an archived recovery contrast without re-opening the parked online policy.
- Rival mechanism: Independent attempt hazards after problem-family adjustment predict no additional loss of accepted recovery among first-attempt misses.
- Threshold basis: Three percentage points is the PI’s smallest worthwhile restart gain. Zero incremental recovery suppression separates the shared-difficulty model from the independence rival.
- Size: 140 development and 140 held-out problems, one archived seed pair per problem. Before held-out scoring, bootstrap development problems for the paired spread of each primary contrast and report MDE ≈ 2.80·s_D/√140. If the predicted separation or three-point effect is below the corresponding MDE, limit inference to justified upper bounds and leave unresolved comparisons imprecise.
- Inputs: E-0163/results/raw_merged, E-0163/results/manifest.json, E-0163/results/per_unit.jsonl, E-0163/results/summary.json, E-0163/results/dry_replay.json, E-0163/code/e0163.py, E-0163/code/analyze.py
- Start from: none.
- One-item command: none.
- Expected fields: Problem and split, attempt completion times or censoring, finish and grader states, phase and provenance, both leg charges, predicted and observed recovery, and matched baseline.
- Question: Does shared problem difficulty explain weak accepted-proof recovery after a cutoff miss?

```predictions
- claim: C-0346
  role: win
  metric: suppression_lcb_pp
  group: restart
  direction: above
  threshold: 0
  why: "Recovery among misses is below the independence forecast."
  p: 0.45
- claim: C-0346
  role: win
  metric: forecast_skill_lcb
  group: restart
  direction: above
  threshold: 0
  why: "Shared difficulty improves held-out recovery forecasts under the Brier loss."
  p: 0.35
- claim: C-0346
  role: win
  metric: matched_acceptance_gain_ucb_pp
  group: restart
  direction: below
  threshold: 3
  why: "The archival contrast excludes the PI's target."
  p: 0.55
- claim: C-0346
  role: kill
  metric: matched_acceptance_gain_lcb_pp
  group: restart
  direction: above
  threshold: 3
  why: "The archival contrast exceeds the claimed limit."
  p: 0.10
- claim: C-0346
  role: kill
  metric: suppression_ucb_pp
  group: restart
  direction: below
  threshold: 0
  why: "Recovery moves opposite to the shared-difficulty prediction."
  p: 0.10
```

## Hypotheses under test & predictions

Fit a family-adjusted piecewise completion hazard \(z_i h_0(t)\) and a pooled, attempt- and length-bin-specific acceptance probability conditional on completion. Fit shared lognormal \(z_i\) with both legs on development problems. For cutoff miss \(M\), predict \(E[S(24k\mid z_i)V_2(32k\mid z_i)]/E[S(24k\mid z_i)]\). Compare against the same model with zero shared variance. Under that rival, conditional recovery reduces to the family-standardized marginal forecast.

## Design

- Manipulated variable: Cut the first draw at 24,000 generated tokens and buy the live 32,000-token draw only after no completed submission. Submit the first completion regardless of its offline label.
- Controlled variables: Same model, prompts and paired seeds; charge full inputs and generated tokens for used legs. Retain failures and censoring separately.
- Strongest simple baseline: The measured uninterrupted upper hull at equal mean cost, with no extrapolation. Report checked arms separately.
- Model / data: Archived gpt-oss-120b and the mixed rigorous-solution pool. Use paired problem bootstrap with model refits, cost rematching, and simultaneous bounds. Keep one split per problem.
- Seeds / independent items: Use the Size gate. Treat unstable fits and indistinguishable forecasts as unresolved.
- Known-answer / sanity test: A long first leg and a completed second leg yield charge equal to both inputs plus 24,000 plus the second output. The zero-variance fixture must reproduce the independence forecast.

## Metrics

- Primary: Strict parsed acceptance and total tokens against the matched frontier; paired suppression and forecast skill among misses.
- Secondary: Completion, truncation, charge and trace integrity, and blind validity sensitivity on changed submissions. Keep grader failures distinct and audit specifications and references.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All wins | Joint replay prediction survives | Seek audited support on replay scope | A |
| Any kill | At least one predicted direction fails | Refute failed claim after audit | A |
| Wide bounds or unusable traces | Imprecise or infeasible, respectively | Hold | A |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: One working day.

## Pseudocode

```text
smoke and freeze split; fit and size on development pairs
predict and replay held-out pairs; audit changed submissions
bootstrap forecast and matched-cost contrasts
```
