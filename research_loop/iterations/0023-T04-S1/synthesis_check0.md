## Synthesis faithfulness check: thread T04 (C-0050, whether the 300-character output storage cut hides printed-answer support)

I checked `synthesis.md` against both candidates and both reviews, the directives, the ledger entry for C-0050 and graveyard entry G-0007. The synthesis is faithful. Each substantive item from candidates A and B is either kept, moved into a conflicts table with a resolving action, or dropped with the review objection that justifies dropping it. No speculation is upgraded to fact, and no claim is promoted. I found no blocking problems. I'm fairly confident in this verdict; the residual risks are minor and listed below.

### 1. Dropped items
- **Kept, with a reason given:**
  - Candidate B's replay is kept as an instrument check only. The reason given is review R2's fatal flaw: matching the first 300 characters does not authenticate the unseen suffix.
  - B's rescaling of earlier results by the retention factor is dropped because covariance attenuation does not carry over to odds ratios or log-loss (R2).
  - B's "fewer than 2% truncated negatives → falsify" rule is dropped because it bounds the wrong conditional probability (R2).
  - B's answer-offset pile-up prediction is dropped because censoring does not require it (R2).
  - B's binomial power claim (n≈400 attempts) is dropped because the count is assumed and the attempts are clustered by problem.
  - MathConstruct OWN-EF is dropped because those rows have no stored tool outputs (R2).
  - B's proposed new claim C-0082 (correctness-dependent retention) is covered by the "no promotion from a pilot" row.
- **Minor omission:** R1's extra replay gate (two replays must produce identical full-output length) is not mentioned. This doesn't matter, because replay is excluded as authentication for a stated reason.
- R1's native `prov` lead is kept, but not as the first step. The reasons are stated: the native and E-0040 matchers differ, and nobody has shown the native field exists for the target Euler panel. The disagreement goes to the conflicts table with a resolving check.

### 2. Distortion or misattribution
None found.
- The code facts (300-character and 3,000-character cuts, provenance recomputed in `discord.py`, native `prov` computed before the cut) are attributed correctly to the candidates and reviews, and are labelled as review findings rather than new measurements.
- The 170 problems × seeds 1–6 panel is called "inherited, unverified".
- The `/NAS/.../x44` archive is correctly qualified as "if accessible". `context/code_pointers.md` says it is not readable from here.

### 3. Conflicts
All five disagreements are turned into cheap resolving actions:
- whether replay can identify historical support;
- whether native `prov` is comparable;
- whether the length pre-filter means anything;
- whether earlier gains can be rescaled;
- whether the original longer responses exist at all.

None is settled by argument alone.

### 4. Review flags
All three of R2's fatal flaws in B are respected. R1's feasibility worry about A (the longer responses probably were never stored) is handled with a 30-minute search limit, after which the historical comparison is recorded as infeasible and the work falls back to B's fresh-logging design.

### 5. Machine-readable blocks
- The prereg is complete against `experiment_template/prereg.md`: hypotheses, design, seeds (≥3), known-answer fixtures, metrics, decision rule, budget and pseudocode are all present.
- No claim IDs are allocated, so the next free ID (C-0082) is not touched.
- No supported or refuted status is assigned. This matches the 12-03 directive that pilots never promote claims.
- The prereg does not give a numeric minimum detectable effect (MDE). It says this explicitly and limits itself to a finite-panel pilot. That is consistent with the pilot tier and with rule 11's "redesign, don't run" for any confirmatory extension.

### 6. Readability
- The body defines S (answer detected before the cut), P (detected in the stored prefix), Y (correctness), the retention factors q_y and the per-problem quantity D_i. It also explains E-0040, C-0017, C-0018, T02, T03 and G-0007 when they first appear.
- The brief is in English, has all its sections, contains no evidence tags or A/B labels, and explains C-0050. It says plainly that no experiment was run, that support is reasoning only, and that we don't know yet whether records exist, with the bounded search as the cheapest check.

### 7. Research overview
There is no `research-md` block, so item 7 does not apply.

```verdict
approved: true
issues: []
```