**What was run.** A fix round for the Euler failure diagnostic's instrument check. Nothing was run on Euler data.

**Result.** The rescue-rate interval fails because of rare groups, not because it is too narrow. When only 5% of first attempts fail, about 42% of simulated panels cannot form the interval at all. When it can be formed, it covers 95–96% of the time.

**Checks.** All command logs and the wrapper are now in the experiment folder. The stop rule was kept.

**Caveats.** The next design needs an interval that stays defined when a group is rare, plus the analysis-path fixes the auditor listed.

_E-0048 executed by claude. Codex audit: PASSED after 2 round(s); compute 0 GPU-h (self_reported). Interpretation happens in S8._
