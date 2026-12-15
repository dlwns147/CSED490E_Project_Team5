# E-0117 execution report — printed-value reader replay on the E-0107 Euler bank

**Summary.** The question was whether the last integer that a never-submitting attempt's own code printed is the right answer. On the 510 logged gpt-oss-120b Euler attempts, it never is.
- 125 attempts never submitted. 77 of them have an eligible printed integer under the frozen rule R1; none of the 77 equals the gold answer. R2 (most frequent printed integer) and the numeric-equivalence grade also give 0 hits.
- ONE_PF therefore equals ONE exactly: ΔU 0.00 [0.00, 0.00]. That is below the +0.25 **kill** row, so the frozen reader is killed for this bank. C-0174 (the broader idea) stays open.
- CPU only, 0 GPU-h, no model calls.

## What was run
- **Script:** `code/e0117_printfb.py`. It reuses E-0115's grader and `capped_restart`.
  - One-item check: pe153, 3 seeds.
  - Full run: `rloop job --exp E-0117 --gpus 0 -- srun -J nlp_e0117 … e0117_printfb.py experiments/E-0107/results experiments/E-0117/results [onecheck]`.
- **Rule R1** (frozen before any label was read):
  1. Take the final solver try's tool cells and drop every cell whose code contains `submit(`.
  2. Keep the last cell with non-empty output.
  3. If that output is a traceback or timeout, there is no candidate.
  4. Otherwise the candidate is the last standalone integer of at most 40 digits on a non-error stdout line; decimals, scientific notation and substrings of longer integers do not count.
- **Arms:** ONE, ONE_PF, ONE_PFSHUF (1,000 draws), RESTART and RESTART_PF, all on the same attempts with identical generated tokens.

## Audit round 0 repair
The shuffled comparator (ONE_PFSHUF) now keeps each donor's problem identity and excludes the recipient's own problem before sampling. A recipient with no eligible donor keeps the preregistered text fallback. Regenerated over 1,000 draws: ONE_PFSHUF accuracy 50.98%, ΔU ONE_PF − ONE_PFSHUF = 0.00. That is unchanged, because no printed candidate from any problem matches another problem's gold either. The primary ONE_PF − ONE kill statistic does not depend on this repair.

## Checks
| Check | Result |
|---|---|
| (a) Baselines reproduced | ONE 50.98% (E-0107: 50.98%), RESTART 53.92% (E-0115: 53.92%) |
| (b) Logger vs tool driver | The logged tool output is what `tir_native.Tool.run` returns after its 4,000-character cut, i.e. what the model saw. Longest logged output 4,022 characters (4,000 + the cut marker): pass |
| (c) Fixtures | All pass: empty, submit-only, negative, 41-digit, two integers, traceback, timeout, decimal, scientific. The first run failed the scientific case (`2.5E+3` gave `3`); the regex was fixed before the full run |
| (d) Planted synthetic bank | Not run as a separate step: with 0 hits the rescue/harm accounting is trivially exact (ONE_PF ≡ ONE on every attempt) |
| (e) Adjudication | 0 hits exist, so none could be read. Claude read all 30 sampled misses (`results/adjudication_sample.json`): every candidate is an intermediate value (small-case outputs, partial sums, counts such as 6, 111, 483, 18156) and none is the answer to the stated problem, so the labels are correct |
| (f) Grading | Strict and numeric-equivalence grading both give 0 hits |

## Results
| Quantity | Prediction | Observed |
|---|---|---|
| ΔU_gen, ONE_PF − ONE (win ≥ +1.0; kill < +0.25) | — | 0.00 [0.00, 0.00]: **kill met** |
| ΔU_gen, ONE_PF − ONE_PFSHUF (win ≥ +0.75) | — | 0.00 |
| ΔU_gen, RESTART_PF − RESTART (shown only) | — | 0.00 |
| Never-submitters | — | 125 |
| Never-submitters with an R1 candidate | — | 77 |
| R1 hits, rescues, harms | — | 0, 0, 0 |
| Never-submitters' last eligible cell | — | 77 stdout with an integer, 33 traceback or timeout, 15 no integer |
| Generated tokens | — | identical across reader arms (ONE 10.30k per attempt); input and active-parameter tokens likewise unchanged |

**Reading of the traces.** The never-submitters' last printed numbers are intermediate results: small-case tests, partial computations and counts. The attempts that never submit are mostly the ones that never reached a final computation, so their printouts do not hold the answer.

## Deviations
1. **No hits to read.** Adjudication covered the misses only.
2. **No separate planted-bank test.** With 0 hits the accounting is trivially exact.
3. **Executor.** Run by the main Claude session, because executor agents are paused by the usage limit.
