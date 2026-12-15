**Verdict: OK to lock.** I found nothing in the four checks that would change the decision. I could only read the prereg, p1.md, p1_sanity.md and the cells table. The code (`gen267.py`, `analyze_e0267.py`) and `power_spec_seed1.md` are not in this folder. Where a check depends on them, I relied on the sanity results and p1.md's statements.

1. **Cost accounting.** It is the same for every arm.
   - The cells table shows input plus output tokens for all six arms.
   - SPEC's cost includes the generated spec and the longer prompt.
   - FB-1>T charges all three stages (sanity: 330 in, 77 out, exact match).
   - SPEC+FACT-1 and CHEAP+FACT-1 charge both stages, also an exact match.
   - No arm's cost is dropped.

2. **Arms against the prereg.**
   - SPEC uses CHEAP's sampling, cap and low effort, with the registered instruction appended.
   - The gpt-oss FB stage uses the E-0258 CHEAP settings (effort low, cap 8,192), and the prereg says to label it as an adaptation.
   - Spec compliance is poor for q8b (36/131 on MAMO and 4/40 on OptiBench). That reflects how the arm behaves, not a deviation from the prereg.
   - The new rows differ from the stored baseline rows in two ways. They ran on RTX 3090s, and q8b used max-model-len 32768. Prompts and caps stay well below that length and sampling is unchanged, so I see no bias.

3. **Evaluation split.**
   - Development and evaluation IDs are disjoint by construction.
   - The split reproduces E-0266 `p1_split.json` for MAMO and OptiBench, and p1.md says this is asserted.
   - BWOR, LogiOR and optc use the registered hash rule.
   - No SPEC evaluation generation was run.

4. **Decision table.**
   - The sanity decision fixtures cover INVALID, ESTIMATE ONLY, WIN, KILL and HOLD, including the bounds exactly at zero and at 5 pp.
   - The frontier is checked against the analytic chord to 1e-10.
   - The replay of the stored baseline rows (342 rows) has 0 mismatches.
   - `--mde` takes `power_mde.json`, so the table can be applied to the code's outputs as written.

```result
ok_to_lock: true
blocking: none
notes:
- q8b|logior|SPEC+FACT-1 gets MDE 2.6 pp from only 18 development IDs, with most arms near 5% accuracy. The prereg says a degenerate distribution cannot certify resolution, so confirm the analyzer's degenerate flag lets this cell reach WIN or KILL. Otherwise treat that cell as ESTIMATE ONLY.
- SPEC+FACT-1 uses the vendored `module_index.json.gz` and the gs07 sandbox venv, not the E-0258 container library set that the stored CHEAP+FACT-1 rows used. Differences in checked-fact rendering could shift SPEC+FACT-1 against CHEAP+FACT-1. Report this in the verdict record.
- The gpt-oss FB-1 rows carry no per-row `ran_on`. Runtime is only in `run_meta.json`, which is not copied into the project. Copy it in before cleanup.
- The SPEC prompt was motivated by E-0266 p6/p7 trace readings, which may include evaluation IDs. This affects only prompt provenance, not the split.
</parameter>
</invoke>
```
