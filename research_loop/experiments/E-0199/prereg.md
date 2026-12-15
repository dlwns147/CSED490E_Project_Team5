# Preregistration — Matched twin theorems: does sharing an edge set add a translation penalty?

**In plain words.** Each bipartite-matching theorem gets an unshared twin that gives each premise its own edge set. Qwen3-4B translates the whole statement and every clause alone, under the same gold declarations and grader. If whole-statement faithfulness falls short of the clause product more on the shared twin than on the unshared twin, shared objects carry a binding penalty.

- Type: discriminative
- Target claims: C-0359
- Code change: new
- Depends on: none
- Actions: win → port the twin probe to about 40 hand-split Lean statements and design a shared-binding scaffold; kill → record that a 10-point shared-object shortfall is excluded for this language (clause independence stays unresolved) and end the binding line
- Retry because: the iteration-427 design was never queued; repairs are matched twins, standalone two-way clause grading, a failure bound, and a frozen scoring protocol
- Rival mechanism: predicate misreading or format failure raises errors equally in both twins (Δ≈0); binding predicts Δ>0
- Threshold basis: win margin 0.10 is the card's size. Assumed cluster-level SD of Δ is 0.14 (to be replaced by stage 0), so MDE = 2.80·0.14/√28 = 0.074 < 0.10. Stage 0 gates this.
- Size: stage 0 uses the 12 fit theorems and their twins (separate clusters). Stage 1 needs ≥28 eval clusters with a pair-eligible theorem (≥2 edge-taking premises), 32 whole and 32 per-clause draws per variant.
- Units per arm: 28
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0169/inputs/manifest.json`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/code/`
- Start from: E-0177 `code/gen_e0167.py` and `code/fp/process.py --no-lean`; new `twins.py`, `probe.py`, `analyze_t29.py`
- One-item command: `python code/twins.py <manifest.json> /tmp/x.jsonl --only P-C9-two_wd --draws 2`
- Expected fields: `tid, variant(shared|unshared), arm(whole|clause_j), draw_id, faithful, wellformed, finish, tokens`
- Question: Is the product-minus-whole shortfall larger on shared twins than on unshared twins?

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

## Design
- **Twins.** Frozen before any draw. Each eval theorem with ≥2 edge-taking premises gets an unshared twin by renaming E per premise. Pairs match on predicates and clause count. Declaration count is a covariate.
- **Arms.** Whole and clause prompts give the same gold symbols and use E-0177 decoding (thinking, T=0.6, 8192 cap). A clause output may be several assumptions.
- **Grading.** Whole draw: equivalent to the reference. Clause: equivalent in both directions to the reference clause alone under the common declarations.
- **Retries.** Malformed or truncated draws count as failures. Only a transport failure with no completion is retried, with the same draw ID, and every attempt is charged.
- **Gap.** D = Π f_j − w per twin; Δ = mean over pairs of D_shared − D_unshared. Cluster bootstrap of 10,000 resamples.
- **Folds.** 5 folds by premise-set cluster (hash mod 5), frozen. Fit g and both rivals by Bernoulli likelihood on training folds. Score held-out whole draws, with probabilities clipped to [0.001, 0.999].
- **Stage 0 gate.** Run the 12 fit theorems. Proceed only if the projected MDE is ≤0.10 and ≥28 eval clusters are pair-eligible. Otherwise the run is infeasible, not falsified.
- **Sanity.** (a) Reference clauses grade faithful. (b) A planted `matching(M,M)` alone grades unfaithful. (c) `matching(M,M)` with `M⊆E` grades equivalent. (d) 20,000 simulated pairs with planted Δ=0.10 recover it within ±0.03.

## Decision rule
| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| Every win row met | Binding penalty | supported after audit | Lean port |
| Kill row met | 10-point shortfall excluded | refuted at that size | close line |
| Neither | Imprecise | none | stop |
| Gate or smoke fails | Infeasible | none | repair once |

## Budget
- Max GPU-hours: 6 (expected about 3).
- Max wall-clock: 1 day.
