# Phase B review: Iteration 19, thread T01 (Part B, label-free reinforcement learning), stage S1

## Summary

Both candidates agree on the first step. Before anything else, check whether the stored MathConstruct OWN-EF rows (276 instances × 12 inference seeds; OWN-EF is the stored inference recipe) contain the fields needed to compare attempts that ended the same way: exact finish reason, truncation flag, token counts and session lineage. That question is C-0080. Candidate A then runs the termination-matched shorter-attempt test (C-0073) in the same job if the census passes, and adds two cheaper follow-ups. Candidate B stops after the census. B is more careful, and it catches a real experiment-ID collision that A walks into. I still prefer A for the next step. B's design guarantees another iteration with no scientific observation, while the directives warn that another unexecutable S1 counts as a failure. Neither candidate has a fatal flaw or a fabricated citation. A has two weaknesses that must be fixed before it is locked.

I checked these facts in the bundle:
- `STATE.yaml` lists `active_experiment: E-0049` for the main thread, while T01 has `active_experiment: null`.
- C-0054 (the shorter-attempt signal) reads 0.661, with interval [0.545, 0.770].
- `context/code_pointers.md` says the full row set is only on gpu-server (`/NAS/.../results/x44`), and the local `results/` copy is partial.
- The old loader `poc/discord.py` behaves as both candidates describe. Line 96 overwrites rows by key, line 101 uses `int(z.get("out_tokens") or 0)`, and lines 75/89/101 reduce `finish` to `== "submitted"`.

---

## Candidate A: census, then the matched test, plus a reward-covariance screen and a gradient-alignment probe

### 1. Fatal flaws
None. The weaknesses below are serious but fixable, and none of them invalidates the ranking or the gating logic.

### 2. Evidence problems
- No citations are used, so there is no fabrication risk.
- "0.661 within-pair rate" matches C-0054 (problem-weighted, tie-adjusted rate from E-0040, the stored-attempt trace-discrimination experiment, under recorded labels).
- A tags its claim that the raw rows are absent locally to the results directory. That is consistent with `code_pointers.md`, which calls the local set partial.
- The slope predictions in Proposal 3 are tagged `[INFER]` but never derived. A says the slope of log a_i against log p(1−p) is about 1 under the replicator model (C-0081) and about 2 under the calibrated logit model (C-0071). That holds only if the reward's calibration ρ_i and the gradient norms do not vary with p. A does not state this assumption.

### 3. Fixable weaknesses
- **Experiment-ID collision.** A calls its experiment "E-0049-min". In `STATE.yaml`, E-0049 is already the main thread's active, locked experiment, and `prereg_locks.jsonl` holds a lock under that ID. Reusing the ID risks the engine treating the main thread's lock as approval of T01's design. It needs a fresh ID.
- **The label-audit bounds are undefined or vacuous.** A audits 60 of 3,312 attempts and reports the matched rate r_matched "under the two extreme assignments of unresolved labels." If every unaudited attempt counts as unresolved, the bounds approach [0, 1] and carry no information. There is also a deeper problem. Eligibility requires exactly one correct attempt in a pair, so flipping labels changes which pairs exist. "All favouring shorter" is then not obviously the extremum of a problem-weighted mean of per-instance shares. This is the same objection the checker raised against the median assignments in iteration 18, and A has moved it rather than fixed it. The fix is to define the bounds over the audited sample only, or to prove the extremum under label-dependent eligibility.
- **The power gate is anti-conservative and computed after the data.**
  - The plausible effect is 0.16, which is the *unmatched* C-0054 effect. If termination explains part of the signal, the matched effect is expected to be smaller, so this overstates the plausible effect.
  - The standard error comes from Phase 1's own bootstrap, so the MDE is known only after the endpoint is computed.
  - Better: compute the MDE from the eligible-pair structure after Phase 0, using recorded labels with outcomes masked or a planted 0.58 effect, before r_matched is read. Also declare a matched plausible effect smaller than 0.16.
- **Session lineage is censused but not used.** The matching stratum Z is (finish string, truncation flag), and pairs are never required to come from independent sessions. Project rule 16 says seeds that continue the same session are not replications. B handles this correctly.
- **Proposal 2:**
  - The modal answer is frozen from only 3 seeds. On problems with no repeated answer among those seeds, the mode is undefined, and A gives no tie rule.
  - The predictions table for C-0072 versus C-0081 fills both columns with "negative" for the wrong-mode cell. A admits the identity is algebra, so the only discriminating quantities are the two magnitudes, and A sets no thresholds for them.
