# E-0236 · Why small models fail on OR program synthesis (descriptive; D-042)

- Id: E-0236
- Gap: idea 1 now targets small models (D-042). E-0231 / E-0233 measured failure causes for Qwen3-8B, gpt-oss-20b and
  Qwen3-32B only: visible failures 56% / 13% / 20% of cheap rows, runs-but-wrong 14-18%. For Qwen3-1.7B and 4B (where a
  hand-written API card gave +44 / +31 pt on OptiBench, records 10-17) the failure mix on the five tasks, and which failures
  a repair or thinking removes, are not measured.
- Estimand: per model (Qwen3-1.7B, Qwen3-4B, Qwen3-8B; Qwen3-32B-AWQ as contrast) x task (OptiBench third 202, MAMO
  audited 656, BWOR 82, LogiOR 92, optc 128): the distribution of failure causes of no-example programs (non-thinking and
  thinking), and per cause the share a single repair fixes under each feedback type.
- Code change: new (generation for 1.7B / 4B; analysis; no decision rule: descriptive, no predictions block)
- Inputs: experiments/E-0232/code (gen.py, feedback.py, strict reader, lane / launchers; copy), E-0232 raw rows for Qwen3-8B
  and Qwen3-32B-AWQ (CHEAP / THINK s1-3, FB / PLAIN / REVISE / RESAMPLE first repairs), experiments/E-0231/code/classify.py
  (categories; copy), experiments/E-0232/inputs/run_nlopt.py, eval_ids.json.
- Generation (1.7B and 4B only; E-0232 settings, seeds 1-3): CHEAP (non-thinking) and THINK (thinking; 16k cap) on all
  problems; on each CHEAP visible failure, one repair each with FEEDBACK, PLAIN (stderr), REVISE (no execution detail) and
  a fresh RESAMPLE draw (E-0232 prompts).
- Categories (E-0231's, fixed): A API misuse (non-existent name, wrong signature, wrong enum; with the wrong call), B
  environment, C solver-status handling, D output contract, X other crash, E runs-but-wrong (auto sub-labels: integrality,
  objective sense, scale / units, constant offset; else E-other), F correct; plus T for THINK rows truncated at the cap.
- Outputs (per model x task, no pooled number in main tables): results/failure_table.md (CHEAP and THINK: % per category);
  results/fix_table.md (per category: fix rate of FEEDBACK / PLAIN / REVISE / RESAMPLE repairs and of THINK on the same
  problem x seed, with tokens); results/api_errors.md (top wrong calls per model with counts; does the error rate and the
  call set shrink with size); results/eother_labels.md (30 E-other rows per model sampled with seed 0, labelled by the
  executor: missing constraint, wrong coefficient / data reading, wrong variable domain, wrong objective, misread
  question; one-line quote each); results/size_trend.md (each category's rate vs model size, per task); report.md one page.
- Sanity test: (0) classifier on 20 stored Qwen3-8B rows reproduces E-0231's labels; (1) smoke 1.7B and 4B x 2 tasks x 5
  problems through the production path.
- Budget: 10 GPU-h; executor $20.
- Where (D-035): gpu-server GPUs with < 1 GB used immediately before start first, else Slurm -p RTX6000ADA,L40S,A6000,RTXPro6000
  --exclude=n46,n62,n63,n64; E-0234 has priority on gpu-server.
- Actions: the per-category fix table chooses what the small-model method must fix (and which feedback does it); the
  E-other labels say whether silent errors have a common, checkable cause.
