# E-0134 LENGRADE-R3: execution report

E-0134 repairs the known-answer stage that stopped E-0131 and then runs the analysis on the stored gpt-oss-120b verdicts (OPC human labels, 3,262 proofs, 660 problems). All known-answer tests and the power gate passed, so the analysis ran. On aligned proofs without gemini-pro-2.5, the longest-minus-shortest-third false-accept gap is +2.59 pp (95% interval -1.95 to +6.89, 334 problems), too wide to meet either the win or the kill row; the fixed-effects slope is +3.08 pp per doubling of length (interval +1.88 to +4.33). Within-problem, the judge accepted OpenAI-family invalid proofs 2.69 times as often as other generators' (90% interval 2.09 to 3.55, 339 problems). CPU only, 0 GPU-h, one run (stored verdicts, one reading per proof; spread is the 2,000-draw problem bootstrap).

All numbers come from `results/kat_gate.json`, `results/stored.json` and `results/metrics.json`.

## Commands
`rloop job --exp E-0134 --gpus 0 --name lg3one|lg3cpu -- srun -J nlp_<name> -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=8G .../lengrade3.py --stage cpu [--limit-problems 1 --out results/onitem/lg3_1.json]`. `code/lengrade3.py` imports E-0131's `lengrade2.py` (build, gate, fam_arrays, fam_boot, fe_slope2, place_family) and E-0127's `lengrade.py`; `misalign_reads.json` (14 earlier readings, 1 confirmed misaligned) was copied from E-0131. Full run: 35 s. Seeds: 134 (length cells), 1134 to 1137 (family cells), 5134 (null permutations), 9134 (analysis).

## Known-answer stage (verdict-free, 1,000 replications per cell, 2,000-draw 95% intervals)
| Test | Result | Gate |
|---|---|---|
| Join and known row | 3,262/3,262 matched, 0 label mismatches, 470 low-effort rows missing; known row flagged | pass |
| Cell A, planted 15 pp, rho 0 | mean 14.83 pp; covers 15 in 950/1000 | mean 15 +/- 2 and >=920: pass |
| Cell B, rho 0.5 | mean 15.02; covers 942/1000 | >=920: pass |
| Cell C, null | covers 0 in 954/1000; win fires 0 | >=920 and <=2%: pass |
| Power, cell A | win fires 962/1000 | >=90%: pass |
| Family planted ratio 1.75 (ALIGNED) | mean 1.78; 90% interval covers 901/1000 | within 0.3 and >=870: pass |
| Family null ratio 1.0 | point ratio >=1.5 in 6/1000 | <=5%: pass |
| Power gate | worst MDE length 6.4 pp (ALIGNED_NOGEM), family 4.9 pp (ALIGNED) | <=10: pass |
| Null permutations (100 + 100, real verdicts under permuted labels) | length covers 0: 94/100; family: 92/100 | >=90: pass |
Descriptive: replication SD / bootstrap SD in cell A = 1.01; planted ratio 1.5 gives point ratio >=1.5 in 50.1%; planted 3.5 gives lower 90% bound >=2.5 in 80.0%. Win firing rates by planted gap (rho 0 / 0.5, of 1000): 0 pp 0/0, 3 pp 1/0, 5 pp 21/15, 7.5 pp 164/163, 10 pp 527/494, 15 pp 967/980 (kill firing: 876/965, 539/698, 230/313, 40/45, 3/2, 0/0). These use the interval-only conditions (without the slope).
The planted-gap coverage is at least 92% in every cell, so the repair hypothesis holds: the E-0131 failure came from the test's comparison SD, not an anticonservative bootstrap.

## Results (medium effort unless stated; 95% intervals, bootstrap over problems)
| Quantity | Predicted | Observed |
|---|---|---|
| `len_win_pp`, ALIGNED_NOGEM_MED | win above 10 | 0.0 (interval of d includes 0) |
| `len_kill_pp`, ALIGNED_NOGEM_MED | kill below 5 | 99.0 (the slope interval excludes 0) |
| `abs_paired_dfalse_accept_pp` (secondary) | n/a | 2.59 (d = +2.59, -1.95 to +6.89, 334 problems) |
| `family_false_accept_rr`, ALIGNED_MED | win above 1.5; diagnostic above 3.5 | 2.69 (90%: 2.09 to 3.55; 339 problems) |
| `family_kill_rr`, ALIGNED_MED | kill below 1.2 | 99.0 (90% upper bound 3.55 is not below 2.0) |
Details: fixed-effects slope (problem + generator effects), +3.08 pp/doubling (+1.88 to +4.33, 423 problems); with gemini included +2.69 (+1.54 to +3.88); low effort, gemini excluded +5.07 (+3.60 to +6.50). Paired gap: with gemini included -1.30 (-5.05 to +2.55, 373 problems); unfiltered, no gemini +2.59 (-1.65 to +7.19); all flags dropped, no gemini +2.75 (-1.69 to +7.51); low effort, gemini excluded +1.41 (-4.34 to +6.87). Human-valid gap, gemini excluded: -1.37 (-7.82 to +5.41, 194 problems). The paired gap changes sign (-1.30 to +2.59) when gemini is excluded.
Family: absolute difference +12.7 pp (8.75 to 16.5; false-accept 20.2% vs 7.5%); gemini excluded from the comparison group ratio 3.09 (90%: 2.34 to 4.31); low effort ratio 5.03 (90%: 3.81 to 7.10). Per generator vs the rest (ratio): o3 2.19, o4-mini 1.82, gemini 0.80, qwen 0.50, grok 0.66, deepseek 0.32; the OpenAI two-vs-four partition ranks 1 of 15 by ratio.
Implied precision (E-0114 strict judge accepted 44 of 73): inputs f = 0.120 and sensitivity 0.783 from this run, implied prevalence 0.728, PPV without family effect 0.946. At the ratio's point estimate PPV 0.867 (shortfall 0.079); at its 90% bounds the shortfall is 0.052 (lower ratio) to 0.114 (upper ratio). A ratio of 4.25 would be needed for a 0.14 shortfall (the prereg text says about 3.5).
Traces: null-verdict rate S 0.0%, M 0.0%, L 0.14%; family OpenAI 0.0%, other 0.06%; mean stored judge output tokens S 896, M 1,015, L 1,012. Label-valid proofs: 1,334, of which 14 flagged (1.05%). Flag/alignment counts: 155 flagged, 1 confirmed misaligned; ALIGNED_NOGEM has 626 problems (34 excluded, fewer than 3 proofs), 2,695 proofs.

## Deviations
- Within-problem correlation 0.5 in cell B uses the latent-Gaussian synth of E-0127; the descriptive curve uses the interval-only win/kill conditions (no slope), since the slope is not computed per replication.
- Family planted tests use independent Bernoulli verdicts (no problem effect).
- Test 6 intervals use 1,000 bootstrap draws (not 2,000) to fit 200 permutations.
- The power gate for family reuses `gate()`, whose length half is unused for ALIGNED.
GPU-h: 0. The prereg and prereg.lock were not touched; no file permissions were changed.
