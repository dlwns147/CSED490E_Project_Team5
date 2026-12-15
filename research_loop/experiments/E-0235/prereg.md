# E-0235 · Baseline models on the five OR tasks under the strict reader (descriptive; D-041)

- Id: E-0235
- Gap: idea-1 tables since E-0232 carry only same-model policies; the trained OR specialists and the larger general model
  used earlier (OptiMind-SFT, LLMOPT-14B, SIRL-32B, ORLM-8B, STORM-4B, gpt-oss-120b) were measured on other subsets, other
  keys or other readers (E-0228 common reader for OptiMind / LLMOPT only; inventory 1a-1e), so they cannot sit beside
  E-0232 / E-0234 per task.
- Estimand: per task (OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128) and per baseline model,
  accuracy and input + output tokens per problem (3 seeds averaged), graded by E-0232's strict reader (fix round 1) and
  run_nlopt.correct against OR_CLEAN keys.
- Code change: new (generation where rows are missing; re-scoring of stored rows; no decision rule: descriptive, no
  predictions block)
- Inputs: experiments/E-0232/code (strict reader, sandbox, gpu-server / Slurm launchers; copy), E-0228's specialist code and rows
  (gen.py run_optimind, OptiMind-SFT s1-3, LLMOPT-14B stored rows), poc/ wrappers for SIRL / ORLM / STORM named in the
  inventory (process/consolidate_idea1/inventory.md: 1a-1d), experiments/E-0232/inputs/run_nlopt.py, eval_ids.json.
- Models and protocol (each model's own published prompt / output format; its program executed in the SAME sandbox and its
  answer read by the SAME strict reader; a model whose published format ends in a solver call without a printed value gets
  the minimal published wrapper that prints the objective, the same for every task; list every wrapper):
  OptiMind-SFT (20B), LLMOPT-14B, SIRL-32B, ORLM-8B (greedy and sampled as published), STORM-4B (its TIR loop, 3
  samples as published, majority as its card), gpt-oss-120b (one program, medium effort, P_FREE / P_MIP as E-0232 THINK).
  3 seeds each where sampling is used; reuse a stored row only if prompt, model, settings and seed match (list them).
- Units: problem (1,160) x model x seed.
- Outputs: results/table_e0235.md (per task: model, accuracy, out tokens, in+out tokens, active-param x tokens, seeds),
  results/per_unit.jsonl, the reuse list, the wrapper list, per-task failure categories (E-0231 classifier) per model.
- Sanity test: (0) the strict reader on each model's 3 stored rows per task reproduces a hand-read value; (1) smoke 1
  problem x task x model through the production path.
- Budget: 16 GPU-h; executor $20.
- Where (D-035): gpu-server GPUs with < 1 GB used immediately before start first, else Slurm -p RTX6000ADA,L40S,A6000,RTXPro6000
  --exclude=n46,n62,n63,n64. E-0234 shards have priority on gpu-server if both wait.
- Actions: the table is joined to E-0234's per-task table as reported reference rows (not in any decision hull).
