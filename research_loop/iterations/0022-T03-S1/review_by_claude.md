I've finished the blind review of both candidates. **I prefer B**, though both have a fatal problem: each leaves out stored results that already bear on the confidence half of C-0053 (the claim that wrong attempts are more confident). A leaves out all of them. B quotes a rate of 0.33 from two panels and omits a third panel, which it lists as an input to its own rank-1 proposal, where the rate is 0.59.

## Facts checked against the bundle

I checked these against `docs/prereg/PREREG_DIFF.md`, `host/rloop/experiments/E-0040/results.md`, `poc/lp_session.py` and `poc/tir_dispute2.py`:

- **E-0040 (within-pair trace discrimination on stored attempts):** "more calls = right" is 0.511 [0.389, 0.629] on Euler and 0.521 on OR. Both are imprecise for C-0053. Both candidates quote this correctly.
- **CONF-MC (MathConstruct, 42 pairs where exactly one attempt is right, "one-right pairs"):**
  - Within-pair rates: lowest-group confidence 0.33, tail confidence 0.45, mean log-prob 0.50, fewer tokens 0.55.
  - Pooled lowest-group AUROC: 0.830.
- **Euler seeds 14/15 (24 one-right pairs):** tail 0.79, mean log-prob 0.62, lowest-group 0.33, fewer tokens 0.46. Pooled final-answer log-probability AUROC is 0.437 (min) and 0.378 (sum).
- **Euler seeds 16/17 (27 one-right pairs, the CONF-E2 replication):** tail 0.70, mean confidence 0.70, mean log-prob 0.70, lowest-group **0.59**, fewer tokens 0.56.
- **What the stored rows contain:** each attempt row (`tir_dispute2.py:108`) stores only `s.summary()`. That is a few scalars plus at most 64 final-message log-probabilities (`lp_session.py:49-53`). The per-token confidence arrays are not saved, and the lowest-group window is W = 1024 tokens with a stride of 128.

## Candidate A: one zero-GPU test of both halves on Euler seeds 14/15 and 16/17

1. **Fatal flaws**
   - **The headline prediction is already contradicted by stored data, and A doesn't say so.** On Euler, the right attempt has the higher mean log-probability in 0.62 and 0.70 of one-right pairs, and the higher tail confidence in 0.79 and 0.70. Whole-trace confidence is therefore informative in the right direction on exactly the panel A proposes. C-0053's confidence half survives at most for the final-answer tokens. A's endpoint r_Q quietly narrows to those tokens without naming this change of target or saying that the general claim is close to falsified on Euler.
   - **It breaks the power rule (rule 11).** A writes "the plausible effect and numerical MDE are currently unknown". The rule requires the detectable effect to be stated before the run. With about 51 one-right pairs on roughly 50 problems, MDE ≈ 2.8·0.5/√50 ≈ 0.20, which A could have computed. As written, the proposal cannot be locked.
2. **Evidence problems:** none fabricated. The E-0040 numbers and the description of the 64-token logger check out.
3. **Fixable weaknesses**
   - "Comparable initial execution conditions" is never operationalized. These pairs come from independent sessions, so it is unclear what matching would remove.
   - The explanation it calls "execution-state-only", which predicts both rates are 0.5, does not differ in its predictions from the difficulty-only null.
   - A planned answer-token alignment is limited: `final_lp` is the first 64 tokens of the whole final message, not the answer span. Alignment is only possible if the stored `final` text can be re-tokenized.
4. **Unique value**
   - The two-margin mixture model (r_N − ½ = αa/2, r_Q − ½ = αb/2), which requires both signs on one population.
   - The four-way infeasible / falsified / imprecise / supported mapping.
   - The warning against zero-filling missing fields.
5. **Clarity:** the math notation reads well. However, the explanation it calls "answer-length or logging artifact" is never quantified.

## Candidate B: three proposals, rank 1 is a length-matched decomposition of the confidence result

1. **Fatal flaws**
   - **It selectively reports the anomaly it is built on.** "Lowest-group 0.33 on two families" leaves out the Euler 16/17 replication at 0.59, even though B lists that panel as an input. B also leaves out that tail and mean confidence favour the right attempt on Euler (0.79, 0.70, 0.62). The "most surprising measurement anywhere in T03" therefore holds on MathConstruct and one Euler seed pair, and fails to replicate on the other. Its own power estimate (MDE ≈ 0.17) puts a 0.33 from 24 pairs within noise.
   - **Two of the five rank-1 measurements are infeasible right now.** Measurements (b) and (c) need per-token arrays. The stored rows hold only summaries, which can be confirmed by reading `tir_dispute2.py:108` with no gpu-server file needed. B marks this as "unknown", but it is already answered.
2. **Evidence problems**
   - The length-artifact argument uses "shorter is right 0.66" on MathConstruct. That is the E-0040 population figure. On the CONF-MC log-probability panel itself the figure is 0.55, which B cites only as a hedge ("unless the relation differs in the LP panels").
   - The argument's sign still holds at 0.55, just more weakly. No fabricated citations.
3. **Fixable weaknesses**
   - Proposal 3 is underpowered by B's own numbers (MDE ≈ 0.25), and B correctly says it should be redesigned rather than run.
   - Proposal 2 depends on the "printed by own code" field, which is censored (that is T04's question). B does flag this.
4. **Unique value**
   - **The order-statistic length artifact for lowest-group confidence:** the minimum of m window means falls roughly as σ√(2 ln m), whatever the correctness. This is a real, testable alternative and matters for DeepConf baselines.
   - The body-versus-answer split (H-F, answer-level fabrication), tested by whether the attempt's own code printed the answer.
   - The silent-stratum test, which C-0053's own prediction requires.
   - The proposal to split C-0053 into a calls half and a confidence half.
   - Even without per-token arrays, measurements (a), (d) and (e) are feasible and decisive at zero GPU.
5. **Clarity:** generally good. Writing "R2" and "C-0080" without describing them is a minor gap.

## Head-to-head

B is more useful. It names concrete alternative mechanisms with predictions that differ, and its feasible core runs at zero GPU on rows that already exist. That core is: raw within-pair rates, the body-versus-answer split by provenance, and the joint table of call and confidence directions. A names no testable alternative beyond the null, gives no MDE, and misses the same contradicting data.

The synthesis should fix three things:
- Report all three panels, including Euler 16/17's lowest-group 0.59 and the Euler tail and mean results of 0.70–0.79.
- Drop measurements (b) and (c), since per-token arrays are not stored.
- Restate C-0053's confidence half as limited to final-answer tokens. That narrower claim is the only version the stored evidence still leaves open.

```verdict
preferred: B
fatal:
  A: ["Omits stored Euler within-pair results (mean log-prob 0.62/0.70, tail 0.79/0.70 favouring the right attempt) that already contradict C-0053's confidence half on its chosen panel", "No stated plausible effect or computed MDE, violating rule 11; not lockable"]
  B: ["Headline anomaly (lowest-group 0.33 on two families) omits the Euler 16/17 replication at 0.59 and the right-direction tail/mean results, so the motivating fact is selectively reported", "Rank-1 measurements (b)/(c) need per-token confidence arrays that tir_dispute2.py:108 shows are not stored; infeasible as designed"]
fabrication_suspected:
  A: []
  B: []
```