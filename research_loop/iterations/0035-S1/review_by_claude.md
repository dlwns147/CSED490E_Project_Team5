# Phase B blind review, iteration 35 (S1 Diagnose, main thread)

**Summary.** Both candidates make the same main proposal: one matched, fully logged Euler panel where each first attempt is followed by both a fresh second attempt and a PHP-hinted second attempt (Progressive-Hint Prompting, where the first answer is shown as a hint). This setup tests C-0088 (the claim that the historical hinted-versus-fresh gap comes entirely from different execution conditions). Neither candidate has a fatal flaw. B is more useful for the next step because it gives a computed, if assumed, MDE (minimum detectable effect), a measurable GPU-hour estimate, a calibration gate, and two zero-GPU companion diagnostics. A is more careful in places, but it ends with no power figure and "GPU-hours: unknown", which rule 11 says must be settled before a run. I found no fabricated citations; neither candidate cites any papers.

---

## Candidate A

**1. Fatal flaws.** None. The design is sound and correctly states that the hinted-versus-fresh contrast cannot be read from the stored E-0049 rows (E-0049 is the stored Euler acquisition diagnostic, whose failure and full-cost endpoints were withdrawn as infeasible).

**2. Evidence problems.** I found none. A says the PHP implementation "can generate two additional rounds, stops on consecutive answer agreement, and falls back to an earlier answer". `poc/php_eul.py` confirms this: `for r in range(MAXR)`, the `"unknown"` hint when the first answer is missing, and the fallback `last = next(... if x["pred"])`, which goes back to the base answer. That makes A's distinction between one hinted round and the full PHP baseline a real, checked point.

**3. Fixable weaknesses.**
- **No power estimate and no cost estimate.** A writes "Estimated GPU-hours: unknown" and declines to give any planning value of s_D (the standard deviation of the per-problem paired difference). Rule 11 requires a stated detectable effect before a run. A passes that work to "Claude's execution contract", so the proposal cannot be ranked by information per GPU-hour, which is the stage's ranking criterion. A labelled sensitivity range, as B gives, would have cost nothing.
- **One first attempt per problem.** A uses K = 1 shared first attempt. The paired H − F difference per problem is then a single ±1/0 value, which gives the largest s_D. A does not discuss using more first attempts per problem to reduce variance.
- **The outcome table has no numbers.** The predictions are "excludes zero" or "satisfies a prospectively justified equivalence criterion", and A explicitly calls the 4-point effect and 2-point margin provisional. That is honest, but rule 12 asks for a quantitative prediction the PoC can contradict.

**4. Unique value (keep in the synthesis).**
- Separating the primary endpoint (second attempt versus second attempt, with a missing answer scored as wrong) from final-output results under PHP's own fallback. This prevents fallback copying from being counted as better computation.
- The exact identity Δa = (1−p)(r_H − r_F) + p(b_F − b_H), described explicitly as an accounting decomposition rather than a mechanism. Here p is first-attempt accuracy, r is the rescue rate after a wrong first attempt, and b is the breakage rate after a correct one.
- The signed distortion correction ΔU_recorded − ΔU_validated = 100·E[e_H − e_F] + 0.5·E[m_H − m_F], where e is recorded minus validated correctness and m is omitted thousands of tokens. A also requires the audit to include concordant outcomes, since an audit of disagreements alone cannot bound distortion.
- Strong synthetic sanity fixtures, including "an empty rescue denominator must return undefined, not zero" and "an injected prerequisite failure must block downstream execution even when an old passing artifact exists".

**5. Clarity.** The writing is generally clear. The selectors PROV2 and CONF-TAIL are named but never defined (CONF-TAIL is the existing tail-confidence selector).

## Candidate B

**1. Fatal flaws.** None.

**2. Evidence problems.**
- **Wrong claim ID.** B says preservation "needs a new claim ID, C-0089". C-0089 already exists in the ledger: it is "Separate outcome-linked call and confidence signals", and the next free ID is C-0095. This is a bookkeeping error, not a fabrication.
- **Supported numbers.** The historical "+7.6 points on one seed" matches C-0085, and B correctly labels it unaudited and descriptive. The "2.9–14.3 U" headroom range appears in the project directives.
- **Assumptions are labelled.** All cost and variance figures are tagged [SPEC], which is appropriate.

**3. Fixable weaknesses.**
- **The power assumption needs a derivation.** B assumes 20–30% of (H, F) pairs disagree and gets s_D ≈ 0.25–0.35 for the mean of 4 pairs per problem, which gives an MDE of about 5.4–7.5 points. That range is plausible only if the 4 contrasts within a problem are weakly correlated. B should show the variance-of-a-mean step and include an intra-problem correlation term. Its 40-problem calibration gate partly protects against a wrong assumption here.
- **The PHP arm is incomplete.** "PHP (A1→H)" uses one hinted round. Real PHP may buy a second round and fall back to an earlier answer, so this is A's point that B missed. Either generate the possible second round or describe the arm as "one-round hint" rather than the PHP baseline.
- **Secondary endpoints are probably underpowered.** The C-0059 and C-0047 columns (C-0059: failure-associated rescue; C-0047: useful information arriving after the purchase decision) will likely be underpowered. C-0079 (the E-0048 calibration result on rare-failure ceilings) showed only 6.8% detection when the failure probability is 0.05. B's "fewer than 30 failures means infeasible" rule is good, but the claim that its outcome table "separates five hypotheses at once" overstates what the panel can resolve.
- **The planted-gold-hint sanity check needs a label.** It injects the gold answer, so it should be explicitly marked as a harness test outside the no-check setting so that no one reads it as a result.
- **Proposal 2 has an upfront feasibility problem.** Its cost half reuses the E-0035 rows, whose retry costs E-0049 already showed cannot be recovered. B says so, but only the grading half survives.
- **Proposal 3 uses the censored stored rows.** These are the rows the directives deprioritise. B ranks it third for that reason, which is reasonable.

**4. Unique value (keep in the synthesis).**
- K = 4 shared first attempts per problem, to reduce s_D.
- An explicit, arithmetic MDE, plus the honest statement that the panel cannot establish C-0088's ±2-point equivalence band, so a null result counts as imprecise, not falsified.
- A 40-problem block that measures both s_D and throughput before the rest of the panel runs.
- A concrete token and GPU-hour estimate: about 21M tokens, roughly 2–4 GPU-hours of generation, with a 12 GPU-hour cap.
- Full tool outputs instead of the 300-character prefix, which fixes the T04 defect (T04 is the thread about censored stored provenance).
- A token-counter reconciliation check that compares summed call-level tokens with the vLLM usage counters.
- A zero-GPU grader audit sampled by each pair's contribution to the headroom.
- A correct note that the parking-lot random-hint arm would touch G-0006 (the retired hint-adoption mixture) and that its revival condition is not met.

**5. Clarity.** B defines B_2 (the hindsight headroom over two attempts) and A_early/A_late (partition values computed from information before and after the second attempt is bought) only briefly. An outsider would need one more sentence on each. The rest is clear.

---

## Head-to-head
Both candidates converge on the same core panel, so the question is which one is closer to being runnable. B gives a computed MDE, a throughput estimate, and a calibration gate, so rule 11 can be applied immediately. A leaves power and cost "unknown". A contributes two corrections the synthesis must adopt: modelling the full PHP stopping and fallback rule, and the signed distortion formula with concordant-outcome auditing. The synthesis should take B's structure (K = 4, power gate, 40-problem calibration) and add A's PHP-fidelity rule and accounting rule.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```