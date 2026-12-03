## Phase C′: synthesis faithfulness check (iteration 7, S1)

**What I checked.** I read A, B, R1, R2 and the synthesis. I compared them against `claims.jsonl` (C-0044 to C-0054), `SCHEMA.md`, the prereg template, `refs.jsonl`, `matrix.csv`, `poc/headroom.py` and E-0035 `results.md`. I also fetched ALGO (arXiv:2305.14591) this session to settle the R1/R2 disagreement over its numbers.

### 1. Dropped items

- [OBS:synthesis.md §2, §3, §4] **A's ceiling is described as retained, but the prereg does not contain it.**
  - Three places say it survives: §2 ("Preserve A's interval propagation whenever this ceiling is reported"), the Conflict 1 row ("Claude computes E[V], the two cell contributions, and their uncertainty … part of the stored-row diagnostic"), and the Dropped table ("Its mathematics survives as a secondary diagnostic").
  - The prereg's Metrics section has no E[V], m₀, m₁ or A_Z. It also lacks A's synthetic known-answer cells (A_Z = 3, A_Z = 0, a boundary case).
  - So the action that resolves Conflict 1 is not actually registered.
- [OBS:synthesis.md §3] **Conflicts 2–4 get resolving actions that are never scheduled.** These are the synthetic heterogeneous-stratum factorization check, the matched-J/different-f verdict tables, and the gate-recovery check. Each is priced at 0 GPU-h, but none appears in the prereg or as an explicit deferral to a named later step. Conflicts that merely have a resolving action listed are not yet resolved.
- [OBS:reviews/R1.md] **R1's constructive fixes are dropped without a reason.** R1 asked to:
  - restate C-0047 with a realistic selector (r < 1), because its oracle-selector signature is already contradicted at the point estimate (E[V] ≈ +2.3/+2.2/+4.1 U);
  - replace A_early/D_p with fixed-r realistic-selector versions.

  The synthesis keeps the numbers but neither adopts these fixes nor says why not. As a result, directive class (b), pre-payment gates [OBS:process/directives.md, 12-02 E-0040 line], has no diagnostic at all in the executable core. A one-line disposition is needed.
- [OBS:reviews/R1.md] R1's silent-share break-evens for S₁ > 2 (Euler ≈ 0.40, OR ≈ 0.72, MathConstruct ≈ 0.32) are dropped. Yet the prereg says the "plausible margin" is unknown. [INFER] These numbers are exactly the plausible-margin input the power gate lacks.
- B's parking-lot items are omitted silently: OEIS-REF/AIME panels, and re-executing stored code as a 0-token checker. Out of scope, so not blocking.

### 2. Distortions and misattributions

- [FACT:arXiv:2305.14591] **The ALGO correction is accurate.** The abstract says "correct for 88% of the cases" without naming a benchmark. Section 4.3 gives 88.5% for LeetCode and 72% for CodeContests. Siding with R1 over R2 is therefore backed by verification, not argument.
- [OBS:~/SJ/POSTECH/nlp/poc/headroom.py:21,86,89-127] Manifest details the synthesis added that are not in A or B are grounded in the code:
  - the `euler`/`eulert` sets, `V.SETS` and `T.R`;
  - the cost-sensitivity rule (reprice zero-token or error rows at the family maximum).
- [OBS:E-0035 results.md] The KA-0 values (+7.14/+2.85/+6.45) match the stored results.
- I found no SPEC→FACT upgrades. B's plug-in table is correctly downgraded to "inherited approximations". The PROV2 caveat (unseen seeds, unpaired) is carried over from R1 accurately.

### 3. Conflicts resolved by argument

None outright. Conflicts 1–4 are each matched to a resolving action, but those actions have no registered home (see §1).

### 4. Review-flagged flaws

- R1's fatal flaw for A (an unreachable negative branch) is handled: A's ceiling is demoted.
- R2's three fatal flaws for B are handled: there is no universal checker exclusion, no J-only gate, and the cross-fit/D_p exclusions are dropped.
- R1's objection to the C-0056 threshold is handled: C-0056 is not registered.
- No fabrication is ignored.

### 5. Machine-readable blocks

- **The prereg is incomplete, and says so itself.**
  - It contains "Registration candidate, not an executed or locked experiment", "Numerical MDE and a defensible plausible margin are currently unknown", and "Claude must supply … the generator and analytic truths before locking".
  - Two required pieces are therefore missing: the KA-1 synthetic joint distribution and the power-gate threshold.
  - [OBS:STATE.yaml resolved_human iter 3–5] [OBS:process/directives.md] This repeats the E-0028 failure, where a self-declared non-lockable prereg was locked. It also breaks the operator rule that "a prereg that cannot be executed as written is a fatal flaw".
  - The decision rule's "Powered" branches depend on a margin that has not been specified.
- **The claims block uses an invalid evidence type.** C-0055's evidence uses `"type":"file"`, but SCHEMA allows only experiment|citation|log|reasoning. Separately, `"source":"B"` breaks the ledger's claude/codex/both convention; that one is minor.
- **Ids and statuses are fine.** C-0055 is the next free id. `kind: question`, `status: open` is valid, and there are no supported/refuted changes.
- **The refs block re-adds existing entries.** Both refs are already in `refs.jsonl` with `verified: true` (added_iter 0). This is harmless if the engine de-duplicates.
- **The matrix-csv rows are one column short.** They have 8 fields, but the header has 9 (`added_iter` is missing).
- [INFER] **The prereg names target claims it makes no predictions about** (C-0035, C-0047, C-0048, C-0054). It states that "no prediction … follows". Not blocking, but either trim the target list or add C-0049's derived bound. C-0049 states TPR ≤ v + f(1−v), and the ledger measures v directly.

```verdict
approved: false
issues:
  - "Prereg is self-declared non-lockable: freeze a concrete KA-1 synthetic generator (cluster counts per family, p_i distribution, P(Q), cost distribution, analytic S1/S0/pi_u truths) and a prespecified numeric power-gate rule (e.g. proceed for a family iff the variance-only simultaneous half-width z_{1-0.05/6}*SE <= a fixed X U), using R1's silent-share break-evens (Euler ~0.40, OR ~0.72, MC ~0.32) to justify the plausible margin; remove 'not executable/locked' language once done."
  - "A's ceiling is said to survive (sec. 2, Conflict-1 action, Dropped table) but is absent from the prereg: either add E[V], m_0, m_1, A_Z with A's kink-safe simultaneous-interval propagation and A's synthetic known-answer cells as registered secondary metrics, or state explicitly that it is dropped and why."
  - "Conflict-resolving synthetic checks (heterogeneous-stratum factorization, matched-J/different-f verdict tables, gate-recovery) are priced at 0 GPU-h but not scheduled: put them in the prereg's synthetic-control section or name the later step that owns them."
  - "Give an explicit disposition for R1's recommendations to restate C-0047 with a realistic selector (r<1) and to replace A_early/D_p with fixed-r realistic-selector cells; as written, directive class (b) (pre-payment gates) is dropped without a stated reason."
  - "claims-jsonl: C-0055 evidence type 'file' is not allowed by SCHEMA (experiment|citation|log|reasoning); change it to 'reasoning' (or 'log' with a path), and use a ledger-conventional source value."
  - "matrix-csv rows have 8 fields against a 9-column header; append added_iter (7). The refs-jsonl entries duplicate existing verified refs and can be omitted."
```