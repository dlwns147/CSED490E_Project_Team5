# Start packet — E-0199 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0359
- Code change: new
- Depends on: none
- Actions: win → port the twin probe to about 40 hand-split Lean statements and design a shared-binding scaffold; kill → record that a 10-point shared-object shortfall is excluded for this language (clause independence stays unresolved) and end the binding line
- Retry because: the iteration-427 design was never queued; repairs are matched twins, standalone two-way clause grading, a failure bound, and a frozen scoring protocol
- Rival mechanism: predicate misreading or format failure raises errors equally in both twins (Δ≈0); binding predicts Δ>0
- Threshold basis: win margin 0.10 is the card's size. Assumed cluster-level SD of Δ is 0.14 (to be replaced by stage 0), so MDE = 2.80·0.14/√28 = 0.074 < 0.10. Stage 0 gates this.
- Size: stage 0 uses the 12 fit theorems and their twins (separate clusters). Stage 1 needs ≥28 eval clusters with a pair-eligible theorem (≥2 edge-taking premises), 32 whole and 32 per-clause draws per variant.
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/inputs/manifest.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/code/`
- Start from: E-0177 `code/gen_e0167.py` and `code/fp/process.py --no-lean`; new `twins.py`, `probe.py`, `analyze_t29.py`
- One-item command: `python code/twins.py <manifest.json> /tmp/x.jsonl --only P-C9-two_wd --draws 2`
- Expected fields: `tid, variant(shared|unshared), arm(whole|clause_j), draw_id, faithful, wellformed, finish, tokens`
```predictions
- {claim: C-0359, role: win, metric: delta_point, group: twins, direction: above, threshold: 0.10, why: "Shared-twin shortfall exceeds unshared by the card's size.", p: 0.30}
- {claim: C-0359, role: win, metric: delta_ci_low, group: twins, direction: above, threshold: 0.0, why: "Cluster-bootstrap lower bound excludes zero.", p: 0.30}
- {claim: C-0359, role: win, metric: delta_failure_bound_ci_low, group: twins, direction: above, threshold: 0.0, why: "Gap survives the worst-case relabelling of malformed and truncated draws.", p: 0.25}
- {claim: C-0359, role: win, metric: unshared_gap_abs, group: twins, direction: below, threshold: 0.05, why: "Zero-sharing calibration: the product fits the unshared twin.", p: 0.50}
- {claim: C-0359, role: win, metric: g_hat, group: twins, direction: below, threshold: 0.85, why: "Multiplier (shared w/product over unshared w/product) at most 0.85.", p: 0.30}
- {claim: C-0359, role: win, metric: logloss_gain_vs_product_ci_low, group: twins, direction: above, threshold: 0.0, why: "Held-out g model beats the pure product.", p: 0.30}
- {claim: C-0359, role: win, metric: logloss_gain_vs_const_ci_low, group: twins, direction: above, threshold: 0.0, why: "Beats the constant-rate model.", p: 0.35}
- {claim: C-0359, role: win, metric: logloss_gain_vs_length_ci_low, group: twins, direction: above, threshold: 0.0, why: "Beats the English-length logistic.", p: 0.30}
- {claim: C-0359, role: kill, metric: delta_ci_high, group: twins, direction: below, threshold: 0.10, why: "A 10-point shared-object shortfall is excluded.", p: 0.45}
```
