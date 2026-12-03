# Blind review: Stage S1 (diagnose), thread T03 (C-0053: the latent confident-shortcut hypothesis)

## Summary

Candidate A is not a proposal. It is a two-sentence status note about a background file search, so it has nothing to review on substance. Candidate B proposes one zero-GPU feasibility diagnostic for C-0083, the claim that wrong attempts have higher final-message confidence within same-problem pairs. I checked B's code observations against `poc/lp_session.py` and `poc/tir_dispute2.py`, and they hold. B is the only usable candidate. Its main weakness is that it settles a measurement question and does not discriminate between hypotheses about behaviour, and it leaves out one concrete bias mechanism that its own code reading points to.

---

## Candidate A

**Fatal flaws.**
- A does not answer the stage. S1 asks for up to three ranked experiment proposals, each with target claims, a prediction table, a setup, a sanity check, GPU-hours and ledger consequences. A gives none of these. All it says is that "a background file search … has finished" and "doesn't change the proposals I already gave". Those proposals are not in the candidate file, so nothing can be evaluated or carried into the synthesis.

**Evidence problems.** A has no tagged claims. It mentions resting on "the record in `PREREG_DIFF.md`" but makes no checkable claim based on it.

**Fixable weaknesses.** None can be fixed in place, because the content is missing. This looks like an output-capture error: the final turn of an agent was saved instead of its answer.

**Unique value.** None.

**Clarity.** An outsider cannot tell which proposals A means or what the search was for.

---

## Candidate B

### What B proposes
B proposes a diagnostic of 2 CPU-hours and 0 GPU-hours with no model calls. It would establish whether the stored `final_lp` field can measure the confidence quantity that C-0083 intends. It would use only initial Euler attempts from seed pairs 14/15 and 16/17, hand-built fixtures with known answers, and a separate report for each failure kind. It also corrects how the power gate of the later correctness test is computed.

### Verification of B's code observations (I checked each one)
- **`final_lp` construction** (`lp_session.py:44–46, 53`). The logger finds the last `<|channel|>` token followed by a token beginning with `final`. It takes log-probabilities from position j+2 onward, drops `None`, keeps the first 64, and rounds to 3 decimals in `summary()`. No token identities are stored. **Confirmed.**
- **Text clipping** (`tir_dispute2.py:108`). It stores `"final": fin[k][-2000:]`, the *last* 2,000 characters, while `final_lp` keeps a *prefix*. **Confirmed.**
- **Finish-reason literal.** The solver initialises `self.fin = "stop"`, copies the raw `finish_reason`, and flags `s.fin != "stop"` (line 108). The previous synthesis's pseudocode filtered on `r.finish=="normal"` (`prev/synthesis.md:151`). On these writer fields that filter would make every row ineligible. **Confirmed. This is a real bug in the previous prereg design and the most valuable single finding in either candidate.**

### Fatal flaws
None. B is explicit that the diagnostic cannot establish or falsify the shortcut mode itself, so it does not overclaim.

### Evidence problems
- None fabricated. B cites no papers, and its OBS tags point to files whose contents match what B says.
- One mild overreach. B says the intended statistic is a mean over final-message "content" positions and treats recovering that as the goal. C-0083's ledger statement, however, already defines the endpoint as the mean "over its retained tokens (at most the first 64)", which is the logger-defined statistic. B's second outcome row ("only the logger-defined rounded statistic is recoverable") is therefore what the claim already tests, not a fallback. B should say so, otherwise the diagnostic looks more necessary than it is.

### Fixable weaknesses
1. **It does not discriminate between hypotheses.** S1 asks for experiments whose outcomes differ between competing hypotheses. B's prediction table contrasts measurement explanations, not C-0053 against its alternatives. That is defensible as a precondition, but B should say which competing hypotheses about behaviour (for example confident shortcut, length confound, or boundary artefact) the eventual test would separate.
2. **A concrete confound is left unstated.** B's own reading of line 46 implies that, because the slice starts at j+2, the token after `final` (normally `<|message|>`) is probably included. That token is near-deterministic, so its log-probability is about 0 [INFER]. A token with a log-probability near 0 raises the mean more when the message is short. Using B's formula, the bias is about b/(m+b)·(0 − Q_content) for m content tokens. If wrong members write shorter final messages, this artefact alone could produce C-0083's "reversal" [INFER]. This is the cheapest discriminating check available: compare the within-pair rate with and without dropping the first retained value, stratified by final-message length. That check would turn B's feasibility study into a genuine S1 discrimination. Note that the `<|message|>` inclusion is an inference from token layout, not something verified on stored rows. The cheapest check is to inspect `L.tokens[j+1:j+3]` on one fixture.
3. **The non-identifiability fixture is trivial.** Two complete records that produce the same summary but different content means are non-identifiable by construction, so passing that test shows little. A stronger known-answer check would feed one real stored row with known token identities through the writer and require byte-identical `final_lp` output.
4. **Power repair is described but not computed.** B rightly says that tie counts alone cannot supply the covariance between the two seed blocks of one problem. It then proposes "an independent planning panel or an explicitly conservative variance bound" without giving the bound. The conservative bound is cheap to state. A tie-adjusted pair score lies in [0,1], so its per-problem variance is at most 0.25. With n problems that gives MDE ≤ 2.80·0.5/√n, which is about 0.20 at n ≈ 49 problems. B should state this and compare it with the number of eligible problems.
5. **C-0082** (more tool calls identify the right attempt among normally finished, submitted pairs) is set aside correctly. B should still note that the same `"stop"`/`"normal"` bug affects C-0082's eligibility filter.

### Unique value (should survive into the synthesis)
- The `"normal"` versus `"stop"` filter bug in the previous pseudocode.
- The prefix-versus-suffix mismatch: `final_lp` keeps the first 64 tokens, while the stored text keeps the last 2,000 characters.
- Keeping the three outcomes apart: *infeasible on these artifacts* is distinct from *falsified*.
- Problem-level averaging, with both seed blocks resampled together.

### Clarity
B is mostly clear. It introduces "S1's bounded statistical design" and "planning panel" without definitions. The fixture design would be easier to follow with one worked numeric example.

---

## Head-to-head
B is the only candidate that can be used. It finds a verified bug that would have zeroed the eligible set of the previous design. It also identifies a real mismatch between the stored measurement and the claim, at no GPU cost. A contains no proposals. The synthesis should adopt B, restate C-0083's endpoint as the logger-defined statistic, and add the boundary-token and length-stratified check so the step actually discriminates between hypotheses.

```verdict
preferred: B
fatal:
  A: ["No proposals present: the candidate is a status note about a background search and answers none of the S1 requirements"]
  B: []
fabrication_suspected:
  A: []
  B: []
```