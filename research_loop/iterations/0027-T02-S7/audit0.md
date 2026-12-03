E-0052, the stored-Euler comparison of tail-confidence selection (CONF-TAIL) and shorter-attempt selection (SHORT), **does not pass audit yet**. The reported arithmetic is internally consistent, and the original project contains the hash-matching analysis script and referenced execution logs; however, evaluation validation, audit provenance, loader testing, and full-cost accounting remain incomplete. These are verification limitations, not evidence that C-0060—the hypothesis that the two selectors’ population ceilings straddle 2.0 utility units—has been falsified. [OBS:experiment/results/report.json] [OBS:experiment/results/manifest.json] [INFER]

I read code and retained records without executing the experiment, generating labels, or changing files.

### Checks that hold

The implementation averages both orientations and both seed blocks within each problem, then bootstraps complete problems using the registered 2,000 replicates and analysis seed 21. Its CONF-TAIL and provenance-gated baseline implementations match the historical selector functions inspected in the original project. No training or checkpoint loading occurs in this diagnostic. [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

Arithmetic spot checks agree with the report: the CONF-TAIL cell means sum to −1.56225 + 1.65030 = 0.08805 utility units, and its ceiling retains only the positive 1.65030 contribution. For ONE, retaining the first attempt, 44.5588235 − 0.5 × 9.52978235 = 39.7939323 utility units. These are consistency checks on stored outputs for the reported 170 problems and two seed blocks, not an independent reconstruction from source attempts. [OBS:experiment/results/report.json]

The original experiment directory contains the job logs omitted from the supplied copy, including the successful sanity output and failed SSH connection attempt. The sanity log records the registered algebra targets, but does not establish loader coverage. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0052/results/jobs/]

### Blocking findings

1. **“Validated” labels exceed the evidence retained.** The preregistration requires specification, gold-answer, final-text and parsing validation. At `experiment/results/evaluation_audit.jsonl:32`, for example, validation establishes agreement between the extracted answer and stored gold; the record explicitly says gold was not independently recomputed. The report describes this same automated procedure for the queued attempts, with manual reading limited to flagged cases. Independent recomputation is not necessarily required, but specification and gold validation need supporting evidence beyond agreement with the existing dataset. Until supplied, the bounds fixing these labels cannot be described as covering all evaluation uncertainty. **Fix:** retain the required validation evidence or mark unsupported validation dimensions unresolved and revise the bounds and conclusions. [OBS:experiment/prereg.md:50] [OBS:experiment/exec_report.md:54] [OBS:experiment/results/evaluation_audit.jsonl:32]

2. **The audit-producing computation lacks execution provenance.** `experiment/results/jobs.jsonl:1–9` records freeze, sanity, inventory, auditqueue and report jobs, but no job producing `automated_checks.json` or `evaluation_audit.jsonl`. The analysis script merely consumes the latter at lines 312–319. Source attempt files are also unavailable at the inspected local and NAS paths, preventing direct verification of loader output and the complete panel. **Fix:** retain the audit-generation code, command and log, and make the hashed source records—or a sufficient lossless audit export—available. The existing analysis-job logs resolve only part of the provenance requirement. [OBS:experiment/results/jobs.jsonl] [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py:312] [OBS:experiment/results/manifest.json]

3. **The required loader sanity test was not run.** The preregistration requires fixtures through the production loader. The script’s sanity function constructs already-parsed dictionaries at lines 195–238, bypassing file loading, parsing, eligibility and source-field interpretation. Inventory and historical reproduction do not provide known-answer coverage of those operations. **Fix:** have the executor run retained synthetic source records through the production loader and downstream calculation, with exact expected outputs and a logged job. [OBS:experiment/prereg.md:56] [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py:195]

4. **Absolute utility endpoints use an unverified replacement for fully charged cost.** The loader assigns both length and cost from `out_tokens` at line 129. The generation code separately accumulates completion tokens, prefill and tool-output tokens; the report acknowledges that the latter costs are not retained as charges. This supports a completion-token diagnostic, but does not establish the preregistered full-cost endpoint. **Fix:** establish the registered charging convention and completeness from retained accounting evidence, or designate full-cost ceilings infeasible while preserving explicitly labeled completion-token results and common-cost-cancelling selector contrasts. [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py:129] [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py:25] [OBS:experiment/exec_report.md:61]

### Nonblocking findings and interpretation

- The reported “right-rate” conditions on switching attempts, whereas the theoretical quantity is selector accuracy across all correctness-discordant pairs. Those quantities are not interchangeable. Report the theoretical quantity separately or state that the switch-conditioned rate is descriptive only. The direct purchase-payoff calculation does not depend on this substitution. [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py:363] [OBS:prev/synthesis.md]
- The nominally label-free inventory computes correctness and reports historical grading changes before audit-queue construction. Eligibility does not visibly depend on correctness, so this is an ordering deviation rather than demonstrated outcome-based selection. [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py:125] [OBS:~/SJ/POSTECH/nlp/poc/e0052_selector_ceiling.py:245]
- Paired accuracy intervals exist in `report.json`, but the execution report omits them and an explicit Pareto comparison. Include both, with uncertainty and the completion-token limitation stated. Omitting unmatched Progressive-Hint Prompting and ASC-2 records is permitted by the preregistration. [OBS:experiment/results/report.json] [OBS:experiment/prereg.md:25]
- The reported outside-experiment script addition is disclosed. The shared repository contains other changes, but without a before-run snapshot they cannot be attributed to this experiment. No unreported experiment-specific modification is established. [OBS:experiment/exec_report.md:77] [INFER]

Keep the pilot descriptive and claim status unchanged. Its reported confidence intervals remain uncalibrated for confirmation, and unresolved evaluation and accounting issues are separate from statistical imprecision. [OBS:experiment/prereg.md] [INFER]

```verdict
pass: false
blocking:
  - "Specification and gold-answer validation are not established by the retained parser-versus-stored-gold checks; provide validation evidence or revise unresolved-label bounds."
  - "The automated evaluation-audit computation has no matching job record or retained producer code, and source attempts are unavailable for direct verification; retain the missing provenance and source evidence."
  - "Known-answer fixtures bypass the production loader despite the preregistered requirement; execute and retain loader-level fixtures before accepting end-to-end correctness."
  - "Absolute utility ceilings substitute completion-token counts for unverified fully charged costs; establish accounting completeness or mark full-cost endpoints infeasible."
nonblocking:
  - "Analysis code matches the manifest hash, and referenced analysis-job logs were recovered from the original project directory; package them with the portable audit bundle."
  - "Switch-conditioned right-rates do not equal the selector accuracy used in the theoretical exchangeability model; distinguish the estimands."
  - "The inventory computes correctness before audit-queue construction, although the inspected eligibility rules do not select on correctness."
  - "The execution report omits retained paired accuracy intervals and an explicit Pareto comparison."
  - "The outside-experiment script addition is disclosed; other shared-repository changes cannot be attributed without a before-run snapshot."
prereg_deviations:
  - "Implementation and output paths changed, and execution used the gpu-server job wrapper."
  - "Completion-token counts replaced unverified fully charged costs."
  - "Synthetic fixtures bypassed the production file loader."
  - "Evaluation validation used automated extraction checks and flagged-case reading without retained evidence establishing the required specification and gold validation."
  - "The nominally label-free inventory included correctness analysis."
  - "The human-readable report omitted the required explicit Pareto comparison."
```