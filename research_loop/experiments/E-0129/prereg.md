# Preregistration — EVALFULL: lossless regrade, two-sided pair census, endpoint recomputation and gold-free printed-candidate scan on the E-0107 Euler bank

- Type: diagnostic and repair (pilot tier; CPU only; descriptive; no automatic claim-status change; any status proposal comes from the audited analysis stage)
- Part: A (answering), standard no-check setting; evaluation validity only. No method is run and nothing is charged to a policy.
- Target claims: C-0094 (grader or gold errors in Euler discordant pairs); C-0212 (plus-signed exponent grader bug); C-0174 (correct value printed but lost before submission). It informs C-0100 (Part A frontier) through the validity of the contrasts that use E-0107 labels (E-0115 and E-0123).
- Code change: small (one new CPU script reusing the E-0115 grader wrapper and its exponent path, the E-0117 event join and number tokenizer, and the E-0123 pair construction).
- Depends on: none
- Inputs (the executor confirms each by directory listing first; these existed when this was written unless marked):
  - `host/rloop/experiments/E-0107/results/bank_attempts.jsonl` (510 attempts: 170 problems × seeds 151–153), `bank_events.jsonl` (per-call events used for the delivered tool output), `detok.jsonl` (token text rebuilt from token ids), `grader_audit_adjudication.json` and `gold_provenance.json` (the earlier 30-pair adjudication and the 170/170 gold-key check)
  - `host/rloop/experiments/E-0122/results/rows.jsonl` and `code/e0122_anyscan.py`, `code/e0122_post.py` (the earlier integer-only scan, used as the comparison)
  - `host/rloop/experiments/E-0123/results/rows.jsonl` and `code/e0123_modes.py` (per-attempt stage, pair construction and the endpoint code to recompute)
  - `host/rloop/experiments/E-0115/code/e0115_restartk.py` (functions `grader` and `final_of`; the `E0115_GRADEFIX` path for `e+NN`)
  - `host/rloop/experiments/E-0117/code/e0117_printfb.py` (event join, 4,000-character delivery boundary, number tokenizer)
  - `poc/run_compute.py` (the module `grader()` imports); the Euler answer keys `nlp_data/compute/euler_dev.json` and `euler_test.json` (NOT checked by me; the executor confirms their paths first)
  - `results/x44/euler*` and `eulert*` stored Euler files (23 files hold 28 exponent-form rows; read-only; secondary)
- Start from: `E-0115/code/e0115_restartk.py` (grader wrapper with the exponent fix) plus `E-0122/code/e0122_anyscan.py` (scan) plus `E-0123/code/e0123_modes.py` (pairs and endpoints). Change: add the lossless exponent comparator, the gold-free candidate grammar with the unresolved class, the two-sided census and the endpoint recomputation.
- One-item command (the executor instantiates `$EXP` as the engine-assigned experiment directory, keeps the transcript, and confirms the printed fields before the census): `python $EXP/code/evalfull.py host/rloop/experiments/E-0107/results $EXP/results/onecheck onecheck` (problem pe776, which has the known `e+33` label split)
- Expected fields: per attempt `key`, `pid`, `label_recorded`, `label_lossless`, `changed`, `gold_format` (integer | decimal | scientific), `candidates` (gold-free parsed numbers), `H` (1 if wrong under corrected labels and a candidate is grader-equal to gold), `unresolved_reason` (none | unparsable | delivery_missing_or_truncated | precision_undeterminable), `first_hit_cell`; per pair `pair_id`, `set` (submitted | landmark), `member_error_class` for both members (none | grader | gold | specification | unresolved)
- Question (one sentence): Among the 510 stored E-0107 Euler attempts, which recorded labels are wrong, how much do the frozen E-0123 endpoints move when labels are corrected, and how often does a wrong attempt print a gold-equal number that a gold-free extraction would see?

## Machine-readable predictions
These rows only let the engine check outcomes. They are descriptive. No claim status changes from this run, and any change is proposed by the analysis stage.
```predictions
- claim: C-0212
  role: win
  metric: flips_to_correct
  group: E0107_lossless_regrade
  direction: above
  threshold: 0.5
  why: "at least one recorded label (pe776 seed 151) flips to correct under lossless exponent normalisation"
- claim: C-0212
  role: kill
  metric: flips_to_correct
  group: E0107_lossless_regrade
  direction: below
  threshold: 0.5
  why: "if no label flips, the seed-151 wrong label has another cause and the plus-sign explanation is wrong"
- claim: C-0094
  role: win
  metric: endpoints_changing_registered_interpretation
  group: E0123_recomputed
  direction: above
  threshold: 0.5
  why: "if at least one frozen E-0123 endpoint changes its registered interpretation under corrected labels, label errors matter for the pair signal in this bank"
- claim: C-0094
  role: kill
  metric: endpoints_changing_registered_interpretation
  group: E0123_recomputed
  direction: below
  threshold: 0.5
  why: "if no endpoint changes interpretation after correcting every verified error, label errors do not change the E-0123 reading for this bank"
- claim: C-0174
  role: kill
  metric: h_bank_upper
  group: gold_free_scan
  direction: below
  threshold: 0.02
  why: "a finite-bank upper end (unresolved counted as hits) below 0.02 excludes the exploratory 2% rescue level on this bank only"
- claim: C-0174
  role: win
  metric: h_bank_lower
  group: gold_free_scan
  direction: above
  threshold: 0.05
  why: "a resolved lower end above the claim's exploratory 0.05 target would show material printed-correct headroom on this bank"
```

