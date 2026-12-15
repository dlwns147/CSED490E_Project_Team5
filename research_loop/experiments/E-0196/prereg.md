# Preregistration — Locate decisive Lean translation tokens

**In plain words.** Reuse the same failed translation trace to test whether three low-margin theorem slots locate a sharp drop in the chance of a faithful completion. Compare with random slots and measure an entropy-based locator and changes during thinking.

- Type: discriminative
- Target claims: C-0350
- Code change: new
- Depends on: none
- Retry because: none
- Actions: win → size a fresh policy trial against eight independent draws and the strongest branch rival; kill → drop the fixed margin locator and retain fresh draws as the policy baseline.
- Rival mechanism: Meaning settles during thinking or margins reflect surface choices. Either predicts little advantage over uniform statement slots. Thinking checkpoints and entropy-selected tokens distinguish these explanations where location is resolved.
- Threshold basis: The card projects about 40 points of lift over random slots. Require at least 30 points to justify implementing the policy trial, plus evidence that lift is positive.
- Size: 40 independent clusters, one eligible first draw each. Planning SD 0.50 gives MDE about 22 points by 2.80·SD/√40, before location uncertainty. On disjoint development clusters check eligible supply, throughput, paired SD and simulated power for the full win rule at 40 points of lift, including confirmation and unresolved labels. Stop before scaling if power is below 80% or the budget cannot cover the design.
- Units per arm: 40
- Inputs: `E-0177/results/audit_Y1_theorems.json`, `E-0177/code/`, `E-0187/code/`, `E-0170/code/`, `~/SJ/POSTECH/nlp_side_ro/side`, `/SSD/huggingface` (GPU host). Build and freeze the source and reference manifest using the matching and geometry builders. Gate on both pools resolving to original prompts, gold specifications and audited graders.
- Start from: E-0177 matching generation, E-0187 geometry units and E-0170 formal guard. Add raw-token prefix continuation and blinded scoring.
- One-item command: none (new runner).
- Expected fields: family, cluster, split, seed, token prefixes, logits, slots, continuation and finish records, truncation, grading evidence, guard and veto outcomes, input and output ledger.
- Question: Do structural margins locate decisive statement tokens more often than uniform structural slots?

```predictions
- {claim: C-0350, role: win, metric: lift_point_lower, group: margin, direction: above, threshold: 0.30, why: "The conservative point estimate warrants policy work.", p: 0.25}
- {claim: C-0350, role: win, metric: lift_ci_low, group: margin, direction: above, threshold: 0, why: "Paired evidence clears uniform slots.", p: 0.35}
- {claim: C-0350, role: kill, metric: lift_ci_high, group: margin, direction: below, threshold: 0.30, why: "Even optimistic evidence excludes the useful lift.", p: 0.35}
```

## Hypotheses under test & predictions

| Hypothesis | If true | Rival |
|---|---|---|
| C-0350 | Low margins cover dominant statement drops | Uniform slots match them or drops concentrate upstream |

## Design

- Manipulated variable: Freeze three lowest-margin structural slots, uniform slots, and three full-vocabulary entropy maxima anywhere. Probe before and after each structural or entropy token, plus eight fixed thinking checkpoints. Coarse changes identify intervals only.
- Controlled variables: Same Qwen3-4B thinking sampler, prompt, absolute cap and raw prefixes. Freeze slot parser and tie order on development. Use 16 continuations per prefix to nominate drops and 16 independent continuations at unresolved or confirmatory endpoints. Deduplicate identical prefixes.
- Strongest simple baseline: Exact expected hit of three uniform structural slots on the same trace. Report paired entropy hits separately because earlier continuations can cost more.
- Model / data and seeds: Hold out matching premise and geometry template clusters. Screen one fresh seeded first draw per cluster in frozen order. Retain every screened draw for veto reach. Condition localization on guard-passing unfaithful draws.
- Known-answer test: On a synthetic trace with a forced faithful-to-unfaithful transition, recover a drop of 1 at the planted token and uniform hit probability min(3,S)/S for S eligible slots. Smoke one real item per family before scaling.

## Metrics

- Primary: Paired locator hit lift. Use independent confirmation with simultaneous binomial bounds for candidate drops and competing endpoints. Bound unresolved grades and locations both ways, including no-drop traces. Bootstrap paired clusters within family.
- Secondary: Report rates of one dominant drop, statement-side location and entropy hits with uncertainty. Audit gold, rubric and pivotal disagreements blind to locator. Report veto reach by family, finish failures, truncation, offline grader CPU and all screening and probe tokens. Charge recomputed prefixes and retries, with reuse credit only for retained state.

## Decision rule

| Outcome | Interpretation | Status | Next |
|---|---|---|---|
| All wins | Useful localization over uniform slots | Review after audit | A |
| Kill | Useful lift excluded | Review retirement | A |
| Neither | Imprecise | Hypothesized | A |
| Preflight fails | Infeasible at this size or cap | Hypothesized | D |

## Budget

- Max GPU-hours: 3, including smoke and development. This is a planning cap subject to throughput verification.
- Max wall-clock: 24 h.

## Pseudocode
```
freeze splits and locators; smoke and check power and cost
screen first draws; probe and independently confirm candidate drops
audit labels; bound hits; bootstrap paired clusters; write metrics
```
