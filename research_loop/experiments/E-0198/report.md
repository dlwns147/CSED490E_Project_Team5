status: done

# E-0198 report (fix round: pilot analysis + audit pack, L1 pair)

## Result: L1 sizing gate FAILS -> hold as imprecise (no evaluation run, DLER not started)
- Pilot (150 sizing problems, 6 shards sz0-sz5, all rc 0): 85 base-covered, 10 lost / 75 kept. Informative cells (both classes in one benchmark x base count stratum): 8 losses, 8 retentions, 19 pairs.
- Pilot stratified AUROC 0.579 (gain +0.079), source-stratified bootstrap 95% CI of gain [-0.50, +0.50] (analysis, 4000 reps); sizing bootstrap SD 0.230 (2000 reps).
- Projected sizes (2.80 x SD, projected losses / retentions in informative cells): n=300 MDE 0.410, 15.4 / 14.8; n=375 MDE 0.354, 19.7 / 19.2; n=450 MDE 0.318, 23.8 / 23.5. None meets MDE <= 0.05 and >= 40/40, so `choice = null`, `gate_pass = false` (results/sizing_L1.json). Prereg: "hold if informative cells are too sparse".
- Losses by benchmark: MATH500_L45 0/30 covered, AIME24 2/3, AIME25 1/2, OmniMATH 7/50.
- Sanity test (tied = 0.5, perfect = 1.0, tolerance 1e-8): pass (in sizing_L1.json and analysis_L1_sizing.json).

## Metrics written
results/metrics.json: qualified_pairs = 0, precise_failed_pairs = 0 (group length_vs_rarity). Neither is a verdict: no pair was evaluated or audited. results/per_unit.jsonl has the two count units plus per-pair rows (L1: qualified 0, precise_failed 0, gain 0.079). metrics_detail.json holds the pilot figures. code/finalize.sh regenerates these from analysis_L1_sizing.json (`_sizing` source).

## Audit pack
results/audit/L1_sizing_pack.jsonl: 245 items (170 parser disagreements, cap_hit_base 65, cap_hit_trained 1, sole_success_base 4, sole_success_trained 5). **Not judged**: no blind LLM review was run, because the gate failed and the pilot is not a verdict basis. If PI wants the pilot labels adjudicated, a fresh Claude session must judge the pack (the reviewer is an LLM).

## Jobs
Earlier (not redone): smoke jobs and pilot_L1_sz0..sz5 on gpu24 (rc 0, about 7.8 GPU-h total, results/jobs.jsonl). This round, CPU only: `pilot_size` (code/e0198_size.py L1) and `pilot_analysis` (e0198_analysis.py L1 --split sizing, then e0198_auditpack.py L1 sizing). Outputs: results/size_L1.out, an_L1.out, pack_L1.out.

## Deviations / notes
- Not run: L1 evaluation (up to 450 problems) and DLER pair, as the sizing gate did not select a size; this follows the prereg's hold rule, not a change to it.
- Engine note: the default `python` on the login node is 3.9, and `python -m rloop` fails with a SyntaxError (f-string with backslash, rloop/jobs.py:286). I used ~/venvs/rloop/bin/python for the job command. Engine untouched.
- No files changed outside experiments/E-0198/.