## Hypotheses under test & predictions
| Question (claim id) | Predicted outcome if the explanation holds | Predicted outcome if it fails |
|---|---|---|
| C-0212: plus-signed exponents are a grader false negative | the lossless regrade flips pe776 seed 151 to correct and flips no correct label to wrong | no flip, or a correct label flips to wrong, so the comparator is unsound or another cause exists |
| C-0094: label errors matter for the pair signal | corrected labels move at least one frozen endpoint across its registered interpretation | corrected endpoints keep every registered interpretation; I expect 1 to 2 flips and no change [SPEC] |
| C-0174: a correct value is printed and lost | at least one resolved wrong attempt prints a gold-equal candidate that survives regrading | no resolved hit (the one known hit is expected to be the pe776 seed-151 label artifact) |

## Design
- **Manipulated variable.** The grader and scanner version only. Stage 1 changes the grader (recorded versus lossless exponent normalisation). Stage 3 changes the scanner (E-0122 integer-only versus gold-free grammar). No generation.
- **Controlled variables.** The 510 stored attempts, problems, seeds 151–153, the 4,000-character delivery boundary and the answer keys (170/170 verified earlier).
- **Strongest simple baseline.** The recorded labels, the E-0123 endpoints and the E-0122 integer scan, reported side by side.
- **Stage 1: lossless exponent test (C-0212).**
  - Only these rewrites are allowed: `e+NN` → `eNN`, and `E` accepted for `e`.
  - The specification-defined tolerance is unchanged. There is no rounding in either direction and no gold-dependent precision.
  - Also list the pe964 seed-152 `0.0000000000e+00` case with the gold string, and regrade the 28 exponent-form rows in the older stored Euler files with the same comparator. The cross-bank result is secondary.
- **Stage 2: two-sided census and endpoint recomputation (C-0094).**
  - Audit both members of every original discordant pair (36 submitted pairs, 62 landmark pairs). A recorded-correct member can also be wrong.
  - For each member, Claude records the submitted answer, the gold string, the problem's stated answer format and the regrade result, and assigns one class: none | grader | gold | specification | unresolved. Codex reviews and does not label.
  - Correct every verified label error whatever the count.
  - Rebuild pair sets from the full regraded bank. Recompute every frozen E-0123 endpoint with its original weighting (pairs averaged within a problem, then across problems with at least one pair), eligibility, tie rule (0.5) and 10,000-resample problem-clustered bootstrap.
  - The endpoints are r_stage (fewer reminders; differing pairs only), r_calls, r_conf_term and r_conf_prefix, on all their sets.
  - Report Δr = r_corrected − r_recorded for each, and whether the registered interpretation changes (win row, kill row, or neither). The touched-pair share is reported descriptively only.
  - Distinguish counts: one corrected attempt versus pair memberships changed. E-0123 already reported 1 corrected attempt and 2 changed pair memberships in each set.
- **Stage 3: gold-free printed-candidate scan (C-0174).**
  - Candidate grammar (frozen before any wrong attempt is read): integers; decimals; scientific notation with `e`, `E`, `e+NN`, `e-NN`; thousands separators removed. Candidates are extracted from the delivered tool output up to the 4,000-character boundary without any gold information.
  - A candidate is a hit when the project grader, with its existing tolerance and the precision the problem statement states, accepts it against the gold. If the statement does not fix a precision for a non-integer gold, the attempt is unresolved with reason `precision_undeterminable`. It is never forced.
  - Define H_is = 1 if attempt (i, s) is wrong under corrected labels and a candidate is a hit. Then h_bank = (1/170) Σ_i (1/3) Σ_{s=151..153} H_is.
  - **Primary result:** h_bank_lower (unresolved as 0) and h_bank_upper (unresolved as 1). After the automatic pass, Claude reads the unresolved list once and adjudicates what can be settled. The rest is reported as unresolved.
  - **Secondary:** a one-sided 95% Clopper–Pearson bound on the problem-level indicator Z_i (any wrong attempt of problem i has a hit), labelled conditional on exchangeable problems and on reliable detection. With zero events in 170 problems it is 1 − 0.05^(1/170) = 0.0175. It supports no statement about future attempts.
  - **Oracle ceiling (secondary and labelled):** a gold-dependent matcher that accepts rounding in either direction. It is not an executable selector.
  - **Diagnostics, not certificates:** the share of correct attempts whose gold is detected, per gold format; the share of wrong attempts with at least one parsed candidate; and the number of wrong attempts with no delivered tool output.
