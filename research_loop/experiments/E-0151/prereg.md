# Preregistration — calibration cost of sequential certification

- Type: poc
- Target claims: C-0274
- Code change: new
- Depends on: none
- Inputs: none
- Start from: none
- One-item command: none (smoke: one synthetic calibration run)
- Size: 10,000 independent simulated runs per cell are the units, each drawing its own ordered sample of 300 problems. At the design point the mean calibration count is roughly 59 problems, so the 15% margin is about 9 problems. The Monte Carlo standard error of the mean is on the order of 1 problem, so 10,000 runs resolve the threshold. The units are simulated, so this resolves the design point only, not real Euler traces.
- Expected fields: per run and procedure: certified flag, stopping n
- Question: does sequential betting certify the same stop rule with fewer calibration problems than a two-look procedure?

## Machine-readable predictions
```predictions
- {claim: C-0274, role: win, metric: mean_calibration_problems, group: betting, vs: two_look, relative: true, direction: below, threshold: -0.15, p: 0.30, why: "at least 15% cheaper calibration"}
- {claim: C-0274, role: win, metric: certify_probability, group: betting, vs: two_look, direction: above, threshold: -0.02, p: 0.80, why: "the saving is not bought by certifying less"}
- {claim: C-0274, role: kill, metric: mean_calibration_problems, group: betting, vs: two_look, relative: true, direction: above, threshold: -0.03, p: 0.35, why: "the two-look procedure is as cheap"}
```

## Hypotheses and predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0274 | ratio at most 0.85 | ratio above 0.97 |

- Rival mechanism: early stopping is the whole benefit, so two looks capture it. On loss-free records betting and the exact test both need 59 problems.
- Threshold basis: with 10.3k tokens per full attempt and about 100 calibration problems, 15% is about 155k tokens, or 155 tokens per problem over 1,000 deployed problems, about 8% of a 2k saving. At 10,000 deployed problems it is under 1%, so a win matters only for small workloads. Monte Carlo error at 10,000 runs is far below the margins.
- Actions: win → use betting calibration in later stopping experiments; kill → use the two-look exact procedure.

## Design
- Manipulated variable: calibration procedure, on identical ordered samples.
- Procedures: (1) betting confidence sequences checked after every problem; (2) exact binomial loss test plus a fixed-n betting bound for mean saving, at one planned n (smallest n with 80% joint power); (3) the same tests at two prespecified looks, n=72 and a final n planned for 80% power, each at δ/2.
- Same requirements: lost-correct rate below α=0.05 and mean saving above 500 tokens, each at δ=0.05; both must pass.
- Population (design point): loss Bernoulli(0.01), independent of saving; saving is Uniform(0, 20k) with probability 0.2, else 0, scaled by 38k. These are assumed values, not measurements. Secondary cells: loss rate 0 and 0.025; saving probability 0.1 and 0.4.
- Strongest simple baseline: procedure (3); procedure (2) is reported too.
- Cost: every calibration problem is charged full generation; failure falls back to full generation. All procedures share a 300-problem maximum.
- Seeds and items: 10,000 independent runs per cell.
- Known-answer test: at loss rate 0.05 (the boundary), certification frequency is at most 0.057 for each procedure; with zero losses the fixed exact loss test first passes at n=59.

## Metrics
- Primary: mean calibration problems to certification or fallback.
- Secondary: certification probability, median n, amortized tokens at 1,000 and 10,000 deployed problems.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| Both win rows met | betting is cheaper in this model | hypothesized pending audit and real traces | A |
| Kill row met | simpler procedure suffices | refuted at the design point | A |
| In between | gain too small to settle adoption | unchanged | A |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 3 h CPU

## Pseudocode
```
for cell, run in 10,000: draw 300 (loss, saving); apply three procedures
check known answers first; summarise
```
