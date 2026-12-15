# E-0240 · Small trained OR models as reference rows for the small-model tables (descriptive; D-045)

- Id: E-0240
- Gap: idea 1 now targets Qwen3-1.7B / 4B / 8B (D-045). E-0235 measures the trained OR baselines used before (OptiMind-SFT
  20B, LLMOPT-14B, SIRL-32B, ORLM-8B, STORM-4B, gpt-oss-120b); the small trained models released since (SIRL-Qwen2.5-7B,
  OptMATH-Qwen2.5-7B, PEARL-Qwen3-4B; verified in the 12-07 literature check) are not measured under our harness.
- Estimand: per task (OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128) and per model, accuracy and input +
  output tokens per problem (3 seeds averaged), strict reader + run_nlopt.correct against OR_CLEAN keys, beside E-0235's rows.
- Code change: small (E-0235's runners / wrappers / strict reader reused; no decision rule: descriptive, no predictions block)
- Inputs: experiments/E-0235/code (copy), its wrapper list and protocol; public weights: chenyitian-shanshu/SIRL-Gurobi (7B) or
  SIRL-COPT (7B) as available, OptMATH 7B (github.com/optsuite/OptMATH; weights if released), PEARL-Qwen3-4B
  (github.com/AuroraLHL/PEARL; weights if released). A model without public weights is recorded as infeasible with the URL.
- Protocol: as E-0235 (each model's published prompt / output format, same sandbox; COPT / Gurobi programs run where the solver
  is importable, else recorded; with and without the minimal objective-print wrapper, both reported; 3 seeds where sampled).
- Outputs: results/table_e0240.md per task; per_unit.jsonl; failure categories (E-0231 classifier) per model.
- Sanity test: (0) strict reader on 3 stored rows per model reproduces a hand-read value; (1) smoke 1 problem x task x model.
- Budget: 6 GPU-h; executor $12.
- Where (D-044 / D-045): gpu-server unified queue (process/gpu-serverq, lines placed with the small-model lines, before E-0234) + Slurm.
- Actions: reference rows in every small-model table (E-0239); not in any decision hull.
