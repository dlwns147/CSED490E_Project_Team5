# E-0249 · Why FB-1>T falls below THINK outside MAMO: loss decomposition per task x model (descriptive, CPU; D-063)

- Id: E-0249
- Type: descriptive (no decision rule, no predictions block)
- Gap: E-0243 (stored E-0239 rows): FB-1>T beats THINK on Qwen3-4B/8B MAMO (8B 81.3% @3.0k vs 78.5% @8.0k) but falls below it
  elsewhere (8B: BWOR 28.5 vs 37.8, LogiOR 26.8 vs 34.8, optc 24.5 vs 28.9, OptiBench 54.3 vs 54.8; 4B BWOR 18.3 vs 24.0).
  CHEAP>T (no repair) is also below THINK there. Which rows make the gap is not measured.
- Units: problem x seed rows of E-0239 / E-0243 for Qwen3-4B and 8B (1.7B as contrast) on OptiBench, BWOR, LogiOR, optc
  (MAMO as contrast), same seeds pairing as E-0243 replay (code: experiments/E-0243/code/build243.py; rows:
  nlp_data/rloop_raw/E-0239/raw + host_gpu-server copies). Strict contract, production reader.
- Decomposition (per cell; counts and % of n, and the net gap THINK - FB-1>T in points = sum of signed parts):
  L1 CHEAP silent wrong accepted (runs, prints a number, wrong) where THINK (same seed) is right;
  L2 FB-1 repair accepted wrong (visible failure -> repair runs -> wrong) where THINK is right;
  L3 escalated to THINK (repair still visible failure) but THINK wrong on this seed;
  G1 FB-1>T right where THINK wrong (gains: CHEAP right, repair right, or THINK-after-failure right);
  plus tokens per part. For L1 / L2: E sub-labels (sense / integrality / constraint missing / data misread / other) from
  E-0238's classifier + rerun (copy code), and for L1 the share that a cheap label-free signal would flag: (a) solver status
  not OPTIMAL printed as a number, (b) integrality violated in the returned solution vs the problem's integer wording,
  (c) objective sense keyword mismatch (maximize/minimize wording vs code), (d) second CHEAP draw disagrees (DIFF rows
  where stored). Report each signal's recall on L1 and false-alarm rate on CHEAP-right rows.
- Reading: 20 L1 + 20 L2 rows per task (Qwen3-8B, Random(0)), one-line quote of the error each (results/read.md).
- Outputs: results/decomp.md (per task x model), results/signals.md, results/read.md, report.md one page. No pooled numbers.
- Budget: CPU only; executor Sonnet / medium, $8.
