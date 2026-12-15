# Start packet — E-0160 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: diagnostic
- Target claims: C-0290
- Code change: small
- Depends on: none
- Actions: win → lock the measured frozen frontier for the trained-policy comparison; kill → retain valid rows and identify the frozen arm or accounting fault that needs repair before comparing training.
- Rival mechanism: A change in decoding can recover some of the same accuracy–token trade-off as a weight update. A future trained policy that improves beyond decoding must produce positive paired accuracy excess at a bracketed frozen cost.
- Threshold basis: Zero excess defines equal-cost frontier ordering. This ticket has no trained-policy promotion or kill threshold.
- Size: Reuse E-0147's 45 calibration problems from 15 families, with four generation seeds per arm, and 53 evaluation problems from 19 held-out families, with eight seeds per arm. Bootstrap families with paired seeds and problems intact. Report pre-scale \(2.80s_D/\sqrt n\) where compatible prior pairs or dry-run data support it, and realized precision on the held-out families. The pertinent paired noise is unknown. The registered fixed-price calculation does not size an accuracy-at-matched-cost test. Treat the table as descriptive and leave weakly resolved comparisons open.
- Inputs: `host/rloop/experiments/E-0147/inputs/` and `host/rloop/experiments/E-0147/code/`, `host/rloop/experiments/E-0112/code/` for the offline grading dependency, and the MathConstruct data and package under `../nlp_data/`. These project locations are visible locally. Verify `/SSD/huggingface/Qwen/Qwen3-4B` and its registered fingerprint on the execution host. Check for admissible frozen rows already produced by E-0147 before generating duplicates.
- Start from: The E-0147 generation and grading clients. Add an arm-level ledger that reconstructs deployed fork costs and reports actual measurement costs separately.
- One-item command: `python host/rloop/experiments/E-0147/code/e0147_gen.py gen cal --arm base06 --seeds 1-1 --probs "$B0_SMOKE_ID" --par 1` with `B0_SMOKE_ID` set to one calibration ID from the manifest and `POC_BASE_URL` pointing to the frozen server.
- Expected fields: Problem, family, split, seed, arm, checkpoint fingerprint, offline grade, source prefix, closure boundary, per-call usage, finish reason, cap or truncation, log probabilities, and cost provenance.
```predictions
- claim: C-0290
  metric: family_overlap_count
  group: split_integrity
  direction: below
  threshold: 1
  why: "Calibration and held-out evaluation must share zero source families."
```

## Jobs so far

- `20261205-125810_59eba3_one_item` rc=1 7s gpu_h=0.002017 executor=ssh log=`results/jobs/20261205-125810_59eba3_one_item.log`
  ```
  RLOOP_PROVENANCE host=f4f08a1bfc91 cuda_visible=7 gpus=0, NVIDIA RTX PRO 6000 Blackwell Server Edition;1, NVIDIA RTX PRO 6000 Blackwell Server Edition;2, NVIDIA RTX PRO 6000 Blackwell Server Edition;3, NVIDIA RTX PRO 6000 Blackwell Server Edition;4, NVIDIA RTX PRO 6000 Blackwell Server Edition;5, NVIDIA RTX PRO 6000 Blackwell Server Edition;6, NVIDIA RTX PRO 6000 Blackwell Server Edition;7, NVIDIA RTX PRO 6000 Blackwell Server Edition
  bash: line 1: cd: ~/SJ/POSTECH/nlp: No such file or directory
  ```
