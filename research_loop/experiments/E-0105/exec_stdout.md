E-0105 ran (CPU only), with P0 (E-0104) passed and its hashes asserted. On E-0102's 512 attempts, the public-schema readers change no parse status. Every reward-contrast coefficient is exactly zero, so all endpoints are negligible with zero width. Details are in experiments/E-0105/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0105/results
sanity_test_passed: true
infeasible: false
deviations: ["review stage extended after the label-free hash to record checker evidence on the 6 canonical-disagreement rows (coefficients file unchanged, hash asserted; recorded t08_p1.py hash predates the edit)", "no Y* adjudication needed: zero rows with nonzero coefficient", "C-0155 event = parse-status disagreement parsed_ref != parsed_coerce (per E-0104 pre-flight), canonical disagreements reported beside it", "bfcl venv on a Slurm CPU node; gate a 512/512"]
changed_files_outside_experiment: []
summary: "512 rows: 0 parse-status disagreements (coerce and valid), 6 canonical-only disagreements on 2 instances; all coefficients for T_F, T_R, W_R, T_M exactly 0 -> [L,H]=[0,0] negligible; majority 62 identical / 2 canonical renaming; C-0157 0/18 eligible; C-0162 non-evaluable (|D_v|=0)"
```

~~~brief
**What changed.** E-0105, the reader-validity comparison, ran. On E-0102's 512 Qwen3-4B MathConstruct attempts, reading the answer's type and nesting depth from the public problem text instead of from the original problem's reference solution changes no attempt's parse status. So the label-free rewards are identical under both readers.
**What was run.** A CPU-only replay of the benchmark's answer parser under three readers: the benchmark's own, one that coerces to the public format, and one that strictly validates it. It is followed by frozen, label-independent coefficients for four reward contrasts: finish, shortness, shortness within a finish state, and majority vote.
**Result.**
- Parse-status disagreements: 0 of 512 for both public readers.
- Rows parsed by both readers: they differ only in representation on 6 attempts of 2 instances (the same digits as text versus integers).
- All four reward contrasts are exactly 0, with no uncertainty. The coefficients do not depend on labels, so no answers needed hand-grading.
- Majority-vote groupings are unchanged on all 64 instances.
- Against the predictions: the "no meaningful difference" hypothesis (C-0155) is met on this panel; the positive-contrast (C-0156), negative-contrast (C-0163) and majority-merge (C-0157) hypotheses failed; the validator-share hypothesis (C-0162) cannot be evaluated (no disagreements).
**Checks.**
- The replay reproduced all 512 stored parses.
- Every frozen hash from the preparation step was asserted.
- As separate evidence, for the instance whose reference is a string (public text: integer), the benchmark's checker accepts only the string form and errors on the integer form. Those attempts are wrong answers under either form.
**Caveats.**
- 393 of 512 attempts hit the 16k token cap and only 25 of 64 instances have any parsed attempt, so the comparison rests on 97 parsed attempts.
- The result is specific to this panel and model.
~~~