- **Seeds and items (sized from the decision).**
  - Stages 1–2 are a census of a fixed bank, so there is no sampling error for the pair counts. The three seeds continue the same sessions and are not independent replications. There are at most 170 independent problems, and the result describes this bank only.
  - The decision is whether to relabel and rerun contrasts. Three flipped labels would move ONE accuracy by 0.6 points (100 × 3/510), about a third of the 1.67-point MDE of the E-0115 restart contrast. The census therefore reports every flip, and no count threshold gates the correction.
  - For stage 3 the bank gives h_bank resolution of 1/510 = 0.002 per attempt. The 0.02 line is about 10 attempts.
- **Known-answer and sanity tests (all must pass before any wrong attempt is read; failure means INFEASIBLE).**
  1. 20 correct submissions rewritten to `e+NN` and `E+NN` forms are accepted (at least 19 of 20). 20 submissions with the last digit changed are rejected (at least 19 of 20).
  2. Gold strings are planted in 20 synthetic tool outputs per format (integer, decimal at stated precision, `e33`, `e+33`, `E+33`, thousands separators); recovery at least 95% per format.
  3. Explicit rounding-boundary fixtures: a value at the last stated digit, round-half cases, and a value just across a rounding boundary. The grader's verdict on each is fixed in advance and must reproduce.
  4. The shuffled-gold control (gold values of other problems) is rerun with the new scanner. Its hit rate stays below 0.005.
  5. ONE accuracy reproduces 50.98% (260 of 510) under the recorded grader, and the lossless regrade changes only the listed rows.
  6. Recomputing the E-0123 endpoints under the recorded labels reproduces its published rates, for example r_conf_prefix 0.419 on landmark pairs.

## Metrics
- **Primary:**
  - flips_to_correct and flips_to_wrong under the lossless regrade;
  - for both members of each pair, the error classes;
  - Δr and the interpretation change for each frozen E-0123 endpoint;
  - h_bank_lower and h_bank_upper, with the unresolved list by reason.
- **Secondary:**
  - ONE accuracy and the E-0115 RESTART − ONE utility difference under corrected labels;
  - cross-bank label changes;
  - the Clopper–Pearson bound (conditional) and the oracle ceiling;
  - per-format detection on correct attempts;
  - the stage × finish × candidate-format table.

## Decision rule (outcome → next action)
No row changes a claim status automatically. "Propose" means the analysis stage proposes it from audited results.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Sanity test fails | infeasible as designed (not falsified) | none | D, redesign |
| Only the known pe776 flip; no other flip; no endpoint changes interpretation; h_bank_upper < 0.02 | labels and the registered readings are sound for this bank; no printed-gold rescue is visible in this bank | none now; A may propose closing C-0094 for this bank and parking C-0174 | A, then no more stored-row work on this bank |
| Any verified label error (any count) | the bank has a grader, gold or specification defect | none now; A may propose C-0212 as supported | correct labels, rerun E-0115 and E-0123 contrasts on CPU, then A |
| An endpoint changes its registered interpretation | label errors matter for that pair signal in this bank | none now; A may propose support for C-0094 for this bank | A with the recomputed endpoint |
| Exactly one resolved surviving hit | one printed-correct event; the rate is imprecise | none; C-0174 stays open | A, then P only if a fresh logged bank is proposed |
| Two or more resolved surviving hits, or h_bank_lower ≥ 0.05 | a printed-value selector may have headroom on this bank | none now; A may propose keeping C-0174 open at a material level | P (fresh logged bank, selector defined without gold) |
| Unresolved attempts make h_bank_upper ≥ 0.02 while h_bank_lower < 0.02 | valid but inconclusive (imprecise, not falsified) | none | A, report the unresolved list; one adjudication round by Claude |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1.5 h CPU for the scripts, plus up to 3 h for Claude's adjudication of the census and unresolved lists

## Pseudocode
```
manifest = list_inputs(); stop with INFEASIBLE if any listed input is missing
A = load(bank_attempts); E = events_by_key; P, ge = grader()
G_lossless = ge with e+NN -> eNN and E accepted; tolerance unchanged
run sanity tests 1-6; stop with INFEASIBLE if any fails
for a in A: label_lossless = G_lossless(a.pid, a.final); changed = label_lossless != a.correct
pairs_orig = E-0123 pair construction on recorded labels   # submitted (36), landmark (62)
census = classify_both_members(pairs_orig)                  # Claude records the classes
pairs_new = E-0123 pair construction on corrected labels
for endpoint in frozen_endpoints: r_rec, r_new = recompute(endpoint, pairs_orig, pairs_new); report delta_r and interpretation
tool_out = delivered output up to the 4000-character boundary per attempt
cands = gold_free_extract(tool_out)                          # frozen grammar, no gold information
for a in A: H, unresolved = hit_or_unresolved(cands, gold[a.pid], statement_precision, label_lossless)
h_bank_lower = sum(H over resolved) / 510; h_bank_upper = (sum(H) + n_unresolved_wrong) / 510
secondary: clopper_pearson_upper(sum(Z), 170) (conditional); oracle_ceiling (gold-dependent matcher, labelled)
write metrics.json {flips_to_correct, endpoints_changing_registered_interpretation, h_bank_lower, h_bank_upper}
```
