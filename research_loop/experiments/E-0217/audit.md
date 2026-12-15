# Audit E-0217

## Recomputed verdict

**HOLD.** All five task-level `gain_vs_hull` values are exactly zero. GUARD-4 and OURS each scored 47/60, with identical success counts on every task. GUARD-4 used 3,111.13 mean charged tokens against 3,163.52 for OURS, so it supplies the full comparator value at the OURS budget. [Per-unit results](experiments/E-0217/results/per_unit.jsonl) · [Main analysis](experiments/E-0217/results/main_analysis.json)

| Locked prediction row | Tasks | Mean gain | Bootstrap 95% interval | Threshold and margin |
|---|---:|---:|---:|---|
| WIN if gain > 0.15 | 5 | 0.000 | [0.000, 0.000] | Misses by 0.150. The threshold lies outside the interval. |
| KILL if gain < 0.00 | 5 | 0.000 | [0.000, 0.000] | Exactly on the threshold. The margin is zero, so strict inequality fails. |

Every task resample used by the reference scorer has mean zero. The experiment’s separate bootstrap, which keeps all five tasks and resamples paired seeds within each, also reports `[0, 0]`. The verdict discrepancy comes from the **decision rule**. The preregistration prose calls for KILL when the upper bound is below 0.15, and `analyze217.py` also accepts a point estimate at or below zero. Both conditions hold here. The locked prediction row and `score.py` require a point estimate strictly below zero. The finalization log records both outputs. [Preregistration](experiments/E-0217/prereg.md) · [Reference scorer](scripts/score.py) · [Finalization log](experiments/E-0217/results/logs/E-0217-finalize.log)

## Validity

| Gate | Finding |
|---|---|
| Coverage | **Met for the amended panel.** Stage 0 identified five expressible tasks among the original twelve. All five appear in every arm, with six main seeds × two modes per task, giving 60 trajectories per arm. The seven excluded tasks include `konig_general`. [Inventory](experiments/E-0217/results/inventory.json) · [Main trajectories](experiments/E-0217/results/main_analysis_traj.json) |
| Production scorer | **Failed.** Of 47 credited OURS successes, 46 have `search: "reference"`. The processor assigns those candidates the reference class’s stored Lean result. Other eligible classes use the E-0171 generic prover. The registered end-to-end result requires a candidate certificate and the teammate’s Lean ProofAudit. Agreement on 18 stored sanity trajectories does not establish that chain for the main candidates. [Candidate processor](experiments/E-0217/code/proc217.py:59) · [Main trajectories](experiments/E-0217/results/main_analysis_traj.json) · [Teammate pipeline](experiments/E-0217/code/teammate_d5cb40a/scripts/statement_pipeline.py:198) |
| Fit and evaluation leakage | Pilot seeds 0–1 and main seeds 2–7 are disjoint. **The offline-reference gate failed.** The manifest extracts symbol names from each evaluation reference and the generator inserts them in the prompt. During selection, a match to *any* known reference class forces the veto to pass and can supply `lean_ok`. Those fields affect OURS and LEAN-FIRST-4 stopping decisions, charged tokens, and credited successes. [Manifest builder](experiments/E-0217/code/build_manifest.py:14) · [Generator](experiments/E-0217/code/gen217.py:50) · [Processor](experiments/E-0217/code/proc217.py:66) |
| Matched baseline and registered rival | TEAM uses the registered Qwen sampling settings and token caps on the same tasks. Its prompt adds the reference-derived symbol list. The hull correctly includes zero, TEAM, OSS-1 and GUARD-4. LEAN-FIRST-4 is reported separately and scored 51/60, four successes above OURS. Its implementation reads the reference-aware Lean flag, and the processor skips the backend for vetoed draws, so its stopping test does not independently exercise the full registered backend. [Arm logic](experiments/E-0217/code/analyze217.py) · [Generation settings](experiments/E-0217/code/gen217.py) |
| Run accounting | All **15/15** ledger entries have matching log return codes and elapsed times from their start and end stamps, including six failed attempts. Four main generation shards, pilot scoring, and finalization have separate `START` and `EXIT 0` logs. Those six runs are missing from `jobs.jsonl`, but their completion is documented. [Job ledger](experiments/E-0217/results/jobs.jsonl) · [Ledger logs](experiments/E-0217/results/jobs) · [Additional run logs](experiments/E-0217/results/logs) |
| Preregistration lock | **Matched.** The SHA-256 of `prereg.md` is `e1f345fe7b677965bc489fa256ab3f4d13703f2dde1501c06ed8f829a4240b8e`. The digest authenticates the text containing both decision rules. [Lock](experiments/E-0217/prereg.lock) |

**Citation checks.** The cited teammate report exists under the title *Fixed preservation guidance: new-seed replication*. It gives 3/18 and 54,489 tokens for the original prompt. Commit `d5cb40a`, the task list, and the replication protocol exist. The E-0171 report contains the quoted 0.711 and 0.215 results. E-0211 and claim C-0375 exist, and the claim records 0.969 at 3.55k tokens. [Teammate report](~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/docs/KONIG_PRESERVATION_REPLICATION_RESULTS.md) · [Replication protocol](~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/experiments/konig_preservation_replication_v1/protocol.json) · [E-0171 report](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0171/report.md) · [E-0211 preregistration](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0211/prereg.md) · [Claim register](~/SJ/POSTECH/nlp/host/rloop/knowledge/claims.jsonl)

The research charter, formal-pipeline document, and E-0218 follow-up registration also exist. The project research index identifies D-08 and GF3. I could verify those labels there, but could not independently establish standalone source titles for them. [Charter](~/SJ/POSTECH/nlp/host/rloop/CHARTER.md) · [Formal pipeline](~/SJ/POSTECH/nlp/host/rloop/context/teammate_formal_pipeline.md) · [E-0218 registration](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0218/prereg.md) · [Research index](~/SJ/POSTECH/nlp/host/rloop/RESEARCH.md)

## Code finding affecting the decision sample

The sizing simulation shifts OURS separately in **every outer replicate** to force that replicate’s gain to 0.15. This removes the between-replicate variation it was supposed to measure and makes the threshold comparison sensitive to floating-point rounding. At all three candidate sizes, the saved result gives an SD of approximately `2.8e-17`, zero wins, and 100% kills under the nominal true gain of 0.15. That calculation selected six seeds. It does not establish the registered power target, and a valid sizing calculation could have required additional decision seeds. [Sizing code](experiments/E-0217/code/sizing217.py:24) · [Sizing results](experiments/E-0217/results/sizing.json)

```audit
pass: false
verdict: hold
interval: "gain_vs_hull = 0.000, 95% bootstrap interval [0.000, 0.000], n = 5 tasks"
blocking:
  - "The locked prediction rows yield HOLD, while the locked prose and experiment analysis yield KILL on the same observations."
  - "Evaluation references enter prompts, veto decisions, and Lean acceptance. The registered candidate-level production path is unverified for 46 of 47 credited OURS successes, and the same shortcut affects the selector rival."
  - "Replicate-specific recentering invalidates the power calculation used to choose six main seeds and could change the required decision sample."
nonblocking:
  - "Six runs have independent completion logs but no jobs.jsonl entries. All 15 listed runs reconcile."
  - "D-08 and GF3 were corroborated as project labels. Standalone source titles were unverified."
```