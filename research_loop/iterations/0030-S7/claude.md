> Re-submitted after an engine restart (cycle stopped to adopt template update 5855ed1). The execution itself was completed earlier and is unchanged: same artifacts in experiments/E-0051/results/.

# E-0051 execution report — storage-cut provenance on the frozen Euler panel

## Summary
E-0051 asked whether stored Euler tool outputs, cut to 300 characters at storage, hide printed-answer support (claim C-0050). The historical comparison the prereg asks for is infeasible: no record of the tool outputs before the 300-character cut exists for this panel, so no stored prefix could be paired and authenticated against a longer response. Using only logical identification from the stored rows (a stored output shorter than 300 characters was not cut; an attempt with the answer already in its prefix cannot be a missed case), 862 of 987 eligible attempts (87.3%) are identified with M = 0 and none with M = 1; the remaining 125 attempts are unknown, giving equal-problem-weighted identification bounds L = 0.000, U = 0.135 for the missed-support rate. All 13 synthetic matcher, boundary and identity fixtures passed. Zero GPU; about 10 s of CPU on gpu-server.

## What was run
- Script: `poc/e0051_storagecut.py` (new; no existing poc file edited), copied to gpu-server and run through `host/rloop/tools/gpu-server_job.sh` (log rows in `experiments/E-0051/results/jobs.jsonl`, logs in `results/jobs/`).
  1. `python3 e0051_storagecut.py ka` — known-answer fixtures (rc 0, PASS).
  2. `python3 e0051_storagecut.py discover` — bounded archive search (rc 0, 3.8 s).
  3. `python3 e0051_storagecut.py run` — panel freeze and identification (rc 0).
- Panel: `tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl` (170 problems x 6 seeds = 1,020 slots), written by `poc/tir_submit.py`, which stores every tool output as `o[:300]` and, in this S0 arm, writes no native `prov` field. Hashes in `results/manifest.json`.
- Matcher: frozen E-0040 semantics. Answer a = norm(last \boxed{} integer of `final`); P = 1 if some whole-number token of the stored outputs (joined by spaces) normalises to a. S would be the same matcher on the pre-cut response.
- Identification rule (logic only, no pre-cut text): P = 1 gives M = 0; P = 0 with every output shorter than 300 characters and as many stored outputs as calls gives S = 0, so M = 0; otherwise M is in [0, 1]. A P match ending exactly at character 300 of a 300-character output is flagged as boundary-ambiguous.

## Results
Known-answer fixtures (`results/ka_result.json`): 13/13 pass. They cover the answer before the cut, only after the cut, nowhere, a number crossing the cut, a crossing prefix that equals a different answer (flagged ambiguous, P=1 S=0), digit grouping (matcher 1 misses "1,234,567"; the tir_native provenance matcher finds it), a "submitted"-only output, a natural 300-character output, support in one of several calls, the same prefix with different suffixes, mismatched call or seed identity (rejected), and the identification logic.

Archive discovery (`results/discovery.json`): 1,442 files under `/NAS/SJ/POSTECH/nlp/results` (including `x44/`) whose names contain "euler" or "tirsub3" were scanned. 24 files contain some output over 300 characters, all OEIS runs in `x44/`; none contains a row of the panel's problem ids. Local project files hold no other copy. `tir_submit.py` keeps the full output only in memory (it is fed to the model and then cut), so pre-cut evidence was never written.

| Quantity | Value |
|---|---|
| Slots / rows present / duplicates / missing | 1,020 / 1,020 / 0 / 0 |
| Eligible attempts (parsable boxed answer) | 987 (33 without one; reported separately) |
| Problems with an eligible attempt / uncovered | 170 / 0 |
| Rows with a native `prov` field | 0 |
| Rows with stored outputs != calls | 0 |
| Eligible attempts with P = 1 (M = 0 identified) | 768 (77.8%) |
| P = 0, no output reaches 300 characters (M = 0 identified) | 94 |
| P = 0, at least one 300-character output (M unknown) | 125 (16 recorded correct, 109 recorded wrong) |
| Attempts identified with M = 1 | 0 (none could be, without pre-cut text) |
| Boundary-ambiguous P matches | 0 |
| Problems fully identified; mean D_i on them | 106; 0.000 |
| Identification bounds over all 170 problems (L, U) | 0.000, 0.135 |
| Tool outputs stored / exactly 300 characters / longer | 18,335 / 854 (4.7%) / 0 |
| Attempts with at least one 300-character output | 404 of 1,020 |
| Finish reasons | submitted 783, stop 233, length 4 |

