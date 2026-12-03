# Phase B blind review: iteration 38, stage S1, thread T03 (the "confident shortcut" hypothesis)

## Summary

I read both candidates against the logger code (`poc/lp_session.py`), the T03 claims, the iteration-36 decision, and the user directives. I prefer B.

- **Candidate A** proposes a zero-GPU fixture test of whether the logger's stored summaries can recover content-only confidence. Its facts are correct, but reading the code already settles the question, so the run would add almost no information.
- **Candidate B** proposes a fresh, fully logged panel of 4 attempts per problem. It removes the cause of the iteration-36 rejections and is the only design that can separate C-0053 from C-0089. It has real but fixable gaps: there is no power gate for the covariance that does this separation, its add-on P2 is confounded, and its pilot block will likely fail the gate.

Neither candidate cites any papers, so there is nothing to check for fabrication. I am fairly confident in this verdict.

---

## Candidate A: zero-GPU check of whether stored logger summaries can recover content confidence

### Fatal flaws
1. **The outcome is known before running it.** A asks whether two token-level records can produce the same stored summary but different content-only confidence rankings.
   - The logger (`lp_session.py`) keeps `token_logprobs[j+2:]`, drops `None` values, keeps the first 64, stores no token identities, and rounds each value to 3 decimals in `summary()`.
   - Any map that rounds and discards identities is non-injective. A collision that reverses the ranking can be written by hand in one line: two content values in the same 0.001 rounding bin, compared against a reference that sits between them.
   - So the "competing instrument accounts" in A's table are not competing hypotheses. They are deterministic facts about the code. The stage rule drops experiments whose outcome does not depend on which hypothesis is true, and this one fails that rule.
   - A partly admits this: "Finite fixture success does not prove general recoverability".
2. **It does not test any scientific claim in the thread's scope.** A says itself that it "does not directly discriminate C-0083, C-0093, or C-0053".
   - C-0083: wrong answers have higher final-message confidence.
   - C-0093: traces carry no within-problem information.
   - C-0053: a shared latent confident-shortcut mode.

   This is the fifth or later S1 iteration on this thread. The 12-03 directive explicitly says to "prefer fresh generation with full logging over more stored-row diagnostics". A goes the other way and offers no path to a pilot.

### Evidence problems
- The code observations are accurate. One small imprecision: rounding happens in `summary()`, not when `final_lp` is retained. This does not change the argument.
- A says two-attempt contrasts identify only "loading-times-mode-imbalance products". That matches the iteration-36 objection on record, so the observation tag is fair.

### Fixable weaknesses
- The test could be replaced by a short analytic proof, which costs nothing and is just as conclusive. A could then move straight to designing the fresh panel.

### Unique value
- **The structural-share identity** L_raw − Q = h·(μ_S − Q) is worth keeping as a known-answer check for any new logger. Here L_raw is the unrounded legacy mean, Q the content-only mean, h the share of structural tokens in the retained slice, and μ_S their mean log-probability.
- **Fixture coverage worth keeping:** `finish_reason="length"`, a missing final channel, and the 64-value boundary all make good unit tests for B's new logger subclass.

### Clarity
- "Legacy final slice", "admissible response" and "restricted endpoints" are never defined for an outsider.
- The outcome table says "Return to S1 …" without explaining what would be different the next time.

---

## Candidate B: P1, a fresh 4-attempt Euler panel with an internal-pilot gate, plus P2, a prefill-only probe that scores both answers

### Fatal flaws
None. Each of the four iteration-36 objections is resolved by removing its cause:
- The variance now comes from raw Q, not rounded proxies.
- The attempt count is fixed at m = 4 from the start, so the eligible population never changes.
- No stored-row alignment is needed.
- The detection and equivalence gates are separate and use the Bonferroni-adjusted z = 2.24. That value is correct for α = 0.05 split across two two-sided endpoints, and 3.08 = 2.24 + 0.84 is correct for 80% power.

