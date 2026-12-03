## Summary

I read both candidates against the bundle and checked the project record they rely on (`docs/prereg/PREREG_DIFF.md`, `host/rloop/pilots/P01/README.md`, `poc/restart_confirm.py`). **Candidate B is clearly more useful.** It is built on the experiment that already exists for this target. That is E-0100, the confirm-tier RESTART run on fresh Euler seeds 21–26. RESTART caps each attempt at 38,000 tokens, stops at the first attempt that submits an answer, and allows at most two attempts. In E-0100 it gained +2.65 accuracy points [+1.57, +3.82] over one attempt for +3.75k tokens.

Every E-0100 and P01 number in B that I checked matches the record. B does have two reasoning errors that the synthesis must fix. **Candidate A** is careful and well cited, but it reasons as if RESTART had no result and no definition. So four of its six hypotheses explain a shorter-attempt selector rather than RESTART's termination-restart mechanism. I am confident in the ranking. I am less sure that B's preferred hypothesis is right.

---

## Candidate A

### Fatal flaws
1. **It misses the target's own evidence.** A says "the supplied claim contains no supporting experiment" and that "the packet names RESTART but does not specify its executable policy." The bundle's `context/INDEX.md` points to the computation record. That record defines RESTART (cap 38k tokens, stop at the first submitted attempt, at most 2 attempts). It also reports E-0100: RESTART − ONE (one attempt) = +2.65 points [+1.57, +3.82] for +3.75k tokens. Its trace counts are 778 rotations completed at attempt 1, 104 at attempt 2, and 138 never completed. The record states that the whole gain comes from replacing unfinished first attempts. `knowledge/prereg_locks.jsonl` also carries the E-0100 lock. As a result:
   - **H1 (suffix deletion)** and **H2 (length predicts correctness among completed answers)** explain a keep-the-shorter selector. RESTART does not use one: it selects on submission status alone.
   - **H4 (resetting shared execution state)** does not apply to RESTART as run. In `poc/restart_confirm.py` the two attempts are independent fresh seeds (seed i, then seed i+1) truncated offline at 38k. No state is shared, so a "reset" contrast has nothing to compare.

   S3 asks for hypotheses that explain the target observation. A explains an effect RESTART does not have and leaves the measured one (+2.65 points from unfinished first attempts) without a dedicated mechanism. Only H3 (termination) comes close.
2. **No quantitative predictions (project rule 12).** A's predictions are signs or identities: "β > 0," "rate equals 1/2," "g ≤ 0," "pathwise answer identity." None gives a number the proof-of-concept could contradict. Rule 12 asks for "a derived, quantitative prediction." The data needed for numbers were available (see flaw 1).

### Evidence problems
- **The citations check out.** arXiv:2505.17813 ("Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"), arXiv:2508.15260 ("Deep Think with Confidence") and arXiv:2304.09797 (PHP) are all in `refs.jsonl` as verified. I did not re-verify A's attribution of the sequential stopping rule to Section 5.3 of 2505.17813, but it is consistent with the paper's design.
- **The MDE was computable.** A says "the supplied packet provides no suitable variance estimate … a numerical MDE … would be invented." The E-0100 interval gives one: half-width ≈ 1.13 points, so s_D/√n ≈ 0.57 and the minimum detectable effect is about 1.6 points at n = 170 problems. The refusal is honest given what A read, but A did not read far enough.

### Fixable weaknesses
- **H1 is an implementation check, not a hypothesis about the world.** "Identical selected answers when the decision-irrelevant suffix is cut" is true by construction under the stated conditions. It belongs in a known-answer test.
- **The headline measurement is costly and undecided.** It is a fresh paired generation run with no GPU-hour or power estimate, even though 0-GPU replays on fully logged fresh rows (seeds 21–26) can test most of the table.

