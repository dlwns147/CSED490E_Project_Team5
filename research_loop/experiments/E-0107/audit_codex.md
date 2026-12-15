E-0107 (the fresh Euler restart-policy pilot) **passes this repair audit for its limited pilot decision**. The previous blocker—validating gold answers using the experiment’s own generations—is resolved by a retained public answer-list comparison and matching execution logs. [OBS:experiment/results/gold_provenance.json] The result remains conditional on replay validity and does not authorize claim promotion or population-level falsification. [OBS:experiment/prereg.md]

The repair script compares dataset keys against a separate community answer list; its final execution log matches the stored result of 170 matches, no conflicts, and no unresolved entries. I inspected the source copy and corresponding adjudication entries for Euler problems 184, 475, and 972. This provides external corroboration, although not an independent mathematical derivation of every answer. [OBS:experiment/code/e0107_gold_provenance.py:13] [OBS:~/SJ/POSTECH/nlp_data/euler_dl/Solutions.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/jobs/20261203-220517_7c32eb_gold_provenance2.log]

For 170 problems with three generation seeds, the retained contrast for C-0146 (restart at 16,000 tokens) against termination-triggered RESTART remains −1.37 accuracy points and −1.75 utility units, with a 95% utility interval of [−3.00, −0.61]. This supports the registered “not admitted” pilot decision, conditional on C-0167 (token-cap invariance required for replay). [OBS:experiment/results/gold_provenance.json] [OBS:experiment/prereg.md]

Remaining issues are nonblocking for that decision:

- **The unresolved-gold bound is not generally valid.** `experiment/code/e0107_gold_provenance.py:53` changes only pairs already disagreeing under the existing key. An incorrect key could also turn two currently wrong, distinct answers into a correctness disagreement. Bound all distinct policy outputs on unresolved problems, with consistent problem-level labels. The stored unresolved set is empty, so this defect does not affect the present result. [OBS:experiment/code/e0107_gold_provenance.py:53] [INFER]
- **The report still mixes superseded and repaired results.** Its opening selected-cutoff interval and later hazard table disagree with its repair tables. Replace the stale summaries with final stored outputs, and mark historical values explicitly. [OBS:experiment/exec_report.md:8] [OBS:experiment/exec_report.md:36] [OBS:experiment/exec_report.md:107]
- **Resource accounting and portability remain incomplete.** The reported GPU total omits the additional grader-audit allocation recorded in the ledger. Original repair logs are accessible on the host but absent from the portable bundle; reconcile the total and include those logs. [OBS:experiment/exec_stdout.md:5] [OBS:experiment/results/jobs.jsonl]

```verdict
pass: true
blocking: []
nonblocking:
  - "The unresolved-gold sensitivity code only changes existing correctness disagreements; bound all distinct policy outputs under consistent problem-level labels before using it with unresolved gold. The current unresolved set is empty, so the present result is unaffected."
  - "The execution report retains superseded cutoff intervals and hazard results; replace them with final stored outputs."
  - "The reported GPU-hour total omits the additional grader-audit allocation recorded in jobs.jsonl; reconcile the total."
  - "Repair logs are accessible on the host but absent from the portable bundle; retain portable copies and a versioned answer-source snapshot."
  - "The repaired terminal-event construction still lacks a retained regression fixture."
  - "Replay remains conditional on token-cap invariance, and this pilot authorizes no claim promotion or population-level falsification."
prereg_deviations:
  - "Separate variance-component estimates were replaced with identified sums and projection bounds."
  - "The adaptive self-consistency reference uses a modified answer-selection rule."
  - "Progressive-hint and ALWAYS-SHORTER reference points and active-parameter-token metrics remain omitted."
  - "The matched-cost frontier lacks registered bootstrap refitting, and input-cost sign classifications lack uncertainty."
  - "GPU 0 replaced the planned GPUs 2–5, and lane accounting uses retained phase records after an SSH transport failure."
  - "Post-audit repairs added refitted hazard intervals, a paired slope interval, a grouped selected-cutoff bootstrap, disagreement adjudications, and external answer-key corroboration."
```