# Audit E-0220

## Recomputed verdict

**HOLD.** LEAN-STMT closed 5 of 16 lemmas. The comparator hull reached 2 of 16 at LEAN-STMT’s mean token cost, giving a gain of **0.1875**. The registered 95% lemma-bootstrap interval was **[−0.0625, 0.4375]**. It includes zero and the 0.25 promotion threshold.

| Locked row | Value from 16 units | Margin | Reference scorer 95% interval | Registered hull-bootstrap 95% interval |
|---|---:|---|---|---|
| WIN, gain > 0.25 | 0.1875 | 0.0625 below threshold | [0, 0.4375] | [−0.0625, 0.4375] |
| KILL, gain < 0.05 | 0.1875 | 0.1375 above threshold | [0, 0.4375] | [−0.0625, 0.4375] |

Both margins are inside the sampling uncertainty. The five positive `gain_vs_hull` rows are P02, P04, P05, P06 and P16. Each contributes 0.875 and the other eleven contribute −0.125, giving a mean of 3/16. V3 closed P05 and P09 at every plan budget. Its one-draw point already attained 0.125 at 15,093.6875 mean tokens. LEAN-STMT used 21,663.1875, below the registered ceiling of 66,843.75, twice V3’s four-draw mean of 33,421.875. The preregistration’s additional KILL test also fails because the upper bound exceeds 0.25.

I recomputed the point result from the unit records. The bootstrap endpoints come from the saved panel aggregate and production scoring log. I inspected both interval implementations without executing either scorer.

## Validity

- **Coverage.** All four arms have records for the same 16 panel lemmas, above the registered minimum of 14. All 16 frozen intended propositions passed the corrected elaboration check before panel generation. The first check had returned exit code zero despite internal errors. Its replacement records the individual checks.
- **Production scoring.** The finalization log records the frozen pipeline, 27 selected statements reviewed and one disagreement adjudicated. The committed selections hash matches the file and the digest in the review artifact. The decision uses arm-blind faithfulness judgments and proof acceptance, with the registered statability gate for the language-based arms. Bounded Lean equivalence is auxiliary evidence. The smoke records show the four rubric controls classified correctly, a `sorryAx` proof rejected, and the planted drifted first proof selected before review.
- **Leakage.** The inspected prompt builders keep intended declarations out of LEAN-STMT, V3 and TEAM. V3’s worked examples are named development tasks. Only PROOF-GIVEN receives the intended declaration. The stage-one freeze predates panel generation, and the supplied panel-units and intended-source hashes match. I could not independently compare the original sealed English file to its preregistered digest or inspect the raw request archive. The supplied evidence supports separation, with those provenance limits.
- **Matched baseline and rival.** LEAN-STMT and V3 used GPT-OSS-20B on the same English lemmas, with charged prompt and completion tokens through each stopping point. The hull contains zero, TEAM on Qwen3-4B, and V3 at one through four plan draws. TEAM closed 0/16. The registered PROOF-GIVEN diagnostic closed 5/16 and was excluded from the hull. LEAN-STMT produced six accepted proofs, five on statements judged faithful. These counts do not establish either registered failure mechanism as decisive.
- **Job reconciliation.** The 25 ledger entries represent 23 distinct runs. Two entries repeat the terminal records for the intended-proposition checks. For 21 runs, including the failed first sanity run and finalization, the start time, end time and return code match the log stamps. For `sanity-lean-v4` and `sanity-lean-v5`, Slurm cancellation messages match the job IDs and terminal times. All 23 runs are accounted for.
- **Preregistration lock.** The SHA-256 of `prereg.md` is `09fa4604d2532f4bd05345adb7158ae7d7c316f97fd5d4d65bf5394d0f7bb0ff`, exactly matching `prereg.lock`.
- **Citations.** All three external references resolve. LeanEuclid is the benchmark in Murphy et al., *Autoformalizing Euclidean Geometry*. The NeurIPS paper is Li et al., *Autoformalize Mathematical Statements by Symbolic Equivalence and Semantic Consistency*. DriftBench is the benchmark in *The Faithfulness Gap: Certifying Semantic Equivalence Between Natural-Language and Formal Mathematical Statements*, at the registered arXiv ID. The snapshot contains selected code and hashes from earlier internal experiments, but I could not independently verify their complete historical results, including E-0219’s 5/16 claim. [ICML proceedings](https://proceedings.mlr.press/v235/murphy24a.html) · [NeurIPS proceedings](https://proceedings.nips.cc/paper_files/paper/2024/hash/6034a661584af6c28fd97a6f23e56c0a-Abstract-Conference.html) · [arXiv record](https://arxiv.org/abs/2606.16541)

## Code findings

**The exported per-unit gain preserves the point estimate but loses comparator uncertainty.** `pipe220.py` subtracts the full-panel hull value of 0.125 from every LEAN-STMT closure before writing `per_unit.jsonl`. When `score.py` resamples those rows, the comparator stays fixed even when the sampled lemmas change. The panel aggregator resamples whole lemmas and rebuilds all comparator points and the hull on every draw, as registered. This explains the different lower endpoints in the table. The generic scorer also applies strict point thresholds without enforcing the registered interval and token gates. Applying all gates to this panel still gives HOLD.

Two additional implementation details have no observed effect on this verdict. `v3_select` can select a draw if the veto raises after the guard passes, because the unset veto value is false in the selection test. Every guard-passing panel draw has an explicit veto result. Also, `finalize.sh` checks that the selection digest file exists without comparing its contents to the selections before review. The independently computed digest, commit log and review digest agree for this run.

```audit
pass: true
verdict: hold
interval: "Registered paired lemma-bootstrap 95% CI [-0.0625, 0.4375]. Reference scorer 95% CI [0, 0.4375] for both rows."
blocking: []
nonblocking:
  - "The fixed-hull export understates lower-tail uncertainty here. The registered resampled-hull interval is available and gives HOLD."
  - "The generic scorer omits the interval and token gates and uses strict point thresholds. Applying the full registration gives HOLD."
  - "V3 veto exceptions can pass selection, and finalization checks only for digest-file existence. Panel veto records and selection digests reconcile."
  - "The original sealed English file, raw requests and complete predecessor results were unavailable for independent verification."
```