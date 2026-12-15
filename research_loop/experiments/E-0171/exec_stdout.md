```exec-report
status: done
gpu_h_used: 6.2
results_dir: experiments/E-0171/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "evaluation family counts 29/36/33/30 (only 35 distinct tree-bound classes admitted), total 128 kept", registered: "128 evaluation theorems, structure families unspecified", ran: "128 theorems, tree-bound 29, tree-imgbound 36, tree-proj 33, pair-proj 30", affects_decision: false}
  - {what: "teacher, training, smoke and dev GPU jobs were handed over with --sbatch-script (excluding broken node n63) and are not engine-measured; GPU-h estimated from log wall time", registered: "engine-measured jobs", ran: "6.2 GPU-h total estimate, evaluation/gpt-oss jobs measured by the engine", affects_decision: false}
  - {what: "gpt-oss-20b comparison row with its own sampling settings (T 1.0, medium reasoning, 16384 cap)", registered: "gpt-oss-20b one-shot", ran: "2 draws x 2 wordings per theorem", affects_decision: false}
  - {what: "hand audit read 40 of 127 student-disagreement cells plus 30 wording/gold pairs; programmatic parser covered all 552 wordings", registered: "up to 40 disagreements, 30 wordings", ran: "as stated", affects_decision: false}
changed_files_outside_experiment: []
summary: "Dev gate passed (s_D 0.239); veto student 0.244 vs valid-sample student 0.223 vs untrained 0.215 faithful Lean-verified one-shot on 128 theorems: gain +0.021 [-0.021, +0.066]; gain kill row met, win rows and frontier kill row not met; one training seed"
```

~~~brief
**What changed.** E-0171 (countermodel-veto self-training) ran in full: the veto student reaches 0.244 faithful, Lean-verified one-shot accuracy against 0.223 for the valid-sample student and 0.215 for the untrained model, a gain over the simpler filter of +0.021 [-0.021, +0.066].
**What was run.** Qwen3-4B (thinking mode) sampled 3,200 translations of 400 training theorems; two LoRA students were trained on 346 identical sources, one on a drawn well-formed translation and one on a drawn translation that no small graph disproves (same data size, 66 steps, one seed; target faithful share 0.595 vs 0.948). Both were evaluated one-shot on 128 theorems from premise structures absent from training (2 wordings x 2 draws), against the untrained model's one-shot and first-survivor sampling (caps 1-8, matched-cost mixtures) and gpt-oss-20b.
**Result.** The precision gate passed (dev s_D 0.239, MDE 0.059). Predictions: gain_vs_valid 0.10 predicted, 0.021 observed; its interval upper end 0.066 is below 0.10 (kill row met); the lower end -0.021 is not above 0; frontier gain +0.007 [-0.043, +0.054] (win row not met, frontier kill row not met). Tokens per theorem are 3,716 / 3,711 / 3,812 (untrained / valid / veto); the untrained frontier reaches 0.570 only at 16.9k tokens. Survival rose 0.229 / 0.238 / 0.264 while the faithful share among survivors stayed 0.94 / 0.93 / 0.93. Per family the veto minus valid gain is +0.106 on projection goals and -0.052 on tree-bound goals (both intervals include 0). gpt-oss-20b one-shot reaches 0.711 at 2,550 tokens. Training cost 1.5 GPU-h plus 1.76 GPU-h teacher sampling; about 6.2 GPU-h in total.
**Checks.** Known-answer tests, planted-gain recovery, false-statement veto, a wording audit of all 552 theorems and 40 hand-read student disagreements all passed; smoke check passed. Deviations (family counts, unmeasured early GPU jobs) do not change any registered row.
**Fix round 2 (logic).** (1) Figure regenerated: dark line = registered frontier (upper hull of the untrained one-shot and first-survivor points with the zero-token policy, same function as analyze171.py); caption names the answer-time check of first-survivor sampling (countermodel veto on the candidate statement alone, no reference, no Lean); student markers are point estimates without intervals. (2) Veto sanity test replayed strictly on CPU (code/veto_strict.py, results/veto_fixtures.json, fixture-level outcomes kept): a fixture counts only if it parses and the countermodel explicitly rejects it. Result: 60 of 60 genuine vetoes, 0 exceptions, 0 not vetoed, so the veto gate is unchanged and no registered row, number or decision changes. sanity171.py now applies the strict rule (pass true).
**Caveats.** One training seed; 54-56% of all outputs fail the structure guard in every arm, which bounds every success rate; the students barely moved from the base (KL 0.028 nats/token). Teacher-and-training cost is repaid only after about 133k deployed theorems for the veto student, never for the valid student. GPU-h of the early jobs are log estimates.
~~~
