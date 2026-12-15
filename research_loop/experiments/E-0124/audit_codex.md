E-0124 (forcing unfinished proofs at 16,000 tokens, with a medium-effort comparison) completed, and its reported aggregate results agree with the stored analysis and figures. The forcing result remains imprecise, not falsified: its utility interval includes zero. I cannot approve the experiment’s sizing conclusion because the preregistration specifies incompatible effect sizes that lead to opposite feasibility decisions. [OBS:experiment/results/analysis.json] [OBS:experiment/prereg.md]

The recorded tests passed, including judge sanity and fork integrity; the GPU job and cleanup have matching logs. The implementation keeps judging offline, preserves problem-level pairing, and charges the generated prefix in the forced policy. I inspected code and stored records without executing experiment code or producing new labels; I did not independently reproduce the bootstrap. [OBS:experiment/results/tests.json] [OBS:experiment/results/logs_txt/20261204-023733_e3cf95_e0124_gpu.txt] [OBS:experiment/code/pforce.py]

**Blocking — contradictory sizing target.** The preregistration’s sizing prediction specifies \(1.96s_D^2\) “for a 4 U gain,” while its required minimum detectable effect formula implies
\[
n=(2.80s_D/4)^2=0.49s_D^2.
\]
The analysis implements and reports both: approximately 1,346 versus 336 problems, respectively, against a 560-problem pool. Consequently, the contradiction changes the registered feasibility decision. The executor correctly preserved the literal registered coefficient, but that does not establish feasibility for the stated effect. Resolve the target effect, coefficient, and decision precedence in a revised design; retain these pilot observations without rerunning generation. [OBS:experiment/prereg.md] [OBS:experiment/code/pforce.py] [INFER]

**Nonblocking caveats.**

- The sign-change metric follows the explicitly registered substitution rule: audited proofs receive audit labels and unaudited proofs retain judge labels. Its value of zero must not be described as general grading robustness: the supplemental simulation reverses the gain’s sign in 96.8% of draws. That simulation extrapolates from a selected audit sample and draws error probabilities separately for individual proofs, so it is not a validated population correction or complete propagation of shared calibration uncertainty. [OBS:experiment/code/pforce.py] [OBS:experiment/results/analysis.json]
- The medium-effort result is a judge-labelled pilot observation on the same 30 development problems, with two attempts per problem. It supports further investigation, not an established accuracy-preserving improvement; the supplied blind audit covers forced and continued proofs, not medium proofs. [OBS:experiment/prereg.md] [OBS:experiment/results/audit/audit_labels.json]
- The supplied figures match the reported descriptive values and distinguish completed continued proofs in the score histogram. They do not establish statistical superiority. Per-length audit agreement requested by the preregistration is absent from the audit summary. [OBS:experiment/results/figures.yaml] [OBS:experiment/results/audit/audit_agreement.json]

```verdict
pass: false
redesign: true
redesign_reason: "Revise the sizing design to specify one target utility effect, its consistent sample-size coefficient, and precedence among the feasibility, grading-sensitivity, and pilot decision rules. The registered coefficient yields about 1,346 problems while the stated 4-U target yields about 336, crossing the 560-problem pool limit. Preserve the completed pilot observations; another generation run cannot resolve this design contradiction."
blocking:
  - "experiment/prereg.md, heldout_n_req_force16_ub90 prediction and decision rule at line 134, specifies 1.96*s_D_ub^2 for a 4-U effect. Under the required MDE formula, a 4-U effect requires 0.49*s_D_ub^2. experiment/code/pforce.py lines 674-677 and 740 preserve the literal formula and report both alternatives. The stored estimates of approximately 1,346 versus 336 problems produce opposite feasibility decisions against 560 available problems. Resolve the target and formula in a revised design rather than selecting an interpretation after observing results."
nonblocking:
  - "The sign-change metric correctly implements the registered audited-subset substitution, but its zero value does not establish grading robustness. The supplemental sign reversal relies on extrapolating selected-sample audit rates, and pforce.py lines 655-666 draw calibration probabilities separately for individual proofs rather than sharing calibration uncertainty within each simulated population. Keep this simulation explicitly exploratory."
  - "Medium-effort accuracy remains an offline judge-labelled development result; the supplied blind audit does not validate medium proofs. Do not promote the medium pilot threshold crossing into an accuracy-preserving method claim."
  - "The audit summary reports agreement by arm but omits the preregistered length-stratum summaries. This omission does not change the registered forced-arm agreement metric."
  - "The raw generation files omitted from the bundle are available in the original repository, and matching job logs exist there. Inspection covered code, stored records, aggregate consistency, and figures; the auditor did not execute analysis code or independently reproduce bootstrap intervals."
prereg_deviations:
  - "The one-item check used the assigned E-0124 path and ran inside the GPU job rather than using the E-NEW-A placeholder command."
  - "The three dry-run forks were retained as main-phase observations with the same settings and seeds."
  - "Generation stopped issuing at a configured 5,400 seconds rather than 5,760 seconds; neither deadline was reached."
  - "A supplemental simulation extrapolated audit disagreement rates to unaudited proofs, alongside the registered substitution analysis."
  - "Audit blinding could not conceal proof style or repeated problem identity, and the requested length-stratum agreement summaries were omitted."
  - "Fork and medium requests shared a thread pool, allowing phase overlap rather than strictly completing all forks and fork judging before medium generation; no budget cutoff was reached."
```