# Preregistration — Countermodel veto screening pilot (C-0355)

**In plain words.** On stored draws of Lean translations of 111 graph theorems, drop each draw that one frozen 5-CPU-second search refutes with a validated finite counterexample, then take the plurality class. This is extension (i), an external checker, and uses no labels or model judge at selection time. We test whether this beats plain eight-draw plurality by at least 5 points. A win only licenses fresh-theorem confirmation. Voting-versus-first-survivor and early-stopping outputs are saved without decision roles.

- Type: poc
- Target claims: C-0355
- Code change: new
- Depends on: none
- Actions: win → confirm on fresh theorems and a larger finite universe, and open the gated stopping and voting decisions from the saved replay; kill → drop veto filtering and test survivors that are true but unfaithful.
- Retry because: E-0186 ended in an environment failure with no verdict. The new driver enforces one end-to-end deadline, freezes submitted keys before grades, and registers a reachability gate.
- Rival mechanism: wrong winners are true-but-unfaithful survivors, so the veto changes only wrong-to-wrong picks and the gain is about 0. C-0355 predicts gains on theorems where a refutable wrong class outvoted the faithful one.
- Threshold basis: planning s_D about 0.15, so MDE ≈ 2.80·0.15/√111 ≈ 0.04 (estimate; the gate recomputes it from frozen picks), against an expected 0.08 (C-0339). A lower bound at 0.05 would need a point near 0.09, so the win is point ≥ 0.05 plus lower bound > 0. Kill is an upper bound below 0.05, the claim's own gain.
- Size: 111 eval theorems in 31 premise-set clusters, 200 random 8-draw subsets each, kept within the cluster. Gate: simulate the analysis bootstrap with the actual cluster weights and d_t = ±c_t. Reachability at δ = 0.08 (win) and δ = 0 (kill) is computed before grades are joined. If the kill is unreachable, it is reported and a non-win is HOLD.
- Units per arm: 111
- Inputs: ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/processed_stage1.json; ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/answer_time_classes.json; ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/per_theorem.json; ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/inputs/manifest.json; ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0186/code/ (rate_run.py, witness_search.py, indep_eval.py, gates.py, fp/dsl.py)
- Start from: E-0186 `code/rate_run.py` (run_gen, indep_valid) and `gates.py`. New driver `veto_replay.py` with `apply_veto`.
- One-item command: `python veto_replay.py --tid P-C14-proj_r --cap 5 --subsets 20 --out one_item_veto.json`
- Expected fields: per candidate: seed (crc32 of "E0355|tid|key"), found, cpu_s, witness, valid_dsl, valid_indep, timeout. Per theorem: picks (plain, veto, first-survivor, early-stop), concrete submitted key, charged tokens, c_t.
- Question: Does a label-blind validated veto raise exact-statement faithful selection at eight draws by at least 5 points over plain voting at equal model tokens?

```predictions
- {claim: C-0355, role: win, metric: faithful_rate_diff, group: veto8, vs: plain8, direction: above, threshold: 0.05, why: "pilot point gain of at least 5 points", p: 0.6}
- {claim: C-0355, role: win, metric: diff_ci_low, group: veto8_vs_plain8, direction: above, threshold: 0.0, why: "cluster-bootstrap lower bound above 0", p: 0.5}
- {claim: C-0355, role: kill, metric: diff_ci_high, group: veto8_vs_plain8, direction: below, threshold: 0.05, why: "gain of 5 points ruled out", p: 0.1}
- {claim: C-0364, metric: faithful_rate_diff, group: veto8, vs: first_survivor8, direction: above, threshold: 0.05, why: "shown only: voting after veto versus first survivor", p: 0.25}
- {claim: C-0356, metric: token_saving, group: veto_early_stop, vs: veto8, direction: above, threshold: 0.25, why: "shown only: stopping savings, no decision role", p: 0.55}
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0355 veto raises faithful selection | veto8 − plain8 ≥ +0.05, gains on theorems where a refutable wrong class won plain voting | upper bound < 0.05, changed picks wrong-to-wrong |

## Design
- Manipulated: arm. Plain plurality at 8 draws (and 32 as reference), vetoed plurality at 8, first survivor at 8, early-stop and fixed-k vetoed arms are saved with no roles.
- Controlled: the same ordered draws and subsets for all arms; the submitted statement is the exact Lean statement of the earliest draw in the winning class; one witness per distinct candidate, no retries; timeout or invalid witness keeps the candidate.
- Baseline: plain 8-draw plurality at identical tokens.
- Smoke (hard stop): through `apply_veto`, the true fixture must be kept, the refutable fixture vetoed with both validations inside 5 s, and a forced validation timeout kept. `gates.py` evaluator agreement and fit references must also pass (0 of 111 reference statements get a witness).
- Order: witnesses → picks frozen and hashed → gate → grades joined. Both statements of every distinct changed pair are graded blind to arm. Unresolved grades are bounded both ways: win rows use the worst case, kill rows the best case.

## Decision rule
| Outcome | Interpretation | Status | Next |
|---|---|---|---|
| Smoke or gate fails | infeasible or imprecise | none | D: repair |
| Both win rows met | pilot gain | C-0355 stays hypothesized | confirm on fresh theorems |
| Kill row met | gain ruled out | C-0355 refuted | survivors-true-but-unfaithful |
| Otherwise | small or imprecise | HOLD | report interval |

## Budget
- Max GPU-hours: 0. About 3 CPU-hours (witnesses about 0.5, replay under 0.5, Lean audit about 2).

## Pseudocode
```
w[c] = apply_veto(c, seed, cap=5) per distinct candidate  # search + both validators in one timer
for tid, r in 1..200: perm = shuffle(draws); sub = perm[:8]; picks[arm] from survivors
freeze + hash picks; gate(c_t, actual cluster weights); join grades; cluster bootstrap
```
