I checked the ledger, the graveyard and the code both candidates cite. Now I'll write the review.

# Phase B: blind review, S1 iteration 9

## Summary

Both candidates propose diagnostics about whether a self-check signal can turn the measured hindsight headroom into realised utility U (U = 100·accuracy − 0.5·thousands of tokens). Candidate A gives three proposals. Its top one is a paid, GPU-based pilot that measures how well a newly generated checker flags wrong stored answers. Candidate B gives one zero-GPU proposal: it re-scores an existing regex-based self-check detector, but against *recoverable* errors rather than all errors. Neither has a fatal flaw and I found no fabricated citations. Candidate A is more useful for the next step: it measures the quantity the operator's checker method needs, the TPR (true-positive rate) and FPR (false-positive rate) of a fresh checker. Candidate B adds one sharp correction that the synthesis should keep: the gain depends on the rescue-specific flag rate, not on the plain TPR. I am fairly confident in this ranking.

## Candidate A

**Fatal flaws.** None.

**Evidence problems.**
- The headroom figures (+7.14 / +2.85 / +6.45 U at K=2 over taking one attempt, from E-0035, the stored hindsight-headroom experiment) match the previous synthesis. The within-pair rate of 0.661 [0.545, 0.770] for shorter MathConstruct attempts matches C-0054. Both are supported.
- "276 instances (92 source clusters)": the bundle confirms the 276 but not the 92. The cheapest check is to count source prefixes in the loader.
- The parking lot says the G1 resource ladder is in the graveyard as G-0012 with no `revive_if` condition met. That is correct.

