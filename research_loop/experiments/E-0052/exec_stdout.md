> Re-submitted after an engine restart (cycle stopped to adopt template update 5855ed1). The execution itself was completed earlier and is unchanged: same artifacts in experiments/E-0052/results/.

# E-0052 execution report — stored Euler selector ceilings and fallback decomposition

## Summary
E-0052 (stored-row diagnostic of how much a second-attempt purchase can be worth above keeping the first attempt, under two terminal selectors) ran to completion on all 170 Project Euler problems (euler + eulert), two seed blocks (seeds 14/15 and 16/17), both attempt orientations, zero GPU. All six known-answer fixtures passed, including the exact algebra fixture (CONF-TAIL +50 U, SHORT -50 U, cell contrast 100 U, ceiling difference 50 U). On this finite panel the observed submitted-status ceiling is A_CONF = 1.65 U for the historical tail-confidence selector CONF-TAIL and A_SHORT = 0.33 U for the shorter-attempt selector SHORT; both point values are below the 2.0 U threshold registered in C-0060, but the descriptive bootstrap interval for A_CONF (95 % percentile [0.63, 2.81] U; Bonferroni-mapped [0.41, 3.93] U) crosses 2.0, so this pilot is imprecise on the CONF component and, per the prereg, changes no claim status. All of A_CONF comes from the no-answer cell (first attempt has no parsable answer), i.e. from CONF-TAIL's answer fallback, not from confidence ranking; the CONF-minus-SHORT linear advantage has a nonzero Q (two different parsable answers) contribution of +2.06 U in the submitted cell.

## What was run
- Script: `poc/e0052_selector_ceiling.py` (new file; modes freeze → sanity → inventory → auditqueue → report), executed on the gpu-server container through `host/rloop/tools/gpu-server_job.sh`, e.g. `DIR=experiments host/rloop/tools/gpu-server_job.sh E-0052 report "python3 e0052_selector_ceiling.py report --out /NAS/SJ/POSTECH/nlp/host/rloop/experiments/E-0052/results"`. Measured job rows in `experiments/E-0052/results/jobs.jsonl` (9 rows; one freeze attempt rc=255 was an SSH connection reset and was rerun; every job ≤ 3 s, 0 GPU-h).
- Data: `results/x44/tirdis2_{euler,eulert}_medium_s14_15.jsonl` and `..._s16_17.jsonl` (gpt-oss-120b, medium effort, native Python tool; initial attempts A and B only; hashes in `manifest.json`). 170/170 problems eligible, 0 exclusions, 680 attempts, tail confidence present on all 680.
- Definitions (frozen in `selector_contract.json`): cell Z = "submitted" if attempt 1 has a parsable answer, else "no_answer"; Q = both answers parsable and different. CONF-TAIL (historical `tir_dispute2.arms`): outside Q keep attempt 1 if it has an answer else attempt 2 (fallback); inside Q keep attempt 2 iff its tail confidence is strictly higher (ties/missing keep attempt 1). SHORT: keep attempt 2 iff strictly fewer generated tokens. D_S = 100·S·(y2 − y1) − 0.5·K2/1000 with K2 = stored out_tokens of attempt 2. Correctness = corrected Project Euler reader (as in `tir_dispute_score.py`). Orientations and blocks averaged within problem, problems equally weighted. 2,000 problem-clustered bootstrap replicates, seed 21.

## Results (170 problems, 2 seed blocks × 2 orientations)

### Primary: cell means and ceilings (U = utility units)
| Quantity | CONF-TAIL | SHORT | CONF − SHORT |
|---|---|---|---|
| m submitted cell (mass 0.893) | −1.56 [Bonf. −3.82, +0.72] | −4.94 [−7.43, −2.50] | +3.38 (95 % [0.44, 6.32]) |
| m no-answer cell (mass 0.107) | +1.65 [+0.41, +3.22] | +0.33 [−0.51, +1.37] | +1.32 ([0.59, 2.21]) |
| Ceiling A = Σ max(m,0) | **1.65** | **0.33** | **1.32** (95 % [0.44, 2.21]) |
| A 95 % percentile bootstrap | [0.63, 2.81] | [0.00, 1.18] | |
| A Bonferroni-mapped | [0.41, 3.93] | [0, 1.37] | |
| Linear EV (no clipping) | +0.09 | −4.62 | |
| Hindsight oracle E[max(D,0)] (diagnostic) | 5.81 | 3.66 | |
Prediction (C-0060): A_CONF > 2.0 and A_SHORT < 2.0. Observed: A_CONF point 1.65 (< 2.0, interval crosses 2.0); A_SHORT 0.33 (< 2.0, upper bounds 1.18–1.37).

