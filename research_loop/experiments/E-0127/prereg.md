# Preregistration — LENGRADE-R: rubric-matched, within-problem test of length-dependent proof-grader error

- Type: discriminative pilot (evaluation validity; serves Part P). No claim-status changes; no authority to clear or correct T07's grader.
- Target claims: C-0111, C-0209 (revised), C-0210 (C-0110 parked)
- Code change: small (new CPU analysis script; fresh arm wraps E-0114's judge call but saves full traces)
- Depends on: none
- Inputs:
  - `~/SJ/POSTECH/nlp_data/proof/opc/sel_items.json` (pid, j, set, problem, proof, label)
  - `~/SJ/POSTECH/nlp_data/proof/opc/opc.jsonl` (generator field, if present)
  - `results/proof/sel_{S1,S2test,S3,S4}_judge1.jsonl` and `_low` variants (stored gpt-oss-120b verdicts)
  - `host/rloop/experiments/E-0114/code/pscreen.py` and `code/e0114_lane.sh`
  - `host/rloop/experiments/E-0114/results/sanity_set.json`
  - All were listed as existing at draft time; the executor re-checks by directory listing first.
- Start from: `host/proof/opc_sel.py` (`items`, `load`) for the CPU part; `pscreen.py` (`strict` prompt and parser, with the C-0202 format fix) for the fresh arm, rewritten to keep the full response, requested limit, finish reason, usage and errors.
- One-item command: `python <exp>/code/lengrade.py --stage cpu --limit-problems 1 --out <scratch>/lg1.json`, then `--stage fresh --n 1`; both must run before the batch. The script is written inside this experiment.
- Expected fields: per proof `pid, j, set, label, chars, stratum, v_med, v_low, null_verdict`; per fresh row `response, finish_reason, requested_max, score, ge5, strict7, usage, error`.
- Question: On problems with proofs in both extreme length thirds, does judge acceptance differ by length within each human-label class, and how much of any gap among human-valid proofs depends on the 5/7 versus 7/7 threshold?

## Machine-readable predictions
```predictions
- claim: C-0111
  role: win
  metric: abs_paired_dfalse_accept_pp
  group: STORED_MED
  direction: above
  threshold: 10
  why: "a 10-point false-accept gap would give a length-shifting method about 1.5 spurious utility units"
- claim: C-0111
  role: kill
  metric: abs_paired_dfalse_accept_pp
  group: STORED_MED
  direction: below
  threshold: 5
  why: "below 5 points the bias is under 0.75 units for a 30% length shift"
- claim: C-0209
  role: win
  metric: abs_threshold_interaction_pp
  group: FRESH_STRICT
  direction: above
  threshold: 10
  why: "the apparent sensitivity gap depends on the acceptance threshold"
- claim: C-0209
  role: kill
  metric: abs_threshold_interaction_pp
  group: FRESH_STRICT
  direction: below
  threshold: 5
  why: "no threshold dependence"
```

## Design
- **Stratifier.** Within-problem length thirds by stored characters (ties by j). Problems with fewer than 3 proofs are excluded and counted.
- **Primary estimator.** Per human-label class y, d̂_y = mean over common-support problems of (J̄_L − J̄_S). Problems are bootstrapped (2,000 draws). The estimate describes the overlap population only. Pooled ratio-of-sums contrasts are descriptive.
- **Generator confound (C-0210).** Tested only in problem-by-generator cells with at least 3 proofs, and only if the generator field exists (checked before reading verdicts). With thin overlap it is reported unresolved.
- **Fresh arm.** About 450 judgments from S3 ∪ S4, stratified by label and extreme stratum, excluding the sanity-set proofs; one reading per proof with E-0114's strict 0–7 prompt. Scored at ≥ 5 and at 7/7 on the same judgments.
- **Rival / null.** No length dependence; known-answer null by within-problem length permutation.

## Feasibility (computed before any verdict is read)
The executor computes the MDE (2.80 × bootstrap SD) on common-support problems for each decision-bearing contrast: the stored paired false-accept gap, the within-cell gap, and the fresh threshold interaction. It uses labels and lengths only, under stated assumed error rates (false accept about 0.12, valid-proof acceptance about 0.85) and an explicit within-problem correlation range (0 to 0.5). A contrast is read confirmatorily only if its MDE is at most 10 points. Otherwise it is reported as descriptive intervals and the experiment is redesigned before further fresh judging. Synthetic Bernoulli verdicts are planning assumptions only.

## Known-answer tests (must pass before results are read)
1. Planted gap: verdicts replaced by Bernoulli(0.10) in S and Bernoulli(0.25) in L among invalid proofs recover d̂_f = 15 ± 4 points.
2. Null: 20 within-problem length permutations give an interval covering 0 in at least 18.
3. Join integrity: every stored (pid, j) matches one item; the fresh parser returns a score on at least 95% of rows.

## Metrics
- **Primary.** abs_paired_dfalse_accept_pp (human-invalid class); abs_threshold_interaction_pp = |d⁽⁷⁾ − d⁽⁵⁾| (human-valid class, fresh).
- **Secondary.** Paired gap among human-valid proofs; pooled descriptive contrasts; low-effort readings; problem-fixed-effects length slope.
- **Traces.** Null-verdict rate by stratum, with bounds for unresolved verdicts; judge output tokens, finish reasons and requested limits by stratum; pipeline disagreement reported separately from explicit decisions.
- **Utility.** No method is compared, so U is not computed; judge tokens are reported for future charging.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any decision contrast has MDE > 10 points | Underpowered | none | D (redesign) before more fresh judging |
| \|d̂_f\| ≥ 10, CI excludes 0 | Calibration risk on this corpus | none (reported) | A; T07 requires a rubric-matched adjudicated sample before attributing gains |
| \|d̂_f\| < 5, CI inside ±8 | Corpus contrast bounded; not a clearance of T07's grader | none | A; the same adjudicated-sample requirement still applies |
| Threshold interaction ≥ 10, CI excludes 0 | Apparent sensitivity gap is threshold-dependent | none | A; strict false-rejection stays unresolved without strict labels |
| Within-cell gap keeps sign and ≥ half the size | Generator confound not supported | none | A |
| Otherwise | Imprecise | none | A |

## Budget
- GPU: at most 0.75 GPU-hours, counted as allocated GPUs × elapsed time including image load and server start. Unjudged rows are reported as censored.
- CPU: at most 1 hour. Wall-clock: at most 3 hours.
- Cleanup: stop the vLLM server and free GPU memory.

## Pseudocode
```
items = load sel_items; V = join stored verdicts (assert 1:1); gen = generator field or None
rank by chars within problem; strata S/M/L; common-support problems per class
KATs 1-3 -> abort on failure
MDE per decision contrast from labels+lengths only (assumed rates, correlation 0-0.5)
paired equal-weight d_f, d_s; pooled descriptive; within-cell if gen
fresh: sample, judge with strict prompt, save full traces, score >=5 and 7/7
write metrics.json with all groups; stop GPU lane
```