### Unique value (keep in the synthesis)
- **The novelty constraint.** The successor "stop attempt 2 once it can no longer be the shorter one" is sequential short-m@k from arXiv:2505.17813. So it is a baseline, not a contribution. B only says it "dominates ALWAYS-SHORTER by construction" and misses this.
- **The matched-cost mixture frontier F(k).** A defines it as a linear program over measured arms, with the gap g = A_candidate − F(K_candidate). It also warns that mixture-weight selection must be done on separate data.
- **The rescue-minus-harm identity** ΔA = P(S=1, Y₁=0, Y₂=1) − P(S=1, Y₁=1, Y₂=0), which needs no independence assumption.
- **H6's audit decomposition**, which splits recorded-versus-validated differences into a label term ε and a cost term m. It also notes that auditing only favourable disagreements cannot bound the artifact.
- **The DeepConf point.** Online DeepConf includes per-prompt warmup, which must be charged. A stored terminal-confidence selector does not measure online DeepConf.

### Clarity
The prose is clear. However, "the supplied packet provides no …" appears repeatedly where the record does supply the material, which would mislead an outside reader about what is known. The `brief` block says "six explanations remain plausible" but never mentions the measured E-0100 gain.

---

## Candidate B

### Fatal flaws
None. The errors below are serious, but the measurement B selects (M3) would itself expose them.

### Evidence problems (checked against the record)
- **All E-0100 numbers match** `score_20261202192942.log`: ONE 50.7% @ 10.53k tokens, RESTART 53.3% @ 14.28k, ASC-2 54.1% @ 27.09k, ALWAYS-SHORTER 51.9% @ 21.06k. The trace counts 778/104/138 and the 242 unfinished first attempts also match.
- **All P01 numbers match** the P01 README: Euler chose (38000, 2), MathConstruct chose (12099–38000, 3), PHP 59.4% @ 23.54k, GATE-NC 82.1% @ 7.05k. "ALWAYS-SHORTER 82.3%" on MathConstruct is in the E-0047 table of `PREREG_DIFF.md` (82.3% @ 10.33k).
- **The code reading is correct.** ONE scores the final answer regardless of finish status and is uncapped. RESTART scores attempt 1 only if `finish == "submitted"` and tokens ≤ 38,000 (`poc/restart_confirm.py`, lines 39–51). So the lenient-reader bias does run against RESTART, as B says.
- **The arithmetic checks out.** ICC = (0.135 − 0.056)/0.181 ≈ 0.44. The Beta(0.31, 0.98) moments reproduce E[ρ] = 0.240 and E[ρ²] = 0.1375. E[ρ²(1−ρ)] ≈ 0.041. The MDE is 2.80 × 2.25/3.92 ≈ 1.6 points. The ONE/ASC-2 mixture at 14.28k gives 51.5%.
- **Citations.** I recognise doi:10.1016/0020-0190(93)90029-9 as Luby, Sinclair and Zuckerman, "Optimal speedup of Las Vegas algorithms," *Information Processing Letters* 47(4), 1993, but my automated lookup was not run, so this is a recollection. B's "Sources" list includes a Crossref link for a different DOI (10.1007/3-540-57785-8_163). That is a citation-hygiene slip, not evidence of fabrication; the synthesis should cite only the IPL DOI. arXiv:2401.10480 (ESC, "Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning") is correct.

### Fixable weaknesses (two are substantive)
1. **The ICC evidence is assigned to the wrong hypothesis.** B counts ICC ≈ 0.44 "against H1." But the ICC measures how much the non-submission probability ρ_i varies *between* problems. H1 is a claim about the *within-problem* submission hazard. Luby-style restarts help exactly when a problem's own run-length distribution is heavy-tailed, and that is fully compatible with a large ICC. H1 and H2 are not exclusive. The ICC supports H2's "difficulty marker" component without counting against H1. Only the stratified hazard in M3 separates them, so the prior ranking "H2 medium-high, H1 low-medium" rests partly on this error.
2. **A lower bound is used as a point estimate.** The 104 rescued answers are right at a rate of at least 27/104 ≈ 0.26, because the net gain of 27 rescues also absorbs ONE's lenient credit on unfinished attempts. B then uses q ≈ 0.26 as a point value, both in the "2.5× less likely" claim and in H2's +1.0-point prediction for a third attempt. That prediction is therefore a lower bound. The comparison with 0.66 for finished attempts also mixes problems of different difficulty. B's own falsifier ("the same problems' ordinary finished attempts") is the right comparison, but B does not apply it to its supporting evidence.
3. **Overlapping rotations.** The 1,020 "rotations" are 6 cyclic pairs over the same 6 seeds per problem. Each attempt appears once as attempt 1 and once as attempt 2. The moment estimates stay unbiased, but the effective sample size is 170 problems, and any interval on the ICC or Beta fit must bootstrap over problems.
4. **H6's Euler prediction rests on unchecked tabulation.** It relies on "13.5% of rotations where both attempts run away cost up to 2 × 38k." That is 138/1,020 ≈ 13.5%, but it assumes those attempts hit the cap, and B itself notes that cap hits were never tabulated.
5. **The successor's accuracy is already known.** "Stop attempt 2 once it can no longer be the shorter one" selects exactly as ALWAYS-SHORTER does. Ties keep the incumbent, as in line 53 of the code. On Euler, its accuracy is therefore fixed at 51.9%: 1.4 points below RESTART and only +1.2 over ONE. It can matter only on MathConstruct. B should have said so, and should have named it as sequential short-m@k (see A's unique value).

