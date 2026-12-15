# Start packet — E-0196 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0350
- Code change: new
- Depends on: none
- Retry because: none
- Actions: win → size a fresh policy trial against eight independent draws and the strongest branch rival; kill → drop the fixed margin locator and retain fresh draws as the policy baseline.
- Rival mechanism: Meaning settles during thinking or margins reflect surface choices. Either predicts little advantage over uniform statement slots. Thinking checkpoints and entropy-selected tokens distinguish these explanations where location is resolved.
- Threshold basis: The card projects about 40 points of lift over random slots. Require at least 30 points to justify implementing the policy trial, plus evidence that lift is positive.
- Size: 40 independent clusters, one eligible first draw each. Planning SD 0.50 gives MDE about 22 points by 2.80·SD/√40, before location uncertainty. On disjoint development clusters check eligible supply, throughput, paired SD and simulated power for the full win rule at 40 points of lift, including confirmation and unresolved labels. Stop before scaling if power is below 80% or the budget cannot cover the design.
- Inputs: `E-0177/results/audit_Y1_theorems.json`, `E-0177/code/`, `E-0187/code/`, `E-0170/code/`, `~/SJ/POSTECH/nlp_side_ro/side`, `/SSD/huggingface` (GPU host). Build and freeze the source and reference manifest using the matching and geometry builders. Gate on both pools resolving to original prompts, gold specifications and audited graders.
- Start from: E-0177 matching generation, E-0187 geometry units and E-0170 formal guard. Add raw-token prefix continuation and blinded scoring.
- One-item command: none (new runner).
- Expected fields: family, cluster, split, seed, token prefixes, logits, slots, continuation and finish records, truncation, grading evidence, guard and veto outcomes, input and output ledger.
```predictions
- {claim: C-0350, role: win, metric: lift_point_lower, group: margin, direction: above, threshold: 0.30, why: "The conservative point estimate warrants policy work.", p: 0.25}
- {claim: C-0350, role: win, metric: lift_ci_low, group: margin, direction: above, threshold: 0, why: "Paired evidence clears uniform slots.", p: 0.35}
- {claim: C-0350, role: kill, metric: lift_ci_high, group: margin, direction: below, threshold: 0.30, why: "Even optimistic evidence excludes the useful lift.", p: 0.35}
```
