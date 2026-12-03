# Execution report — E-0042 STRAT-LEDGER (restricted silent-checker accounting)

**Summary.** Claude implemented the locked prereg in `poc/stratledger.py` (plus a descriptive trace supplement, `poc/stratledger_traces.py`) after four Codex pre-flight rounds. All known-answer suites passed with the registered 20,000 resamples, and the reproduction check (KA-0) matched the stored E-0035 headroom exactly. The input manifest was frozen on gpu-server and verified, then the analysis ran on stored rows only (zero GPU). Only OR passed the frozen power gate. Euler and MathConstruct are underpowered, so they have no intervals and no threshold decisions.

## Results (raw output: experiments/E-0042/results/run.log; manifest: results/manifest.json)
- **Euler:** power gate failed (SE 0.577 U, MDE 1.62 U > 1.0). S1 point estimate +2.83 U. H 7.14 = H_visible 3.43 + H_silent 3.70.
- **OR:** power gate passed (SE 0.163 U). S1 +2.18 U, simultaneous interval [+1.73, +2.64] → imprecise around 2 U. A_Z (submitted-status acquisition ceiling) 2.29 [1.66, 2.98] → imprecise. H 2.85 = 0.57 + 2.28.
- **MathConstruct:** power gate failed (SE 0.703 U, MDE 1.97 U). S1 point estimate +4.71 U. H 6.45 = 1.26 + 5.19.
- **Comparators, VISIBLE-REPLACE − ONE (descriptive):** Euler +0.28 U, OR +0.42 U, MathConstruct +1.07 U. The shorter-of-pair selector matches its algebraic reconciliation to within 1e-12 in every family.
- **Cost sensitivity:** no classification changed.
- **Traces:**
  - Generation truncation is rare.
  - Stored code was truncated at 3,000 characters in 9.5% of Euler rows and 1.5% of OR rows.
  - There are no lineage fields: the attempts are independent S0 seeds.
  - Logits are not stored.

## Deviations
- The trace reporting required by the prereg lives in a separate descriptive script that reads the same frozen inputs, so the KA-bound script stays unchanged. Codex accepted this in pre-flight 4.
- The bounded manual audit (up to 30 contributing pairs per family) has not been performed yet. The prereg requires it before substantive interpretation.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0042/results
sanity_test_passed: true
deviations: ["trace reporting in separate descriptive script poc/stratledger_traces.py (accepted at pre-flight 4)", "bounded manual audit not yet performed"]
changed_files_outside_experiment: ["poc/stratledger.py", "poc/stratledger_traces.py", "docs/prereg/PREREG_DIFF.md"]
summary: "KA suites and KA-0 passed; Euler and MathConstruct underpowered at the frozen gate; OR S1 +2.18 [+1.73,+2.64] imprecise; most hindsight headroom is in the silent stratum"
```

~~~brief
**What was run.** A zero-GPU accounting of where the hindsight headroom of two stored attempts sits. The split is between "visible" failures (the first attempt did not submit or shows no supporting printed output) and "silent" ones (a normal-looking wrong answer). The experiment also asks how much a perfect, free checker that catches silent errors could gain over taking the first attempt (S1, compared with a 2 U threshold).
**Result.**
- OR (2,596 problems): S1 = +2.18 U, interval [+1.73, +2.64]. That is imprecise around the 2 U threshold.
- Euler (170 problems) and MathConstruct (276 instances): too few problems for the registered precision. Their point estimates are +2.83 U and +4.71 U, with no decision.
- In all three families most of the headroom is in silent failures: Euler 3.70 of 7.14 U, OR 2.28 of 2.85 U, MathConstruct 5.19 of 6.45 U.
- Replacing only visibly failed attempts gains just +0.3 to +1.1 U.
**Checks.** All known-answer tests passed. The stored E-0035 headroom (+7.14 / +2.85 / +6.45 U) was reproduced exactly. The inputs were frozen by hash before the run.
**Caveats.**
- Recorded labels only; OR is known to have gold-label defects.
- The registered manual audit of the 30 largest contributing pairs per family is still to be done.
- Two of three families are underpowered.
~~~
