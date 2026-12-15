# E-0148 exec report
Question: among published Qwen3-4B answers (MathConstruct, 16 problems x seeds 105-136), is matching the plurality of the other seed-fold associated with higher correctness?
Run: `experiments/E-0148/code/plur.py` via `rloop job --gpus 0` (Slurm CPU, 69.5 s, 0 GPU-h). Data: 512 stored base attempts (E-0146); correctness = stored `correct_valid` (validated reader); `correct_orig` as secondary. Outputs: results/analysis.json, attempts.jsonl, per_unit.jsonl, metrics.json.
Deviations: none. Choices within the prereg: min plurality count 1 (literal) as primary; count>=2 reported as secondary.
See claude.md.manual.md for numbers.
