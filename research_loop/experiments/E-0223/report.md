status: running        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0223

## Milestones
- [x] code written (files): code/space_probe.py, panel223.py, train223.py, gen223.py (copy of E-0206 gen206), gen_oss223.py (copy of E-0171 gen_oss),
      proc223.py (copy of E-0206 proc206, no reference lookup), analyze223.py, lane223.sh, finalize.sh, cpu_job.sh, gpu_job.sh
- [x] fresh panel generated, frozen and hashed before any generation: inputs/manifest.json, sha256
      55389b8cabf7183994c55367044e2b5214a92372223101ac7d78c6c0dc39d77b, results/panel.json. Specs: E-0223-specs2 (seed 223, 300,000
      draws over all generator families, 694 fresh classes = the saturated fresh space). Admission (veto-free + search + Lean,
      E-0223-check-s0..7, all rc 0): 654 of 694. Frozen n = 650 (>= 600, not HOLD-bound), 0 overlap with the excluded classes. Families:
      chain-imgbound 218, chain-bound 111, chain-proj 27, pair-proj 123, tree-imgbound 91, tree-proj 48, tree-bound 32.
  - Class-space probe (E-0223-space, rc 0, results/space_probe.json): 200,000 draws of the tree + pair families (E-0206's evaluation
    families) give only 448 distinct classes, 296 fresh after excluding every E-0171 manifest class (552; all splits = every
    E-0171 / E-0206 / E-0209 / E-0211 training or evaluation source), the E-0167 pool and E-0170. E-0167's own pool.py has 78 classes,
    24 not in E-0171. So 650 fresh theorems cannot come from tree + pair alone; the panel draws from every family of the generator
    (train = E-0167's chain topology + distractor blocks, tree, pair). See Deviations 1.
- [x] sanity (0) training-token counter, 20-step dry run (code/sanity0.py, login node, tokenizer only; results/sanity0.json): PREF's first
      20 steps = 1,411,984 gradient-target tokens; sft_matched's step rule gives 34 steps = 1,412,027 (ratio 1.00003). **pass.**
      Full runs as planned: PREF 66 steps / 4,540,446 tokens; sft_matched 110 steps / 4,524,630 tokens (ratio 0.9965, within 2%);
      PREF total FLOPs 2.083e17 (incl. reference scoring 1.70e16); sft_flop 121 steps / 2.080e17 FLOPs (ratio 0.9985), 4,971,264 tokens;
      sft_matched 1.892e17 FLOPs (0.908 of PREF).
- [x] sanity (1) planted batch (smoke job E-0223-smoke, slurm 1734050 on n95, rc 0; results/smoke/sanity.json): 2 pairs, 10 steps of the
      shared-dropout DPO term (one train-mode forward per sequence gives both the value and the gradient). lp(neg) −550.0 → −1278.9 and
      −373.0 → −1180.4. **pass.**
- [x] FLOP calibration (same job; results/smoke/calibrate.json): on one 3,604-token sequence the first analytic formula was 0.893 (fwd)
      / 0.853 (train pass) of torch FlopCounterMode; the difference was the counter's full L x L attention and 2x LM-head backward. The formula
      now uses that convention (arithmetic check against the same measurement: fwd 1.0000, train 0.9995). Each full training job re-runs the
      calibration (calibrate_<arm>.json). sanity0 re-run with it: PREF total 2.458e17 FLOPs (reference scoring 1.92e16); sft_flop 120 steps,
      2.453e17 (ratio 0.998), 4,936,060 gradient tokens; sft_matched 2.249e17 (0.915 of PREF), token ratio 0.9965.
- [x] sanity (2) + (3), smoke through the production scorer: 2-step trainings of pref / sftm / sftf on 2 pairs (match code paths run;
      realised tokens = plan), vLLM with the 4 adapters + base, 4 panel theorems (FX0666, FX0112, FX0058, FX0440; results/smoke_units.txt)
      x 2 wordings x sample 0 in all 5 arms (40 outputs, all finish stop, 0 retries), then finalize.sh smoke (CPU job E-0223-smoke-score,
      slurm 1734110, rc 0): proc223 → analyze223. 4 credited successes, every one lean_source = candidate (Lean run on the candidate's
      own canonical statement, 1.2–2.0 s). per_unit.jsonl had per-theorem rows for success / tokens (5 arms), gain, token_ratio,
      gain_vs_frontier and secondary contrasts (no scalar rows). `python scripts/score.py experiments/E-0223` printed every row with a value
      (gain 0.125 met / token_ratio 0.939 met / kill not met; verdict hold, units short 4 < 600 as expected). Smoke outputs archived in
      results/smoke/ (per_unit.jsonl, metrics.json, summary.json).
- [x] full run launched 2026-12-05 ~22:25 KST (run ids in jobs.jsonl; logs results/logs/<run_id>.log; raw outputs, adapters and training logs in
      ~/SJ/POSTECH/nlp_data/rloop_raw/E-0223/):
  - E-0223-train-pref (slurm 1734111, RUNNING on n95 at check; ~38 s/step, 66 steps, about 45 min): NLL + DPO beta 0.1, 3 epochs, shared dropout draw.
  - E-0223-train-sftm (slurm 1734112, RUNNING on n86): SFT, 110 steps = PREF's gradient-target tokens (planned ratio 0.9965).
  - E-0223-train-sftf (slurm 1734113, PENDING (Priority) at check): SFT, 120 steps = PREF's total FLOPs (planned ratio 0.998).
  - E-0223-gen-s0..s5 (slurm 1734114–1734119, afterok on all three trainings): one vLLM server per shard with base + pref + sftm + sftf +
    sfts (E-0171 survivor adapter = SFT-SURV); 650 theorems split into 6 hash shards; 2 wordings x samples 0..7; 5 clients x 16 concurrent requests.
  - E-0223-oss-s0..s1 (slurm 1734120–1734121, PENDING (Priority) at check): gpt-oss-20b context row, 1 draw per wording (1,300 outputs).
  - When every gen / oss job has ended: `cd host/rloop && sbatch experiments/E-0223/code/finalize.sbatch` (CPU, 16 cores: proc223 on all
    arms, analyze223 → results/per_unit.jsonl, metrics.json, summary.json; gzips raw generations), then
    `python scripts/score.py experiments/E-0223 --out experiments/E-0223/verdict.json`. The interval parts of the decision rule (gain 95%
    LCB > 0.02 for WIN, UCB < 0.05 for KILL) and gain_vs_frontier > 0 are read from score.py's ci95 and summary.json
    (contrasts.*.ci95_paired_theorem_bootstrap, hull re-estimated per resample); gain_vs_frontier has per-unit rows but no prediction row.
  - Training realised-vs-plan check after the jobs: train_<arm>.json `realised_equals_plan`, grad_target_tokens, total_flops; calibrate_<arm>.json.
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->
1. **Panel families.** Registered: fresh theorems from E-0167's generator with new seeds, classes disjoint from all prior sources.
   E-0167 pool.py is a fixed enumerator (78 classes, 1 wording); the generator that made E-0206's theorems is E-0171 theorems.py
   (E-0167's chain families + tree / pair families + a second wording). I use E-0171 theorems.py with seed 223 over all its families.
   The tree + pair families alone hold 296 fresh classes (< 600). Changes what the rows compare: the panel includes chain-topology
   structures (the topology of the training sources, but fresh classes), unlike E-0206's tree / pair evaluation set. Per-family results are reported.
2. **Scorer path.** proc223 = E-0206's proc206 with the reference-class shortcut removed (E-0171 proc171.class_info copied the
   reference's Lean label when a candidate's class equalled the reference class) and a fresh per-class cache (not seeded from
   E-0171 / E-0206). Every credited success has lean_source = candidate. Does not change the compared quantity; it removes a lookup.

3. **Frontier operationalisation.** Registered: hull of {BASE, SFT-SURV, SFT-MATCHED, SFT-FLOP} per-sample-count points at PREF's mean
   inference tokens. Ran: upper concave hull of each baseline's one-shot (mean tokens per output, mean success) point plus the no-answer
   point (0, 0), flat beyond its best point; per-theorem value = PREF_i − the same two-arm mixture of the baselines' theorem successes
   (weights from the full panel). k-sample points without a check cost k times the tokens at the same success, so they are dominated and omitted.
4. **gpt-oss-20b context row**: 1 draw per wording (2 per theorem), E-0171 gen_oss settings (T 1.0, reasoning medium, 16,384 cap), new seed tag.
   Not in any decision row.
5. **Concurrency**: 16 concurrent requests per arm client, 5 arm clients against one server per shard (80 in flight per GPU), to fit the
   GPU budget. No effect on scores (per-request seeds are fixed).
6. **FLOP convention**: the matched FLOPs use torch FlopCounterMode's convention (full L x L attention), calibrated in the smoke. Under a
   causal-half attention convention the sft_flop / PREF ratio would differ slightly; both arms are counted the same way.

## Facts noted
- Budget: registered 12 GPU-h. Used so far: smoke 1734050 (~0.2 GPU-h). Training ≈ 0.8 (pref) + ~0.7 + ~0.8 GPU-h. Generation is 52,000
  Qwen3-4B outputs (~3.9k completion tokens each in E-0206); at E-0206's 16-request rate it would take ~10 GPU-h per 10,000 outputs, so the
  5-arm shared server is needed; the GPU-h of the six gen shards is measured from their log stamps. A total above 12 GPU-h is possible.
- Wording 2 never appears in training (E-0171 design); chain-topology panel theorems share the training sources' topology but not their classes.

## Changed files outside the experiment
None. E-0171 / E-0206 / E-0167 code and data are read only (imported or copied into code/). Raw data under nlp_data/rloop_raw/E-0223/ (site rule).

## Problems / what a fix round needs
- None at launch. If a gen shard fails it can be re-submitted with the same lane command (`bash experiments/E-0223/code/gpu_job.sh
  E-0223-gen-sK-r gen K 6 8`); gen223 resumes from the existing rows.