- **Proposal 3:** p_i estimated from 8 samples is very noisy, and a regression on log p(1−p) with that noise will be attenuated toward 0. That weakens the "about 1 versus about 2" separation. A needs either a measurement-error correction or more samples per problem.

### 4. Unique value
- **Phase-gated single job.** The census and, conditionally, the matched endpoint run together, which saves an iteration.
- **Clear outcome table.** It keeps infeasible, falsified and imprecise apart, and it says an interval containing 0.5 is not support for C-0073.
- **Known-answer Plant B.** The rate depends only on the termination stratum Z, and the test checks that r_matched covers 0.5 while r_unmatched does not. This directly validates the matching.
- **Trace read-out.** For each matched pair it reports the token difference, finish string and tool-call count. That links to thread T03's shortcut-mode hypothesis C-0053 (wrong attempts as fewer tool calls and higher confidence) without redoing T03's work.
- **Proposal 2's S(MAJ)/S(GOLD) screen.** This is the only proposed zero-GPU measurement of whether the required TTRL-style majority-vote baseline can work at all on Euler. It should survive.

### 5. Clarity
- "The checker" is never defined. It is the preregistration reviewer whose objections came up in iteration 18.
- g_Y,i and g_R,i are not defined in Proposal 3. They are the gradients of expected correctness and expected reward for problem i.
- "Cov(R, e) audit" is used without saying that e is the recorded-minus-validated label error.

---

## Candidate B: a field census only (C-0080)

### 1. Fatal flaws
None. The census gives each competing explanation of feasibility a different observable outcome, so it is a legitimate discriminating diagnostic for a question-type claim.

### 2. Evidence problems
None found. Every `[OBS]` tag points to a file that supports it:
- the loader behaviours, in `discord.py`;
- the gpu-server-only mirror, in `code_pointers.md`;
- the E-0049 collision, in `STATE.yaml` and `prereg_locks.jsonl`.

B also correctly calls 276 × 12 "expected manifest dimensions, not newly verified counts."

### 3. Fixable weaknesses
- **No scientific endpoint, by design.** Even if every field is present, the project learns nothing about C-0073, C-0071 or C-0075 until a further registration and review cycle. The 12-02 operator directive says "a fifth unexecutable S1 is a failure," and the iteration-18 escalation complained about many diagnose rounds without a measurement. A conditional Phase 1, as in A, costs nothing extra if Phase 0 fails.
- **The matching key may be too strict.**
  - B requires documented separate session starts and matches on failure category and execution conditions.
  - If lineage was never logged, which is plausible for seeds run by filename, every pair becomes ineligible.
  - That outcome would be "infeasible," even though a lineage-agnostic analysis with a stated caveat could still be informative.
  - B should report the eligible-pair count under both the strict key and a relaxed key.
- **Little guidance for the next steps.** It offers no fallback panel and no path toward the majority-vote and gold-reward baselines that thread T01 must eventually compare against.

### 4. Unique value
- **The E-0049 ID collision.** This is a real process error that A repeats.
- **The row-level mapping rule.** Run-level metadata or a seed filename does not establish lineage or the absence of truncation.
- **A richer fixture.** It includes a continued session spanning two seed IDs and partial-file metadata. It also includes the invariance check that changing correctness labels must leave the eligible-pair list unchanged, which makes the pair population independent of the outcome.
- **Explicit accounting rule.** Missing costs must never become zero costs, and the report states whether fully charged tokens and U = 100·acc − 0.5·ktok can be computed.
- **A correct restatement of the iteration-18 objections.** Median assignments are not extrema, and within-stratum permutation does not preserve source-problem dependence.

### 5. Clarity
- The summary is clear. The LaTeX definitions of A_ij and K_ij are helpful.
- The table "Competing explanation for the current uncertainty" is clear.
- "Recorded failure category" is not defined, and the reader cannot tell which field it maps to.

---

## Head-to-head

A is more useful for the next step. It answers C-0080 in the same zero-GPU job and, only if the census passes, produces the first real measurement in thread T01: the termination-matched shorter-attempt rate that tests C-0073. It also queues a cheap screen of the required majority-vote baseline. B is more rigorous on the instrument but guarantees no observation this round. The synthesis should take A's structure and graft in four of B's elements: a fresh experiment ID, B's fixture with the label-invariance check, session lineage in the matching key (reported both strict and relaxed), and the rule that missing costs never become zero. It should also fix A's label bounds and compute A's MDE before the endpoint is read.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```