### Evidence problems
- None of substance. B's description of the logger matches the code.
- The model algebra is right: if N = n − αM + ε and Q = q + βM + ε, the within-cell covariance is −αβ·Var(M | problem, correctness).

### Fixable weaknesses
1. **κ has no power gate, although κ is what makes the 4-attempt design worth its cost.** κ is the pooled within-cell covariance of tool-call count N and content confidence Q.
   - Only r_Q and D get gates. Here r_Q is the wrong-higher rate on content-only confidence, and D = r_L − r_Q is the gap between the legacy and content-only rates.
   - Rule 11 requires a computed detectable effect for the comparison that separates C-0053 (shared latent mode) from C-0089 (separate signals). κ is that comparison, and it has none.
   - The fix is to add a κ gate in block 1 at a prespecified material |κ|, or to label κ as descriptive only.
2. **κ < 0 has a cheap alternative explanation that B does not rule out.**
   - If attempts within one problem × correctness cell follow different solution routes (the subject of C-0091), and the route changes both the number of tool calls and how long the final message is, then N and Q can covary with no shared latent state.
   - Final-message length also feeds the structural share h, so it ties Q to the message's composition.
   - The fix is to condition on final-message length, or report κ within length strata.
3. **The gate will probably fail, and B could check this now at no cost.**
   - Euler accuracy is about 51.5% (ONE baseline). If 20–30% of problems are discordant, the full panel has about 35–50 eligible problems.
   - With δ = 2/(100·π_disc) ≈ 0.07–0.10, detection needs a per-problem SD ŝ of roughly 0.14–0.2. That is low for a tie-adjusted rate.
   - This is my own estimate, not a measured number. B should compute the expected eligible count and SD from the stored discordance rate in E-0040 (the earlier within-pair trace-signal measurement) before spending block 1. Otherwise its own stop rule is likely to fire.
4. **P2 is confounded and its known-answer check does not work.**
   - Δ = log p(a_W | trace_W) − log p(a_R | trace_W) compares summed log-probabilities of numeric strings with different token counts, so answer length confounds it. B should normalise per token, or condition on equal token length.
   - The proposed check edits the final answer and then teacher-forces it. But the scored prefix stops before the answer, so the edit changes nothing the check can see. A valid check would plant a value into the trace's last tool output and confirm that the probability of that value rises.
5. **Internal-pilot reuse.** Block 1 is used to set the gate and is then included in the final analysis. This is acceptable when only the variance is estimated, but B should say so explicitly.

### Unique value
- The 4-attempt design that makes κ identifiable and separates C-0053 from C-0089.
- Utility-anchored margins: δ is set from the 2.0-unit utility margin through C-0087's relation, gain ≈ 100·π_disc·(r − 0.5).
- A blinded audit that plants label flips into the evaluation (covers C-0094, evaluation errors).
- Measured baselines reported on the same attempts with accuracy, tokens and U: ONE (keep the first attempt), CONF-TAIL (tail-confidence selector) and ASC-2 (agreement baseline).
- A stop rule based on block-1 cost that is measured, not assumed.

### Clarity
- S_QR and S_LR are defined only "as in the iteration-36 model". They need restating here.
- "Blocks 40–43" (seed blocks) and "silent stratum" are not explained.

---

## Head-to-head

B is more useful for the project's next step. A's experiment answers a question the code already answers and leaves every T03 hypothesis untouched, which repeats the stored-row loop the 12-03 directive asked to leave. B removes the cause of the iteration-36 rejections, follows the pilot-tier process, and is the only design that can separate a shared latent mode from separate signals. Before locking, B needs three things: a κ gate, a length control for κ, and a fixed P2. A's structural-share identity should be added as a check on B's new logger.

```verdict
preferred: B
fatal:
  A: ["Instrument outcome is determined analytically by code inspection (rounding and identity loss make the summary map non-injective), so the experiment yields no information gain and discriminates no hypothesis", "Tests none of the thread's scientific claims (C-0053, C-0083, C-0093) and offers no path to the fresh-logging pilot the 12-03 directive requests"]
  B: []
fabrication_suspected:
  A: []
  B: []
```