E-0123 (the stored Euler prefix-versus-terminal confidence audit) still does not pass. The rerun corrects six-entry lists but substitutes a different metric wherever fewer than five log probabilities were retained. The available artifacts support exploratory results for that substitute metric; they do not establish the preregistered confidence endpoints. [OBS:experiment/code/e0123_modes.py:20] [INFER]

**Blocking — the registered confidence metric remains unavailable.** At `experiment/code/e0123_modes.py:20–23`, lists with fewer than five finite entries are averaged using their actual length. The preregistration requires the negative mean of exactly five top log probabilities. The executor reports this fallback for 11,031 tokens; its frequency within decision-relevant windows and its effect on pair ordering are not established. A small bank-wide fraction does not bound changes to a rank-based endpoint. [OBS:experiment/exec_report.md] [OBS:experiment/prereg.md] [INFER]

The new four-entry fixture explicitly validates the substitute calculation rather than recovering the missing fifth value. The source logger retains rounded dictionary values and summary counts, but its HTTP record does not preserve the missing candidate probabilities. Thus another identical rerun cannot repair the registered metric. A revised design must specify a recoverable confidence statistic and missing-data treatment, or use data retaining complete top-five probabilities. This affects `r_conf_prefix_lo_adj`, used by both win and kill predictions, and the terminal-versus-prefix interpretation. [OBS:experiment/code/e0123_modes.py:30] [OBS:~/SJ/POSTECH/nlp/poc/e0103_core.py:78] [INFER]

The repair otherwise behaves as reported:

- Sorting and selecting five entries fixes the six-entry defect; the six-entry, ordering and two-token fixtures pass in the retained successful rerun. [OBS:experiment/results/analysis.json]
- Successful one-item and full rerun records follow the failed strict-assertion runs. The full rerun log agrees with the exported confidence estimates and intervals. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/20261204-023446_1e3490_nlp_e0123_fix2_fu.txt]
- Under the fallback metric, prefix confidence remains 0.419 with adjusted interval [0.274, 0.581], across 31 contributing problems from three stored seeds. No registered prediction threshold is met by the exported metrics; that does not validate the missing-data substitution. [OBS:experiment/results/analysis.json] [OBS:experiment/results/metrics.json]
- The regenerated figure matches those exported intervals and uses the full probability axis. Its clipped axis-label ending is cosmetic. [OBS:experiment/results/figures/pair_rates.png]

I read code and retained records without running experimental code or producing new measurements. The outcome is **infeasible as preregistered for exact confidence**, alongside **imprecise exploratory substitute-metric results**, not a falsification of either mechanism. [INFER]

```verdict
pass: false
redesign: true
redesign_reason: "The retained bank lacks five candidate log probabilities for some tokens, so the registered exact top-five confidence statistic cannot be recovered from the supplied artifacts. Specify a recoverable statistic and explicit missing-data treatment in a revised exploratory design, or use complete top-five records. Preserve the existing fallback results as descriptive and do not change claim status."
blocking:
  - "At experiment/code/e0123_modes.py:20–23, tokens with fewer than five finite log probabilities use a variable-length mean instead of the preregistered top-five mean. The fixture at lines 30–37 validates that substitution rather than the registered metric. No window-level sensitivity or rank-invariance evidence establishes that missing entries cannot change r_conf_prefix_lo_adj, its win and kill predictions, or the terminal-versus-prefix interpretation. Complete candidate probabilities or a revised design are required."
nonblocking:
  - "At experiment/code/e0123_modes.py:163–165, executor-chosen decision effects remain exploratory precision assumptions rather than a prospective power certificate."
  - "At experiment/code/e0123_modes.py:173–177, numeric regrading reports changed pair membership without corrected-label endpoint sensitivity. Retain registered-label qualification and resolve sensitivity before interpreting mechanisms."
  - "At experiment/code/e0123_modes.py:187–188, ONE_U excludes prefill tokens. Label it generated-token utility; fully charged utility is required for a cost comparison."
  - "Successful reruns have matching job records and retained logs under results/logs_txt, but logs are not packaged at the expected results/jobs locations and figure generation lacks a retained job record."
  - "The executor reports no outside-experiment changes, but an independent outside-directory diff is not supplied."
  - "The report's command-duration summary describes the initial runs rather than the successful final reruns."
prereg_deviations:
  - "Tokens with fewer than five stored log probabilities use all available finite entries rather than exactly five."
  - "Decision effects of 0.20 for reminders and 0.10 for confidence and calls were supplied by the executor."
  - "Planted simulations use 1,500 bootstrap resamples rather than the general 10,000-resample setting."
  - "Submitted-and-active comparisons were added as descriptive analyses; length-tertile matching was already preregistered."
  - "Calls and reminder counts are read from attempt summaries rather than reconstructed from events."
  - "RESTART baseline values are quoted rather than recomputed, and its input-token and utility summaries remain absent."
```