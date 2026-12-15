# E-0238 · Small-model failure causes from STORED rows (descriptive, CPU only; D-042)

- Id: E-0238
- Gap: E-0236 generates new Qwen3-1.7B / 4B rows on the five tasks but its Slurm shards wait ~1 day; stored no-example rows
  for these models already exist (results/x3: opt_q17_* and opt_q4b_*: OptiBench full 605 `free` s1-3, OptMATH original
  `mip` s1-3, X6 pool `mip` / `think` s1-3), never classified by cause (user 12-07: "이미 이런 실험 결과를 해서 저장되있지 않나?").
- Estimand: per model (Qwen3-1.7B, 4B; Qwen3-8B / 32B-AWQ / gpt-oss-20b where the same stored files exist, as contrast)
  x stored set (OptiBench full 605 and its E-0232 third 202; OptMATH original; X6), the share of rows in each E-0231
  category, the top wrong API calls, and for E rows the auto sub-labels; THINK vs CHEAP where both are stored.
- Code change: small (analysis only; no generation; CPU; no decision rule: descriptive, no predictions block)
- Inputs: ~/SJ/POSTECH/nlp/results/x3/opt_{q17,q4b,q8b,...}_*.jsonl (read-only; list every file used and
  its row count), experiments/E-0231/code/classify.py + rerun.py (copy), experiments/E-0232/inputs/run_nlopt.py (correct(),
  keys; OR_CLEAN=1 where the set has clean keys, else the stored keys, stated per set), E-0232's strict reader.
- Method: classify every stored row with E-0231's classifier under the strict contract (a stored row whose stdout tail
  cannot decide the contract is re-executed in the sandbox, CPU job, 60 s / 4 GiB); for E rows the auto sub-labels; 20
  E-other rows per small model labelled by reading (seed 0), one-line quote each.
- Outputs: results/failure_table.md (per model x set: n, % per category A-F/X, accuracy), results/api_errors.md (top 15
  wrong calls per small model, with counts; compared with Qwen3-8B), results/think_vs_cheap.md (where THINK rows exist: per
  category of the CHEAP row, share the THINK row gets right, and THINK truncation share), results/eother_labels.md,
  report.md one page. No pooled number across sets.
- Sanity test: the classifier reproduces E-0231's labels on 20 stored Qwen3-8B rows (as E-0236 sanity 0).
- Budget: CPU only (one Slurm CPU job or login-node light runs); executor $8.