**Fixable weaknesses.**
1. **The "exact" gain model hides an assumption.** The full expression G = E[F·(100(Y2−Y1) − c2)] − E[C_v] is correct. Here F is the checker's flag, Y1 and Y2 are the correctness of attempts 1 and 2, c2 is the cost of attempt 2 and C_v is the checker's cost. But the "constant-rate" reduction to 100·P(Y1=0, Y2=1)·TPR silently assumes that the flag is independent of Y2 given Y1. A checker that mostly flags errors a retry also fails to fix would satisfy TPR > TPR* (the break-even rate) and still lose utility. The pilot should estimate the flag rate within each (Y1, Y2) cell, using a second stored seed for Y2. It costs no extra GPU time.
2. **The perturbed-answer control is not defined for MathConstruct.** MathConstruct answers are constructions (sets, sequences, graphs), so "a perturbed wrong answer" needs a fixed perturbation operator for each answer type. Without one, the control exists only on Euler.
3. **The hypothesis table only partly discriminates.** "Independent" and "shared misconception" both predict a high flag rate on perturbed answers. Only the silent-stratum J (J = TPR − FPR, on "silent" errors: normally submitted, printed by the attempt's own code, still wrong) separates them, and that count is unknown. A says so and makes counting silent wrongs the 0-GPU first step. That count should be a hard gate before any GPU spend.
4. **The run is not small enough to execute as written.** It needs about 1,300 checker calls on 446 first attempts, plus perturbation controls, plus a 20-problem planted test, all at a speculative 4–6 GPU-h. The directive warned that oversized designs failed to lock four times. A staged design would be safer: Euler first, then MathConstruct only if the Euler checkable fraction is at least 50%.
5. **Proposal 2 overlaps open question C-0055.** C-0055 asks for the visible/silent decomposition and the acquisition ceiling under the frozen submitted-status partition. Proposal 2 is the same accounting that E-0042 (the stored-row accounting run, recorded as infeasible as run) attempted. That is legitimate, because infeasible is not falsified, but A should say it is a re-run under the job wrapper and not new science.

**Unique value.**
- It measures checker TPR and FPR *separately for visible and silent errors*, which ties the checker directly to C-0049 (trace-only conversion is bounded by the visible fraction of errors).
- The answer-sensitivity control (run the checker on the true answer and on a perturbed answer with the same code) is the only design element anywhere that can tell a semantic checker from a surface one.
- TPR* is frozen from the E-0035 panels before any checker call.
- The MathConstruct grader is explicitly kept away from the checker, which prevents oracle leakage at test time.
- Proposal 3 is a random, blinded audit of discordant pairs with planted errors. It is a cheap precondition under project rule 14 (audit the grader before attributing any gain).

**Clarity.** Mostly good. "ASC-2" is defined only in the ledger-consequence bullet, not at first use. "C_v" and "c_A" are used side by side for overlapping costs.

## Candidate B

**Fatal flaws.** None. The proposal is narrow, but it is internally valid.

**Evidence problems.**
- The description of `checkgate.py` is accurate. It flags FAIL when the output of the last call containing "check/verify/valid" matches `False|fail|invalid|violat|Traceback`. That is an operational text signal, not a semantic verdict, as B says.
- B omits one fact: the script was written for **MCOP OWN sessions, seeds 21–23** (`results/x44/agg/mcop_OWN_s{s}.jsonl`), not for the OWN-EF `mcong_medium` seeds 1–12 panel that B targets. Whether those rows carry the `codes` / `outs` fields the detector reads is unknown. The cheapest check is to read one row's keys. B's "infeasible" outcome row covers this case, but the proposal should state it up front.
- The statement that `mcst_php.py` targets MathConstraint, not MathConstruct, is consistent with the file name. It is a correct and useful warning against substituting the wrong baseline.

**Fixable weaknesses.**
1. **It is arguably a test of parked C-0035.** C-0035 says some free trace signal converts headroom into held-out utility, and its status is parked. An existing in-trace self-check is a free trace signal. B says C-0035 "remains parked" but gives no reason why this test differs from un-parking it. The synthesis should say explicitly that it is a C-0035 sub-test, or justify the distinction (an execution-based signal versus a passive trace feature).
2. **The competing hypotheses are mostly outcome bins.** Rows 1 and 2 of B's table are "G > 2" and "G < 2", not mechanisms with different predicted patterns. B itself notes that row 3 is not exclusive. The decomposition into t01 (the flag rate on errors a retry fixes) and f10 (the flag rate on correct answers a retry would break) is where the discriminating power lies, and the table should be written in those terms.
3. **It answers a question the directive did not prioritise.** The operator asked for a stored-row pilot of TPR and FPR for a checker *the model writes for its own answer*. A legacy regex detector over whatever checks happened to occur inside a session measures a different, selected signal: it is present only when the model chose to check. That makes it a selection-biased proxy, which project rule 16 warns against.
4. **There is no MDE (minimum detectable effect) or plausible effect size**, so the power gate in rule 11 cannot be applied before the run. B is honest about this, but it means the proposal is not yet lockable.

**Unique value.**
- The rescue-specific decomposition G = 100·p01·t01 − 100·p10·f10 − E[F·c_b], where p01 and p10 are the probabilities of the transitions wrong→right and right→wrong between attempts. B also argues that ordinary TPR cannot stand in for t01 without a conditional-independence assumption. This is the most important correction to A's model and should go into the synthesis.
- The "dependence control" known-answer test: two synthetic populations with equal TPR and FPR but different t01 must give different utilities.
- Its extractor control cases (truncated output, exception, a check that precedes a changed final answer) are good.

**Clarity.** It is good overall. The headline outcome uses notation (t01, f10) before defining it, and the population (276 instances, 12 seeds) is described as it appears in code rather than in plain words.

## Head-to-head

A is more useful for the next step. Its top proposal directly estimates the checker TPR and FPR the operator's method needs, at an explicit cost, and its answer-sensitivity control can show whether the checker reads the answer at all. B's proposal costs no GPU, but it re-scores a regex detector on a panel it was not written for, and the signal is present only when the model chose to check. The synthesis should adopt A's Proposal 1 with B's rescue-specific term t01 replacing the plain TPR, staged so that it runs Euler first, gated on the 0-GPU silent-error count.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```