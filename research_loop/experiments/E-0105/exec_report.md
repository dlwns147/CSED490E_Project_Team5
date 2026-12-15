# E-0105 execution report — T08 P1: reader-validity comparison on E-0102's panel

**Summary.** E-0102 covers 512 Qwen3-4B MathConstruct attempts (64 instances × 8). On them, reading answer type and nesting depth from the public problem text instead of from the original problem's reference solution changes no attempt's parse status. Rows parsed by both readers differ in canonical form only on 6 attempts of 2 instances: strings versus integers for the same digits.

As a result, every frozen reward-contrast coefficient is exactly zero. The finish, shortness, within-state shortness and majority contrasts (T_F, T_R, W_R, T_M) are exactly 0 for both public readers, with identification width 0. No correctness label could move them, so the Y* review queue (rows with a nonzero coefficient) was empty. Everything ran on CPU, with no GPU.

## Question
On E-0102's 512 attempts, does taking type and depth from the public text (same code otherwise) change the finish, shortness and majority rewards, and is any change aligned with valid answers?

## What was run
Everything ran from `host/rloop`: `python -m rloop job --exp E-0105 -- srun -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=16G ~/venvs/bfcl/bin/python experiments/E-0105/code/t08_p1.py {labelfree | review | labels}`. The script imports the P0 (E-0104) code and asserts that P0 passed. It also asserts every P0 frozen hash, dependency hash and extracted-segment hash.

1. **`labelfree`**
   - Re-runs gates (a) and (b) on all 512 rows: 512/512 and 64/64 match.
   - Applies the three readers (rho_ref, rho_coerce, rho_valid) and computes F, R = F·S, Z, the within-state residual a, and modal membership M.
   - Computes the coefficients c^{T_F}, c^{T_R}, c^{W_R} and c^{T_M} for ref − coerce (primary) and ref − valid (secondary), the identification widths, and the attribution by stratum.
   - Hashes the results (`coefficients_hash.json`). No label was read.
2. **`review`** builds the Y* queue (nonzero primary coefficient, ordered by max_E |c|, cap 160). It was empty. As separate evidence, not Y*, it also ran the benchmark checker on each reader's parse for the 6 canonical-disagreement rows.
3. **`labels`** reads E-0102's recorded label only after the hash check, and computes [L, H] per endpoint with τ = 0.005.

## Results
| Quantity | ref − coerce (primary) | ref − valid (secondary) |
|---|---|---|
| Parse-status disagreements (C-0155 event: parsed_ref ≠ parsed_S) | 0 / 512 | 0 / 512 |
| Canonical disagreements among rows both readers parse (97 rows) | 6 (usamts-1998-4-1 g4 ×4: "4444…" str vs int; usamo-2006-4 g6 ×2: list of str vs list of int) | same 6 |
| F = 1 rows | 96 under each reader | 96 |
| Coefficient mass Σ\|c\| for T_F, T_R, W_R, T_M | 0, 0, 0, 0 | 0, 0, 0, 0 |
| [L, H] for T_F, T_R, W_R, T_M | [0, 0] each → negligible | [0, 0] each |
| Recorded-label contrasts | 0 each | 0 each |
| Token term Cov(L_ktok, X) for T_F, T_R, T_M | 0 each | 0 each |
| Majority categories (64 instances) | 62 identical, 2 canonical renaming, 0 tie-rule-only, 0 partition change | same |
| Partition relation on the common parsed domain | 64 identical, no domain change | same |

Traces for the panel under rho_ref:
- failure kinds: 393 attempts hit the 16k cap, 23 are unparsed and 96 are finished and parsed;
- only 25 of 64 instances have any parsed attempt;
- 18 instances are eligible for C-0157 (≥ 2 commonly parsed attempts).

**Prereg hypotheses against the observations**

| Hypothesis | Prediction | Observed |
|---|---|---|
| C-0155 (≤ 2 disagreements; T_R, W_R, T_M negligible) | met if true | 0 disagreements; all contrasts exactly 0 → met on panel |
| C-0156 (positive contrast in T_F or T_R) | some L ≥ τ | both H = 0 < τ → failed (exact zero) |
| C-0163 (negative contrast in T_F or T_R) | some H ≤ −τ | both L = 0 > −τ → failed (exact zero) |
| C-0157 (≥ 5% of eligible instances change partition by merges only) | ≥ 5% | 0 of 18 → failed (< 5%) |
| C-0162 (\|D_v \ D_c\| / \|D_v\| ≥ 0.80, given \|D_v\| ≥ 5) | — | \|D_v\| = 0 → non-evaluable |
| Grader artefact (recorded-label vs Y* contrasts) | agree | both 0 (no Y* needed) |

**Separate checker evidence (not used in any endpoint).**
- usamts-1998-4-1 g4 (public text "an integer"; the reference stores a string): the benchmark checker accepts only the string parse. On the integer parse it raises "object of type 'int' has no len()". Both parses of the 4 attempts are wrong answers (not multiples of 2^28).
- usamo-2006-4 g6: the checker gives the same verdict (incorrect, wrong sum) on the string and integer parses.

## Deviations
1. **Checker evidence added to `review`.** After the label-free stage was hashed, `review` was extended to also record checker evidence for the 6 canonical-disagreement rows. The prereg lists checker outputs as separate evidence. The coefficients file is unchanged (its hash is asserted), but the hash of `t08_p1.py` recorded in `coefficients_hash.json` is from before this edit.
2. **No Y* adjudication was needed** (no row has a nonzero coefficient), so `results/ystar.jsonl` does not exist.
3. **C-0155 event fixed as instructed.** As agreed in the E-0104 pre-flight, C-0155's event is parse-status disagreement, and canonical disagreements are reported beside it.
4. **Interpreter.** The `bfcl` venv was used on a Slurm CPU node, as in E-0104. Gate (a) reproduces 512/512.

## Files
`code/t08_p1.py`; `results/panel_readers.jsonl` (per row and reader: parsed, canonical, failure kind, F, Z), `labelfree.json`, `coefficients.npz` + `coefficients_hash.json`, `review_queue.jsonl` (checker evidence), `labels.json`, `metrics.json`, `jobs.jsonl`. No figures: every contrast is an exact zero.