### Unique value (keep in the synthesis)
- **It anchors the analysis to E-0100 and P01**, including the decomposition 242 unfinished → 104 rescued → 138 never finished.
- **The model.** Gain = E[ρ_i(1−ρ_i)q_i] and cost = E[τ_i(1+ρ_i)], with an ICC and Beta fit derived from recorded counts.
- **H2's quantitative prediction.** A third attempt adds about +1.0 point for 3–5k tokens, which is at most 0.35 points per thousand tokens, below the ONE→RESTART slope of 0.71. This should be restated as a lower bound (see weakness 2).
- **H3, commitment failure,** with its forced-commit falsifier and the G-0002 counter-evidence. G-0002 is the graveyarded idea of giving timed-out Euler sessions 30 more minutes: it produced 0 hits in 84 replays.
- **H4**, the link between PHP and termination ("near to unknown" hints, fallback copying). It touches C-0085, the main thread's open question on hinted versus fresh second attempts on Euler.
- **H5**, the infrastructure or online-kill artifact, with a concrete finish-code test.
- **H6's family sign-flip prediction** for Euler versus MathConstruct.
- **The cheapest discriminating step**, M3, costs 0 GPU-hours on fresh, fully logged rows.
- **The demand for PHP on the same fresh rotations**, backed by the MDE argument.

### Clarity
B is clear and defines its IDs. Two passages should be reworded: "net of any correct answers ONE recovers," and the slope comparison "0.56 vs 0.71 points per thousand tokens," which uses token increments rather than absolute token levels.

### Evidence neither candidate used (for the synthesis)
P01's reward screen bears directly on A's H2 versus H3. On MathConstruct, the within-problem covariance between correctness and shortness rank stays positive *after controlling for termination state*: 0.0054 [+0.0007, +0.0101], against 0.0103 before. On Euler it is about 0. This is pilot-tier evidence that length carries correctness information beyond termination on MathConstruct but not on Euler.

---

## Head-to-head
B is more useful for the next step. It explains the effect that was actually measured (restarts recover unfinished first attempts) with quantitative predictions taken from verified counts. It also picks a 0-GPU-hour measurement (M3: a submission hazard stratified by problem, plus a replay grid over cap and attempt count) that separates its two leading hypotheses. A's hypotheses mostly target a selector that RESTART does not use, and they give no numbers. The synthesis should start from B. It should fix B's misassigned ICC evidence and its lower-bound q, and import A's three points: the successor is the prior work's sequential short-m@k, the matched-cost mixture frontier, and the audit decomposition.

```verdict
preferred: B
fatal:
  A: ["Ignores E-0100 (confirm-tier RESTART result on the exact target: +2.65 points over ONE, gain entirely from unfinished first attempts) and P01, so H1/H2/H4 explain a shorter-selector or state-reset effect that RESTART, as implemented with independent fresh seeds and submission-only selection, does not have", "No quantitative derived predictions (only signs/identities), violating project rule 12"]
  B: []
fabrication_suspected:
  A: []
  B: []
```