### Mechanism: Q / non-Q decomposition of CONF − SHORT
| Cell | Total | Q part | non-Q part |
|---|---|---|---|
| submitted | +3.38 | +2.06 (95 % [−0.59, 5.00]) | +1.32 ([0.59, 2.21]) |
| no_answer | +1.32 | 0.00 (no Q pairs possible) | +1.32 |
Prediction "Q contribution is zero": observed +2.06 U in the submitted cell (CI includes 0).

### Purchase cost (direct within-cell mean payoff per orientation)
| Cell | mean K2 (ktok) | discordant fraction δ | CONF payoff | SHORT payoff | right-rate r on discordant switches CONF / SHORT |
|---|---|---|---|---|---|
| submitted | 9.10 | 0.142 | −1.75 | −5.54 | 0.74 / 0.43 |
| no_answer | 13.09 | 0.219 | +15.37 | +3.04 | 1.00 / 1.00 |
Prediction "submitted-cell payoff nonpositive for both": observed negative for both.

### Accuracy–tokens trade-off (problem-weighted means, corrected reader)
| Arm | Accuracy | Mean charged tokens | U | U − ONE (95 %) |
|---|---|---|---|---|
| ONE (first attempt) | 44.6 % | 9.53 k | 39.79 | 0 |
| SHORT (always buy) | 44.7 % | 19.06 k | 35.18 | −4.62 [−6.58, −2.62] |
| CONF-TAIL (always buy) | 49.4 % | 19.06 k | 39.88 | +0.09 [−2.05, +2.20] |
| PROV2 (buy if provenance flag) | 47.9 % | 14.44 k | 40.72 | +0.93 [−0.52, +2.40] |
| ORACLE2 (oracle diagnostic) | 52.1 % | 19.06 k | 42.53 | +2.74 [0.73, 4.66] |
| ASC-2, PHP | not available on matched records: these rows hold only two attempts per block (ASC-2 needs a third), and the stored PHP rows (php_eul_s73) start from a different snapshot (seed 5) | | | |
Historical reproduction (all rows): with the runtime grade ONE 38.5 %, CONF-TAIL 42.6 %, PROV2 41.0 %; the corrected reader changes 39 of 680 attempt grades. CONF-TAIL − PROV2 utility here is −0.84 U, against −0.87 U recorded in C-0032.

### Precision (MDE = 2.80·s_D/√n, n = 170 problem clusters)
m_CONF submitted 2.65 U, m_CONF no-answer 1.58 U, m_SHORT submitted 2.72 U, m_SHORT no-answer 1.06 U, CONF − SHORT submitted 4.09 U, no-answer 1.21 U. The distance of A_CONF from 2.0 (0.35 U) is far below the no-answer-cell MDE (1.58 U).

### Evaluation audit
Queue: all 255 selector-disagreement pairs plus up to 4 shared-decision pairs per cell × block stratum = 263 physical pairs, 526 attempts. Every attempt was checked by a script (reader answer equals the last \boxed value; numeric equality with gold agrees with the grade), and the 62 flagged attempts were read by hand (`results/evaluation_audit.jsonl`, evidence in `results/audit_evidence/`). 522 validated, 2 grade corrections (pe776 both attempts of block 14/15: `9.627509725002e+33` equals gold `9.627509725002e33`, 0 → 1; this pair is concordant so no D changes). 4 unresolved: pe351, pe744, pe951 state the gold value without \boxed (graded 0), and pe70 has an unboxed correct value graded 1 — the unboxed-answer rule is ambiguous. Bounds with these 4 labels free: A_CONF [1.21, 1.65], A_SHORT [0.18, 0.33]. With every non-validated label free (the 154 unaudited attempts plus 4 unresolved): A_CONF [0, 9.35], A_SHORT [0, 4.94]. Gold answers were taken from the dataset and not recomputed. No E-0049 corrections applied (no matching attempt identities: E-0049 used tirsub3 seeds 1–6).

### Traces
No-answer first attempts: 73 orientations; 72 finished with "stop" (mostly give-up text such as "I'm sorry, I couldn't…" or a boxed non-number), 1 truncated at length. 86 correctness-discordant submitted-cell orientations are listed with tail confidence, tokens, tool calls, provenance flag and finish in `results/discordant_submitted_traces.jsonl`. Later spend excluded from the counterfactual, per row: referee 1.28 k, judge 3.50 k, small-instance continuations 0.67 k tokens.

