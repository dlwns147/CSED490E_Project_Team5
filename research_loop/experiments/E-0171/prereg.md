# Preregistration — countermodel-veto self-training versus valid-sample self-training

**In plain words**: A small model translates theorems into formal statements. We fine-tune one copy on its own well-formed translations and another on those that no small graph disproves, then ask which gives more faithful statements in a single try on new kinds of theorem.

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
- Question (one sentence): Does the countermodel veto add faithful one-shot accuracy beyond training on well-formed self-samples?

## Machine-readable predictions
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

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0314 (veto supervision helps) | survivor student beats valid student by at least 0.10 and beats the frontier | equal students (adaptation), or higher survival without higher faithfulness (reward hacking) |

## Design
- Generator: random statements in the teammate's language (matching, cover and subset premises; cardinality and endpoint-image goals, including conjunctions). Admit if veto-free, found by search and proved in Lean; do **not** require every premise to be needed. Deduplicate up to renaming.
- Splits: training (target 400), development (24), evaluation (128). Evaluation and development use premise-graph and goal structure families absent from training, and none of the E-0167 pool classes. Two fixed wordings per theorem; training uses the first only, so the second is an unseen wording.
- CPU gate first: if fewer than 400 / 24 / 128 theorems are admitted, report infeasible.
- Teacher: untrained Qwen3-4B, 8 samples per training theorem, E-0170 settings.
- Manipulated: training target. For each source having both a valid sample and a survivor, take one uniformly drawn target from each set (full thinking plus statement; no truncated outputs). The sets overlap by design.
- Controlled: same sources, one target per source, same epochs, optimizer steps, seed and length limit; total target tokens of the two arms matched within 5% (report both).
- Before training: compute q_V and q_S on training sources and record the predicted gap λ(q_S − q_V) as a function of λ.
- Baselines on the evaluation theorems: untrained one-shot; untrained first survivor at caps 1–8 and their mixtures (with-check); gpt-oss-20b one-shot. If gpt-oss-20b cannot be loaded, state the gap; the larger-model comparison then supports no claim.
- Cost: all inference tokens charged; Lean and search time reported. Teacher generation and training are reported separately with the number of deployed theorems needed to repay them.
- Grading: equivalence grade is primary, strict beside it. Report unresolved or small-model-only labels both ways. Claude hand-audits all grader disagreements between students up to 40, plus 30 wordings and gold statements, before reading arm totals.
- Known-answer tests: E-0170's T056 tests pass; a planted 0.10 paired gain is recovered by the analysis; a false statement is vetoed.
- Smoke: 2 theorems through generation, grading and Lean, and a 10-step training run.

## Metrics
- Primary: gain_vs_valid (with 95% interval) and frontier_gain (student success minus frontier success at its mean tokens, frontier recomputed in each bootstrap).
- Secondary: survival rate, faithful share among survivors, tokens, structure failures, truncation, no-faithful-survivor versus proof-search failure, results by wording and structure family.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| all win rows met | veto supervision helps | supported on this family only after audit | confirmation |
| a kill row met | no worthwhile veto-specific gain, or student below frontier | refuted in this scope | stop this method |
| neither | imprecise | unchanged | report; one redesign only with a stated repair |
| generator, precision or sanity gate fails | infeasible | unchanged | report why |

## Budget
- Max GPU-hours: 14 (about 3,200 teacher samples at roughly 4–6 GPU-h, scaled from E-0170's 0.78 GPU-h for 512; training and evaluation the rest), in independent shards.
- Max wall-clock: 36 h

## Pseudocode
```
generate and admit theorems; split by structure family; freeze manifest
known-answer tests; smoke
teacher samples on training theorems; build the two target sets; record q_V, q_S
train two LoRA students
development: all arms, grading, s_D; apply precision gate
evaluation: students, untrained 8-sample stream, larger model
grade, search, Lean; hand audit; frontier and bootstrap
```
