## Summary

I reviewed two S1 proposals for thread T04. The thread tests C-0050, the hypothesis that the stored "printed by own code" provenance flag is censored because only the first 300 characters of each tool output are kept. I checked both against the code. Both correctly identify the cut: `z["outs"] = [o[:300] ...]` at `poc/tir_submit.py:190` and `poc/tir_native.py:196`. Both also correctly note that E-0040, the stored-attempt trace-discrimination study, recomputes Euler provenance from those cut prefixes (`poc/discord.py:76`). Neither candidate has a fatal flaw. Candidate B is more useful because it can actually be run: its free length check and its replay of stored code are executable now. Candidate A's single design depends on "authenticated longer responses", and the code suggests these were never stored for the Euler `tirsub3` rows. Both miss a zero-cost source of uncensored support that already exists in the stored data.

## A finding both candidates missed

In `tir_native.py:196`, `z["prov"] = provenance(z)` is computed **before** `outs` is cut to 300 characters. So every row from the native pipeline already contains both quantities for the same attempt:
- the uncensored support S, which is the stored `prov` field;
- the censored outputs from which P can be recomputed.

That gives an exact paired estimate of the missed-support rate (S=1 but P=0) with no replay and no archive recovery. It does carry a caveat. The two matchers differ: `provenance()` uses a regex with digit-grouping removal, while `discord.py` uses `RC.norm` on extracted numbers. A matcher-agreement control on uncut short outputs is therefore required. A mentions that the native `prov` field exists but sets it aside as "not interchangeable" instead of using it with a matcher control. B does not mention it. The synthesis should make this the first step, ahead of both B's Proposal 3 and B's replay.

## Candidate A

**Fatal flaws.** None that invalidate its conclusions. However, its only design depends on "original longer tool responses" for the E-0040 Euler panel (170 problems × seeds 1–6). The pipeline that produced those rows (`tir_submit.py`) writes only the 300-character prefixes, and A never checks whether any longer copy exists. The most likely outcome is therefore "infeasible". A does say it would record that honestly, but it offers no fallback. Given the directive history (several S1 rounds that failed to lock an executable design), this is close to fatal for the stage.

**Evidence problems.** None found. The OBS tags I checked match the code:
- the 300-character and 3,000-character cuts;
- the `[-200000:]` suffix retention in the native driver;
- provenance recomputed in `discord.py`.

**Fixable weaknesses.**
- No predicted magnitudes. The prediction table only says "zero" versus "some" missed support.
- No MDE (minimum detectable effect), even as a conditional. A argues that one cannot be given, but B shows that a binomial bound on the recovery rate can be stated in advance.
- A does not use the free observation that a stored output of exactly 300 characters marks a truncated output.

**Unique value (keep).**
- A clean separation of the information-loss layers: driver suffix, `Tool.call` head-and-tail shortening, and storage prefix. Because of these layers, even a "complete" tool response may not be the complete execution output.
- Retention modelled separately by correctness (q₁ and q₀), with the explicit point that a confidence interval on q₁−q₀ that contains zero does not establish independence.
- A boundary-split numeric token fixture: a cut can create a spurious partial match, which breaks the one-sided model P = S·B.
- Clear rules for infeasible versus imprecise versus falsified outcomes.

**Clarity.** The writing is dense but defines its terms. The "Competing predictions" table should include expected numbers.

## Candidate B

**Fatal flaws.** None.

**Evidence problems.** Its references to E-0017 and E-0018 hold up: C-0017 and C-0018 in the ledger record the Euler-only provenance increment, and the +0.016 nats figure appears in the claims file. The 0.62 pair accuracy for "printed by own code" on Euler matches the operator directive for E-0040. I found no fabricated citations.

**Fixable weaknesses.**
1. **Replay validity.**
   - Stored code is cut at 3,000 characters, and sessions are stateful.
   - The faithfulness gate (replay's first 300 characters must equal the stored prefix) cannot detect divergence that happens after character 300. Nondeterministic or time-dependent output past the cut would be counted as recovered support.
   - B should add a second gate: replay the 50 P=1 controls and also require identical full-output length across two replays.
2. **Wrong target for S.** B ignores the `Tool.call` head-and-tail shortening that A identified. "Full stdout" from a replay is not what the model saw. The synthesis must say whether S means "the answer was printed" or "the answer was shown to the model".
3. **Arbitrary decision thresholds.** The cutoffs separating H0 from H1 (recovery under 2% versus at least 5%) are not derived from any model. They should be tied to an effect that matters, for example the attenuation needed to change C-0017's increment by a stated amount.
4. **Assumed power.** The power statement assumes n ≈ 400 P=0 Euler attempts with code. That count was not measured. Proposal 3 should measure it first.
5. **Proposal 2 conflicts with the claim.** Regenerating with full logging costs 3–5 GPU-hours (an estimate), and B correctly limits it to the mechanism. That cost is unnecessary if the native-pipeline `prov` rows already give paired S and P.

**Unique value (keep).**
- Proposal 3, the free audit: the fraction of P=0 stored outputs that are exactly 300 characters long is a certified upper bound on missed support. Outputs shorter than 300 characters are complete, so those are true negatives. This could falsify C-0050 in minutes.
- The answer-offset pile-up diagnostic on P=1 rows.
- An explicit hypothesis that censoring depends on correctness (H2), with an example mechanism: long brute-force logs printed first.
- Concrete ledger consequences, including notifying T02 and T03.

**Clarity.** Good. It defines provenance, S, P, B and the family names at first use, and its numbers carry their sources.

## Head-to-head

B is more useful for the next step. Its zero-cost length audit plus its gated replay can be executed on the stored rows that produced the existing provenance claims. A's design most likely ends as "infeasible" because the longer responses do not exist. The synthesis should run, in order:
1. the native-row pre-cut `prov` versus recomputed P comparison, with a matcher-agreement control (missed by both);
2. B's exactly-300-characters audit;
3. B's replay, with A's layer separation, boundary-token fixture and q₁/q₀ framing added.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```