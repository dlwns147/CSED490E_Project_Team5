# Preregistration — OWNADJ-4: PI-adjudicated invalid count among the strict judge's 45 accepted own proofs (finite-bank certificate with sealed reserve)

- Type: diagnostic
- Target claims: C-0217 (strict judge precision on its own accepted proofs), C-0232 (Claude's blind flags on 9 of 21 accepted continued proofs); revival review of C-0110
- Code change: small
- Depends on: none
- Inputs:
  - `host/rloop/experiments/E-0114/results/bank.jsonl` (120 stored gpt-oss-120b high-effort attempts; the 73 with category COMPLETED carry the proof text)
  - `host/rloop/experiments/E-0114/results/judge.jsonl` (strict judge outputs for those 73; 45 accepted under the repaired parser)
  - `host/rloop/experiments/E-0114/results/manifest.json` (problem statements)
  - `host/rloop/experiments/E-0114/results/sanity_set.json` and `host/rloop/experiments/E-0114/results/sanity.json` (read only by the old `load()` in ownadj.py; the new `packet` path must not read them)
  - `host/rloop/experiments/E-0124/results/audit/audit_labels.json` (Claude's blind labels keyed by (pid, j); the 9 flags have arm high, stratum continued, valid 0, judge_strict 1)
  - `host/rloop/experiments/E-0124/code/pforce.py` (imported for the repaired `parse_judge`)
  - `host/rloop/experiments/E-0133/code/ownadj.py` (functions `join`, `exact_ub`, `jeffreys`, `clopper`, the `dump` blind-item writer)
- Start from: `host/rloop/experiments/E-0133/code/ownadj.py`. Copy to `code/ownadj4.py`. Keep `join` and `exact_ub`. Add a `packet` subcommand (selection below) and a `selftest` subcommand. Replace `score` with the branch logic below. Do not call `gate`.
- One-item command: `python3 host/rloop/experiments/<this E-id>/code/ownadj4.py selftest --out host/rloop/experiments/<this E-id>/results/selftest` (runs the join, text-hash, accepted-bank, packet-selection and decision-branch checks on the real stored rows plus synthetic label vectors). Also `python3 host/rloop/experiments/<this E-id>/code/ownadj4.py packet --dry --n 1 --out host/rloop/experiments/<this E-id>/results/one_item`.
- Expected fields: `packet/blind_items.json` rows with `item_id` (opaque), `problem`, `proof_text`; `packet/key.json` (chmod 000) mapping `item_id` to (pid, j), stratum (flagged or unflagged), draw position (1 to 10), judge verdict and score; `packet/labels_template.csv`; `results/selftest.json`.
- Question (one sentence): How many of the strict judge's 45 accepted completed gpt-oss-120b proofs does the PI confirm as invalid, starting from the 9 that Claude flagged mixed blind with 7 random unflagged ones, and what interval for the judge's precision on those 45 follows?

## Machine-readable predictions
```predictions
- claim: C-0217
  role: win
  metric: confirmed_invalid_total
  group: stage1
  direction: above
  threshold: 6.5
  why: "At least 7 PI-confirmed invalid proofs among the 45 certify strict-judge precision of at most 0.844, below the 0.93 predicted from corpus error rates."
- claim: C-0232
  role: kill
  metric: confirmed_valid_flagged
  group: stage1
  direction: above
  threshold: 4.5
  why: "If the PI affirmatively adjudicates at least 5 of Claude's 9 flagged proofs as valid, Claude's blind flags on its own generator's proofs are mostly false alarms; unresolved labels do not count toward this."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0217: strict-judge precision on the 45 accepted proofs is at most 0.844 | K = K1 + K2 ≥ 7 (K1 confirmed invalid among the 9 flags, K2 among the 7 random unflagged) | K ≤ 6 and the adequacy bound B ≤ 9, i.e. precision ≥ 0.80 at 90% |
| C-0232: Claude's 9 flags are mostly real | K1 ≥ 7 (P ≈ 0.74 at flag precision 0.8, 0.95 at 0.9) | at least 5 flags affirmatively adjudicated valid |

## Design
- Manipulated variable: none. This is a count over a fixed finite bank (45 judge-accepted completed proofs), so no sampling error enters K. The only uncertainty is labeller error and unresolved labels, so no power gate applies (C-0234).
- Packet and sealed reserve:
  - Flagged set F: the nine flagged proofs, confirmed by the join to be inside the 45. If the join finds fewer, the packet carries fewer, N_u is recomputed, and the report says so.
  - Unflagged stratum: the other 36 accepted proofs, put in a seeded random permutation (seed 20261204), drawn before any further label is looked at.
  - Stage 1 shows F plus the first 7 of the permutation (16 proofs), shuffled with opaque ids. No judge score, verdict, flag, arm or draw position is shown.
  - Stage 2 reserve: draws 8 to 10 of the same permutation, sealed in `key.json`. They are shown only if stage 1 ends unresolved and the PI agrees, which gives n_u = 10.
  - Later Claude labels on the unread proofs (EFFORT-0) never change which proofs are in the stratum or the sample.
- Label scheme, frozen and printed on the packet:
  - INVALID: a step essential to the conclusion is false, circular, or missing a justification a grader would deduct at least 2 of 7 points for.
  - BORDERLINE: only minor omissions (5 or 6 of 7 equivalent).
  - VALID.
  - CANNOT-DECIDE.
  - Unread items are tracked separately.
- Counting rules:
  - K counts only INVALID. It is the shortfall count. BORDERLINE, CANNOT-DECIDE and unread count as not confirmed invalid, which is conservative for the shortfall claim.
  - For adequacy, every flagged proof not confirmed VALID is counted as possibly invalid, and every unresolved or BORDERLINE sampled unflagged proof counts as invalid in x_u. This is conservative for adequacy.
- Strongest simple baseline: the corpus-based prediction of about 3 invalid among 45 (precision about 0.93) and the family-transfer prediction of about 6 invalid (precision 0.867, range 4.8 to 7.6) [OBS: C-0217 notes]. Both are transfer assumptions, not measurements on this bank.
- Model / data: stored proofs only. No GPU, no judge call, and Claude is not asked to label in this experiment.
- Seeds / independent items: 16 proofs in stage 1, up to 19 with the reserve. The certificate needs no power argument. Adequacy is reachable in stage 1 only if all nine flags are adjudicated VALID and 0 of 7 sampled unflagged are INVALID, which gives B = 9 and precision ≥ 0.80. Otherwise stage 2 is needed.
- Known-answer / sanity test (CPU, before the packet is sent; results logged to `results/selftest.json`):
  1. The id map is a bijection onto (pid, j), and each shown proof text hash equals the bank text hash.
  2. The repaired parser gives 45 accepted and 28 rejected among the 73 completed. The old parser gives 44, and this is reported.
  3. All 9 flags are inside the 45, and F and the draw are disjoint.
  4. `exact_ub(0, N, n)` equals the largest m with comb(N−m, n)/comb(N, n) ≥ 0.10, computed independently in closed form. Coverage of `exact_ub` on planted strata (N = 36, n = 7 and 10, m ∈ {0, 2, 5, 9}, 2,000 draws each) is at least 0.90.
  5. The real `score` function is run on synthetic label vectors and the branch is checked for each:
     - K = 7 → SHORTFALL.
     - K = 6 → not SHORTFALL.
     - All 9 flags VALID and 0 of 7 sampled unflagged INVALID → ADEQUATE exactly at the boundary (B = 9).
     - One flag CANNOT-DECIDE → UNRESOLVED (B = 10).
     - A BORDERLINE flag counts as not confirmed valid.
     - No labels → INFEASIBLE.
  6. The packet path is run end to end on stored input with no file outside the Inputs list read. The command and log are retained.

## Metrics
- Primary:
  - Counts of confirmed-invalid, confirmed-valid, borderline, cannot-decide and unread among the 9 flags and among the sampled unflagged proofs.
  - K and the upper bound 1 − K/45.
  - B and the lower bound 1 − B/45.
- Secondary:
  - Exact (Clopper–Pearson) 90% intervals for the flag confirmation share, descriptive only.
  - Problems in which flags cluster (no population claim).
  - PI-confirmed invalid share among flags, kept as a calibration for Claude's labels used in EFFORT-0.

## Decision rule (outcome → next action), branches exclusive, checked in order
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| 1. K ≥ 7 | Shortfall certified: precision ≤ 1 − K/45 ≤ 0.844, conditional on correct adjudication | C-0217 → supported (at gate); review C-0110 for revival | P: every judge-scored Part P accuracy is relabelled or bounded before any gain is credited |
| 2. K ≤ 6, all 9 flags adjudicated, B ≤ 9 | Adequacy: precision ≥ 0.80 at 90% on the 45 | C-0217's registered falsifier met → refuted (at gate) | P: judge-scored accuracies may be used with this interval |
| 3. K ≤ 6, adequacy bound not reached | Unresolved; list the cause (unread or CANNOT-DECIDE flags, BORDERLINE items, bound too wide at n_u = 7) | none (imprecise) | Stage 2 reserve (to n_u = 10) and PI re-adjudication of unresolved flags; keep the interval [1 − B/45, 1 − K/45] |
| 4. At least 5 flags affirmatively VALID | Claude's flags mostly false alarms | C-0232's falsifier met; its notes record that Claude's labels are unreliable on own proofs | Rank 1, 2 or 3 still applies to C-0217 |
| 5. No labels by the deadline (72 h after the packet is sent) | Human step not done: infeasible, not falsified | none | Every accuracy figure stays labelled "judge-scored, precision unverified, interval from the stored audit" |

## Budget
- Max GPU-hours: 0. CPU minutes for the join, packet, self-test and scoring.
- PI time: about 50 to 80 minutes for the 16 stage-1 proofs, plus about 15 minutes if stage 2 is needed.
- Max wall-clock: packet ready within 1 hour of the run starting; deadline 72 h for the PI.

## Pseudocode
```
join bank, judge(repaired parser), audit_labels on (pid, j); A45 = accepted
F = [p in A45 with audit valid==0 and arm=="high" and stratum=="continued"]   # expect 9
perm = rng(20261204).permutation(A45 - F); stage1 = perm[:7]; reserve = perm[7:10]
packet = shuffle(F + stage1); write blind_items.json + key.json (chmod 000, includes reserve) + labels_template.csv
selftest: bijection, hashes, 45/28 acceptance, F subset of A45, exact_ub vs closed form + coverage,
          synthetic label vectors through score() for every branch
on PI labels: K, V, borderline, undecidable, unread; K1/K2
shortfall = K >= 7                                  # checked first
B = n_flags_not_confirmed_valid + exact_ub(x_unflagged_invalid_or_unresolved, N_u, n_u)
adequate = (not shortfall) and all flags adjudicated and B <= 9
report [1 - B/45, 1 - K/45] and the branch
```
