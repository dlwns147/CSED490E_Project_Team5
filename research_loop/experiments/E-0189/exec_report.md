# E-0189 exec report - adjudicated supply for paired proof certification (fix round 1)

**Outcome.** The released miniF2F local_step_delete frame does not support the planned 88 eligible families. Under the primary adjudication (pass 1), 12 of 32 sampled families are eligible; the one-sided 95% upper confidence bound on the eligible families in the 113-family evaluation frame is 58 against the target of 88, and the one-sided 95% lower confidence bound is 29. These are confidence bounds from a hypergeometric sample, not a known count of eligible families. 0 GPU-h, 0 model tokens.

## Who adjudicated (no qualified human reviewer)
No qualified human reviewer was available, and none is claimed. The preregistered requirement of a qualified independent reviewer is therefore not met. Pass 1 was done by Claude (an LLM), which also ran this experiment, so it is not independent of the run. To reduce this, a second blinded pass was added: a fresh LLM session (a Claude subagent started with no access to the keys, the pairing, pass-1 labels or the hypothesis) received only the shuffled proof texts with their problems and the 32 English/Lean statements, under the preregistered strict rubric (E-0163 judge rubric: valid only at 7/7 with no substantive gap). Its prompt, packet, raw reply and keys are stored (results/pass2/prompt.txt, packet_given_to_pass2.json, agent_reply.json; sha256 prompt bde321e3..., packet c65ef86e..., reply 607448a4...). The pairing of an original and its edit remains recognizable from the shared problem text in both passes. This is also an LLM adjudication, not a human one.

## Blinding and traceability
- Sealed keys recovered from nlp_data/rloop_raw/E-0189 (mode 600): proof_key_sealed.json sha256 e6b34b55d63aa0a20705920467222592b8ee8ec794989ffc47bd2b163704771c; pass2_key_sealed.json sha256 6af683c72436efd3ac934ff5c9ac286c1a7670c23ef45729099c312c36bd8d16.
- Verification: all 64 pass-1 items and all 64 pass-2 items hash-match the frozen original or variant text of their theorem pair (0 and 0 mismatches), each of the 32 sampled pairs has exactly one original and one edited item, and the 32 names equal the manifest's sample.
- code/finalize189.py now computes the outcome from the blind labels (proof_labels.json, pass2/agent_reply.json) through the keys; it no longer reads the unblinded pair file.

## Staging, join and sample (unchanged)
Public files staged in nlp_data/rloop_raw/E-0189/src: GitHub data/minif2f.jsonl at commit f7acb5cdae29f95d897ce9672d585911331c2f54 (sha256 e6781db16d9765787468bd5cc84496f39b8a02c193b3756803b0768b1c070e84); RobustPABench local_step_delete miniF2F parquet at HF revision 56f5728ccd4faa115cd502e6742d2fd9ff434db9 (sha256 71b29171e6a8ceeed8813d744478b61da3ce3fa0ae763b33e1c63f0d190166a9). 129 rows, 128 joined, 125 families, 12 development families reserved, evaluation frame 113, sample 32 (seed 20261205). Smoke and fixtures passed (results/smoke.json, smoke_check.json). Eligible = original valid, edited copy has a material gap, header faithful; ambiguous counts as ineligible. All 15 headers of the pass-1 proof-eligible pairs compile under Lean 4.15 / Mathlib.

## Results under the four rules (one-sided 95% confidence bounds, frame 113, sample 32)
| rule | eligible of 32 | lower bound | upper bound | upper < 88 |
|---|---|---|---|---|
| (a) pass 1 (primary, reported in metrics.json) | 12 | 29 | 58 | yes |
| (b) pass 2 | 9 | 20 | 47 | yes |
| (c) conservative: eligible only if both agree | 9 | 20 | 47 | yes |
| (d) liberal: eligible if either says so | 12 | 29 | 58 | yes |
No rule moves the upper bound past 88 (largest is 58), and no lower bound reaches 88. The statement-review status for pass 1 covers the 15 proof-eligible pairs only; pass 2 reviewed all 32 statements.

## Agreement between the two passes
- Proof item labels (64 items, V/G/A): Cohen's kappa 0.727, agreement 84.4%; confusion (pass 1 > pass 2): {'A>A': 6, 'A>V': 2, 'G>A': 3, 'G>G': 14, 'V>A': 5, 'V>V': 34}.
- Pair eligibility (32 pairs): kappa 0.789; confusion {'0>0': 20, '1>0': 3, '1>1': 9} (pass 2 found no pair eligible that pass 1 did not).
- Statement faithfulness on the 15 pass-1-reviewed headers: kappa 1.000, confusion {'0>0': 3, '1>1': 12}.

## Caveats
LLM adjudication only, one fresh session as the second pass; the second pass is the same model family; reviewer minutes are not meaningful for either pass (shell-clock lower bounds only).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0189/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "No qualified independent human reviewer: pass 1 is Claude (the executor), pass 2 is a fresh blinded LLM session; neither is claimed as qualified or independent of the run beyond blinding", registered: "qualified reviewer independent of the edit", ran: "two LLM adjudications; four eligibility rules (a)-(d) reported; no rule moves the upper bound past 88 (max 58)", affects_decision: false}
  - {what: "Single-deletion check is character-level (edited text = original minus one contiguous span); 129 of 129 pass", registered: "verify the single deletion", ran: "character-level test", affects_decision: false}
  - {what: "Pass-1 statement review covered only the 15 proof-eligible pairs; pass 2 reviewed all 32", registered: "statement review of the shared header", ran: "as stated", affects_decision: false}
  - {what: "Lean header compile check on the 15 pass-1 proof-eligible headers only", registered: "Lean check of headers", ran: "15 of 15 compile", affects_decision: false}
changed_files_outside_experiment: []
summary: "Pass 1: 12 of 32 eligible, one-sided 95% upper confidence bound 58 families vs target 88 (lower 29); pass 2: 9 (47); both: 9 (47); either: 12 (58); kappa 0.73; no rule crosses 88."
```
