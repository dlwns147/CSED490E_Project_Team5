# E-0237 · Natural-language (no-code) baselines on the five OR tasks (descriptive; D-043)

- Id: E-0237
- Gap: every idea-1 arm and every compared method writes and executes a solver program; whether code is needed at all for
  these models on these tasks (a model solving the problem in text, without any tool) is not measured on the five tasks
  under the same keys (D-043).
- Estimand: per model (Qwen3-1.7B, Qwen3-4B, Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ) x task (OptiBench third 202, MAMO audited
  656, BWOR 82, LogiOR 92, optc 128): accuracy and input + output tokens per problem of text-only solving, 3 seeds
  averaged, beside the same model's code arms (E-0232 / E-0236 CHEAP and THINK).
- Code change: new (generation + grading; no decision rule: descriptive, no predictions block)
- Inputs: experiments/E-0232/code (gen.py settings, launchers; copy), experiments/E-0232/inputs/run_nlopt.py (problem texts,
  correct(), OR_CLEAN=1), eval_ids.json; E-0232 / E-0236 code-arm rows (read-only, for the side-by-side table).
- Arms (seeds 1-3; same sampling settings and caps as E-0232 CHEAP / THINK; no tools, no code execution):
  - NL-CHEAP: non-thinking (Qwen3 no-think; gpt-oss low effort). Prompt: the problem + "Solve the problem by reasoning in
    text. Do not write code. End with the final numeric answer as \boxed{<number>}, or \boxed{No Best Solution} if the
    problem is infeasible or unbounded."
  - NL-THINK: the same prompt with thinking (Qwen3 think, 16k cap; q32b 32k; gpt-oss medium).
  - NL-SC-3: majority of the 3 NL-THINK answers (offline; ties -> seed 1).
- Grading: the last \boxed{...} of the final answer (after the thinking block); a number parsed as run_nlopt.value_of does;
  "No Best Solution" credited as in correct(); no box -> wrong. Same run_nlopt.correct tolerance and OR_CLEAN keys as the
  code arms. A response that contains code is graded the same way (code is not executed) and counted (share reported).
- Outputs: results/table_e0237.md per task: model, NL-CHEAP / NL-THINK / NL-SC-3 accuracy, out and in+out tokens,
  beside the same model's code CHEAP / THINK / SC-3 (E-0232; E-0236 for 1.7B / 4B); truncation share; boxed-missing share;
  code-in-text share. No pooled number in the main table.
- Sanity test: (0) the grader on 10 hand-made responses (boxed number, boxed NBS, no box, two boxes, box inside thinking
  only); (1) smoke 2 models x 2 tasks x 5 problems.
- Budget: 10 GPU-h; executor $15.
- Where (D-035): gpu-server GPUs with < 1 GB used immediately before start (E-0234 has priority), else Slurm
  -p RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64.
- Actions: reference rows for every idea-1 table; if NL-THINK >= code THINK on a task at lower cost, idea 1's code premise
  is reported as not holding there.
