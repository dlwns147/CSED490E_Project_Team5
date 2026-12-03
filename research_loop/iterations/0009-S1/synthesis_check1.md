## Phase C′: Faithfulness check of the iteration-9 S1 synthesis

**Summary.** I checked the synthesis against both candidates, both reviews, the claims ledger and the newest operator directives. Most of it is faithful. Candidate A's broken gain reduction, its shared-misconception inference and its unweighted acquisition ceiling are each dropped with a stated reason. Candidate B's term for how often the checker flags errors that a retry can actually fix (the rescue-specific flag rate) is kept correctly. The conflicts are mostly turned into actions. I still reject it, for four reasons. First, the main ranking conflict is settled by argument, not by an action, and the chosen ranking runs against the newest directive without saying so. Second, the preregistration is explicitly not lockable. Third, the brief leaves out that the requested method proof-of-concept (PoC) is not delivered. Fourth, some ledger and overview text uses undefined terms or overstates a result. I am fairly confident in each issue below.

### 1. Items dropped without a reason
- **Candidate A:** the visible/silent split of the checker's true-positive and false-positive rates, the zero-GPU silent-error count, the planted known-answer test, grader isolation, the perturbation control, the label audit and the Proposal 2 difficulty diagnostic are all kept or deferred with reasons. Nothing was dropped silently.
- **Review R2:** R2 suggested getting the second attempt's correctness (Y2) from a second stored seed, at zero GPU cost, so that the rescue-specific rate can be estimated inside the fresh-checker pilot. The synthesis keeps "use the corrected equation" but drops this concrete way to estimate it. This is minor.

### 2. Distortion or overstatement
- **research-md on C-0054:** it says C-0054 "establishes useful discrimination by shorter attempts". The ledger and the E-0040 directive say the signal picks the correct attempt 0.661 of the time, with interval [0.545, 0.770], but loses to taking one attempt when used without a gate. "Useful" overstates this. It should say "discrimination above chance, which does not pay for itself without a gate".
- Attributions to the reviews are accurate: A and R2 favour the fresh checker, and B and R1 favour analysing the stored checks.

### 3. A conflict settled by argument
- **Which experiment comes first.** The newest operator directive (lines 38–42 of `process/directives.md`) asks for one method PoC: a fresh execution checker, with true-positive and false-positive rates from a stored-row pilot. R2 flagged that Candidate B instead re-scores a legacy regex detector. That detector only fires on checks the solver chose to run, so the sample is self-selected, which rule 16 (selection is not population) warns against.
- The synthesis still ranks B first "for immediate preparation". Its resolving action, "verify trace availability", shows whether B is feasible. It does not show whether B's signal can stand in for the checker the directive asks for. The synthesis does not acknowledge that the directive outranks the candidates here.

### 4. Review findings ignored
- R1's three fatal flaws in Candidate A are each handled.
- R2's point that B arguably tests parked claim C-0035 (some free trace signal converts headroom into utility) is handled.
- No fabrication was flagged by either review.

### 5. Machine-readable blocks
- The `claims-jsonl` block is valid JSON, uses the correct next id C-0056, and makes no supported or refuted status change.
- **The prereg is incomplete.** It says "draft; not lockable". It has no source-cluster count, no MDE (minimum detectable effect), no planning effect G_plan and no resolved manifest. The newest directive says four S1 iterations failed to lock and that a prereg which cannot be run as written is a fatal flaw.

### 6. Readability for an outsider
- **C-0056 statement:** it uses "OWN-EF" and "CHECK-GATE" without defining them. R1 explicitly asked for "OWN-EF" to be expanded. The ledger statement must stand alone.
- **Brief:**
  - "Utility units" is never defined. It needs U = 100·accuracy − 0.5·thousands of tokens.
  - "Frozen existing detector" is not explained as a regex over the text that check code printed.
  - It does not tell the PI that this iteration does not deliver the method PoC the operator directive asked for. The synthesis body says this in conflict row 4, so the brief omits material the PI needs.

### 7. Research overview
- The "established" items are C-0022, C-0031, C-0042 and C-0054. All four are supported facts backed by audited experiments, so that part is fine apart from the C-0054 wording above.
- Parked C-0049 (conversion using only trace signals is limited by the share of visible failures) is not mentioned. This is minor.

```verdict
approved: false
issues:
  - "The ranking conflict (stored CHECK-GATE regex diagnostic vs fresh execution-checker pilot) is resolved by argument: the resolving action (verify trace availability) only establishes feasibility of the stored diagnostic, not whether it answers the newest operator directive, which mandates a fresh model-written checker PoC with TPR/FPR from a stored-row pilot. Either rank the fresh-checker stored-row pilot first per the directive, or state explicitly why deviating from the directive is justified and convert the disagreement into a decisive action."
  - "The prereg is explicitly 'draft; not lockable' (no source-cluster count, MDE, G_plan or resolved manifest), contrary to the directive that S1 must lock a minimal executable prereg; complete it or state that S1 produces no lockable experiment and why."
  - "Retain R2's zero-GPU repair for the fresh-checker pilot: estimate the rescue-specific flag rate t01 using a second stored seed for Y2."
  - "C-0056 statement uses 'OWN-EF' and 'CHECK-GATE' undefined (R1 asked for OWN-EF to be expanded); rewrite it so it stands alone (stored solver recipe name; regex text detector on self-check output)."
  - "Brief: define utility U = 100*accuracy - 0.5*thousands of tokens, explain what the 'existing detector' is, and state plainly that this iteration does not deliver the method PoC requested by the operator directive."
  - "research-md overstates C-0054 as 'useful discrimination'; the ledger shows 0.661 within-pair accuracy [0.545, 0.770] on MathConstruct that loses to one attempt when ungated. Reword accordingly."
```