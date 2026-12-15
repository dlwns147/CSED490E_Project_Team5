# Start packet — E-0207 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0349
- Code change: small
- Depends on: none
- Actions: win → re-grade every geometry rate built on E-0187's wrong labels and report artifact share; kill → close C-0349, tag the 18 non-vacuous cases by error type, return to Part P formal.
- Retry because: E-0194 was infeasible. Nine cases copied prompt-example names and got no mapping, and its conclusion query ran under the hypotheses, so it could not separate two true conclusions. Both are repaired below.
- Rival mechanism: The cases are real meaning errors (wrong lengths, angles or point roles). That predicts a certified witness on the unconditional conclusion query for at least 21 of 25 cases. The artifact claim predicts at least 5 cases with all queries unsat on both routes.
- Threshold basis: The panel is a deterministic census, so there is no sampling noise. Five of 25 (20%) is the smallest share that would force a re-grade of E-0187's labels. Kill is below 5 certified-or-unresolved, so a solver timeout alone cannot kill.
- Size: 25 fixed case IDs (final E-0187 per_candidate.jsonl, status proved) and 4 fixtures. Solver seeds are fixed, so there is no seed noise. Units per arm: 25
- Inputs: `E-0187/results/per_candidate.jsonl`, `E-0194/results/units.jsonl`, `E-0178/inputs/manifest.json`, `E-0178/inputs/audit.json`, `E-0187/code/prove_real.py`, `E-0178/code/geo_fragment.py`, `E-0194/code/audit_equiv.py`, `~/venvs/z3`
- Start from: `E-0194/code/audit_equiv.py`. Change the conclusion query to run without hypotheses and add the positional mapping and the fixtures.
- One-item command: `python -m rloop --root $PWD job --exp E-0204b --smoke --profile cpu --name audit_smoke -- ~/venvs/z3/bin/python experiments/E-0194/code/audit_equiv.py --units experiments/E-0194/results/units.jsonl --only G01-2e4a5b561e,FXE1,FXS1`
- Expected fields: `unit_id`, `mapping` (identity | positional), `q1`, `q2`, `q3u` (unconditional), `q3h` (under hypotheses), `route_A`, `route_B`, `status` (equivalent | separated | unresolved | modulo_hyp_only), `solver_s`
```predictions
- claim: C-0349
  role: win
  metric: n_equivalent_of_25
  group: audit
  direction: above
  threshold: 4.5
  why: "At least 5 of the 25 are certified equivalent to the reference, so grader artifacts explain a sizeable share."
  p: 0.12
- claim: C-0349
  role: win
  metric: n_fixture_pass_of_4
  group: audit
  direction: above
  threshold: 3.5
  why: "All four known-answer fixtures give the planted status; otherwise the run is infeasible."
  p: 0.85
- claim: C-0349
  role: kill
  metric: n_equivalent_plus_unresolved_of_25
  group: audit
  direction: below
  threshold: 4.5
  why: "Fewer than 5 cases are equivalent or unresolved, so artifacts cannot account for 5 cases."
  p: 0.55
```

## Code the prereg names (outline)

- `experiments/E-0194/code/audit_equiv.py` (177 lines)
  26: def trees(ref, cand, A):
  37: def _child(conn, ref_dsl, cand_dsl, q, route, timeout_ms):
  81: def run(ref_dsl, cand_dsl, q, route, timeout_s):
  97: def certify(ref, cand, q, model):
  115: def audit(u, ref_dsl, names, timeout):
  152: def main():

## Jobs so far

- `20261205-143657_d3d86e_one_item` rc=1 5s gpu_h=0.00139 executor=ssh log=`results/jobs/20261205-143657_d3d86e_one_item.log`
  ```
  RLOOP_START_EPOCH 1796449119
  RLOOP_PROVENANCE host=f4f08a1bfc91 cuda_visible=7 gpus=0, NVIDIA RTX PRO 6000 Blackwell Server Edition;1, NVIDIA RTX PRO 6000 Blackwell Server Edition;2, NVIDIA RTX PRO 6000 Blackwell Server Edition;3, NVIDIA RTX PRO 6000 Blackwell Server Edition;4, NVIDIA RTX PRO 6000 Blackwell Server Edition;5, NVIDIA RTX PRO 6000 Blackwell Server Edition;6, NVIDIA RTX PRO 6000 Blackwell Server Edition;7, NVIDIA RTX PRO 6000 Blackwell Server Edition
  bash: line 1: cd: ~/SJ/POSTECH/nlp/host/rloop: No such file or directory
  RLOOP_END_EPOCH 1796449119 rc=1
  ```
