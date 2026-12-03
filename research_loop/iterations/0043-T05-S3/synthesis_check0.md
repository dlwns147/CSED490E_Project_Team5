The synthesis is mostly faithful, but I am rejecting it for four problems. I read both candidates, both reviews and the synthesis, and checked its claims against the ledger.

**What holds up**
- The E-0100 numbers match both candidates and review B: ONE 50.7% at 10.53k tokens, RESTART 53.3% at 14.28k, ASC-2 54.1% at 27.09k, ALWAYS-SHORTER 51.9% at 21.06k.
- The counts 778, 104 and 138 and the +2.65 [+1.57, +3.82] interval also match.
- Both reviews' fatal flaws are carried through. B's lower-bound-used-as-point-estimate and its Las Vegas-theorem transfer are dropped as invalid. A's missed evidence is handled as an evidence-search failure.
- The new claims C-0113 and C-0114 are sequential from the given next free id C-0113. Neither is marked `supported` or `refuted`. The brief has no tags, JSON or A/B labels.

**Problems**
1. **A recorded datum is dropped without a stated reason.** B's mixture and chord comparison is missing from the body:
   - A ONE/ASC-2 mixture at RESTART's cost gives 51.5%, about 1.8 points below RESTART.
   - The PHP chord predicts +2.10 points against RESTART's +2.65.
   - B itself marked both as descriptive with no interval. The synthesis says only that frontier superiority is unestablished, which reads as stronger than the ledger supports. It should report these as descriptive and uncertain.
2. **The Euler successor fact is weakened.** Review B showed that "stop attempt 2 once it can no longer be the shorter one" selects exactly as ALWAYS-SHORTER does. Its Euler accuracy is therefore already recorded at 51.9%, which is 1.4 points below RESTART. The synthesis lists the number but never draws this conclusion. Its dropped-items row says the claim that the successor cannot matter on Euler is "too strong", which is a softer reading than the review gave. It also omits that the successor can matter only on MathConstruct.
3. **Other substantive items vanish silently.**
   - The cap and attempt count chosen in the stored-row pilot P01: (38,000 tokens, 2 attempts) on Euler in every fold, and m = 3 on MathConstruct with caps down to 12,099 tokens.
   - The point that the 138 never-finished restarts may cost up to about 5.1k tokens per rotation if they hit the cap, which is a conditional that cap hits were never tabulated.
   - The point that overlapping rotations mean any interval on the intra-class correlation (ICC) must be bootstrapped over problems.
   Each belongs in the body or in the dropped table with a reason.
4. **The Las Vegas citation is unverified in the record.** The synthesis tags `doi:10.1016/0020-0190(93)90029-9` as `[FACT]` and lists it in `refs-jsonl`. That DOI is absent from `knowledge/literature/refs.jsonl`. Review A calls it an unverified recollection with no lookup run, and review B does not state a lookup. Either record a lookup or label it "unverified recollection" and remove it from the refs block (rule 2).

**Smaller points, not grounds for rejection**
- The synthesis's description of how ASC-2 works (compare two answers, take a third on disagreement) is not traceable to either candidate or review.
- The research overview calls C-0042 and C-0054 audited without the ledger entries confirming it. I could not check this from the index lines, which show both as `supported`.

```verdict
approved: false
issues:
  - "The descriptive matched-cost evidence is dropped without a stated reason: the ONE/ASC-2 mixture at RESTART's cost gives 51.5% (RESTART about 1.8 points above it) and the PHP chord predicts +2.10 versus RESTART's +2.65. Restore it labelled as descriptive and without an interval, or list it in the dropped table with a reason; otherwise the 'superiority unestablished' framing is stronger than the recorded numbers."
  - "Review B's point that the 'stop attempt 2 once it can no longer be the shorter one' successor selects exactly like ALWAYS-SHORTER, so its Euler accuracy is already recorded at 51.9% (1.4 points below RESTART) and it can matter only on MathConstruct, is softened to 'too strong' in the dropped table and never stated in the body. State it explicitly."
  - "Substantive items from the candidates and reviews vanish without a disposition: the P01 choice of (38,000 tokens, 2 attempts) on Euler and m=3 on MathConstruct, the conditional up-to-5.1k-token cost of the 138 never-finished restarts, and the requirement to bootstrap ICC/Beta fits over the 170 problems because rotations overlap. Add each to the body or the dropped table with a reason."
  - "The Las Vegas-algorithm citation (doi:10.1016/0020-0190(93)90029-9) is tagged FACT and placed in refs-jsonl although it is not in knowledge/literature/refs.jsonl, and review A calls it an unverified recollection. Either record a lookup or label it 'unverified recollection' and remove it from the refs block."
```

**My vote for the next stage**

I vote for S1. Experiments E-0050, E-0051 and E-0052 are running in the queue but none belongs to this thread, so S8 has nothing to analyze. The explanations that survive review need quantitative predictions with a computed minimum detectable effect (MDE), which is S1 work. The first step is a zero-GPU check of whether the existing E-0100 records support a submission-time and outcome analysis. PHP, the progressive-hint baseline, must be measured on the same fresh rotations before any frontier comparison. The three focus claims are C-0100 (the frontier question), C-0113 (matched-cost baselines explain the gain) and C-0114 (grading or cost artifacts explain the gain).

```vote
next: S1
focus: [C-0100, C-0113, C-0114]
reason: "Design the smallest zero-GPU diagnostic on the stored fresh Euler RESTART rows (submission-time and outcome analysis, a replay over token cap and attempt count, and a matched-cost mixture comparison) with a computed minimum detectable effect, because the recorded +2.65 point gain over one attempt does not yet show a gain over the best matched-cost baseline."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```