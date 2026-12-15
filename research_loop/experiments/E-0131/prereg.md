# Preregistration — LENGRADE-R2: aligned, gemini-excluded length test of the proof grader and a within-problem family-affinity bound on judge self-preference

- Type: discriminative pilot (evaluation validity; serves Part P); CPU only; no authority to clear or correct T07's grader. The judge is an offline measurement instrument, never part of a method.
- Part: P, standard no-check setting. No method is compared, so U = 100·acc − 0.5·ktok is not computed; judge tokens stored in the verdict file are reported for future charging.
- Target claims: C-0111 (grader errors depend on proof length), C-0224 (family affinity of the judge), C-0217 (bounded only, never decided here).
- Code change: small (new script `lengrade2.py` importing the E-0127 estimator functions; no judge call, no model call).
- Depends on: none
- Inputs (the executor confirms each by directory listing first; these were seen to exist when this was written, except where marked):
  - `~/SJ/POSTECH/nlp_data/proof/opc/sel_items.json` (listed; fields pid, j, set, problem, proof, label, model; `model` confirmed by E-0127's stored.json)
  - `~/SJ/POSTECH/nlp_data/proof/opc/opc.jsonl` (listed; its field names are NOT checked by me; the alignment scan uses it only if it has `solution` and `score` fields, otherwise the scan reports "source unavailable" and relies on rules (a) and (b))
  - `host/rloop/experiments/E-0127/results/proofs.json` (per-proof pid, j, set, label, chars, model, v_med, v_low, null_verdict; seen in the bundle copy `experiment/results/proofs.json`; the executor confirms the repository copy)
  - `host/rloop/experiments/E-0127/code/lengrade.py` (functions `load_items`, `assign_strata`, `struct`, `est`, `boot`, `synth`; seen)
  - `host/rloop/experiments/E-0128/prereg.md` (to read the PPV inputs p, f, g for the implied-shortfall table; seen)
- Start from: `E-0127/code/lengrade.py` (cpu stage); changes: add the alignment scan, the gemini filter, the generator-adjusted slope, the family contrast and the hard power gate.
- One-item command: `python $EXP/code/lengrade2.py --stage cpu --limit-problems 1 --out <scratch>/lg2_1.json` (`$EXP` = the engine-assigned experiment directory); then the full run without `--limit-problems`.
- Expected fields: per proof `pid, j, set, label, model, chars, flag_a, flag_b, flag_c, family (openai | other), stratum, v_med, v_low, null_verdict`; per contrast `n_problems, est, lo, hi, sd, mde`; family `rr, rr_lo90, rr_hi90, d_pp`; implied `ppv_shortfall` at the point estimate and the 90% bounds.
- Question (one sentence): On label-aligned proofs without gemini-pro-2.5, does the stored medium-effort judge's false-accept rate differ between the longest and shortest within-problem length thirds, and does it accept OpenAI-family invalid proofs more often than other generators' invalid proofs within the same problem by enough (risk ratio about 3.5) to explain a 0.14 precision shortfall on gpt-oss-120b's own proofs?

## Machine-readable predictions
```predictions
- claim: C-0111
  role: win
  metric: abs_paired_dfalse_accept_pp
  group: ALIGNED_NOGEM_MED
  direction: above
  threshold: 10
  why: "a 10-point false-accept gap between long and short invalid proofs would let a length-shifting method gain about 1.5 spurious utility units"
- claim: C-0111
  role: kill
  metric: abs_paired_dfalse_accept_pp
  group: ALIGNED_NOGEM_MED
  direction: below
  threshold: 5
  why: "below 5 points (with the interval inside ±8) the length bias on other models' proofs is under 0.75 utility units for a 30% length shift"
- claim: C-0224
  role: win
  metric: family_false_accept_rr
  group: ALIGNED_MED
  direction: above
  threshold: 1.5
  why: "the judge accepts OpenAI-family invalid proofs at least 1.5 times as often as other generators' within the same problem"
- claim: C-0224
  role: kill
  metric: family_false_accept_rr
  group: ALIGNED_MED
  direction: below
  threshold: 1.2
  why: "no family affinity: the pooled 1.8 was a difficulty or generator-quality artefact"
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
| C-0111: false-accept rate differs by length third | Aligned, gemini-excluded paired gap of at least 10 points in absolute value, interval excluding 0, and the generator-adjusted slope agrees in sign | Gap under 5 points with interval inside ±8 |
| Rival: generator mix (gemini in the long third, o3 in the short third) produces any apparent gap | Gap changes sign or shrinks by more than half once gemini is excluded or generator effects are adjusted | Gap unchanged by either |
| C-0224: family affinity | Within-problem family risk ratio between 1.5 and 2.5 | Risk ratio under 1.2 (or at least 2.5) |
| C-0217: own-proof precision shortfall of 0.14 | Needs a risk ratio of about 3.5 on own proofs | Family-implied shortfall near 0.05 |

## Design
- **Decision informed.** (1) Whether C-0111 can be bounded on other models' proofs, so T07 knows whether length-shifting methods risk a spurious grader gain. (2) What E-0128 should predict for own-proof precision, and whether family transfer alone can account for a 0.14 shortfall.
- **Smallest effect that changes the decision.** 10 points for the length gap (a 5-point kill with an interval inside ±8). For the family contrast, the decision turns on whether the risk ratio is about 1.5 or 3.5, an absolute gap of about 28 points at an assumed base rate of 0.11 and about 5 to 6 points at ratio 1.5.
- **Manipulated variables.** None; this is an observational recomputation of stored verdicts.
- **Controlled variables.** Stored judge verdicts are used as they are (one reading per proof, medium effort primary, low effort secondary); the corpus is OPC (human labels); problems are the clustering unit; each problem has equal weight.
- **Alignment scan (verdict-independent; rules fixed here).** Flag a proof if (a) its text has fewer than 400 characters; (b) its first or last 300 characters match a failure notice (case-insensitive regex such as `unable to (solve|find|complete)|could not (solve|find|complete)|no (complete )?(proof|solution)|I give up|ran out of`); or (c) if `opc.jsonl` has the needed fields, its text is not found verbatim in the OPC row of that problem and generator, or the label re-derived from the OPC `score` list (mean above 0.5) disagrees with the sel_items label. The executor reads every flagged human-valid proof (at most 60) and records `confirmed misaligned | confirmed fine`. The primary population drops confirmed misaligned rows only; a sensitivity analysis drops every flagged row; the unfiltered numbers are reported too.
- **Populations.**
  - ALIGNED_NOGEM: rows after the alignment scan, with gemini-pro-2.5 removed and thirds re-ranked within problem (problems with at least 3 remaining proofs).
  - ALIGNED: the same without the gemini filter, used for the family contrast (all six generators) and for comparison.
- **Estimators.**
  - Length (primary): the E-0127 equal-weight paired longest-minus-shortest-third false-accept gap, with a 2,000-draw problem bootstrap.
  - Length (second estimator): a linear probability model among human-invalid proofs, with problem fixed effects and generator fixed effects, slope per doubling of length, problem-clustered bootstrap. If the two estimators disagree in sign and either has magnitude at least 5 points, the outcome is called "confounded/imprecise".
  - Family: per problem with at least one invalid proof in each group, the difference in false-accept rate and the risk ratio (sum of problem-weighted accepts over sum of accepts expected under the other group's rate; implemented as the ratio of equal-weight means, bootstrapped by problem). Report each generator against the rest and the rank of the OpenAI-versus-rest partition among the 15 two-versus-four generator partitions as a placebo of between-generator heterogeneity.
  - Implied shortfall: PPV0 from E-0128's inputs (p from the E-0128 stored accept counts, f and g from this run's pooled ALIGNED_NOGEM medium-effort rates), then PPV at f·RR; report at the point estimate and at the 90% bounds.
- **Power gate (hard, in code, before any stored verdict is loaded).** For each decision contrast the script draws synthetic verdicts at assumed rates (false accept 0.11, sensitivity 0.80, within-problem correlation 0, 0.25 and 0.5; 400 draws; 10 synthetic datasets), and computes MDE = 2.80 × bootstrap SD on the real structure of labels, lengths and generators. If MDE exceeds 10 points, the script writes that contrast as `descriptive_only: infeasible` and must not state a verdict; the outcome is infeasible (or imprecise if the gate passes but the real interval is wide). My planning estimates are 6 to 8 points for the length contrast and about 7 points for the family contrast. They are not measured.
- **Seeds / independent items.** Stored verdicts are one reading per proof from one sampling seed per proof; no replication seeds exist, so spread is the 95% problem-clustered bootstrap only. Independent items are problems (about 250 to 370 expected).
- **Known-answer tests (all must pass before any result is read).**
  1. Alignment scan flags S3 matharena_hmmt/hmmt_feb_2025_14 attempt 2 (the known misaligned row, C-0220).
  2. Planted length gap: verdicts replaced by Bernoulli(0.10) in the short third and Bernoulli(0.25) in the long third among invalid proofs recover 15 pp with the mean over 200 replications within ±2 pp, and replication SD within 25% of the gate's SD.
  3. Planted family effect: Bernoulli(0.08) for other generators and Bernoulli(0.14) for the OpenAI family (risk ratio 1.75) recovers the ratio within ±0.3 on the mean of 200 replications.
  4. Null: 20 within-problem permutations of length and 20 within-problem permutations of family labels give intervals covering the null in at least 18 each.
  5. Join integrity: every stored (pid, j, set) row matches exactly one item; the number of missing low-effort rows is reported.

## Metrics
- **Primary (diagnostic).** `abs_paired_dfalse_accept_pp` in ALIGNED_NOGEM_MED (C-0111); `family_false_accept_rr` in ALIGNED_MED (C-0224 and the C-0217 bound).
- **Secondary.** Same contrasts at low effort; the human-valid (sensitivity) gap; the generator-adjusted slope; each generator versus the rest; the placebo partition rank; unfiltered and all-flags-dropped sensitivity versions.
- **Traces.** Null-verdict rate by length third and by family, with worst-case bounds for unresolved verdicts; the judge's stored output tokens (`tok_med`) by stratum; counts of problems and proofs entering each contrast after every filter.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any known-answer test fails | Infeasible (the pipeline did not run as designed) | none | D (repair the failing test, not a new design) |
| Length contrast MDE above 10 points after filtering | Underpowered (descriptive only) | none | A, then park C-0111 until own-generator data exist |
| Length: \|d\| below 5 points, interval inside ±8, second estimator agrees | Length bias bounded on other models' proofs; not a clearance of the grader on our own proofs | proposed for the analysis stage: C-0111 refuted on this corpus | A (T07 still needs the own-proof adjudication) |
| Length: \|d\| at least 10 points, interval excluding 0, second estimator agrees in sign | Calibration risk on this corpus | none (reported); C-0111 supported only if an audit passes | A, then T07 requires an adjudicated sample before crediting any length-shifting gain |
| Length: estimators disagree, or the gap flips once gemini is excluded | Generator-confounded | none | A; the revive condition of G-0023 (a same-generator pool) governs any further test |
| Otherwise | Imprecise | none | A |
| Family RR between 1.5 and 2.5 | Family affinity present but too small to explain a 0.14 shortfall by transfer | note on C-0224 and C-0217 | A; E-0128 uses the family-adjusted predicted PPV |
| Family RR 90% lower bound at least 2.5 | Family transfer alone could produce a shortfall of 0.09 or more | note on C-0224; C-0217 raised in priority | A; run E-0128 first |
| Family RR below 1.2 with 90% upper bound below 2.0 | No family affinity | note on C-0224 | A; E-0128 keeps its original prediction (and still decides own-proof precision) |
| Family MDE above 10 points, or interval wide | Family contrast descriptive or imprecise | none | A |

None of these outcomes decides C-0217. The family contrast tests another generator family, not the judge's own weights, so only E-0128 can support or refute the own-proof claim.

## Budget
- Max GPU-hours: 0 (no GPU job, no judge call).
- Max CPU: 1 hour; max wall-clock: 2 hours.
- Claude reading of flagged proofs: at most 60 proofs at about 1.5 thousand tokens each, under 0.1 million tokens, counted as measurement cost and never charged to a policy.

## Pseudocode
```
load sel_items, proofs.json; assert 1:1 join on (set, pid, j)
alignment scan: rules (a),(b),(c); KAT 1 must flag the known row; read flagged label-valid proofs; build ALIGNED, ALIGNED_NOGEM
run KATs 2-5 on the real structure; stop with exit(2) on any failure
power gate on labels, lengths, generators with synthetic verdicts; mark contrasts descriptive_only if MDE > 10 pp
only then load v_med / v_low:
  length: paired thirds (ALIGNED_NOGEM), problem + generator fixed-effects slope, bootstrap
  family: paired problem-level difference and risk ratio, per-generator vs rest, 15-partition placebo rank
  implied PPV shortfall at RR point estimate and 90% bounds (inputs from E-0128 prereg and this run's f, g)
write metrics.json with every group named in the predictions block
```
