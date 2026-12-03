I checked the synthesis against both candidates and both reviews, and I'm rejecting it. Its core accounting is faithful, and nothing in it looks fabricated or overstated. But some substantive candidate and review items were dropped without a stated reason, and the new ledger entry and the brief have readability gaps. The synthesis also never deals with a review argument that bears on its top-ranked proposal.

## 1. Dropped items with no stated reason

- **Candidate A's Proposal 2, the rescue-mass-by-difficulty test.** Proposal 2 bins stored problems into quintiles by estimated per-attempt success rate p̂. It asks whether rescue mass P(Y1=0, Y2=1) peaks at intermediate difficulty, as C-0046 (selection value versus acquisition cost) predicts. A monotone curve would refute C-0046. This is the only proposal from either candidate that discriminates C-0046 from C-0047 (information arrives too late), and both are focus claims this iteration. The synthesis drops "the proposal" for review R1's reasons. Those reasons cover only the early-information acquisition ceiling (missing cell probabilities, an unsupported ordering). They say nothing about the difficulty-binned rescue-mass test.
- **Review R2's point that Proposal 2 overlaps C-0055.** C-0055 is the open question on the visible/silent headroom decomposition and the submitted-status acquisition ceiling. R2 says Proposal 2 would re-run, under the job wrapper, the accounting attempted in the infeasible E-0042 (the previous stored-row accounting run). The synthesis never mentions this.
- **Four parts of Candidate A's fresh-checker pilot (CHECK-PILOT)**, which review R2 listed as unique value:
  - the known-answer test of 20 planted Euler-style problems (10 correct, 10 off-by-one; required TPR ≥ 0.9 and FPR ≤ 0.1);
  - freezing the break-even threshold from stored panels before any checker call;
  - keeping the MathConstruct grader away from the checker to prevent oracle leakage;
  - R2's own recommendation that a zero-GPU count of silent wrong answers be a hard gate before any GPU spend.

  Ranking the pilot as deferred is fine, but these details should stay attached to it or be dropped with a stated reason.

## 2. Review point not carried forward

- **Selection bias in the stored signal.** Review R2's fixable weakness 3 says the legacy CHECK-GATE signal exists only when the model chose to check during the session. That makes it a selection-biased proxy, which project rule 16 warns against. The synthesis's conflict table only says that availability "would establish feasibility, not equivalence to a fresh checker". The preregistration's alternatives, limitations and decision rule never state that a self-selected detector limits what any outcome can say about a checker the model writes for its own answer. This directly limits the top-ranked proposal.

## 3. Machine-readable blocks and readability

- **C-0056 is not linked to C-0055.** The new open question overlaps C-0055, which already registers checker quantities (t·S1 − f·S0 − c_v·π_u). Yet C-0055 is not among C-0056's parents, and the synthesis body never says how the two differ.
- **C-0056's statement doesn't stand alone.** It says "2.0 utility units" without defining U = 100·accuracy − 0.5·thousands of tokens. It says "frozen computation panel" without naming the panel.
- **The brief uses an unexplained ID.** It says "supported by audited E-0035" without saying that E-0035 is the stored hindsight-headroom experiment.
- **The preregistration leaves the maximum wall-clock unspecified.** It should be fixed, or explicitly marked as a field to fill before locking, next to the open power gate.

Everything else checked out:
- **JSON and IDs:** the claims block is valid JSON, and the new ID starts at the next free one (C-0056).
- **Claim statuses:** no supported or refuted status changes are made without evidence.
- **Research overview:** its "established" items match ledger facts with audited experiments.
- **Graveyard:** G-0012 (the proof-resource-ladder instrument) is correctly not revived.
- **Conflicts:** each one is turned into a resolving action rather than settled by argument.

```verdict
approved: false
issues:
  - "Candidate A's Proposal 2 rescue-mass-versus-difficulty test (quintile bins of leave-pair-out p-hat, where a monotone result would refute C-0046) is dropped with only review R1's acquisition-ceiling objections as the reason; either retain it as the C-0046 versus C-0047 discriminator or state a reason specific to it."
  - "Review R2's observation that A's Proposal 2 overlaps open question C-0055 and is a job-wrapped re-run of the infeasible E-0042 accounting is not mentioned; add it."
  - "Deferred CHECK-PILOT loses A's 20-problem planted known-answer test, the pre-frozen break-even threshold, the grader-isolation (oracle-leakage) safeguard, and review R2's zero-GPU silent-wrong-count hard gate without stated reasons; retain them in the deferred entry or justify dropping them."
  - "Review R2's rule-16 objection that the stored CHECK-GATE signal exists only when the model chose to check (a selection-biased proxy) is not carried into the preregistration's alternatives, limitations or decision rule; add it as an explicit scope limit on every outcome."
  - "C-0056 overlaps C-0055 (which already registers checker utility t*S1 - f*S0 - c_v*pi_u) but omits C-0055 from parents and the synthesis does not explain how the two questions differ."
  - "C-0056 statement must stand alone: define utility units as U = 100*accuracy - 0.5*thousands of tokens and name the panel (stored MathConstruct OWN-EF attempts, 276 instances, seeds 1-12) instead of 'a frozen computation panel'."
  - "Brief uses 'audited E-0035' without describing it; add '(the stored hindsight-headroom experiment)'."
  - "Preregistration leaves maximum wall-clock unspecified; fix it or list it explicitly with the power gate as a required field before locking."
```