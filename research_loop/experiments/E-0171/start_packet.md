# Start packet — E-0171 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: poc
- Target claims: C-0314
- Code change: new
- Depends on: none
- Actions: win → confirm on a second theorem family and a second training seed, then try a second training round; kill → drop countermodel-veto training (use the simpler valid-sample filter if both students gain) and return to C-0299
- Retry because: none
- Rival mechanism: domain and output-format adaptation. It predicts that both students gain about equally. Reward hacking predicts that the survivor-trained student has higher survival but no higher faithful rate on the same theorems.
- Threshold basis: 0.10 is the smallest one-shot gain over the simpler filter judged worth the veto machinery. With 128 theorems and an assumed paired s_D of 0.35 (not yet measured on this panel), MDE = 2.80 × 0.35 / √128 = 0.087.
- Size: unit = evaluation theorem (non-isomorphic; bootstrap clustered by theorem, with structure-family results shown); 128 theorems, 2 wordings, 2 draws per wording per student. One training seed, so results are conditional on that seed. Precision gate: measure s_D on 24 development theorems; if 2.80 × s_D / √128 > 0.10, do not evaluate and report infeasible.
- Inputs: `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0170/code/`, `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0167/code/pool.py`, `~/SJ/POSTECH/nlp/poc/sft_lora.py`, `~/SJ/POSTECH/nlp/poc/start_server.sh`, `~/SJ/POSTECH/nlp/poc/slurm/job.sh`
- Start from: E-0170 code (generation, guard, veto, grading, search and Lean) and `poc/sft_lora.py`. New: theorem generator with two wordings; training-data builder. The LoRA script must render prompts exactly as `gen.py` does (raw Qwen3 chat format, thinking on), not with thinking off.
- One-item command: none
- Expected fields: per theorem, wording, arm and draw: finish reason, prompt and completion tokens, structure status, veto, strict and equivalence grades, unresolved flag, search result, Lean result
```predictions
- claim: C-0314
  role: win
  metric: gain_vs_valid
  group: veto_student
  direction: above
  threshold: 0.10
  why: "The veto adds a gain large enough to justify it."
  p: 0.3
- claim: C-0314
  role: win
  metric: gain_vs_valid_ci_low
  group: veto_student
  direction: above
  threshold: 0.0
  why: "The gain over valid-sample training is resolved."
  p: 0.35
- claim: C-0314
  role: win
  metric: frontier_gain_ci_low
  group: veto_student
  direction: above
  threshold: 0.0
  why: "The student lies above the measured frontier at its token count."
  p: 0.55
- claim: C-0314
  role: kill
  metric: gain_vs_valid_ci_high
  group: veto_student
  direction: below
  threshold: 0.10
  why: "A worthwhile veto-specific gain is excluded."
  p: 0.35
- claim: C-0314
  role: kill
  metric: frontier_gain_ci_high
  group: veto_student
  direction: below
  threshold: 0.0
  why: "The student loses to sampling the untrained model."
  p: 0.12
```

## Code the prereg names (outline)

- `experiments/E-0167/code/pool.py` (214 lines)
  23: def specs():
  34: def nsym(s):
  43: def build(spec, scheme):
  79: def lst(xs):
  83: def english(spec, scheme, st):
  125: def analyse_and_prove(row, do_lean=True):
  137: def main():
  164: def freeze():
- `~/SJ/POSTECH/nlp/poc/sft_lora.py` (87 lines)
  13: class TailTrainer(Trainer):
  15: def __init__(self, *a, **k):
  19: def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
  31: def arg(name, default):
  35: def main():
  53: def collate(batch):
- `~/SJ/POSTECH/nlp/poc/start_server.sh` (18 lines)
- `~/SJ/POSTECH/nlp/poc/slurm/job.sh` (68 lines)
  35: cleanup() {

## Earlier attempts

- earlier attempt kept in `experiments/E-0171/attempts/attempt-1`
