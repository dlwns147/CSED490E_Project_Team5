## Faithfulness check of the iteration-35 S1 synthesis

I compared `synthesis.md` with both candidates (A and B) and both reviews (R1, R2). Most of the synthesis is faithful. It keeps both candidates' main panel, gives reasons for every fatal flaw R2 raised, turns the open conflicts into actions that would resolve them, and keeps B's speculative power and cost figures labelled as speculative. It still fails on two validity points, and I am fairly confident about both. First, a "format repair" step appended a `prereg` block that is not runnable and that contradicts the synthesis's own statement that no preregistration is emitted. Second, a few concrete items from B disappeared without any stated reason.

### 1. Items dropped without a stated reason
- **Token-counter reconciliation check (from B).** B's third known-answer check was that summed call-level tokens must equal the vLLM usage counters on 20 attempts. R1 listed this as unique value worth keeping. It does not appear anywhere in the synthesis, including the "Dropped" table. This matters because full charging of tokens is central to C-0048 (the claim that grading and accounting errors inflate the apparent headroom).
- **ALWAYS-SHORTER arm (from B).** B listed the keep-the-shorter-attempt selector among the derived baselines. The synthesis's baseline list (ONE, PHP, ASC-2, PROV2, CONF-TAIL) leaves it out silently.
- **Audit known-answer checks (from B).** B planted 5 pairs with swapped labels to test the blinded labeller, and planted a breakage gap of 0.10 in a synthetic panel for the analysis code. The synthesis drops the first. It covers the second only indirectly, through A's fixtures.
- **Randomized execution order within each problem (from A).** The synthesis only says "execution conditions". This is minor.

### 2. Distortion or misattribution
I found none of substance. B's 5.4–7.5-point MDE (minimum detectable effect) stays labelled as speculative. The +7.6-point misuse is correctly attributed to R2, and the C-0089 identifier collision is noted.

### 3. Conflicts
They are handled correctly. The disagreements over one versus four first attempts per problem, power, cost and the GPU-hour ceiling are each turned into a concrete resolving action with a cost.

### 4. Review flags
All three of R2's fatal flaws for B, R1's request for a covariance term, and R1's label for the gold-hint check are each either addressed or dropped with a reason. Neither review suspected fabrication.

### 5 and 5c. Machine-readable blocks
- The body says: "No run-ready preregistration is emitted … A preregistration block would conceal those unresolved prerequisites." Yet a `prereg` block was then appended under `<!-- rloop: format repair -->`.
- That block has no budget, no known-answer or sanity test, and no `predictions` block with metric, direction and threshold.
- Rule 5c treats a non-runnable prereg as a validity problem because it would occupy the experiment queue. The block must either be removed, with the disposition recorded outside a `prereg` fence, or become a complete, runnable prereg.
- No claim IDs were issued, and C-0095 is correctly left unused.

### 6. Readability
The body is mostly understandable to an outsider. "ASC-2", "PROV2" and "CONF-TAIL" are defined at first use, and the brief explains E-0049. The brief has no evidence tags or A/B labels, is written in English as `human_language` requires, and does not overstate anything. One small point: the brief says "complete hint-prompting baseline" without naming Progressive-Hint Prompting. That is acceptable.

### 7. Research overview
No `research-md` block was emitted. That is allowed, so there is nothing to check.

```verdict
approved: false
issues:
  - "Remove the appended `prereg` block (added by format repair) or make it runnable: as written it has status not_run_ready, no budget, no known-answer/sanity test and no predictions block with metric/direction/threshold, and it contradicts the synthesis body's statement that no preregistration is emitted; per rule 5c a non-runnable prereg would occupy the queue. Record the 'not run-ready' disposition in prose only."
  - "Candidate B's token-accounting sanity check (summed call-level tokens must equal vLLM usage counters on 20 attempts), which R1 explicitly listed as unique value to keep, is dropped without a stated reason; retain it in the logging/validation requirements or list it in the Dropped table with a reason."
  - "Candidate B's ALWAYS-SHORTER(A1,F) derived arm (keep-the-shorter-attempt selector) is silently omitted from the measured-baseline list; retain it or state why it was dropped."
  - "Candidate B's labeller known-answer check (5 planted pairs with swapped labels that the blinded labeller must flag) for the grading audit is dropped without a reason; retain it as a sanity check for the conditional grading audit or explain its removal."
```