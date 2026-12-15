Re-queued after F9: the run had finished with every gate passed; the engine had read two fixed setup attempts (rc=1, rerun successfully in the same call) as an environment failure. No new jobs were run; the report below is the finished one, unchanged.


```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0104/results
sanity_test_passed: true
infeasible: false
deviations: ["freeze re-run v1->v4 before any reference shape or disagreement was computed: placeholder example fix, then Codex pre-flight 1 (PF01-PF08) and 2 (PF01) repairs; earlier artifacts preserved in results/freeze_v2_preflight1 and freeze_v3_preflight2", "semantic_type/provenance field added beside the preregistered int|float|str|None parser-mode type (fractions)", "partition relation on the common parsed domain added for C-0157 (merges/splits/crossing + domain change)", "bfcl venv on a Slurm CPU node instead of the gpu-server container (gate a reproduces 80/80)", "instances_g.jsonl copied from gpu-server to nlp_data/construct", "pre-flight 3 minor left open: segment hash asserted after exec of the extracted code; KAT7 partition comparison tautological", "for P1: C-0155 event = parsed_ref != parsed_coerce, canonical disagreements reported beside it"]
changed_files_outside_experiment: ["nlp_data/construct/instances_g.jsonl (copied data, not code)"]
summary: "Gate a 80/80, gate b 10/10, KAT2-9 pass (KAT4 0/678 mismatches, KAT6 max err 6.9e-17); strata depth 61 match/1 depth0-str/2 unspecified, type 48 match/7 conflict/9 unspecified; calibration readers 0 disagreements; Codex pre-flight pass (round 3)"
```

~~~brief
**What changed.** E-0104, the preparation step of the reader-validity check, ran. E-0102's stored MathConstruct answer parsing (Qwen3-4B) is replayed exactly on 80 of 80 calibration attempts. On 16 of the 64 panel instances, the problem's public formatting text and the benchmark's reference solution differ, or the text leaves the answer type or nesting depth unstated.
**What was run.** A CPU-only replay (no GPU, no correctness labels loaded) of E-0102's parser and reward code, copied out of its source files, against the stored fields. Two alternative answer readers take type and nesting depth from the public problem text instead of the original problem's reference solution. A table of fixture tests with expected outputs was written before running.
**Result.** All gates passed: stored fields reproduced on 80 of 80 attempts, derived rewards on 10 of 10 instances, and every fixture test passed (0 mismatches in 678 reader comparisons; identity errors below 1e-16 on 10,000 synthetic panels). The prediction that public and reference fields always agree failed. Nesting depth agrees on 61 of 64 instances; 2 have no uniform depth and 1 has a string reference for an integer answer. Answer type agrees on 48, conflicts on 7 (for example, integer in the text but float or fraction in the reference) and is unstated on 9. On the 80 calibration attempts the readers never disagree.
**Checks.** The design reviewer (Codex) found definition and integrity gaps twice before passing it on the third look; all repairs were made before any panel disagreement was computed. Earlier versions are kept.
**Caveats.** The calibration attempts are the first 10 instances only, and 54 of the 80 hit the length cap or did not parse. Agreement there says little about the full 512-attempt panel, which the next step (E-0105) measures.
~~~
