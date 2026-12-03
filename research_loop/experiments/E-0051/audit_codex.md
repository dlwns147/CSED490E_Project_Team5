E-0051 (the historical storage-truncation diagnostic) **does not pass audit**: archive discovery can overlook full outputs, and the identification bounds lack independently inspectable source evidence. The retained logs confirm execution and passing synthetic fixtures, but cannot establish source-level correctness. C-0050 (the hypothesis that stored prefixes hide printed-answer support) remains unresolved. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/ka_result.json] [INFER]

## Blocking findings

1. **Archive discovery cannot establish that pre-cut evidence does not exist.** In `~/SJ/POSTECH/nlp/poc/e0051_storagecut.py:120`, `outs or outs_full or raw_outs` checks only the first nonempty field. Stored prefixes in `outs` therefore conceal longer responses in another field. Lines 97–125 also do not establish the preregistered local-results and retained-execution-log coverage, and silently skip unparsable records. The absence claims in `experiment/exec_stdout.md:6,20,40` exceed the evidence. Inspect fields independently, document searched and skipped sources, retain parsing diagnostics, and report “not recovered within the inspected sources” unless stronger evidence becomes available. [OBS:~/SJ/POSTECH/nlp/poc/e0051_storagecut.py:120] [OBS:experiment/prereg.md] [INFER]

2. **The reported bounds cannot be verified against original responses or a complete frozen manifest.** `experiment/results/attempts.jsonl:1` illustrates the retained schema: derived answers, output lengths and support flags, without original final-answer text or output strings. Referenced source files were unavailable at the checked local and NAS paths. `manifest.json:1` supplies filenames and hashes but no generating versions or call lineage; the script writes this manifest after endpoint processing at lines 169–172. Restore hashed original rows and dependency/provenance records, and document the actual freeze timing. Until then, the bounds are unverified derived results. [OBS:experiment/results/attempts.jsonl:1] [OBS:experiment/results/manifest.json:1] [OBS:~/SJ/POSTECH/nlp/poc/e0051_storagecut.py:169] [INFER]

## Nonblocking findings

- **The discovery narrative contradicts its log.** `experiment/exec_stdout.md:20` describes all longer-output files as OEIS runs, whereas the discovery log includes Euler and OR hint-probe files. Correct the description and inspect their identity schemas before interpreting unmatched IDs as irrelevant executions. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0051/results/jobs/discover_20261202173558.log]

- **Duplicate and missing-field handling violates registered safeguards.** Script lines 147–149 overwrite duplicate rows; line 156 converts missing outputs and call counts to empty/zero values; line 192 zero-fills missing token fields. These choices can manufacture complete coverage or understate costs. Preserve conflicting records as unresolved and distinguish missing fields from genuine zeros. No duplicate-induced effect is demonstrated by the supplied summary, which reports no duplicates. [OBS:~/SJ/POSTECH/nlp/poc/e0051_storagecut.py:147] [OBS:experiment/results/summary.json] [INFER]

- **The identity fixture does not establish execution identity.** Script lines 41–43 and 71–74 test logical keys and prefix equality without distinct session/execution identifiers or source versions. Different executions sharing those keys can pass. Strengthen this control before accepting historical pairs; no accepted historical pair is reported here. [OBS:~/SJ/POSTECH/nlp/poc/e0051_storagecut.py:41] [INFER]

- **The portable package omits available job logs.** The supplied `experiment/results/jobs/` is empty. All three referenced logs were recovered at the original project directory, so execution is verifiable here; include them in the package to make that verification portable. [OBS:experiment/results/jobs.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0051/results/jobs/]

## Checks and interpretation

The preregistration hash matches its lock, and the inspected script hash matches the synthetic-test artifact. The recovered known-answer log records all 13 fixtures passing before the endpoint run. This establishes execution of those fixtures, subject to the identity-control limitation above. [OBS:experiment/prereg.lock] [OBS:experiment/results/ka_result.json] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0051/results/jobs/ka_20261202173555.log]

The run log, summary and report agree on the reported panel totals. Manual arithmetic checks give \(768+94=862\) identified attempts and \(862+125=987\) eligible attempts; the reported accuracy and generated-token mean reproduce utility rounded to 46.2. The implementation averages bounds within problems before averaging across problems, as registered. These checks establish internal consistency, not independent validation of the upper bound against original responses. [OBS:experiment/results/summary.json] [OBS:~/SJ/POSTECH/nlp/poc/e0051_storagecut.py:174] [INFER]

This diagnostic compares representations of the same attempts, so training leakage, checkpoint selection and compute-matched answering arms are not applicable. The report appropriately labels correctness as recorded grades, separates token categories, marks fully charged utility unavailable, and acknowledges missing logits. No method improvement or population conclusion is established. [OBS:experiment/prereg.md] [OBS:experiment/exec_stdout.md:42] [INFER]

Neither `results/metrics.json` nor `results/figures.yaml` is supplied; there are no supplied figures to validate. The external script addition is disclosed, but the package cannot establish whether other external changes occurred. The historical pairing remains infeasible with the evidence recovered—not falsified or statistically imprecise. [OBS:experiment/exec_stdout.md:57] [OBS:experiment/results/] [INFER]

```verdict
pass: false
blocking:
  - "Archive discovery can hide full-output fields behind stored prefixes and does not establish required source coverage. Correct the search and restrict absence claims to inspected sources."
  - "Original response evidence and complete frozen execution provenance are unavailable for independent verification of the identification bounds. Restore hashed source rows and document source versions, lineage and freeze timing."
nonblocking:
  - "The discovery narrative incorrectly describes all longer-output files as OEIS runs despite logs naming Euler and OR hint-probe files."
  - "Duplicate rows are overwritten and missing fields are converted to empty or zero values. Preserve conflicts and missingness explicitly."
  - "The authentication fixture checks logical keys and prefixes without distinct execution identifiers or source-version consistency."
  - "The supplied package omits job logs recovered from the original project directory. Include those logs for portable verification."
prereg_deviations:
  - "Historical pre-cut pairing and authentication were not performed; logical identification bounds were reported instead, which the preregistration permits conditionally."
  - "The required local-results and retained-execution-log search is not established by the discovery implementation."
  - "The manifest is persisted after endpoint processing, without a separately retained complete pre-endpoint freeze."
  - "The implementation overwrites conflicting duplicates and zero-fills absent fields contrary to registered safeguards."
  - "The identity control does not establish distinct execution identity and source-version consistency."
  - "The second matcher was exercised only on synthetic fixtures because the historical panel reportedly lacks native provenance fields."
```