The prereg's first hypothesis (M = 0 everywhere) can be neither confirmed nor refuted: M = 1 can only be shown with pre-cut text, which does not exist. The one-sided-loss hypothesis has no contradicting case (0 boundary-ambiguous matches), but P=1, S=0 cannot be observed either.

Accuracy and tokens (recorded labels, all 1,020 slots, 6 seeds): accuracy 0.515 (recorded label agrees with the row's `correct` field on 1,020/1,020). Mean tokens per attempt: generated 10,500, tool output fed back 641, prefill 203,169, spec 0. U = 100·acc − 0.5·ktok on generated tokens only is 46.2; fully charged U is unavailable because `tir_submit.py` retries an attempt after an exception without recording the discarded work, and the overlap of the prefill and tool-token fields with billing has not been reconciled. The pre-cut and prefix views share answers and tokens, so no method comparison exists. Logits are not stored.

## Deviations
- The historical pairing and authentication step could not run: no pre-cut outputs exist (prereg outcome "original records are unavailable … historical comparison is infeasible"). The bounds come from logical identification only, which the prereg allows ("narrowed only by established logical information").
- The second matcher implementation (tir_native `provenance`) was used on fixtures only; there is no native `prov` field in this panel to compare against.
- Discovery took 4 s, far under the 30-minute cap.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0051/results
sanity_test_passed: true
deviations:
  - "Historical pair authentication infeasible: no pre-cut tool outputs exist for the panel (tir_submit.py writes only o[:300]); bounds come from logical identification only."
  - "Native prov field absent in tirsub3 S0 rows; the second matcher was exercised on fixtures only."
changed_files_outside_experiment: ["poc/e0051_storagecut.py (new file, local and gpu-server)"]
summary: "No pre-cut evidence exists (historical comparison infeasible); logical identification gives 862/987 eligible Euler attempts M=0, 0 M=1, 125 unknown; bounds L=0.000, U=0.135; KA 13/13 pass."
```

~~~brief
**What changed.** E-0051 (storage-cut provenance check for C-0050, the claim that cutting stored tool outputs to 300 characters hides printed answers) ran: the tool outputs from before the cut were never saved for the Euler panel, so the planned comparison of each stored prefix against its full output is infeasible.
**What was run.** On the stored Euler panel (170 problems x 6 seeds = 1,020 attempts, zero GPU) we first checked the answer-matching code on 13 synthetic cases, searched 1,442 stored result files for any longer copy of the outputs, and then marked each attempt as "no missed answer" whenever the stored data alone proves it: the answer already appears in the stored prefix, or no output was long enough to be cut.
**Result.** Of 987 attempts with a parsable answer, 862 are proven to have no missed answer and none is proven to have one; 125 (each with at least one output exactly 300 characters long and no answer in the prefix) stay unknown. Weighting every problem equally, the missed-answer rate lies between 0.000 and 0.135; this is a range of what the data allow, not a confidence interval. 4.7% of the 18,335 stored outputs are exactly 300 characters long. Recorded accuracy is 0.515 with 10,500 generated tokens per attempt (utility 46.2 counting generated tokens only; fully charged utility is unavailable because retried work was not logged).
**Checks.** All 13 known-answer fixtures passed. The only deviation is that no full outputs exist to pair with the stored prefixes, so no case could be authenticated.
**Caveats.** Whether storage hides answers at all is still unknown, and the upper bound comes entirely from the 125 unresolved attempts. The cheapest way to find out is a new run that logs full tool outputs. Correctness labels are the recorded grades, not audited ones.
~~~
