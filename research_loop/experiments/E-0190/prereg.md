# Preregistration — Worked-example replacement on logged Euler attempts

A failed public example may tell us to buy a fresh answer, or it may identify a problem that both attempts are likely to miss. Compare the complete policies including cases where the example cannot be checked.

- Type: poc
- Target claims: C-0344 (worked-example mismatch replacement)
- Code change: new
- Depends on: none
- Actions: win → design a prospective secondary replication; kill → drop checker-triggered replacement and retain the measured no-check policy.
- Rival mechanism: Difficulty and completion explain mismatch. After trace and cost matching, mismatch has no positive rescue advantage.
- Threshold basis: Two percentage points is the provisional adoption margin for adding a checker, carried from E-0150's Euler stopping screen. Require positive lower bounds as well.
- Size: Whole Euler problems, all three logged seeds retained together. Freeze a problem split before grades. Before held-out replay, use calibration problem-level bootstrap noise to require MDE ≈ 2.80·s_D/√n ≤ min(0.02, plausible gain) for both contrasts, with n the available independent held-out problems and s_D from paired matched-cost contrasts. If calibration cannot justify power or overlap, stop as infeasible.
- Inputs: E-0107/results/ (attempts, tool events, request accounting, log probabilities, grader audit); ~/SJ/POSTECH/nlp_data/compute/euler_dev.json
- Start from: none
- One-item command: none
- Expected fields: problem, split, seed pair, replay state, source and binding provenance, final grade, fallback, finish, truncation, trace confidence and total charged tokens per policy.
- Question: Does an external replay of a statement example improve the decision to purchase one fresh Euler attempt?

```predictions
- {claim: C-0344, role: win, metric: min_matched_gain_l95, group: example, direction: above, threshold: 0.0, why: "The joint lower bound must show improvement over both rivals.", p: 0.15}
- {claim: C-0344, role: win, metric: min_matched_gain, group: example, direction: above, threshold: 0.02, why: "Both point gains must clear the provisional adoption margin.", p: 0.12}
- {claim: C-0344, role: kill, metric: min_matched_gain_u95, group: example, direction: below, threshold: 0.02, why: "A joint upper bound under the adoption margin against either rival rules out a worthwhile gain.", p: 0.40}
```

## Hypotheses under test & predictions

Let Y1 and Y2 be first and fresh replacement correctness and g the purchase decision. Accuracy increment is E[g(Y2−Y1)]. At constant marginal cost and equal purchase rates the excess over random is Cov(g,Y2−Y1). Use actual charged cost for inference. A hardness proxy can predict Y1 and still have zero or negative excess.

## Design

- Manipulated variable: Buy one independent replacement on confirmed mismatch and take its standard submission. Keep the first submission otherwise. Freeze seed roles independent of scores.
- Controlled variables: Freeze bindings and replay limits before grades. Require original execution provenance and linkage to the submitted computation. Classify pass, confirmed mismatch, unreplayable, or no example. Reproduce original behavior before changing the bound input. Smoke on 1–2 units.
- Strongest simple baseline: Bracket cost with admissible same-panel measured ONE, termination-triggered RESTART, short-m@k and majority points. Add online DeepConf only with faithful replay. Also use trace-matched random replacement conditioned on submission, length, and available tail confidence, including missingness. Require overlap and charge every model call. Report checker CPU time.
- Model / data: Stored gpt-oss-120b Euler. Keep transport failures distinct from solver failures. Stop if archive admission or cost reconciliation fails.
- Known-answer / sanity test: Identical arms give zero excess. One rescue and one loss cancel.

## Metrics

- Primary: Accuracy and total tokens per arm and paired matched-cost excess against both rivals. Recompute mixtures in problem bootstrap draws and form simultaneous 95% bounds.
- Secondary: Within-problem pass versus mismatch discrimination on discordant pairs, rescue and loss, replay coverage, and sensitivity to unresolved classifications. Leave fallback rows in the denominator. Before attribution, audit up to 30 sampled policy disagreements for gold, grader, specification, binding and trace provenance.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Win | Worth pursuing as a secondary extension | Review for support | A |
| Kill | Worthwhile advantage ruled out | Review for refutation | A |
| Wide interval | Imprecise | None | A |
| Gate fails | Infeasible as designed | None | D only with a specific repair |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: 4 hours.

## Pseudocode

```
Lock split and seed roles. Smoke-test provenance and accounting.
Calibrate replay and rivals. Gate overlap and precision.
Score frozen policies, audit disagreements, and bootstrap paired frontiers.
```
