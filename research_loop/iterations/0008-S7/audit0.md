E-0042 (STRAT-LEDGER, a stored-attempt utility accounting diagnostic) does **not pass audit**: execution provenance is incomplete and the registered evaluation-validity audit remains unfinished. The recovered run log agrees with the headline results, and static inspection supports the core accounting formulas, but neither establishes that the reported run used the frozen inputs. [OBS:experiment/exec_stdout.md] [INFER]

### What could be verified

I read the implementation and its trace supplement in `~/SJ/POSTECH/nlp/poc/`, and recovered `host/rloop/experiments/E-0042/results/run.log` outside the supplied bundle. Its utility contrasts and threshold classifications match the executor’s summary: Euler and MathConstruct are underpowered; OR remains imprecise. These are recorded-output-token results, not verified full-cost method gains. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0042/results/run.log]

The implementation contains the registered ordered-pair formulas, problem-clustered ratio bootstrap, simultaneous interval tails, and both power conditions. The fixed comparators charge the additional attempt when purchased; no tuned policy or strongest-baseline superiority is established. Model checkpoint, training split, and `model.eval()` checks are inapplicable to this stored-row diagnostic. [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py]

The implementation hash matches `ka_result.json`, and the preregistration hash matches `prereg.lock`. The recorded synthetic coverage totals satisfy the registered acceptance criterion; the recovered log reports successful stored-headroom reproduction. Without execution records, these remain artifact-level consistency checks rather than independently verified execution. I ran no experiment, generated no labels, and recomputed no empirical measurements. [OBS:experiment/ka_result.json] [OBS:experiment/prereg.lock] [INFER]

### Findings

**Blocking — Missing frozen inputs and job provenance.** Both supplied manifests are empty; the original experiment directory also has empty manifests. Neither location supplies `results/jobs.jsonl` or corresponding job logs. Consequently, the recovered output cannot establish input/dependency identity, execution chronology, commands, or compliance with the automated wall-clock cap. Restore the original pre-run manifest and contemporaneous records for the controls, analysis, and supplement; do not reconstruct them as though they were frozen beforehand. [OBS:experiment/manifest.json] [OBS:experiment/results/manifest.json] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0042/]

**Blocking — Required evaluation audit is unfinished.** `experiment/exec_stdout.md:19` explicitly acknowledges that the contributing-disagreement audit required by `experiment/prereg.md:174` has not occurred, yet line 22 declares execution done. Claude must complete the registered statement, answer, gold/checker, and execution-record review, preserving unresolved cases and separate corrections. Until then, substantive interpretation is not cleared. [OBS:experiment/exec_stdout.md] [OBS:experiment/prereg.md]

**Blocking — The project record overgeneralizes the diagnostic.** The E-0042 section of `docs/prereg/PREREG_DIFF.md`, beginning at line 2876, concludes that a worthwhile method must detect silent errors rather than use trace/status signals. Testing one fixed visible-replacement comparator and restricted oracle quantities cannot exclude other trace-based gates or selectors, particularly with underpowered or imprecise endpoints. Remove that necessity claim and retain the restricted accounting interpretation pending evaluation audit. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]

**Nonblocking — Trace summary contradicts the log.** `experiment/exec_stdout.md:14` says no lineage fields exist, while the recovered log explicitly reports `prefill_tokens` and `unsubmitted_messages` for Euler and OR. Absence of parent identifiers also does not demonstrate independent sessions. Correct the summary, distinguish available accounting metadata from explicit parent/session identifiers, and describe code-cap hits as possible truncation rather than proven loss. [OBS:experiment/exec_stdout.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0042/results/run.log] [INFER]

**Nonblocking — Failed-gate families still undergo interval computation.** `poc/stratledger.py:287–291` computes original and sensitivity intervals for all feasible families before suppressing their publication at line 303. This differs from the preregistered passing-family-only inference flow. Restrict those computations to passing families; no failed-gate threshold decision appears in the recovered log. [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py]

The separate trace script was explicitly accepted in the recorded pre-flight review. Outside-experiment edits are disclosed, but the shared working tree has unrelated changes and no experiment-specific before/after snapshot; attribution of additional edits is therefore unresolved, not evidence of unauthorized changes. [OBS:~/SJ/POSTECH/nlp/host/collab/reviews/preflight_e0042d_by_codex.md] [OBS:experiment/exec_stdout.md] [INFER]

```verdict
pass: false
blocking:
  - "E-0042 has empty manifests and lacks matching job records and job logs; restore contemporaneous execution provenance before accepting the reported results."
  - "The registered contributing-disagreement evaluation audit is unfinished; Claude must complete it before substantive interpretation or execution completion."
  - "The project record incorrectly excludes broader trace-based methods from restricted, inconclusive accounting results; remove the unsupported necessity claim."
nonblocking:
  - "The trace summary must acknowledge stored prefill_tokens and unsubmitted_messages, avoid inferring session independence from missing parent identifiers, and qualify code-cap hits as possible truncation."
  - "The implementation computes intervals for failed-power-gate families despite withholding their publication; restrict inferential computation to passing families."
  - "No experiment-specific change snapshot establishes whether additional outside-directory edits belong to E-0042."
prereg_deviations:
  - "The required bounded evaluation-validity audit has not been performed."
  - "Trace reporting uses a separate descriptive script, as accepted in the recorded fourth pre-flight review."
  - "Intervals and sensitivity intervals are computed internally for families that fail the registered power gate."
  - "The implementation duplicates the headroom loader logic instead of calling headroom.load(); static comparison supports the main grading and clustering conventions, but frozen-input equivalence remains unverified."
```