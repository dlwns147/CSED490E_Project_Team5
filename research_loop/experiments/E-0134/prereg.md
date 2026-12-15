# Preregistration — LENGRADE-R3: repaired known-answer stage for the aligned, gemini-excluded length test of the proof grader and the within-problem family-affinity bound

- Type: discriminative pilot (evaluation validity; serves Part P); CPU only. It is a repair of E-0131 (infeasible at known-answer test 2). The judge is an offline measurement instrument, never part of a method, and this run has no authority to clear or correct T07's grader.
- Part: P, standard no-check setting. No method is compared, so U = 100·acc − 0.5·ktok is not computed; judge tokens stored in the verdict file are reported for future charging.
- Target claims: C-0111 (grader false-accept rate depends on proof length), C-0224 (judge family affinity), C-0217 (bounded only, never decided here).
- Code change: small (copy `lengrade2.py` to `lengrade3.py`; replace known-answer test 2; run family known-answer tests and the family power gate on ALIGNED; reorder so test 4 runs last among the tests; add composite metrics). No judge call, no model call.
- Depends on: none (E-0131 is closed as infeasible).
- Inputs (listing checked for the three marked "listed now"; the other two were confirmed by E-0131's executor, not re-listed in this design):
  - `~/SJ/POSTECH/nlp_data/proof/opc/sel_items.json` (confirmed by E-0131's run; fields pid, j, set, problem, proof, label, model)
  - `~/SJ/POSTECH/nlp_data/proof/opc/opc.jsonl` (confirmed by E-0131's run; it has `solution`, `label`, `model_id`, no `score`, so alignment rule (c) is not applied)
  - `host/rloop/experiments/E-0127/results/proofs.json` (listed now; per-proof verdicts v_med, v_low)
  - `host/rloop/experiments/E-0127/code/lengrade.py` (listed now; functions load_items, assign_strata, struct, est, boot, synth, analyse, verdict_acc)
  - `host/rloop/experiments/E-0131/code/lengrade2.py` and `host/rloop/experiments/E-0131/results/misalign_reads.json` (listed now; the 14 recorded readings of flagged human-valid proofs, which are verdict-independent and are reused so they are not re-read)
  - `host/rloop/experiments/E-0128/prereg.md` and `host/rloop/experiments/E-0114/results/judge.jsonl` (used only for the implied-precision step; both read by E-0131's code without error)
- Start from: `host/rloop/experiments/E-0131/code/lengrade2.py`. Changes: (1) replace the planted-length test (code lines 232-237) with the coverage test below; (2) build the family structure from ALIGNED for the family tests and the family gate; (3) move test 4 (null permutations, lines 245-272) after all verdict-free tests and raise it to 100 permutations each; (4) write the composite metrics. Copy `misalign_reads.json` into the new `results/` before running.
- One-item command: `python $EXP/code/lengrade3.py --stage cpu --limit-problems 1 --out <scratch>/lg3_1.json` (`$EXP` is the engine-assigned experiment directory; the same one-item invocation ran cleanly for E-0131); then the full run without `--limit-problems`.
- Expected fields: per proof `pid, j, set, label, model, chars, flag_a, flag_b, flag_c, family, stratum, v_med, v_low, null_verdict`; known-answer outputs per cell (see Design); per contrast `n_problems, est, lo, hi, sd, mde`; family `rr, rr_lo90, rr_hi90, d_pp`; `ppv_shortfall` at the point estimate and the 90% bounds; the denominator count of label-valid proofs.
- Question (one sentence): After the known-answer stage is repaired so that it certifies the interval coverage the decisions rely on, does the stored medium-effort judge's false-accept rate on aligned, gemini-excluded invalid proofs differ between the longest and shortest within-problem length thirds by at least 10 percentage points, and does it accept OpenAI-family invalid proofs more often than other generators' invalid proofs within the same problem (risk ratio 1.5 to 2.5, against about 3.5 needed to explain a 0.14 precision shortfall on gpt-oss-120b's own proofs)?

## Machine-readable predictions
Composite metrics are written by the code so that each row expresses the full rule in the decision table.
- `len_win_pp` = |d| if the 95% interval excludes 0 and the fixed-effects slope has the same sign with its 95% interval excluding 0, otherwise 0.
- `len_kill_pp` = |d| if the 95% interval lies inside ±8 pp and the fixed-effects slope interval includes 0, otherwise 99.
- `family_kill_rr` = risk ratio if its 90% upper bound is below 2.0, otherwise 99.

```predictions
- claim: C-0111
  role: win
  metric: len_win_pp
  group: ALIGNED_NOGEM_MED
  direction: above
  threshold: 10
  why: "a 10-point false-accept gap between long and short invalid proofs, agreed by the fixed-effects slope, would let a length-shifting method gain about 1.5 spurious utility units"
- claim: C-0111
  role: kill
  metric: len_kill_pp
  group: ALIGNED_NOGEM_MED
  direction: below
  threshold: 5
  why: "a gap under 5 points with the interval inside plus or minus 8 and an agreeing slope bounds the length bias on other models' proofs at under 0.75 utility units for a 30% length shift"
- claim: C-0224
  role: win
  metric: family_false_accept_rr
  group: ALIGNED_MED
  direction: above
  threshold: 1.5
  why: "the judge accepts OpenAI-family invalid proofs at least 1.5 times as often as other generators' within the same problem"
- claim: C-0224
  role: kill
  metric: family_kill_rr
  group: ALIGNED_MED
  direction: below
  threshold: 1.2
  why: "no family affinity: the point ratio is under 1.2 and its 90% upper bound is under 2.0, so the pooled 1.8 was a difficulty or generator-quality artefact"
- claim: C-0217
  metric: family_false_accept_rr
  group: ALIGNED_MED
  direction: above
  threshold: 3.5
  why: "diagnostic only: a family risk ratio of 3.5 or more would be enough to give a 0.14 precision shortfall by family transfer alone; the pooled exploratory value is 1.8"
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0111: the judge's false-accept rate differs by length third | Aligned, gemini-excluded paired gap of at least 10 points in absolute value, interval excluding 0, fixed-effects slope agreeing | Gap under 5 points with interval inside ±8 and the slope interval including 0 |
| Rival: generator mix (gemini in the long third, o3 in the short third) produces any apparent gap | Gap changes sign or shrinks by more than half once gemini is excluded or generator effects are adjusted | Gap unchanged by either |
| C-0224: family affinity | Within-problem family risk ratio between 1.5 and 2.5 | Risk ratio under 1.2 with 90% upper bound under 2.0 |
| C-0217: own-proof precision shortfall of 0.14 | Needs a risk ratio of about 3.5 on own proofs | Family-implied shortfall near 0.05 |
| Repair hypothesis (new): the E-0131 failure was a mis-specified test, not an anticonservative interval | Planted-gap coverage at least 92% in each cell | Coverage below 92%: the problem bootstrap is anticonservative, which would also put E-0127's intervals in doubt |

## Design
- **Decision informed.** (1) Whether C-0111 can be bounded on other models' proofs, so T07 knows whether length-shifting methods risk a spurious grader gain. (2) What E-0128 should predict for own-proof precision, and whether family transfer alone could account for a 0.14 shortfall. The result changes whether T07 must adjudicate a sample before crediting any length-shifting gain.
- **Smallest effect that changes the decision.** 10 points for the length gap (win), 5 points with interval inside ±8 (kill). For the family contrast, whether the risk ratio is about 1.5 or about 3.5, a gap of about 20 points at base rate 0.11.
- **Noise expected.** Bootstrap SD of the length gap 2.3 pp at the null rate and 2.8 pp at the planted rates (E-0131 gate and diagnostic). Family difference SD 1.9 pp on the gemini-excluded population; recomputed on ALIGNED before any verdict is read. Independent items: 600 to 650 problems for length, as many problems as have an invalid proof in both groups for the family contrast. There are no replication seeds: the stored verdicts are one reading per proof, so spread is the 2,000-draw problem-clustered bootstrap only.
- **Manipulated variables.** None; this is an observational recomputation of stored verdicts. The known-answer stage plants synthetic verdicts on the real structure of labels, lengths and generators.
- **Controlled variables.** Stored judge verdicts (medium effort primary, low effort secondary); OPC human labels; problems are the clustering unit and have equal weight; alignment scan rules (a) and (b) and the 14 earlier readings; populations ALIGNED, ALIGNED_NOGEM, UNFILTERED and ALLFLAGS_DROPPED as in E-0131.
- **Strongest simple baseline.** The within-problem permutation null (lengths and family labels shuffled within each problem), which the null test uses, plus the 15 two-versus-four generator partitions as a placebo for between-generator heterogeneity. The E-0127 exploratory estimate (−1.3 pp, interval −4.9 to +2.5) is the reference for the length contrast.
- **Estimators (unchanged from E-0131).**
  - Length (primary): equal-weight paired longest-minus-shortest-third false-accept gap, 2,000-draw problem bootstrap, 95% percentile interval.
  - Length (second estimator): linear probability model among human-invalid proofs with problem and generator fixed effects, slope per doubling of length, problem-clustered bootstrap. It **agrees** with a win if its point estimate has the sign of d and its 95% interval excludes 0; it **agrees** with a kill if its 95% interval includes 0. If the two estimators disagree in sign and either has magnitude at least 5 points, the outcome is "confounded/imprecise".
  - Family: per problem with at least one invalid proof in each group, the difference in false-accept rate and the ratio of equal-weight means, bootstrapped by problem; 90% percentile interval for the ratio.
  - Implied shortfall: PPV with and without the family ratio (inputs from E-0128's stored counts and this run's pooled rates), at the point estimate and the 90% bounds.
- **Known-answer stage (all verdict-free except test 4; every gate below is computed in code and the run stops with exit code 2 on any failure, before any stored verdict is attached for analysis).** Replications use fixed seeds printed in the output. Length tests run on the real structure of ALIGNED_NOGEM. Family tests run on the real structure of ALIGNED.
  1. **Alignment scan.** It flags the known misaligned row S3 matharena_hmmt/hmmt_feb_2025_14 attempt 2 (C-0220). The run also writes the number of label-valid proofs (the missing denominator of the flag rate).
  2. **Join integrity.** Every stored (pid, j, set) row matches exactly one item, with zero label mismatches; the number of missing low-effort rows is reported.
  3. **Planted length gap (replaces E-0131's test 2).** 1,000 replications per cell; each draws verdicts at stratum rates short / middle / long = 0.10 / 0.175 / 0.25 (true gap 15 pp), computes the estimate and the 2,000-draw 95% interval.
     - Cell A, within-problem correlation rho = 0: the mean estimate lies within 15 ± 2 pp, and the interval covers 15 in at least 920 of 1,000 replications.
     - Cell B, rho = 0.5: the interval covers 15 in at least 920 of 1,000.
     - Cell C, null (all strata 0.11, rho = 0): the interval covers 0 in at least 920 of 1,000, and the win condition (estimate at least 10 and interval excluding 0) fires in at most 2%.
     - Power cell: in cell A, the win condition fires in at least 90%.
     - Descriptive only (never gating): the ratio of replication SD to mean bootstrap SD at the planted rates; the firing rates of the win and kill conditions at planted gaps of 0, 3, 5, 7.5, 10 and 15 pp at rho 0 and 0.5 (middle stratum at the midpoint rate); the two halves of 500 replications reported separately.
  4. **Planted family effect, on ALIGNED.** 1,000 replications each:
     - rates 0.08 (other) and 0.14 (OpenAI family), true ratio 1.75: mean ratio within ±0.3 of 1.75, and the 90% interval covers 1.75 in at least 870 of 1,000;
     - rates 0.10 and 0.10 (ratio 1.0): the point ratio reaches 1.5 in at most 5%;
     - descriptive only: the share of replications with ratio at least 1.5 at a planted 1.5, and with lower 90% bound at least 2.5 at a planted 3.5 (rates 0.08 and 0.28).
  5. **Power gate on the analysed structures.** Synthetic verdicts at f = 0.11, sensitivity 0.80, rho 0, 0.25, 0.5; 10 synthetic datasets per cell; 400 draws; MDE = 2.80 × bootstrap SD, for the length contrast on ALIGNED_NOGEM and for the family contrast on ALIGNED. If either MDE exceeds 10 points, that contrast is written `descriptive_only: infeasible` and no verdict is stated.
  6. **Null permutations (the only test that touches stored verdicts; it stores coverage counts only and no unpermuted estimate).** 100 within-problem permutations of length and 100 of family labels, with the real verdicts attached to the permuted rows: the length interval covers 0 in at least 90 of 100, and so does the family difference interval.
- **Blinding.** No stored verdict is read before tests 1 to 5 pass. Test 6 reads verdicts only under permuted labels. The executor must not open `stored.json` or any other verdict-bearing output until the known-answer stage has passed.

## Metrics
- **Primary (diagnostic).** `len_win_pp` and `len_kill_pp` in ALIGNED_NOGEM_MED (C-0111); `family_false_accept_rr` and `family_kill_rr` in ALIGNED_MED (C-0224, with the C-0217 bound).
- **Secondary.** The raw paired gap `abs_paired_dfalse_accept_pp` and its interval; the same contrasts at low effort; the human-valid sensitivity gap; the generator-adjusted slope; each generator versus the rest; the placebo partition rank among 15 partitions; unfiltered and all-flags-dropped versions of each contrast.
- **Traces.** Null-verdict rate by length third and by family, with worst-case bounds for unresolved verdicts; the judge's stored output tokens (`tok_med`) by stratum; counts of problems and proofs entering each contrast after every filter; the number of label-valid proofs and the share flagged by the scan.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any known-answer test or the power gate fails | Infeasible (the pipeline did not run as designed) | none | A, then park C-0111 and C-0224; no third redesign unless the failure is a code typo that does not touch the design |
| Planted-gap coverage below 92% in any cell with the pipeline otherwise correct | The problem bootstrap is anticonservative; E-0127's intervals are also in doubt | note on C-0111 | A, then a separate stage to re-examine E-0127 |
| Length: contrast descriptive only (MDE above 10 points) | Underpowered | none | A, then park C-0111 until own-generator data exist |
| Length: \|d\| below 5 points, interval inside ±8, second estimator agrees | Length bias bounded on other models' proofs; not a clearance of the grader on our own proofs | proposed for the analysis stage: C-0111 refuted on this corpus | A (T07 still needs the own-proof adjudication) |
| Length: \|d\| at least 10 points, interval excluding 0, second estimator agrees | Calibration risk on this corpus | none (reported); C-0111 supported only after an audit passes | A, then T07 requires an adjudicated sample before crediting any length-shifting gain |
| Length: estimators disagree, or the gap flips once gemini is excluded | Generator-confounded | none | A; the revive condition of G-0023 (a same-generator pool) governs any further test |
| Length: anything else | Imprecise (expected to be likely if the true gap is 3 to 8 points; see the power curve) | none | A |
| Family: ratio between 1.5 and 2.5 | Family affinity present but too small to explain a 0.14 shortfall by transfer | note on C-0224 and C-0217 | A; E-0128 uses the family-adjusted predicted PPV |
| Family: 90% lower bound at least 2.5 | Family transfer alone could produce a shortfall of 0.09 or more | note on C-0224; C-0217 raised in priority | A; run E-0128 first |
| Family: ratio below 1.2 with 90% upper bound below 2.0 | No family affinity | note on C-0224 | A; E-0128 keeps its original prediction (and still decides own-proof precision) |
| Family: MDE above 10 points, or interval wide | Descriptive or imprecise | none | A |

None of these outcomes decides C-0217. The family contrast tests another generator family, not the judge's own weights, so only E-0128 can support or refute the own-proof claim.

## Budget
- Max GPU-hours: 0 (no GPU job, no judge call).
- Max CPU: 1 hour; max wall-clock: 2 hours. Expected about 15 minutes of CPU [SPEC; not measured].
- Claude reading of flagged proofs: none (the 14 earlier readings are reused), so no measurement tokens are spent.

## Pseudocode
```
copy E-0131/results/misalign_reads.json into results/
load sel_items, E-0127 proofs.json; assert 1:1 join on (set, pid, j); report label-valid count
alignment scan (rules a, b; rule c unavailable); KAT: known row flagged; apply the 14 stored readings
build ALIGNED (all generators, confirmed-misaligned rows dropped) and ALIGNED_NOGEM (also gemini removed, thirds re-ranked within problem)
known-answer stage, verdict-free:
  planted length gap: cells A, B, C, power cell (1,000 reps, 2,000-draw bootstrap); descriptive power curve
  planted family effect on ALIGNED: ratios 1.75, 1.0 (gated), 1.5 and 3.5 (descriptive)
  power gate on the analysed structures
  write kat_gate.json; exit(2) on any failure
attach stored verdicts; null permutations (100 + 100), coverage counts only; exit(2) on failure
analysis on stored verdicts:
  length: paired thirds (ALIGNED_NOGEM), problem + generator fixed-effects slope, bootstrap
  family: paired problem-level difference and ratio on ALIGNED, per-generator vs rest, 15-partition placebo rank
  implied PPV shortfall at the point ratio and the 90% bounds
write metrics.json with len_win_pp, len_kill_pp, family_false_accept_rr, family_kill_rr and the secondary groups
```
