I've read both candidates and checked their key numbers and citations against the claims ledger, the reference list and the directives. Here is the review.

# Phase B review: S2 problem discovery, iteration 11

**Summary.** Both candidates stay in the standard no-check setting, propose no methods, and cite only papers that `knowledge/literature/refs.jsonl` lists as verified. Neither appears to have fabricated anything. Candidate B is more useful for the next step. It adds two checks that cost almost nothing and that A lacks: whether the measured hindsight headroom is only sampling luck, and whether discordance mass rather than selector accuracy is the bottleneck. However, B's lead problem misstates the Euler evidence and has to be fixed before the synthesis uses it. A is careful and correct but narrow, and its first problem mostly restates questions the ledger already holds open.

---

## Candidate A

**1. Fatal flaws.** None.
- The information-timing bound A_F1 = E[(E[D|F1])+] ≤ H = E[D+] is correct (conditional Jensen).
- The selection ceiling P(selected answer correct) ≤ P(some candidate correct) is correct.
- The conclusion that independent-pool ceilings cannot bound PHP (Progressive-Hint Prompting) is correct.

**2. Evidence problems.**
- The E-0047 table matches the operator's directive: ONE (keep the first attempt) at 51.5% / 10.5k tokens, and the hindsight arm at 55.5% / 10.9k tokens.
- The four cited papers are all marked verified in refs.jsonl: arXiv:2508.15260, 2506.12721, 2407.21787 and 2304.09797.
- The CONF-TAIL (terminal-confidence selector) figures come from a pre-loop file, `docs/prereg/PREREG_DIFF.md`. These are within-pair accuracy of 0.79 and 0.70, and a utility difference of −0.87 [−3.34, +1.53] versus PROV2 (the provenance-based baseline). A labels them as unaudited, which is correct, but the synthesis should not lean on them.

**3. Fixable weaknesses.**
- **Problem 1 is not new.** It restates C-0047 (decision-relevant information arrives only after the second attempt is bought) and C-0057 (open question on the first-attempt partition ceiling). The only new element is swapping the shorter-attempt selector for CONF-TAIL. A says so itself.
- **It omits E-0040's positive Euler signals.** E-0040 measured which trace signals pick the correct member of a discordant pair (a pair where exactly one attempt is right). On Euler, "finished normally" did so 0.66 of the time and "printed by own code" 0.62. Both are directly relevant to whether usable selection information exists on Euler.
- **No gate is computed.** Every check stops at symbolic MDE formulas, so none of them can be judged as powered.
- **Only three problems.** The OR and MathConstruct families and the proof track are absent.

**4. Unique value.**
- The point that independent-attempt bounds (C-0046) cannot bound PHP without a coupling argument.
- The observation that GATE-NC's bootstrap does not refit the gate inside each resample, so its intervals understate the variability of learning the threshold.
- The signed-correction identity for evaluation defects, with the requirement to recompute the oracle's choices after correction.

**5. Clarity.** Readable overall. The "first-attempt submitted/not-submitted partition" is used without being defined.

---

## Candidate B

**1. Fatal flaws.**
- **P1 misstates the evidence on Euler.** P1 says every implementable trace signal picks the correct member of a discordant pair "about 0.5 of the time on Euler and OR". But E-0040 records 0.66 for "finished normally" and 0.62 for provenance on Euler, and B's own P5 quotes the 0.62. The "pure luck" reading is therefore not supported on Euler, which is exactly the family the directive targets. It may hold on OR, where only the token and tool-call signals were reported.
- **P1's test is close to circular.** The beta-binomial fit is estimated from the same seeds under an independence assumption. If observed headroom H₂ matches the fit's prediction, that shows only that the attempts look conditionally independent given the problem. It does not show that there is no trace signal, because traces can carry information that per-problem success probabilities do not. The decision rule ("upper limit below 2 U means the directive targets luck") claims more than the test can establish.

**2. Evidence problems.**
- **P2's headline overstates CHARTER §6.** The charter says a wrong hint helps through "any number" rather than through closeness to the answer. It does not say PHP with a wrong hint beats independent resampling at matched cost. That comparison is exactly what P2's own check proposes to measure, so it cannot also be the premise.
- **P3 applies the wrong defect rate.** It uses the rate among sampled *wrong answers* (20/40) as if it were δ_d, the defect rate among *discordant pairs*. The resulting δ_d ≈ 0.5 is reasoning only.
- **P6 includes an unverified citation.** APOLLO (arXiv:2505.05758) is flagged as not re-verified in this session. The flag is honest, but the citation should not appear in a refs block.
- **Citations are otherwise fine.** "Give Up to Get More" (arXiv:2611.06372) is marked verified in refs.jsonl. I found no fabrication.

**3. Fixable weaknesses.**
- Restrict P1 to OR, or make the null conditional on the 0.62 and 0.66 signals.
- Reframe P2 as a measurement of the conditional success rate P(Y₂=1 | Y₁=0) under PHP versus an independent seed. B's 6–10 GPU-h fallback for P2 also needs a computed MDE before it runs.
- P5 and P6 add little: P5 is close to buried direction G-0007 (provenance-gated PHP), and P6 to G-0010 (single-hole repair).

**4. Unique value.**
- **P4: the discordance-mass break-even.** The value of buying a second attempt is about 100·π·(2r−1) − c, where π is the discordance mass (probability that the pair is discordant), r the selector's within-pair accuracy and c the second attempt's cost. On MathConstruct, with r = 0.66 and c ≈ 2.65 U, buying pays only if π > 0.083. I checked the arithmetic and it is correct. It points effort away from building better selectors, and the check costs minutes.
- **P1, once corrected:** splitting the headroom into a luck component and a signal component.
- **P3:** a blinded audit of discordant versus concordant pairs.

**5. Clarity.** Good. Terms are defined, and the summary comes first.

---

## Head-to-head

B is more useful for the next step. P4 and a corrected P1 are zero-GPU checks that decide whether "capture Euler's hindsight room" is a reachable target at all, and A has nothing equivalent. A is more careful but largely re-asks C-0047 and C-0057. The synthesis should take B's P1 (corrected for Euler's 0.62 and 0.66 signals), P3 and P4, together with A's coupling caveat for PHP and its point about the GATE-NC bootstrap.

```verdict
preferred: B
fatal:
  A: []
  B: ["P1 states Euler trace signals are ~0.5 within discordant pairs, contradicting E-0040 (finished-normally 0.66, provenance 0.62) and its own P5; its BB-null test cannot establish absence of trace signal"]
fabrication_suspected:
  A: []
  B: []
```