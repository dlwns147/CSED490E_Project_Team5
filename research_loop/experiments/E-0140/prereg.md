# Preregistration — OWNADJ-5: scoring redesign for the PI adjudication of the strict judge's 45 accepted own proofs (reuses the unchanged E-0137 blind packet)

- Type: diagnostic
- Target claims: C-0217 (strict judge precision on its own accepted proofs), C-0232 (Claude's blind flags on 9 of 21 accepted continued proofs), C-0241 (sample-size table for the refutation certificate); revival review of C-0110
- Code change: small
- Size: independent units are 45 accepted proofs from 30 problems, in a finite bank. K is a count, so it has no sampling error. The only noise is PI labelling error and unreadable items. Stage 1 reads 16 proofs (9 flagged, 7 unflagged). Refutation reads 3 to 26 more unflagged proofs, with the number fixed by the flags confirmed valid. Support threshold: K_lo ≥ 7 of 45. Refutation threshold: certified bound B ≤ 6. Expected noise: with Claude-flag precision 0.8, P(K₁ ≥ 7) ≈ 0.74, and with 0.9 it is ≈ 0.95. No MDE applies. Results are limited to this bank and do not extend to the held-out pool.
- Depends on: none
- Inputs:
  - `host/rloop/experiments/E-0137/results/packet/blind_items.json`, `items_readable.md`, `label_scheme.txt`, `labels_template.csv`, `key_location.txt` (the unchanged stage-1 packet; checksummed afresh by this run, see sanity test 1)
  - `host/rloop/experiments/E-0137/results/selftest.json` (archived stage-1 self-test: bijection, text-hash and stratum checks; it holds no packet SHA-256)
  - `~/SJ/POSTECH/nlp_data/rloop_raw/E-0137/key.json` (blinding key, mode 600; opened only by `score`, after `labels.csv` is saved)
  - `host/rloop/experiments/E-0114/results/bank.jsonl`, `judge.jsonl`, `manifest.json` (73 completed proofs, repaired-parser acceptance 45, problem statements)
  - `host/rloop/experiments/E-0124/results/audit/audit_labels.json` (Claude's blind labels keyed by (pid, j))
  - `host/rloop/experiments/E-0124/code/pforce.py` (imported read-only for `parse_judge`)
  - `host/rloop/experiments/E-0137/code/ownadj4.py` (code to copy)
- Start from: `host/rloop/experiments/E-0137/code/ownadj4.py`. Copy to `code/ownadj5.py`. Keep `join`, `exact_ub` and the packet-selection code (permutation seed 20261204). Replace `score_labels` with the branch logic below. Add `mark-sent`, `packet2` (stage-2 blind items) and `selftest`. Remove the −1000 sentinel. Fix the unread counter (CANNOT-DECIDE is subtracted twice) and the `no_leak` check (it ends in `or True`).
- One-item command: `python3 host/rloop/experiments/<this E-id>/code/ownadj5.py selftest --out host/rloop/experiments/<this E-id>/results/selftest`
- Expected fields: `results/selftest.json` with `n_accepted` (45), `n_rejected` (28), `flags_in_A45` (9), `packet_reconstruction_equal` (key-free), `nfinal_table` (v mapped to n, computed by the independent closed form and by `exact_ub`), `branch_checks` (each synthetic case passes), `no_leak` (a real assertion), `type1_sim` and `power_sim`. `results/packet_manifest.json` (SHA-256 of each packet file, recorded at run time). `results/score.json` with `branch` (PENDING | INFEASIBLE | SHORTFALL | LABEL-DEPENDENT | STAGE2-DUE | ADEQUATE | UNRESOLVED-BOUND), counts of VALID, INVALID, BORDERLINE, CANNOT-DECIDE and unread, K_lo, K_hi, v, and a separate `c0232` entry (flags VALID, flags INVALID). Fields `n_final`, `B` and `precision_interval` are null unless the branch assigns them.
- Question (one sentence): How many of the strict judge's 45 accepted completed gpt-oss-120b proofs does the PI confirm as invalid, and, if fewer than 7, can a single-look 90% certificate show that at most 6 are invalid?

## Machine-readable predictions
This is a diagnostic with two separate claims, so no row carries `role: win` or `role: kill` (a mixed global verdict would hide a result that supports one claim while contradicting the other). Rows are emitted into `results/metrics.json` only when the branch is not PENDING or INFEASIBLE. Unavailable values are null, so the engine shows them as "not measured" and issues no verdict.
```predictions
- claim: C-0217
  metric: confirmed_invalid_total
  group: stage1
  direction: above
  threshold: 6.5
  why: "At least 7 PI-confirmed INVALID proofs among the 45 certify strict-judge precision of at most 0.844, below the 0.93 predicted from corpus error rates."
- claim: C-0232
  metric: confirmed_valid_flagged
  group: stage1
  direction: above
  threshold: 4.5
  why: "If the PI affirmatively labels at least 5 of Claude's 9 flagged proofs VALID, the flags on Claude's own generator's proofs are mostly false alarms; unread, borderline and cannot-decide flags do not count. This is reported on its own and does not decide C-0217."
- claim: C-0217
  metric: adequacy_bound_B
  group: final
  direction: below
  threshold: 6.5
  why: "Shown only when the fixed-sample stage two is complete: a certified 90% upper bound of at most 6 invalid among the 45 accepted proofs (precision at least 0.867) is the registered refutation of the shortfall claim, for this finite bank only."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0217: strict-judge precision on the 45 accepted proofs is at most 0.844 | K_lo ≥ 7 (about 6 expected under family transfer; about 3 under corpus rates) | K_hi ≤ 6 and, after the sample fixed by v, B ≤ 6 |
| C-0232: Claude's 9 flags are mostly real | K₁ ≥ 7 (P ≈ 0.74 at flag precision 0.8, 0.95 at 0.9) | at least 5 flags labelled VALID |

## Design
- Manipulated variable: none. This is a count over a finite bank of 45 judge-accepted completed proofs.
- Controlled variables:
  - The packet is unchanged. The label scheme is frozen: INVALID, BORDERLINE, VALID, CANNOT-DECIDE, with an empty label meaning unread.
  - The permutation of the 36 unflagged accepted proofs uses seed 20261204. Draws 1 to 7 are in stage 1, and stage 2 continues the same permutation.
  - Nothing Claude labels later (the effort census) changes which proofs are sampled.
- Strongest simple baseline: the corpus prediction (about 3 invalid, precision about 0.93) and the family-transfer prediction (about 6 invalid, precision 0.867, range 4.8 to 7.6). Both are transfer assumptions, not measurements on this bank.
- Model: K_true is fixed. Stage-1 reads are a without-replacement sample of the 36 unflagged proofs. Given D invalid unflagged proofs, P(no invalid in n reads) = ∏ᵢ₌₀^{D−1} (36−n−i)/(36−i). The one-sided 90% upper bound U(n, x) is the largest D with P(at most x found | D) ≥ 0.10.
- Counting rules:
  - K_lo counts INVALID labels over the flagged proofs and all unflagged proofs read. K_hi adds BORDERLINE.
  - v is the number of flags labelled VALID. A flag that is BORDERLINE, CANNOT-DECIDE or unread counts as possibly invalid in B.
  - Among sampled unflagged proofs, x counts INVALID, BORDERLINE, CANNOT-DECIDE and unread.
  - B = (9 − v) + U(n_final, x).
- Fixed final sample (single look). n_final is set by v alone, for x = 0:

  | v (flags VALID) | 9 | 8 | 7 | 6 | 5 | 4 | 3 | ≤ 2 |
  |---|---|---|---|---|---|---|---|---|
  | n_final (unflagged reads in total) | 10 | 11 | 13 | 16 | 19 | 25 | 33 | refutation impossible |
  | Extra reads after stage 1 | 3 | 4 | 6 | 9 | 12 | 18 | 26 | none |

  Stage 2 is offered only if stage 1 is complete, K_hi ≤ 6, and all 7 stage-1 unflagged reads are VALID. For v ≤ 5 (12 or more extra reads) the PI may decline, which yields UNRESOLVED-BOUND with the interval reported. The self-test must reproduce the table by two independent methods.
- Known-answer / sanity test (CPU, before the PI is asked; logged in `results/selftest.json`):
  1. Packet integrity: write `results/packet_manifest.json` with the SHA-256 of each packet file, labelled as recorded now (the stage-1 run stored none). Rebuild the expected 16 proof-text hashes (9 flags plus permutation draws 1 to 7) from `bank.jsonl`, `judge.jsonl`, `audit_labels.json` and seed 20261204. Compare them with `blind_items.json` as a set, without opening the key and without rewriting the packet. Also check that `blind_items.json` carries only item_id, problem and proof_text.
  2. The repaired parser gives 45 accepted and 28 rejected among the 73 completed proofs, and the old parser gives 44 (reported).
  3. All 9 flags are inside the 45, and the flags and the draws are disjoint.
  4. The n_final table is reproduced by the closed form and by `exact_ub`, for n and n−1 at every boundary.
  5. Planted-truth simulation (2,000 draws per case, a perfect labeller): with 7 invalid proofs planted in the 45, spread over flags and unflagged proofs, the false-refutation rate (branch ADEQUATE) is at most 0.10 plus Monte-Carlo error. With 2 planted invalid proofs, all flagged, the procedure reaches ADEQUATE in at least 90% of draws.
  6. The real `score` function on synthetic label vectors gives the right branch for each of these:
     - K_lo = 7 → SHORTFALL.
     - 5 flags VALID, 4 flags INVALID and 3 unflagged INVALID (K_lo = 7) → SHORTFALL for C-0217 and, separately, the flag-failure output for C-0232.
     - K_lo = 6 and K_hi = 7 → LABEL-DEPENDENT.
     - 9 flags VALID and 0 of 10 unflagged INVALID → ADEQUATE (B = 6).
     - 9 flags VALID and 0 of 9 unflagged INVALID → not ADEQUATE.
     - One flag CANNOT-DECIDE → UNRESOLVED-BOUND.
     - Stage 2 activated but incomplete → STAGE2-DUE, with B null.
     - Partial labels with the reserve activated → every activated item counted, with unread treated as not valid, and B null.
     - No labels before the deadline → PENDING, and after the deadline → INFEASIBLE.
  7. `no_leak` is a real assertion that no pid, key field or judge field appears in any blind row.
  8. The packet path runs end to end on stored input, reading no file outside the Inputs list. The command and log are retained.
  9. Key reconciliation (item_id → (pid, j, stratum) bijection, and the key's draw positions 1 to 10 against the recomputed permutation) runs only inside `score`, after `labels.csv` is saved.
- Reporting rules: no figure or `poc.md` row is drawn from a missing endpoint. `mark-sent` writes the packet-delivery timestamp. INFEASIBLE is issued only after 72 hours from that timestamp.

## Metrics
- Primary: counts of INVALID, VALID, BORDERLINE, CANNOT-DECIDE and unread among the 9 flags and among the unflagged reads; K_lo, K_hi, v; and, when assigned, n_final, B and the interval [1 − B/45, 1 − K_lo/45] for precision.
- Secondary: the Clopper–Pearson 90% interval for the flag-confirmation share (descriptive); the problems in which flagged proofs cluster (no population claim); the PI's labelled-invalid share among flags, kept as a calibration of Claude's labels for the effort census.

## Decision rule (outcome → next action), branches checked in order
C-0217 and C-0232 are decided separately, so row 6 applies alongside any other row.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| 1. K_lo ≥ 7 | Shortfall: judge precision ≤ 0.844 on these 45, conditional on correct adjudication | C-0217 → supported (at gate); review C-0110 for revival | P: every judge-scored Part P accuracy is relabelled or bounded before any gain is credited |
| 2. K_lo ≤ 6 < K_hi | Result depends on borderline strictness | none | a second reader labels only the borderline items; no new sampling |
| 3. K_hi ≤ 6, stage 1 complete, all 7 unflagged reads VALID, v ≥ 3, and stage two activated but not complete | Refutation needs the remaining n_final − 7 reads (STAGE2-DUE) | none | build the stage-2 packet from the same permutation |
| 4. Stage 2 complete and B ≤ 6 (ADEQUATE) | Precision ≥ 0.867 at 90% on the frozen 45-proof accepted bank, conditional on adjudication validity. False rejects, arm-specific bias and the held-out pool are not covered. | C-0217 → refuted for this bank only (at gate) | P: judge-scored method accuracies keep the label "judge-scored, precision unverified"; crediting any contrast needs its own arm-relevant offline validity evidence, including rejected proofs (the effort census, E-0138 / C-0239) |
| 5. K_hi ≤ 6 with a non-valid unflagged read, v ≤ 2, any flag CANNOT-DECIDE or unread, B > 6 after n_final reads, or the PI declines stage 2 | Unresolved (imprecise); name the cause | none | keep the interval; re-adjudicate unresolved flags if that is the cause |
| 6. At least 5 flags VALID (reported on its own, alongside any row above) | Claude's flags on its own generator's proofs are mostly false alarms | C-0232's falsifier met; Claude's labels on its own proofs are recorded as unreliable | row 1 to 5 still decides C-0217 |
| 7. Labels incomplete before the deadline | PENDING; INFEASIBLE after 72 h (infeasible, not falsified) | none | every accuracy stays labelled "judge-scored, precision unverified" |

## Budget
- Max GPU-hours: 0 (CPU minutes for the self-test, stage-2 packet and scoring).
- PI time: about 50 to 80 minutes for the 16 stage-1 proofs, plus about 5 minutes per extra proof if stage 2 is requested.
- Max wall-clock: self-test and tooling within 1 hour; the PI deadline is 72 hours from `mark-sent`.

## Pseudocode
```
selftest (all checks above) -> results/selftest.json, results/packet_manifest.json
mark-sent -> results/sent.json (UTC timestamp)
on PI labels.csv: (open key only now) reconcile key; map item_id -> (pid, j, stratum); counts; K_lo, K_hi, v
c0232 = {flags_valid: v, flags_invalid, flag_failure: v >= 5}      # always reported, never mixed into C-0217
if no labels: branch = PENDING, or INFEASIBLE if now > sent + 72h; metrics.json omits keys; stop
if K_lo >= 7: SHORTFALL                       # n_final, B, interval = null
elif K_hi >= 7: LABEL-DEPENDENT               # n_final, B, interval = null
else:
  if stage 1 incomplete: PENDING
  elif v <= 2 or any flag CANNOT-DECIDE/unread or any stage-1 unflagged read is not VALID: UNRESOLVED-BOUND
  elif stage 2 not complete to n_final(v): STAGE2-DUE            # B = null
  else: x = non-VALID among n_final unflagged reads; B = (9 - v) + exact_ub(x, 36, n_final)
        ADEQUATE if B <= 6 else UNRESOLVED-BOUND                 # B and interval assigned here
report counts, the branch, c0232, and B / interval only where assigned (otherwise null)
```
