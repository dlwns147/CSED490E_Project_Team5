# E-0122 exec report: any-position printed-gold scan (CPU only, 0 GPU-h)

E-0122 scanned every number printed in every tool output delivered to gpt-oss-120b in the 510 E-0107 Euler attempts (170 problems x 3 seeds; 250 attempts wrong over 100 problems) and asked whether the gold answer ever appears in a wrong attempt. It never does: 0 of 250 wrong attempts (h = 0.000), against 246 of 260 correct attempts (positive control). All sanity checks passed.

Question: how often is a wrong attempt's gold answer visible in tool output the model saw (hindsight ceiling for a literal-number printed-candidate reader)?

## What ran
- `code/e0122_anyscan.py` (extends E-0117 `e0117_printfb.py` event join; E-0115 grader for gold). Frozen grammar: tokens matching `(?<![\w.])(?<![eE][+-])-?\d+(?:\.\d+)?(?!\w|\.\d)` in every non-init tool cell, every try (only try 0 exists), error lines included; Decimal numeric equality with gold. Logged outputs are at the 4,000-character delivery boundary (max logged length 4,022 incl. truncation marker; check passed).
- Shuffled control: 20 random other-problem golds per attempt (donor gold value must differ from own), seed 0. Bootstrap over problems, 10,000 resamples, seed 0 (95% percentile interval).
- `code/e0122_post.py`: post-hoc descriptive add-ons (exact zero-event bound, looser substring near-miss count); not part of the frozen estimand.
- Commands (from `host/rloop`): `rloop --root . job --exp E-0122 --gpus 0 --name <n> -- srun -J nlp_e0122 -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=8G env POC_DATA=~/SJ/POSTECH/nlp_data TIR_ENV=1 ~/venvs/bfcl/bin/python experiments/E-0122/code/e0122_anyscan.py experiments/E-0107/results experiments/E-0122/results [onecheck]`. Jobs: results/jobs.jsonl, logs in results/jobs and results/logs_txt.

## Checks (results/analysis.json, results/onecheck/)
- One-item (pe153, 3 attempts): all expected fields produced (key, pid, wrong, n_cells, n_tries, n_numbers, H, first_hit_cell, first_hit_try, shuf_H, submitted).
- Tokenizer fixtures: all pass. Planted test: gold inserted in an earlier cell of 10 wrong attempts, 10 of 10 recovered. Positive control: gold present in 246 of 260 correct attempts (floor 138). Truncation check passed.

## Results (results/analysis.json, metrics.json, post.json; fractions of attempts, problem-weighted, 1 bank = 3 seeds)
| Quantity | Predicted | Observed |
|---|---|---|
| h (all_attempts) | kill if h_hi < 0.05 | 0.000, 95% bootstrap [0.000, 0.000] (h_hi = 0.000) |
| shuffled-gold h | coincidence level | 0.0002 [0.0000, 0.0005] |
| h - shuffled h; lower bound | win if lo > 0.02 | -0.0002; lo = -0.0005 |
| wrong attempts with gold printed | - | 0 / 250 (submitted wrong 125, unsubmitted wrong 125; finish: 125 submitted, 124 stop, 1 length) |
| problems with any hit | - | 0 / 100 problems with a wrong attempt (0 / 170 all) |
| exact (Clopper-Pearson) 97.5% upper bound on per-problem any-hit rate | near 3% | 0.0215 (170 problems); 0.0362 (100 wrong-attempt problems); rule of three 0.0176 |
| h excluding error lines / gold > 100 / gold <= 100 | - | 0.000 / 0.000 / 0.000 |
| looser near-miss (gold digit string of length >= 4 as substring of any output, commas removed) | - | 0 of 250 |
| mean tokens, hit vs wrong non-hit | - | no hit attempts; non-hit wrong attempts mean 14,238 output tokens |

Wrong attempts print on average 209 numbers over a median 21 cells (2 attempts print none); hit position/finish/output-kind strata are empty because there are no hits.

## Deviations
- Percentile bootstrap with zero events is degenerate ([0, 0]); the exact Clopper-Pearson bound is added as a descriptive supplement. Under the bootstrap h_hi 0.000 < 0.02; under the exact bound 0.0215, just above 0.02.
- A tokenizer fixture expectation ("2-3" -> [3]) was wrong (correct grammar behaviour is [2, 3]); the fixture, not the grammar, was fixed. The grammar regex was tightened (scientific-notation and decimal backtracking) after the one-item run on pe153 (no hit there), before any full run read golds.
- The first full run was overwritten by the final run after the fixture fix; results are identical in H.
