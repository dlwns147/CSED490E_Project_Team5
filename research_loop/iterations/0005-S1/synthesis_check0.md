# Phase C′: synthesis faithfulness check (iteration 5, S1)

I compared `synthesis.md` with `candidates/A.md`, `candidates/B.md`, `reviews/R1.md` and `reviews/R2.md`. I also checked it against `process/directives.md` and `experiment_template/prereg.md`. I made no measurements.

## 1. Items dropped without a stated reason

- **B's synthetic known-answer test is gone.** B's P1(c) plants a Thurstone selector with r = 0.75 and gate asymmetry 0.05, and requires both to be recovered in at least 184 of 200 replicates. [OBS:candidates/B.md]
  - It does not appear in the prereg's known-answer list or in the Dropped table.
  - The template requires a test that plants a synthetic effect and checks it is detected. The remaining checks are invariance, accounting and identity checks; none plants an effect and sets a pass threshold. [OBS:experiment_template/prereg.md] [OBS:synthesis.md]
- **The gated break-even r\*_g lost its role without a reason.** R1 named r\*_f as the proposal's "quantitative prediction the data can contradict" (rule 12). [OBS:reviews/R1.md]
  - The synthesis keeps the formula but makes r\*_g a secondary metric.
  - The measured r₀₁ and r₁₀ are never compared with r\*_g in any hypothesis row or decision row.
  - The only reason given ("B's gate-grid alternative remains unresolved") does not cover this. The decomposition is an identity for any (gate, selector) pair, including A's probe.
- **Several smaller items vanished silently.** [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md]
  - B's verified static break-even values: r ≥ 0.979, 0.952 and 0.843. Only the universal claim drawn from them was dropped with a reason; the numbers themselves were not.
  - B's caveat that `provx.py` truncates outputs at 300 characters, which over-counts "not computed".
  - B's gate signals for tool calls and tool timeouts.
  - A's separate reporting of same-answer and different-answer pairs.
  - R1's per-family expectation, based on E-0017, that A_g > 0 is likely only on Euler.

## 2. Distortion or misattribution

- **R1's position on the other-seed null is misattributed.** The Dropped table says R1 "also rejects" promoting C-0038 from that check. [OBS:synthesis.md §4]
  - In fact R1 asked for the result to be relabelled "C-0038 consistent at K=2", which keeps it as a C-0038 check. [OBS:reviews/R1.md]
  - The Conflicts table records this disagreement correctly, so the Dropped row contradicts the synthesis's own conflict entry.
- I found no case where SPEC was upgraded to FACT. Numbers carried over from B are tagged as B's and called descriptive.

## 3. Conflicts

Each of the five conflicts is turned into a resolving action with a cost. This part passes.

## 4. Review findings marked fatal

None was ignored. One finding was acknowledged but not fixed:

- R2 marked A fatal because its prereg leaves essential choices unresolved. [OBS:reviews/R2.md]
- The synthesis carries that same defect forward. See item 5.

## 5. Machine-readable blocks

- **The `claims-jsonl` block looks syntactically valid.** It has three `update` operations, no `supported` or `refuted` changes, and no new ids, so C-0043 is unused. I could not run a JSON parser here; this is from reading it.
- **Possible data loss in the claim notes.** If the engine's `update` replaces the `notes` field rather than appending to it, existing content is lost:
  - C-0035 would lose "original derangement control is invalid; out-of-tuple donor repair remains disputed …".
  - C-0029 would lose its cross-reference to C-0032 and E-0027.
  - Nothing in the synthesis says this removal is intended.
- **The prereg is incomplete (validity failure).** It calls itself "DRAFT — NOT LOCKABLE". [OBS:synthesis.md]
  - The detectable effect is UNKNOWN, with no frozen calibration procedure.
  - The maximum wall-clock is UNRESOLVED.
  - The choice between A's fitted probe and B's gate grid, the feature extractor, the fold hash, the interval construction and the audit estimator are all left open.
  - Check item 5 requires a complete S1 prereg. The newest directive says "a prereg that cannot be executed as written is a fatal flaw" and asks for minimal designs, after four S1 iterations failed to lock. [OBS:process/directives.md]
  - The candidate and review material already contain enough to close these gaps without new measurements:
    - **Power:** R1's cheapest fix, a fixed label-free contrast (PROV2-style replacement against ONE) used to get s_D, or A's disjoint calibration partition with its size fixed in advance.
    - **Folds:** B's crc32-parity split or A's hashed five folds.
    - **Implementation:** a single choice of one implementation as primary, with the other deferred.
  - Leaving every choice open is a validity problem, not a matter of style.
- **The hypothesis table cannot be contradicted by the data.** Its four rows are just the four regions of the (W, G) plane around 2.0, and each "if false" column is the complement. None carries a derived quantitative prediction tied to a claim id, as rule 12 requires.

```verdict
approved: false
issues:
  - "Prereg is self-declared 'DRAFT — NOT LOCKABLE' (MDE unknown with no frozen calibration procedure, wall-clock cap unresolved, A-vs-B implementation unchosen, extractor/fold hash/interval construction/audit estimator unspecified); check item 5 requires a complete S1 prereg and the 12-02 directive makes a non-executable prereg fatal. Freeze one primary implementation (other deferred), a concrete s_D procedure (e.g. R1's label-free PROV2-vs-ONE contrast or A's calibration partition with fixed size), fold hash, simultaneous-interval method and CPU cap, all of which exist in the candidate/review material."
  - "B's planted-effect known-answer test (Thurstone selector r=0.75, gate asymmetry 0.05, recovery >=184/200) was dropped without a stated reason; restore it or an equivalent planted-effect recovery test with a pass threshold, as the prereg template requires."
  - "The gated break-even r*_g, which R1 named as the rule-12 falsifiable prediction, was demoted to a secondary metric with no reason, and the hypothesis table only splits the W/G plane at 2.0. Add a derived prediction (e.g. measured r01/r10 against r*_g on the acquisition set, or E[W]=0 under the difficulty-only lemma) to the hypotheses and the decision rule, tied to claim ids."
  - "Dropped table misattributes R1: R1 asked to relabel the other-seed null as 'C-0038 consistent at K=2', not to reject it as a C-0038 test. Correct the row so it matches the Conflicts table."
  - "List or restore the silently dropped items: B's static break-even r values (0.979/0.952/0.843), the provx.py 300-character truncation caveat, the tool-call and tool-timeout gate signals, A's same-answer/different-answer stratification, and R1's Euler-only A_g expectation."
  - "The claims-jsonl note updates for C-0029 and C-0035 would erase existing notes (C-0032/E-0027 cross-reference; derangement-control and donor-repair status) if update replaces notes; carry the existing text forward or say explicitly that it is removed."
```