## Deviations
1. Script path `poc/e0052_selector_ceiling.py` and the gpu-server job wrapper instead of the prereg's prospective `host/collab/data/t02_selector_ceiling.py` and `python -m rloop job` (stored rows live only on gpu-server); outputs in `experiments/E-0052/results/` instead of `results/t02_selector_ceiling/`.
2. Charged cost = stored out_tokens (all completion tokens of the attempt over every tool round, failed work included); tool-output and prompt tokens are not stored as separate charges, so "full charged cost" follows the project's U convention rather than an independent cost ledger.
3. Fixtures run through the production selectors, accounting, aggregation and bounds, but use synthetic attempt dicts rather than the file loader; the loader is checked by the inventory (no duplicates, no errors, all fields present) and by the historical-grade reproduction.
4. Audit validation combines a scripted check for all 526 attempts with hand reading of the 62 flagged ones; the 154 attempts outside the queue were not audited (as designed). Unresolved labels are kept unresolved.
5. ASC-2 and PHP not reported (no matched records).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0052/results
sanity_test_passed: true
deviations:
  - "Script at poc/e0052_selector_ceiling.py run via host/rloop/tools/gpu-server_job.sh on gpu-server; outputs in experiments/E-0052/results instead of prereg's prospective host/collab path and results/t02_selector_ceiling."
  - "Charged cost = stored out_tokens (completion tokens over all tool rounds); no separate tool-output/prompt charge is stored."
  - "Known-answer fixtures use synthetic attempt dicts through production selector/accounting/aggregation/bounds code, not the file loader."
  - "Audit = scripted check of all 526 queued attempts plus hand reading of 62 flagged; 4 labels left unresolved (unboxed answers)."
  - "ASC-2 and PHP unavailable on matched records (two attempts per block; PHP rows from a different snapshot)."
changed_files_outside_experiment: ["poc/e0052_selector_ceiling.py (new)"]
summary: "170 problems x 2 blocks x 2 orientations: A_CONF 1.65 U (95% [0.63, 2.81]; Bonferroni [0.41, 3.93]), A_SHORT 0.33 U ([0, 1.18]); A_CONF arises only from the no-answer fallback cell; Q part of the submitted CONF-SHORT contrast +2.06 U; submitted-cell purchase payoff negative for both selectors; fixtures passed."
```

~~~brief
**What changed.** E-0052 (a zero-GPU diagnostic on stored Project Euler attempt pairs) measured how much buying a second attempt can be worth above simply keeping the first, under two rules for choosing between the attempts: the existing tail-confidence rule (CONF-TAIL) and "keep the shorter attempt" (SHORT). The observed ceilings are 1.65 utility units for CONF-TAIL and 0.33 for SHORT; both are below the 2.0-unit threshold in hypothesis C-0060 (CONF-TAIL's ceiling exceeds 2.0, SHORT's does not), but CONF-TAIL's interval crosses 2.0.

**What was run.** For 170 Euler problems, two stored seed pairs (seeds 14/15 and 16/17) of gpt-oss-120b with a Python tool, each attempt was treated in turn as the first attempt. For each selector we computed the gain from buying the second attempt (100 times the accuracy change minus 0.5 per thousand tokens of the second attempt), separately for first attempts that gave an answer and first attempts that gave none, and kept only positive cells (the "ceiling"). Utility U = 100 × accuracy − 0.5 × thousands of tokens.

**Result.** CONF-TAIL ceiling 1.65 U (95 % bootstrap 0.63 to 2.81; simultaneous bound 0.41 to 3.93); SHORT 0.33 U (0 to 1.18). All of CONF-TAIL's ceiling comes from first attempts with no answer, where CONF-TAIL simply falls back to the second attempt's answer; when the first attempt gave an answer, buying is a loss for both rules (−1.56 U and −4.94 U). Of CONF-TAIL's 3.38 U advantage over SHORT in answered cases, 2.06 U comes from pairs with two different answers (confidence ranking; interval includes 0) and 1.32 U from other pairs. Always-buy arms against keeping the first attempt (ONE, 44.6 % accuracy at 9.5 k tokens, U 39.8): CONF-TAIL 49.4 % at 19.1 k (U 39.9), SHORT 44.7 % at 19.1 k (U 35.2), provenance-gated PROV2 47.9 % at 14.4 k (U 40.7). The agreement baseline ASC-2 and Progressive-Hint Prompting have no matched stored records here.

**Checks.** All six known-answer fixtures passed, including the exact synthetic targets (+50 / −50 U, contrast 100 U, ceiling difference 50 U). The grading audit covered 526 attempts in 263 pairs (every pair where the two rules disagree plus a sample of agreeing pairs): 2 grade corrections that change no payoff, 4 labels left unresolved because the right value was written without the required box; with those 4 free, CONF-TAIL's ceiling lies between 1.21 and 1.65 U. Deviations: different script location and a gpu-server job wrapper, cost equals stored generated tokens, and fixtures use synthetic inputs rather than the file loader.

**Caveats.** This is one finite panel of 170 problems, and the seeds continue the same setting, so it is not a population confirmation. The distance of CONF-TAIL's ceiling from 2.0 (0.35 U) is much smaller than the detectable effect in that cell (about 1.6 U), so the result is imprecise, not a falsification. 154 attempts outside the audit queue are unaudited; with all of them free, the ceilings could lie anywhere from 0 to 9.4 U. Gold answers were not recomputed.
~~~
