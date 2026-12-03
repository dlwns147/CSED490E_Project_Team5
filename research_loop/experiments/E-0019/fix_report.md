# Fix report, round 1 — E-0019 (Claude, 2026-12-02 03:32 UTC)
- poc/spec_agg_score.py vec(): a vector with any non-integer entry (an execution status) is invalid. A missing token count now raises instead of counting as 0. Re-run on gpu-server over the stored rows.
- Results:

| Quantity | Before | After |
|---|---|---|
| Original agreement | 56.4% | **54.5%** (one sequence had three identical error vectors) |
| REF agreement | 69.1% | 69.1% |
| Agreement difference | +12.7 [0, +25.5] | **+14.5 [+1.8, +27.3]** |
| Plurality-gain difference | −1.2 [−4.8, +1.8] | −1.2 [−4.8, +1.8] |
| pass@1 / pass@3 | — | unchanged |

- The registered exploratory direction holds.
- Withdrawn: the reading "remaining disagreements are no longer competing readings", which was not measured.
