E-0170, the premise-witness priority diagnostic on 64 unseen theorems, passes the audit for its preregistered panel decision. Premise-witness priority and first-survivor selection submitted the same statements at the same token cost, and the registered strict grade reproduces all four decision metrics in the executor’s equivalence-first report. [OBS:experiment/results/per_unit.jsonl] [OBS:experiment/results/summary.json] The preregistered decision is to park premise-witness priority for this formal-proof setting. The selected synthetic panel leaves performance on other theorem families unknown. [INFER]

## Decision checks

The four generation jobs each logged 128 normal completions, and the analysis recorded all eight samples for each of the 64 theorems, clearing the 59-theorem gate. The one-item replay, two-theorem smoke run, and known-answer checks have matching successful job records and logs. The run used 0.78 graphics processing unit (GPU) hours against a 2-hour budget. I checked the stored artifacts and spot-checked the original generation traces without running experiment code. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt] [OBS:experiment/results/sanity_test.json]

| Arm | Strict Lean-verified faithful rate | Mean input and output tokens per theorem |
|---|---:|---:|
| One-shot | 31.25% | 3,398 |
| First survivor, up to eight samples | 92.19% | 10,952 |
| Symbol coverage, up to eight samples | 92.19% | 11,085 |
| Premise-witness priority, up to eight samples | 92.19% | 10,952 |

These points use the same 64 theorems and one generation panel with eight ordered samples per theorem. The selectors charge for every sampled translation they scan, including those scanned before falling back to the first survivor. [OBS:experiment/code/analyze.py] [OBS:experiment/results/summary.json]

- **Rescues and matched-cost gain.** Priority had zero rescues and zero regressions against first survivor. The one-sided 95% Clopper–Pearson upper bound for zero rescues in 64 theorems is \(1-0.05^{1/64}=0.04573\), below the registered 0.05 stop threshold. The observed matched-cost gain and its paired theorem-bootstrap interval are both zero. The bound serves as the registered diagnostic on this panel. [OBS:experiment/prereg.md] [OBS:experiment/results/metrics.json]
- **Residual room after symbol coverage.** On T027, the matching endpoint-cardinality theorem, first survivor and priority stopped at sample 0 after 3,572 tokens. Symbol coverage scanned samples 0 and 1 for 12,114 tokens and selected a statement that compared the two endpoint counts instead of comparing each count to the number of edges. Sample 2 preserved the reference and was a strict, Lean-verified survivor. This is the stored headroom case, so the observed share is 1 of 64 and its upper bound is 0.07199. The observed share falls below the preregistration’s 0.05 trigger for adding another selector. [OBS:experiment/results/raw/gen_2.jsonl] [OBS:experiment/results/candidates.jsonl] [OBS:experiment/results/per_unit.jsonl] [OBS:experiment/prereg.md]
- **Grade and proof checks.** The engine’s pre-audit flag correctly identifies the headline grade change. The corresponding decision-change flag is unsupported by the stored strict results, which reproduce all four registered metrics. The Lean check uses a candidate’s canonical statement class, preserving types and logical content under renaming and reordering. Reference proofs are reused for matching classes, and the candidate cache records eight newly checked classes. No figure manifest was supplied, and the executor reported no changes outside the experiment directory. [OBS:experiment/audit_feedback.md] [OBS:experiment/results/summary.json] [OBS:experiment/code/fl.py] [OBS:experiment/code/analyze.py] [OBS:experiment/results/lean_cache.json] [OBS:experiment/exec_stdout.md]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "experiment/code/analyze.py:217–225 exports the equivalence grade to the decision file even though the preregistration makes strict faithfulness primary. The stored strict analysis reproduces all four registered values, so this deviation leaves the panel decision intact. Lead the report and decision export with the strict results."
  - "experiment/code/grading.py:122–133 treats agreement on small graphs as affirmative equivalence, although the registered secondary grade leaves such cases unresolved without an equivalence argument. The survivor breakdown contains no success accepted through small-graph agreement alone. Preserve unresolved labels in subsequent uses of this grader."
  - "experiment/code/analyze.py:159–165 suppresses potential rescues whenever the comparator is ambiguous, and lines 149–179 do not apply the registered adverse ambiguity assignment when computing the signal. An ambiguous comparator can fail while a distinct priority pick succeeds. The unchanged priority picks and the stored headroom disagreement leave this panel's decisions intact. Apply adverse assignments to distinct picks and couple the label when both selectors submit the same statement."
  - "experiment/code/sanity170.py:30–35 tests a local copy of the selection logic. The production rule agrees on inspection with the tested cases and with the spot-checked stopping costs. Route the fixture through the production selector so it can catch future selection regressions."
  - "experiment/code/analyze.py:101–109 stores Lean pass flags and timings while discarding proof plans and detailed verifier output. Job logs, manifest flags, and cache entries document the checks, with limited evidence for independent certificate inspection. Retain the canonical declarations and verifier output alongside future certificates."
  - "experiment/code/gen.py:44–58 does not retain token usage for failed HTTP attempts or record logits. All shipped analysis samples have normal finish reasons, and the registered costs use returned prompt and completion counts. The cost figures therefore cover recorded generations and the traces support no logit-based diagnosis."
prereg_deviations:
  - "The executor reported theorem equivalence as the headline grade and exported it to metrics.json. The registered strict grade was retained and gives the same decision metrics."
  - "The secondary equivalence implementation accepts small-model agreement as faithfulness. The reported held-out survivor results use normal-form agreement or the ambient-object reduction."
  - "Lean proof status was checked per canonical statement class, with existing reference status reused for identical classes, rather than by compiling every submitted text separately."
  - "The generation seed derivation added the E0170 tag. The prompt, sampling settings, shared candidate order, and sample indices were preserved."
  - "The executor reported enlarged proof-search budgets relative to the original teammate defaults. The implementation uses the same inherited search budgets as the preregistration's E-0167 starting code."
  - "The smoke job generated two held-out theorems before release, and the first production shard regenerated both at the same sample indices and seeds. The reported GPU budget includes the smoke job separately."
```