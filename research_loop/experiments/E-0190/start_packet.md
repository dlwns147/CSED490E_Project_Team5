# Start packet — E-0190 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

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
```predictions
- {claim: C-0344, role: win, metric: min_matched_gain_l95, group: example, direction: above, threshold: 0.0, why: "The joint lower bound must show improvement over both rivals.", p: 0.15}
- {claim: C-0344, role: win, metric: min_matched_gain, group: example, direction: above, threshold: 0.02, why: "Both point gains must clear the provisional adoption margin.", p: 0.12}
- {claim: C-0344, role: kill, metric: min_matched_gain_u95, group: example, direction: below, threshold: 0.02, why: "A joint upper bound under the adoption margin against either rival rules out a worthwhile gain.", p: 0.40}
```
