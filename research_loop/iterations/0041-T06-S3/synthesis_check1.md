## Phase C′ faithfulness check: synthesis for C-0101 (iteration 41, thread T06)

**Summary.** I compared `synthesis.md` against both candidates, both reviews, the ledger index, the graveyard, `RESEARCH.md` and the literature table. The synthesis is faithful. It keeps both reviewers' fatal-flaw findings as dropped items with reasons: B's invalid unconditional tail-covariance falsifier, B's unsupported six-mechanism power claim, and A's underpowered screen, shown by the 0.008 detectable effect against the 0.0054 residual. It does not promote any SPEC item to FACT. I am moderately to highly confident in this verdict. I could not run the engine's verify step or check the ledger's evidence rules, so I checked the claim and refs blocks only by eye.

### Checklist

| # | Result |
|---|---|
| 1. Dropped items | No substantive item was dropped without a reason. Thresholds, B's checker/format hypothesis and the cap-trend gates are merged or dropped in the "Dropped" table. B's accuracy-neutral compression, wrong-mode, optimizer, capability-floor and difficulty hypotheses all survive. |
| 2. Distortion | None found. I re-derived the wrong-mode result (A′ = −q_m·A, q_m′ = q_m(1−q_m)), the family-transfer identity, the law of total covariance, and 0.5 × 0.0054 = 0.27 points. All match. The priors match each candidate's. B's "medium-high" optimizer prior is kept only as disputed. The misattributed FACT tag for hard-problem reversal is demoted to speculation, as R1 and R2 asked. I fetched the abstract of 2504.05185 (Concise Reasoning via RL), and the synthesis's "efficient RL training" wording is supported. |
| 3. Conflicts | Each disagreement in the conflict table has a concrete resolving action with a cost. None is settled by argument. |
| 4. Review flags | Both reviews' fatal flaws and the supervision accounting for ShorterBetter and L1 are handled. The version-specific 54% MathConstruct figure is handled. The missing historical artifacts are kept as attributed reports, not verified facts. |
| 5. Blocks | The C-0103 line is valid JSON and uses the correct next free id. The threads block is well formed. All refs titles match the candidates' lists. |
| 6. Readability and brief | The brief has no evidence tags, JSON or A/B labels, and it is in English. It explains its IDs and states "no training benefit is established." The body is dense but self-contained. |
| 7. Research overview | All four "established" items (C-0042, C-0054, C-0058, C-0031) are ledger-supported with audited experiments. All 12 graveyard topics are listed. Nothing hypothesized is presented as known. |

### Non-blocking notes

- **Unverifiable source.** The first paragraph tags `[OBS:check_feedback.md]`, which is not in the bundle. It reads as feedback from an earlier check round. A reader cannot verify it, so the tag should be dropped or the file named.
- **Missing caveat on C-0054.** The ledger's C-0080 notes that the E-0040 loader zero-filled missing token counts and collapsed finish reasons. That bears directly on a shortness signal. The overview and brief should add one sentence saying so.
- **Missing solution spaces.** The "if true" solution-space lines are absent for difficulty-dependent harm and shared-parameter interference. A's and B's versions of them were dropped without a stated reason.
- **Notation and terms.**
  - The body reuses `A`, `M` and `K` for different quantities, though each is defined locally.
  - "Dr. GRPO" is never explained.
  - T01 is not described at first use.
  - The A/B/R1/R2 labels are never introduced in the body.
- **Weaker items.**
  - The diagnostic-versus-confirmation family split appears only in the overview, not the body.
  - The refs id `arXiv:2502.10197v1` is not in the plain `arXiv:<id>` form and could trip the engine's verify step.
  - C-0103 has sign predictions only, with no quantitative effect. The synthesis says this openly.
  - The threads block names C-0103 as the key hypothesis although the shortlist ranks it fifth.

```verdict
approved: true
issues: []
```