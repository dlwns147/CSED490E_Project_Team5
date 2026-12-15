status: done           # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0233

## Milestones
- [x] code written: `code/build_ids.py` (build set + sanity 0), `code/gen.py` (runs E-0232's gen.py unchanged + errata prefix + `build`
  mode), `code/errata.py` (classify / resolve / render / tokenize; R and X lists), `code/resolve_sbx.py` (sandbox-side introspection),
  `code/sanity1.py` (fixtures + errata checks), `code/score233.py` (production scorer; imports E-0232's build.py), `code/sanity2.py`,
  `code/finalize.sh`, `code/launch_full.sh`, `code/lane.sh`, `code/submit.sh`, `code/wrap.sh`, `code/gpu-server_{launch,run,watch,pull}.sh`;
  `code/e0232/` = unedited copy of E-0232's gen.py, feedback.py, build.py, contract_check.py, gpu-server_sbx.sh, e0228/, e0231/ taken
  2026-12-06 23:24 KST, after exec_4 had written the strict parser (feedback.read_stdout / parse_line) and doctest stripping
  (hashes: results/e0232_copy_hashes.txt); `code/dev/` = debug scripts (no result uses them)
- [x] sanity (0) PASS (host): build set OptiBench 403 + MAMO 207 = 610; overlap with evaluated ids 0; no build text equal to an evaluated
  text (results/sanity0.json, results/build_ids.json)
- [x] errata build (seed 0 CHEAP, 610 draws per model, no labels read): E-0233-build-q8b, -q32b, -oss20b rc 0; errata, R lists, X lists,
  unresolved_<m>.json and coverage written 23:40 KST, before any evaluated generation; frozen hashes results/errata_frozen.sha256
- [x] sanity (1) / (1b) PASS: fixtures of every entry type render as expected from real sandbox tracebacks; the historical q8b
  MakeRowConstraint row (E-0230 optibench-6) resolves to `ortools.linear_solver.pywraplp.Solver.Constraint` (the overload the program calls);
  every entry of the 9 lists re-resolves in the evaluation sandbox; 0 code lines (results/smoke/sanity1_fixtures.json)
- [x] smoke (sanity 3) PASS through the production scorer: E-0233-smoke2-q32b-gpu-server (Qwen3-32B-AWQ x bwor, optc x 5 problems x seeds 1-3 x
  E-CHEAP + FEEDBACK chain, X-CHEAP, R-CHEAP; 0 failed rows); score233.py -> results/smoke/{per_unit.jsonl, metrics.json, table_e0233.md};
  `scripts/score.py --results results/smoke`: every win / kill row has a value, problems [] (results/smoke/score_py.txt).
  Code hash 79172f321e4a003b9e8eccc44c78bf1b3abbc41b8bf929c8924614eb3acde646 (results/smoke/smoke.md)
- [x] sanity (2) PASS (exec_3, finalize.sh, E-0232 raw2 after its closed fix round): OURS 72.95% / 6531.06 in+out tokens in both E-0233 and
  E-0232 metrics.json (d = 0.0 pt / 0.0 tokens); CHEAP, THINK, DIFF, AGENT-3 also identical (results/sanity2.json)
- [x] full run launched 2026-12-06 23:45 KST on code hash 79172f32... (36 shards)
- [x] finalize.sh rc 0 (36 in-use run ids, all rc 0; results/finalize.done, finalize.log); `scripts/score.py --out verdict.json`: verdict
  **kill**, problems [], units 3480/3480 (results/score_py.txt)
- [x] done (2026-12-07 01:40 KST)

## Errata (results/errata/; tokens in the model's own tokenizer, via the vLLM server's /tokenize)
| model | E entries / tokens | R entries / tokens | visible build failures | coverage of visible / of category A | unresolved keys (rows) | build charge per evaluated problem in / out |
|---|---|---|---|---|---|---|
| Qwen3-8B | 9 / 355 | 10 / 323 | 344 | 0.549 / 0.721 | 2 (3) | 178 / 261 |
| gpt-oss-20b | 6 / 300 | 9 / 295 | 101 | 0.426 / 0.573 | 5 (25) | 199 / 282 |
| Qwen3-32B-AWQ | 10 / 395 | 11 / 337 | 141 | 0.539 / 0.776 | 0 (0) | 178 / 211 |

X lists: X_q8b = E_oss20, X_oss20 = E_q32b, X_q32b = E_q8b (text unchanged). gpt-oss-20b's largest unresolved key: "cp_model: float
coefficient / constant" (13 rows; CP-SAT pybind call with no library Python frame, not found on the failing line).

## Full run (all 36 in-use shards ended rc 0)
One shard = model x list (E, X, R) x seed, all 5 tasks; Qwen3-32B-AWQ shards split into mamo | optibench, bwor, logior, optc. List E runs
E-CHEAP s then FEEDBACK turns 1-3 on its visible failures (E-AGENT-3; turn 1 = E-OURS's one repair). E-OURS, E-DIFF, X-DIFF, R-DIFF are
offline (score233.py) with E-0232's THINK s rows. Rows: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0233/{E,X,R}; gpu-server rows come back
via each shard's login-node watcher (code/gpu-server_watch.sh) and code/gpu-server_pull.sh.
- gpu-server (GPU < 1 GB used checked right before start): E-0233-full-q32b-E-s1-mamo (GPU 0, gpu-server:3513030), E-0233-full-q32b-E-s1-rest
  (GPU 7, gpu-server:3513219); both started (server loading at 23:46 KST).
- Slurm (-p RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64): 34 shards, all PENDING (Priority) at 23:46 KST.
- Run ids: E-0233-full-q32b-E-s1-mamo (gpu-server:3513030), E-0233-full-q32b-E-s1-rest (gpu-server:3513219), E-0233-full-q32b-E-s2-mamo (1742371),
  E-0233-full-q32b-E-s2-rest (1742372), E-0233-full-q32b-E-s3-mamo (1742373), E-0233-full-q32b-E-s3-rest (1742374), E-0233-full-q32b-X-s1-mamo
  (1742375), E-0233-full-q32b-X-s1-rest (1742376), E-0233-full-q32b-X-s2-mamo (1742377), E-0233-full-q32b-X-s2-rest (1742378),
  E-0233-full-q32b-X-s3-mamo (1742379), E-0233-full-q32b-X-s3-rest (1742380), E-0233-full-q32b-R-s1-mamo (1742381), E-0233-full-q32b-R-s1-rest
  (1742382), E-0233-full-q32b-R-s2-mamo (1742383), E-0233-full-q32b-R-s2-rest (1742384), E-0233-full-q32b-R-s3-mamo (1742385),
  E-0233-full-q32b-R-s3-rest (1742386), E-0233-full-q8b-E-s1 (1742387), E-0233-full-q8b-E-s2 (1742388), E-0233-full-q8b-E-s3 (1742389),
  E-0233-full-q8b-X-s1 (1742390), E-0233-full-q8b-X-s2 (1742391), E-0233-full-q8b-X-s3 (1742392), E-0233-full-q8b-R-s1 (1742393),
  E-0233-full-q8b-R-s2 (1742394), E-0233-full-q8b-R-s3 (1742395), E-0233-full-oss20-E-s1 (1742396), E-0233-full-oss20-E-s2 (1742397),
  E-0233-full-oss20-E-s3 (1742398), E-0233-full-oss20-X-s1 (1742399), E-0233-full-oss20-X-s2 (1742400), E-0233-full-oss20-X-s3 (1742401),
  E-0233-full-oss20-R-s1 (1742402), E-0233-full-oss20-R-s2 (1742403), E-0233-full-oss20-R-s3 (1742404)
- What remains (next call): (1) all 36 end lines rc 0 (a shard that fails at server start, e.g. a busy GPU, is resubmitted with
  `E0233_SUPERSEDES=<id> bash code/submit.sh <id>b gpu "<lane args>"`; rows already written are kept by write_all); (2) E-0232's fix round
  (exec_4) done — re-read its report; if its final rows are not in nlp_data/rloop_raw/E-0232/raw2, set E0233_RAW232; if exec_4 changed
  feedback.py / build.py after 23:24 KST, re-copy into code/e0232 and re-smoke the scorer; (3) `bash code/finalize.sh` (pull, end-line check,
  score233.py, sanity (2), results/finalize.done); (4) `python3 scripts/score.py experiments/E-0233 --out experiments/E-0233/verdict.json`.

### exec_2 (2026-12-07 01:27 KST): end-line check
- 41 full-run launch lines; in use (not superseded) 36. 35 in-use shards have end lines rc 0 (Slurm 28; gpu-server: q32b-E-s1-rest,
  q32b-E-s1-mamo-g2, oss20-X-s2-g7, oss20-X-s3-g7, oss20-E-s2-g0, oss20-R-s1-g7). Superseded: q32b-E-s1-mamo (rc 1), oss20-E-s1,
  oss20-E-s2, oss20-X-s2, oss20-X-s3, oss20-R-s1 (Slurm, cancelled_before_start by the PI), oss20-E-s1-g0 (below).
- E-0233-full-oss20-E-s1-g0 (gpu-server GPU 0) ended rc 1 after 76 s: "server failed"; its vLLM log
  (gpu-server /NAS/SJ/POSTECH/nlp/results/server_vllm_e0233_oss20_unit_E_1_x_3554682.log): "CUDA out of memory occurred when warming up sampler
  with 1024 dummy requests" (GPU 0 showed 3 MiB used at the lane's start; at its end 8563 MiB).
- Re-submitted: **E-0233-full-oss20-E-s1-g0b** (supersedes -g0; gpu-server GPU 0, 3 MiB used right before start; gpu-server:3602974, watcher
  login:1828643), lane args "oss20 unit E 1", launched 01:26 KST; server loading at 01:27 KST. Rows already written by -g0 (none past server
  start) are kept by write_all.
- Code hash now 2bcb279b... (vs smoke 79172f32...): the only files changed after the smoke are code/gpu-server_chain.sh and code/gpu-server_chain7.sh
  (PI launch helpers, 00:22 / 00:24 KST); no workload or scorer file changed (find code -newer results/smoke/smoke.md).
- Not yet done: sanity (2), finalize.sh, score.py, per-task tables. Next call: wait for the -g0b end line rc 0, then step 2 of the brief.

## Results (exec_3; code hash b5db4d5bbce0b5104d690e951406efda6077b4480624c8af7755bdcc7c921f89; scorer/workload files unchanged since the smoke,
added after it: code/pertask_ci.sh, code/report_tables.py)
Sources: results/metrics.json, per_unit.jsonl, table_e0233.md (every model x task table with all columns incl. uncharged tokens),
results/pertask/<task>/ (per-task bootstrap), results/report_tables.md (this section). Full-run GPU seconds (36 shards, each lane's
"gpu-seconds" line): 28719 s (results/gpu_seconds.json). Tokens: input + output, every call, build charge included unless marked.

### Per task: every arm, per model (accuracy / out tok / in+out tok incl. build charge / APT B x ktok / in+out tok per correct; 3 seeds averaged)

**optibench** (n = 202 problems per model)

| arm | Qwen3-8B acc | out | in+out | APT | io/correct | gpt-oss-20b acc | out | in+out | APT | io/correct | Qwen3-32B-AWQ acc | out | in+out | APT | io/correct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHEAP | 21.3% | 414 | 705 | 5.8 | 3313 | 57.3% | 491 | 826 | 3.0 | 1442 | 39.3% | 356 | 648 | 21.2 | 1649 |
| THINK | 54.8% | 7780 | 8068 | 66.2 | 14726 | 66.7% | 2083 | 2418 | 8.7 | 3628 | 50.0% | 6350 | 6638 | 217.7 | 13275 |
| SC-3 | 64.9% | 23340 | 24203 | 198.5 | 37321 | 73.3% | 6250 | 7255 | 26.1 | 9903 | 65.8% | 19049 | 19913 | 653.1 | 30243 |
| DIFF | 55.0% | 7630 | 8462 | 69.4 | 15400 | 68.5% | 2024 | 2844 | 10.2 | 4153 | 59.4% | 5063 | 5839 | 191.5 | 9829 |
| AGENT-3 | 44.9% | 964 | 2613 | 21.4 | 5822 | 66.5% | 646 | 1248 | 4.5 | 1876 | 55.6% | 614 | 1579 | 51.8 | 2840 |
| AGENT-THINK-2 | 64.5% | 10121 | 10756 | 88.2 | 16670 | 71.3% | 2384 | 2844 | 10.2 | 3990 | 73.6% | 7262 | 7856 | 257.7 | 10674 |
| RESAMPLE | 56.4% | 7266 | 8429 | 69.1 | 14936 | 69.3% | 2103 | 3034 | 10.9 | 4378 | 61.9% | 4746 | 5711 | 187.3 | 9230 |
| REVISE | 54.8% | 7748 | 9467 | 77.6 | 17280 | 69.1% | 2172 | 3255 | 11.7 | 4708 | 60.6% | 5143 | 6410 | 210.2 | 10584 |
| OURS | 56.9% | 6383 | 8516 | 69.8 | 14959 | 70.1% | 2010 | 3200 | 11.5 | 4563 | 62.9% | 4351 | 5836 | 191.4 | 9282 |
| OURS-PLAIN | 55.6% | 7176 | 9088 | 74.5 | 16341 | 69.8% | 2073 | 3224 | 11.6 | 4619 | 62.4% | 4395 | 5770 | 189.3 | 9251 |
| E-CHEAP | 17.2% | 704 | 1529 | 12.5 | 8908 | 58.3% | 728 | 1563 | 5.6 | 2683 | 45.5% | 582 | 1446 | 47.4 | 3176 |
| E-AGENT-3 | 46.5% | 1308 | 4035 | 33.1 | 8671 | 66.2% | 873 | 2026 | 7.3 | 3062 | 58.6% | 876 | 2665 | 87.4 | 4550 |
| E-OURS | 55.8% | 6944 | 10554 | 86.5 | 18922 | 70.1% | 2227 | 4280 | 15.4 | 6103 | 63.9% | 3944 | 6606 | 216.7 | 10345 |
| E-DIFF | 53.1% | 8239 | 9969 | 81.7 | 18761 | 69.3% | 2259 | 3875 | 13.9 | 5590 | 61.4% | 4684 | 6396 | 209.8 | 10420 |
| X-CHEAP | 16.5% | 691 | 1480 | 12.1 | 8970 | 57.9% | 659 | 1571 | 5.7 | 2713 | 39.1% | 650 | 1475 | 48.4 | 3772 |
| X-DIFF | 55.0% | 8350 | 9995 | 82.0 | 18189 | 69.3% | 2136 | 3927 | 14.1 | 5666 | 59.1% | 5479 | 7148 | 234.5 | 12100 |
| R-CHEAP | 27.6% | 691 | 1485 | 12.2 | 5387 | 53.1% | 744 | 1573 | 5.7 | 2961 | 43.1% | 556 | 1363 | 44.7 | 3165 |
| R-DIFF | 56.4% | 7696 | 9343 | 76.6 | 16555 | 65.5% | 2281 | 3895 | 14.0 | 5946 | 59.2% | 4984 | 6603 | 216.6 | 11147 |

**mamo** (n = 656 problems per model)

| arm | Qwen3-8B acc | out | in+out | APT | io/correct | gpt-oss-20b acc | out | in+out | APT | io/correct | Qwen3-32B-AWQ acc | out | in+out | APT | io/correct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHEAP | 43.4% | 472 | 843 | 6.9 | 1944 | 86.9% | 489 | 902 | 3.2 | 1038 | 86.4% | 371 | 742 | 24.4 | 859 |
| THINK | 78.5% | 7582 | 7950 | 65.2 | 10133 | 89.5% | 2010 | 2423 | 8.7 | 2707 | 71.8% | 6659 | 7027 | 230.5 | 9780 |
| SC-3 | 85.7% | 22747 | 23850 | 195.6 | 27839 | 95.4% | 6031 | 7270 | 26.2 | 7619 | 84.0% | 19978 | 21080 | 691.4 | 25097 |
| DIFF | 79.2% | 6289 | 7296 | 59.8 | 9210 | 94.1% | 1462 | 2374 | 8.5 | 2525 | 86.4% | 1756 | 2579 | 84.6 | 2986 |
| AGENT-3 | 76.8% | 897 | 2141 | 17.6 | 2787 | 93.5% | 539 | 1059 | 3.8 | 1133 | 88.2% | 426 | 908 | 29.8 | 1029 |
| AGENT-THINK-2 | 85.7% | 8232 | 8728 | 71.6 | 10188 | 94.2% | 2106 | 2581 | 9.3 | 2739 | 87.2% | 7083 | 7692 | 252.3 | 8821 |
| RESAMPLE | 80.0% | 5040 | 6314 | 51.8 | 7890 | 95.1% | 1316 | 2260 | 8.1 | 2376 | 87.6% | 1628 | 2505 | 82.2 | 2861 |
| REVISE | 79.3% | 6585 | 8390 | 68.8 | 10578 | 94.6% | 1425 | 2443 | 8.8 | 2584 | 86.8% | 1761 | 2714 | 89.0 | 3125 |
| OURS | 82.5% | 4299 | 6235 | 51.1 | 7556 | 94.9% | 1313 | 2349 | 8.5 | 2476 | 87.0% | 1666 | 2642 | 86.7 | 3037 |
| OURS-PLAIN | 79.8% | 6203 | 8097 | 66.4 | 10150 | 94.8% | 1346 | 2366 | 8.5 | 2495 | 87.1% | 1693 | 2659 | 87.2 | 3053 |
| E-CHEAP | 58.1% | 757 | 1662 | 13.6 | 2859 | 88.3% | 722 | 1635 | 5.9 | 1853 | 80.8% | 602 | 1546 | 50.7 | 1912 |
| E-AGENT-3 | 76.2% | 1048 | 2759 | 22.6 | 3619 | 93.3% | 758 | 1766 | 6.4 | 1893 | 83.1% | 694 | 1858 | 60.9 | 2236 |
| E-OURS | 83.1% | 3830 | 6519 | 53.5 | 7847 | 94.5% | 1439 | 3261 | 11.7 | 3450 | 84.1% | 2173 | 4261 | 139.8 | 5064 |
| E-DIFF | 80.1% | 4979 | 6803 | 55.8 | 8495 | 93.8% | 1552 | 3251 | 11.7 | 3466 | 84.4% | 2312 | 4121 | 135.2 | 4883 |
| X-CHEAP | 44.7% | 762 | 1631 | 13.4 | 3653 | 88.4% | 647 | 1638 | 5.9 | 1854 | 76.2% | 670 | 1575 | 51.7 | 2066 |
| X-DIFF | 79.8% | 6568 | 8375 | 68.7 | 10492 | 93.3% | 1477 | 3353 | 12.1 | 3592 | 82.5% | 2944 | 4701 | 154.2 | 5696 |
| R-CHEAP | 47.7% | 707 | 1580 | 13.0 | 3315 | 87.7% | 758 | 1665 | 6.0 | 1899 | 83.1% | 585 | 1472 | 48.3 | 1771 |
| R-DIFF | 79.9% | 6430 | 8262 | 67.7 | 10336 | 94.2% | 1657 | 3352 | 12.1 | 3560 | 84.6% | 2229 | 3922 | 128.7 | 4639 |

**bwor** (n = 82 problems per model)

| arm | Qwen3-8B acc | out | in+out | APT | io/correct | gpt-oss-20b acc | out | in+out | APT | io/correct | Qwen3-32B-AWQ acc | out | in+out | APT | io/correct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHEAP | 8.5% | 915 | 1409 | 11.6 | 16500 | 41.9% | 790 | 1322 | 4.8 | 3157 | 29.3% | 604 | 1098 | 36.0 | 3751 |
| THINK | 37.8% | 11577 | 12067 | 98.9 | 31919 | 59.3% | 4267 | 4799 | 17.3 | 8086 | 35.0% | 8826 | 9316 | 305.6 | 26648 |
| SC-3 | 53.7% | 34731 | 36201 | 296.8 | 67465 | 68.3% | 12801 | 14398 | 51.8 | 21083 | 53.7% | 26478 | 27948 | 916.7 | 52085 |
| DIFF | 36.2% | 12704 | 14148 | 116.0 | 39107 | 61.0% | 4436 | 5850 | 21.1 | 9594 | 43.5% | 8210 | 9577 | 314.1 | 22018 |
| AGENT-3 | 18.3% | 2169 | 5102 | 41.8 | 27892 | 54.9% | 982 | 1886 | 6.8 | 3436 | 45.5% | 1061 | 2542 | 83.4 | 5584 |
| AGENT-THINK-2 | 50.4% | 19307 | 20527 | 168.3 | 40722 | 64.2% | 4978 | 5706 | 20.5 | 8883 | 69.5% | 10884 | 12115 | 397.4 | 17429 |
| RESAMPLE | 37.4% | 13245 | 15310 | 125.5 | 40938 | 61.4% | 4339 | 5919 | 21.3 | 9644 | 48.0% | 7656 | 9352 | 306.8 | 19497 |
| REVISE | 36.2% | 13775 | 17115 | 140.3 | 47307 | 61.4% | 4416 | 6240 | 22.5 | 10166 | 47.6% | 8247 | 10470 | 343.4 | 22014 |
| OURS | 36.6% | 13006 | 16691 | 136.9 | 45623 | 61.8% | 4106 | 6006 | 21.6 | 9720 | 48.8% | 7811 | 10241 | 335.9 | 20994 |
| OURS-PLAIN | 36.2% | 13839 | 17369 | 142.4 | 48009 | 62.2% | 4135 | 5987 | 21.6 | 9626 | 48.4% | 7941 | 10273 | 337.0 | 21237 |
| E-CHEAP | 11.8% | 1171 | 2199 | 18.0 | 18651 | 41.5% | 1011 | 2043 | 7.4 | 4926 | 20.3% | 845 | 1912 | 62.7 | 9405 |
| E-AGENT-3 | 17.5% | 2544 | 6579 | 53.9 | 37638 | 48.8% | 1179 | 2589 | 9.3 | 5308 | 33.7% | 1296 | 3545 | 116.3 | 10508 |
| E-OURS | 38.2% | 13439 | 18299 | 150.0 | 47888 | 57.3% | 4387 | 7102 | 25.6 | 12390 | 41.1% | 8923 | 12749 | 418.2 | 31052 |
| E-DIFF | 38.6% | 12782 | 15103 | 123.8 | 39110 | 57.7% | 4565 | 6753 | 24.3 | 11699 | 38.2% | 9085 | 11459 | 375.9 | 29989 |
| X-CHEAP | 8.9% | 1222 | 2214 | 18.2 | 24757 | 38.2% | 929 | 2039 | 7.3 | 5337 | 18.3% | 894 | 1922 | 63.0 | 10507 |
| X-DIFF | 37.4% | 12868 | 15106 | 123.9 | 40392 | 56.1% | 4512 | 6887 | 24.8 | 12277 | 35.8% | 9805 | 12139 | 398.2 | 33934 |
| R-CHEAP | 11.0% | 998 | 1993 | 16.3 | 18160 | 37.0% | 990 | 2016 | 7.3 | 5450 | 23.2% | 822 | 1832 | 60.1 | 7905 |
| R-DIFF | 37.8% | 12475 | 14735 | 120.8 | 38976 | 59.3% | 4923 | 7148 | 25.7 | 12044 | 40.7% | 9262 | 11535 | 378.3 | 28376 |

**logior** (n = 92 problems per model)

| arm | Qwen3-8B acc | out | in+out | APT | io/correct | gpt-oss-20b acc | out | in+out | APT | io/correct | Qwen3-32B-AWQ acc | out | in+out | APT | io/correct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHEAP | 6.9% | 1089 | 1623 | 13.3 | 23578 | 37.3% | 912 | 1462 | 5.3 | 3918 | 19.2% | 825 | 1359 | 44.6 | 7075 |
| THINK | 34.8% | 11377 | 11907 | 97.6 | 34233 | 51.4% | 4471 | 5021 | 18.1 | 9760 | 35.5% | 9220 | 9750 | 319.8 | 27459 |
| SC-3 | 46.7% | 34132 | 35721 | 292.9 | 76427 | 56.5% | 13413 | 15064 | 54.2 | 26652 | 55.4% | 27661 | 29250 | 959.4 | 52765 |
| DIFF | 34.8% | 13160 | 14737 | 120.8 | 42369 | 54.3% | 4933 | 6408 | 23.1 | 11791 | 37.0% | 9875 | 11409 | 374.2 | 30873 |
| AGENT-3 | 11.6% | 3215 | 7616 | 62.5 | 65690 | 46.0% | 1298 | 2572 | 9.3 | 5590 | 34.4% | 1787 | 4287 | 140.6 | 12455 |
| AGENT-THINK-2 | 48.2% | 19132 | 20936 | 171.7 | 43445 | 62.0% | 5848 | 6844 | 24.6 | 11047 | 59.8% | 12191 | 13906 | 456.1 | 23261 |
| RESAMPLE | 34.8% | 14363 | 16792 | 137.7 | 48278 | 55.8% | 4850 | 6565 | 23.6 | 11767 | 39.1% | 10045 | 12132 | 397.9 | 31003 |
| REVISE | 34.4% | 14756 | 18796 | 154.1 | 54607 | 55.4% | 4946 | 7062 | 25.4 | 12740 | 36.6% | 10465 | 13565 | 444.9 | 37070 |
| OURS | 33.3% | 14384 | 18915 | 155.1 | 56744 | 55.1% | 4838 | 7106 | 25.6 | 12903 | 39.5% | 9795 | 13193 | 432.7 | 33405 |
| OURS-PLAIN | 34.4% | 14690 | 19002 | 155.8 | 55206 | 55.1% | 4778 | 6969 | 25.1 | 12654 | 37.0% | 9858 | 13092 | 429.4 | 35425 |
| E-CHEAP | 4.3% | 1418 | 2485 | 20.4 | 57165 | 42.4% | 1091 | 2140 | 7.7 | 5049 | 21.4% | 994 | 2100 | 68.9 | 9824 |
| E-AGENT-3 | 8.0% | 3539 | 9051 | 74.2 | 113543 | 47.5% | 1380 | 3029 | 10.9 | 6381 | 31.9% | 1985 | 5458 | 179.0 | 17119 |
| E-OURS | 30.1% | 14465 | 20434 | 167.6 | 67948 | 56.9% | 4726 | 7821 | 28.2 | 13750 | 45.3% | 9245 | 14005 | 459.4 | 30924 |
| E-DIFF | 31.5% | 13433 | 15894 | 130.3 | 50421 | 55.8% | 4704 | 6958 | 25.0 | 12470 | 40.6% | 9661 | 12155 | 398.7 | 29954 |
| X-CHEAP | 4.7% | 1337 | 2368 | 19.4 | 50278 | 43.8% | 1035 | 2163 | 7.8 | 4934 | 19.2% | 1053 | 2120 | 69.5 | 11040 |
| X-DIFF | 34.1% | 13602 | 15987 | 131.1 | 46940 | 53.3% | 4623 | 7032 | 25.3 | 13202 | 38.8% | 9939 | 12361 | 405.4 | 31884 |
| R-CHEAP | 7.6% | 1267 | 2302 | 18.9 | 30256 | 36.2% | 1101 | 2145 | 7.7 | 5919 | 17.8% | 1011 | 2060 | 67.6 | 11606 |
| R-DIFF | 35.1% | 13045 | 15441 | 126.6 | 43936 | 53.6% | 5269 | 7569 | 27.3 | 14116 | 39.1% | 9987 | 12375 | 405.9 | 31626 |

**optc** (n = 128 problems per model)

| arm | Qwen3-8B acc | out | in+out | APT | io/correct | gpt-oss-20b acc | out | in+out | APT | io/correct | Qwen3-32B-AWQ acc | out | in+out | APT | io/correct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHEAP | 6.0% | 1167 | 2251 | 18.5 | 37576 | 56.0% | 1004 | 2074 | 7.5 | 3704 | 28.1% | 998 | 2082 | 68.3 | 7402 |
| THINK | 28.9% | 11927 | 13007 | 106.7 | 44996 | 72.7% | 3841 | 4911 | 17.7 | 6759 | 33.3% | 9803 | 10883 | 357.0 | 32648 |
| SC-3 | 42.2% | 35781 | 39020 | 320.0 | 92492 | 82.0% | 11523 | 14733 | 53.0 | 17960 | 57.8% | 29409 | 32648 | 1070.9 | 56472 |
| DIFF | 28.4% | 13433 | 16590 | 136.0 | 58445 | 73.7% | 4263 | 6953 | 25.0 | 9435 | 39.6% | 9628 | 12672 | 415.7 | 32015 |
| AGENT-3 | 15.1% | 3247 | 8657 | 71.0 | 57319 | 64.6% | 1223 | 2782 | 10.0 | 4307 | 38.0% | 1746 | 4609 | 151.2 | 12124 |
| AGENT-THINK-2 | 40.6% | 19124 | 21751 | 178.4 | 53541 | 79.9% | 4404 | 5725 | 20.6 | 7161 | 63.8% | 12735 | 15385 | 504.6 | 24113 |
| RESAMPLE | 28.1% | 14481 | 19128 | 156.9 | 68012 | 75.3% | 4335 | 7400 | 26.6 | 9832 | 41.7% | 9425 | 13198 | 432.9 | 31676 |
| REVISE | 27.9% | 14861 | 21296 | 174.6 | 76426 | 74.2% | 4524 | 7921 | 28.5 | 10672 | 41.4% | 9765 | 14379 | 471.6 | 34728 |
| OURS | 26.8% | 14296 | 21162 | 173.5 | 78894 | 73.2% | 4253 | 7643 | 27.5 | 10444 | 42.4% | 9434 | 14242 | 467.1 | 33551 |
| OURS-PLAIN | 27.6% | 14275 | 20913 | 171.5 | 75762 | 73.7% | 4139 | 7471 | 26.9 | 10137 | 40.1% | 9629 | 14357 | 470.9 | 35799 |
| E-CHEAP | 7.0% | 1595 | 3212 | 26.3 | 45683 | 54.9% | 1201 | 2771 | 10.0 | 5042 | 19.0% | 1249 | 2906 | 95.3 | 15285 |
| E-AGENT-3 | 12.5% | 3847 | 10859 | 89.0 | 86876 | 62.8% | 1400 | 3414 | 12.3 | 5440 | 26.0% | 1960 | 5471 | 179.5 | 21009 |
| E-OURS | 28.6% | 15850 | 24255 | 198.9 | 84671 | 74.5% | 4212 | 8250 | 29.7 | 11077 | 32.6% | 9702 | 15639 | 512.9 | 48042 |
| E-DIFF | 28.6% | 14440 | 18524 | 151.9 | 64666 | 74.2% | 4241 | 7682 | 27.7 | 10351 | 34.9% | 10030 | 14004 | 459.3 | 40131 |
| X-CHEAP | 7.6% | 1519 | 3100 | 25.4 | 41052 | 53.6% | 1147 | 2795 | 10.1 | 5210 | 18.7% | 1286 | 2903 | 95.2 | 15483 |
| X-DIFF | 28.4% | 14049 | 18014 | 147.7 | 63461 | 71.9% | 4200 | 7785 | 28.0 | 10832 | 35.9% | 10712 | 14696 | 482.0 | 40892 |
| R-CHEAP | 11.5% | 1430 | 3016 | 24.7 | 26319 | 49.5% | 1233 | 2797 | 10.1 | 5653 | 17.7% | 1232 | 2831 | 92.9 | 15986 |
| R-DIFF | 29.9% | 13285 | 17181 | 140.9 | 57370 | 69.5% | 4413 | 7900 | 28.4 | 11362 | 34.4% | 10795 | 14771 | 484.5 | 42970 |

### Per task: gain vs the baseline hull (in+out tokens, build charged), four E policies + routing; 95% paired bootstrap (code/pertask_ci.sh; reported only)

| task | E-CHEAP gain [lcb, ucb] | E-DIFF gain [lcb, ucb] | E-AGENT-3 gain [lcb, ucb] | E-OURS gain [lcb, ucb] | routing gain [lcb, ucb] | selected | simult. lcb | all_ucb | call on this task |
|---|---|---|---|---|---|---|---|---|---|
| optibench | -10.41 [-13.53, -7.45] | -6.65 [-8.67, -4.86] | -1.53 [-4.12, +0.94] | -5.40 [-7.62, -3.34] | -5.40 [-7.62, -3.54] | E-AGENT-3 | -4.29 | +0.94 | hold |
| mamo | -6.58 [-7.92, -5.23] | -2.73 [-3.63, -1.89] | -2.58 [-3.58, -1.56] | -1.45 [-2.38, -0.59] | -1.45 [-2.38, -0.60] | E-OURS | -2.64 | -0.59 | kill |
| bwor | -10.27 [-13.98, -7.03] | -13.45 [-16.87, -10.10] | -9.13 [-12.69, -6.19] | -14.97 [-18.91, -11.18] | -14.97 [-18.92, -11.18] | E-AGENT-3 | -12.76 | -6.19 | kill |
| logior | -2.26 [-6.33, +1.50] | -9.98 [-13.44, -6.72] | -8.31 [-12.69, -4.15] | -12.31 [-15.62, -8.87] | -12.31 [-15.62, -8.90] | E-CHEAP | -6.29 | +1.50 | hold |
| optc | -7.62 [-10.44, -4.71] | -13.15 [-16.17, -10.43] | -10.33 [-13.79, -6.85] | -16.50 [-19.66, -13.41] | -16.50 [-19.66, -13.41] | E-CHEAP | -10.93 | -4.71 | kill |

Per model x task gain vs hull (point, pt; from results/table_e0233.md):

| model | task | E-CHEAP | E-DIFF | E-AGENT-3 | E-OURS |
|---|---|---|---|---|---|
| Qwen3-8B | optibench | -14.31 | -9.49 | -1.78 | -8.26 |
| Qwen3-8B | mamo | -6.35 | -3.01 | -1.44 | +0.37 |
| Qwen3-8B | bwor | +1.08 | -3.71 | -5.26 | -8.88 |
| Qwen3-8B | logior | -4.88 | -9.18 | -19.06 | -17.37 |
| Qwen3-8B | optc | -1.01 | -7.65 | -11.83 | -12.21 |
| gpt-oss-20b | optibench | -9.20 | -2.44 | -2.66 | -1.80 |
| gpt-oss-20b | mamo | -6.01 | -1.38 | -1.16 | -0.67 |
| gpt-oss-20b | bwor | -13.80 | -6.99 | -7.82 | -7.56 |
| gpt-oss-20b | logior | -0.24 | -6.16 | -0.25 | -5.07 |
| gpt-oss-20b | optc | -9.50 | -6.18 | -5.13 | -6.05 |
| Qwen3-32B-AWQ | optibench | -7.74 | -8.03 | -0.14 | -6.15 |
| Qwen3-32B-AWQ | mamo | -7.37 | -3.81 | -5.13 | -4.07 |
| Qwen3-32B-AWQ | bwor | -18.10 | -29.66 | -14.30 | -28.46 |
| Qwen3-32B-AWQ | logior | -1.68 | -14.59 | -5.62 | -14.49 |
| Qwen3-32B-AWQ | optc | -12.34 | -25.60 | -14.04 | -31.25 |

### Registered pooled decision rows (3480 problem x cell units; in+out tokens, build charged)

| policy | gain vs hull | 95% lcb | 95% ucb |
|---|---|---|---|
| E-CHEAP | -7.28 | -8.35 | -6.23 |
| E-DIFF | -5.90 | -6.66 | -5.16 |
| E-AGENT-3 | -4.17 | -5.05 | -3.25 |
| E-OURS | -5.62 | -6.39 | -4.81 |

Selected policy E-AGENT-3: gain_vs_hull -4.17 pt, simultaneous gain_lcb -5.16 pt, all_ucb -3.25 pt -> **kill** (WIN iff gain_vs_hull >= +0.01 and gain_lcb > 0 (simultaneous); KILL iff all_ucb < 0; else HOLD).
Output tokens only (reported): selected E-AGENT-3, gain -2.48, simult. lcb -3.49, all_ucb -1.61; E-CHEAP -7.40 [-8.64, -6.21]; E-DIFF -4.66 [-5.44, -3.97]; E-AGENT-3 -2.48 [-3.31, -1.61]; E-OURS -3.11 [-3.92, -2.43].

Per model pooled over tasks (point gain, pt): Qwen3-8B: E-CHEAP -6.50, E-DIFF -5.19, E-AGENT-3 -4.31, E-OURS -4.58; gpt-oss-20b: E-CHEAP -7.05, E-DIFF -2.87, E-AGENT-3 -2.26, E-OURS -2.30; Qwen3-32B-AWQ: E-CHEAP -8.29, E-DIFF -9.63, E-AGENT-3 -5.93, E-OURS -9.98.

Pooled arm points (reported beside the per-task tables): 

| arm | acc | out | in+out | in+out uncharged | APT B x ktok | io/correct |
|---|---|---|---|---|---|---|
| CHEAP | 54.5% | 570 | 1039 | 1039 | 14.6 | 1904 |
| THINK | 66.5% | 6189 | 6656 | 6656 | 113.5 | 10015 |
| SC-3 | 76.8% | 18568 | 19967 | 19967 | 340.6 | 25985 |
| DIFF | 71.4% | 4988 | 6194 | 6194 | 90.1 | 8673 |
| AGENT-3 | 68.0% | 974 | 2288 | 2288 | 31.4 | 3365 |
| AGENT-THINK-2 | 78.1% | 7577 | 8409 | 8409 | 140.4 | 10765 |
| RESAMPLE | 72.6% | 4731 | 6205 | 6205 | 90.4 | 8543 |
| REVISE | 71.9% | 5209 | 7107 | 7107 | 102.1 | 9885 |
| OURS | 73.0% | 4496 | 6531 | 6531 | 95.8 | 8953 |
| OURS-PLAIN | 72.2% | 4952 | 6920 | 6920 | 99.1 | 9581 |
| E-CHEAP | 56.4% | 822 | 1826 | 1390 | 26.5 | 3239 |
| E-AGENT-3 | 65.9% | 1215 | 3199 | 2763 | 45.9 | 4851 |
| E-OURS | 72.1% | 4641 | 7678 | 7242 | 115.7 | 10656 |
| E-DIFF | 71.0% | 4962 | 7036 | 6600 | 106.4 | 9914 |
| X-CHEAP | 52.3% | 816 | 1821 | 1385 | 26.7 | 3481 |
| X-DIFF | 70.2% | 5449 | 7549 | 7113 | 115.4 | 10749 |
| R-CHEAP | 54.6% | 801 | 1773 | 1338 | 25.5 | 3250 |
| R-DIFF | 70.8% | 5238 | 7269 | 6833 | 108.3 | 10264 |

### Personalization and routing

- E-CHEAP - X-CHEAP: accuracy +4.06 pt [+3.18, +4.99]; in+out tokens +5.1 [-3.8, +14.3]; adopt per-model build: True.
- Routing (E-OURS vs hull incl. E-CHEAP, E-DIFF, E-AGENT-3): gain -5.62 pt [-6.40, -4.83]; adopt: False (adopt iff gain >= +0.01 and lcb > 0).
- Paired differences (accuracy pt; in+out tokens), point [95% CI]:
  - E-OURS - OURS: acc -0.89 [-1.59, -0.16]; tokens +1147 [+1015, +1273]
  - E-DIFF - DIFF: acc -0.44 [-1.08, +0.18]; tokens +842 [+749, +937]
  - E-CHEAP - CHEAP: acc +1.82 [+0.84, +2.84]; tokens +787 [+777, +797]
  - R-CHEAP - CHEAP: acc +0.02 [-0.89, +1.01]
  - X-CHEAP - CHEAP: acc -2.24 [-3.19, -1.27]

### Mechanism (per seed row; covered = the CHEAP s row failed with a key in the model's own errata)

| model | arm | group | rows | visible failure | fail on covered key | fail on uncovered key | pass-but-wrong (answer, wrong) | correct |
|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | CHEAP | all | 3480 | 56.1% | 23.8% | 14.9% | 13.9% | 30.1% |
| Qwen3-8B | CHEAP | covered | 828 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| Qwen3-8B | CHEAP | not_covered | 2652 | 42.3% | 0.0% | 19.5% | 18.2% | 39.4% |
| Qwen3-8B | E-CHEAP | all | 3480 | 45.9% | 21.5% | 11.4% | 16.3% | 37.8% |
| Qwen3-8B | E-CHEAP | covered | 828 | 53.3% | 30.6% | 10.6% | 11.2% | 35.5% |
| Qwen3-8B | E-CHEAP | not_covered | 2652 | 43.6% | 18.7% | 11.7% | 17.9% | 38.5% |
| Qwen3-8B | X-CHEAP | all | 3480 | 56.1% | 22.4% | 13.9% | 13.9% | 30.0% |
| Qwen3-8B | X-CHEAP | covered | 828 | 63.9% | 32.4% | 10.7% | 9.2% | 26.9% |
| Qwen3-8B | X-CHEAP | not_covered | 2652 | 53.7% | 19.2% | 14.8% | 15.4% | 30.9% |
| Qwen3-8B | R-CHEAP | all | 3480 | 51.1% | 18.6% | 18.4% | 14.5% | 34.4% |
| Qwen3-8B | R-CHEAP | covered | 828 | 58.0% | 29.2% | 15.7% | 10.1% | 31.9% |
| Qwen3-8B | R-CHEAP | not_covered | 2652 | 48.9% | 15.3% | 19.3% | 15.9% | 35.2% |
| gpt-oss-20b | CHEAP | all | 3480 | 13.3% | 4.1% | 4.7% | 15.5% | 71.2% |
| gpt-oss-20b | CHEAP | covered | 143 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| gpt-oss-20b | CHEAP | not_covered | 3337 | 9.6% | 0.0% | 4.9% | 16.2% | 74.3% |
| gpt-oss-20b | E-CHEAP | all | 3480 | 10.3% | 3.2% | 4.3% | 17.3% | 72.4% |
| gpt-oss-20b | E-CHEAP | covered | 143 | 28.7% | 20.3% | 6.3% | 18.9% | 52.4% |
| gpt-oss-20b | E-CHEAP | not_covered | 3337 | 9.5% | 2.5% | 4.2% | 17.3% | 73.3% |
| gpt-oss-20b | X-CHEAP | all | 3480 | 9.7% | 2.5% | 4.5% | 18.2% | 72.2% |
| gpt-oss-20b | X-CHEAP | covered | 143 | 25.2% | 12.6% | 7.0% | 25.2% | 49.7% |
| gpt-oss-20b | X-CHEAP | not_covered | 3337 | 9.0% | 2.0% | 4.4% | 17.9% | 73.1% |
| gpt-oss-20b | R-CHEAP | all | 3480 | 12.0% | 2.2% | 5.1% | 18.2% | 69.8% |
| gpt-oss-20b | R-CHEAP | covered | 143 | 32.9% | 16.8% | 10.5% | 25.9% | 41.3% |
| gpt-oss-20b | R-CHEAP | not_covered | 3337 | 11.1% | 1.5% | 4.9% | 17.9% | 71.0% |
| Qwen3-32B-AWQ | CHEAP | all | 3480 | 19.9% | 7.0% | 5.8% | 17.7% | 62.4% |
| Qwen3-32B-AWQ | CHEAP | covered | 244 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| Qwen3-32B-AWQ | CHEAP | not_covered | 3236 | 13.8% | 0.0% | 6.3% | 19.1% | 67.1% |
| Qwen3-32B-AWQ | E-CHEAP | all | 3480 | 20.6% | 10.7% | 6.9% | 20.5% | 58.9% |
| Qwen3-32B-AWQ | E-CHEAP | covered | 244 | 53.3% | 34.0% | 16.0% | 25.8% | 20.9% |
| Qwen3-32B-AWQ | E-CHEAP | not_covered | 3236 | 18.1% | 8.9% | 6.2% | 20.1% | 61.7% |
| Qwen3-32B-AWQ | X-CHEAP | all | 3480 | 23.9% | 12.3% | 7.7% | 21.3% | 54.8% |
| Qwen3-32B-AWQ | X-CHEAP | covered | 244 | 54.1% | 34.8% | 13.9% | 29.1% | 16.8% |
| Qwen3-32B-AWQ | X-CHEAP | not_covered | 3236 | 21.6% | 10.6% | 7.2% | 20.7% | 57.7% |
| Qwen3-32B-AWQ | R-CHEAP | all | 3480 | 21.8% | 10.0% | 7.6% | 18.7% | 59.5% |
| Qwen3-32B-AWQ | R-CHEAP | covered | 244 | 62.7% | 43.4% | 13.5% | 18.9% | 18.4% |
| Qwen3-32B-AWQ | R-CHEAP | not_covered | 3236 | 18.7% | 7.5% | 7.1% | 18.7% | 62.6% |

Agreement gates (two cheap programs agree -> accept, else THINK):

| model | gate | accepted | wrong among accepted | think fallback |
|---|---|---|---|---|
| Qwen3-8B | OURS | 46.1% | 16.5% | 53.9% |
| Qwen3-8B | E-OURS | 49.9% | 15.1% | 50.1% |
| Qwen3-8B | DIFF | 20.8% | 20.7% | 79.2% |
| Qwen3-8B | E-DIFF | 32.6% | 15.8% | 67.4% |
| Qwen3-8B | X-DIFF | 19.8% | 18.0% | 80.2% |
| Qwen3-8B | R-DIFF | 23.2% | 15.0% | 76.8% |
| gpt-oss-20b | OURS | 78.9% | 9.4% | 21.1% |
| gpt-oss-20b | E-OURS | 78.9% | 9.5% | 21.1% |
| gpt-oss-20b | DIFF | 67.3% | 8.2% | 32.7% |
| gpt-oss-20b | E-DIFF | 70.2% | 8.6% | 29.8% |
| gpt-oss-20b | X-DIFF | 70.8% | 9.6% | 29.2% |
| gpt-oss-20b | R-DIFF | 67.0% | 9.6% | 33.0% |
| Qwen3-32B-AWQ | OURS | 67.7% | 11.0% | 32.3% |
| Qwen3-32B-AWQ | E-OURS | 68.4% | 17.1% | 31.6% |
| Qwen3-32B-AWQ | DIFF | 60.6% | 9.1% | 39.4% |
| Qwen3-32B-AWQ | E-DIFF | 59.7% | 12.4% | 40.3% |
| Qwen3-32B-AWQ | X-DIFF | 51.3% | 11.9% | 48.7% |
| Qwen3-32B-AWQ | R-DIFF | 57.3% | 8.8% | 42.7% |

## Budget so far
GPU: builds 421 + 319 (oss20) + ~548 (q32b) + 208 (oss20b) s; smoke 127 + ~420 s (gpu-server). Full-run GPU-s come from each lane's "gpu-seconds" line.

## Calls
- 2026-12-06 exec_1: wrote code/; sanity (0); errata build (3 models, oss20 errata re-run); X / R lists; sanity (1), (1b) fixtures and errata
  checks; smoke through the production scorer and score.py; launched the 36 full-run shards. Files changed: experiments/E-0233/{report.md,
  jobs.jsonl, code/*, results/{build_ids.json, sanity0.json, eval_ids.json (copy of E-0232's), e0232_copy_hashes.txt, fixture_mrc_row.json
  (one E-0230 row), sanity1_fixtures.json, errata/*, errata_superseded/*, errata_frozen.sha256, smoke/*, logs/*, sbatch/*, launch_full.log}}.
  Outside the project root: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0233/{build, smoke_raw, E, X, R}; on gpu-server (container sj_nlp):
  /NAS/SJ/POSTECH/nlp/host/rloop/experiments/E-0233/{code, results} and /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0233. Nothing changed in poc/,
  E-0228..E-0232, the kit, prereg.md or prereg.lock.

- 2026-12-07 exec_2: pulled gpu-server rows (code/gpu-server_pull.sh); end-line check of the full-run shards; one failure (oss20-E-s1-g0, vLLM
  OOM at warm-up) re-submitted as E-0233-full-oss20-E-s1-g0b on gpu-server GPU 0. Files changed: experiments/E-0233/{report.md, jobs.jsonl,
  results/logs/*, results/jobs_gpu-server.jsonl}; rows under nlp_data/rloop_raw/E-0233 (pull).

- 2026-12-07 exec_3: end-line check (all 36 in-use shards rc 0, incl. oss20-E-s1-g0b); E-0232 code copy hashes re-checked (unchanged);
  `bash code/finalize.sh` (gpu-server pull, scorer on E-0232 raw2, sanity (2) pass); scripts/score.py -> verdict.json (kill); per-task bootstrap
  (code/pertask_ci.sh) and report tables (code/report_tables.py); GPU seconds summed from shard logs (inline command -> results/gpu_seconds.json).
  Files changed: experiments/E-0233/{report.md, verdict.json, code/pertask_ci.sh (new), code/report_tables.py (new), results/{finalize.log,
  finalize_runs.json, finalize.done, score233.log, metrics.json, per_unit.jsonl, table_e0233.md, sanity2.json, score_py.txt, gpu_seconds.json,
  report_tables.md, pertask/*, logs/*, jobs_gpu-server.jsonl}}; rows under nlp_data/rloop_raw/E-0233 (pull). Nothing outside E-0233 changed.
## Deviations from the prereg
- Each key is resolved in its own sandbox process (one process per key is an implementation choice): in one process, importing cvxpy
  first made the later ortools lookups fail (found by the fixtures). The first oss20 errata (E-0233-build-oss20) ran 35 s before this fix
  reached disk (4 entries / 205 tokens, 9 unresolved keys); it was rebuilt from the same 610 draws by E-0233-build-oss20b (6 entries / 300
  tokens; the first files are kept in results/errata_superseded/). No evaluated generation existed at either time.
- The MakeRowConstraint fixture's expected object is `pywraplp.Solver.Constraint` (what the program calls; its SWIG body calls
  MPSolver::MakeRowConstraint), not `Solver.RowConstraint`, which the prereg names as an example. Its signature is SWIG-generic `(self, *args)`
  with an empty docstring, so the rendered entry has no argument list (rule: inspect.signature or the first docstring line).
- Entry rendering choices inside the registered rule: header line "Library facts (read from the installed libraries in this environment):";
  entries "- `<name>` does not exist in `<parent>`. Closest names in `<parent>`: ...", "- `<callable>` signature: ...", "- `<object>` error:
  <message>". A modelling-rule key's object is the library callable that the program's failing line invoked (first site-packages frame after
  the program's last frame), else the library exception class, else the callable on the failing line. An entry whose text equals an earlier
  entry's is not repeated. Entries are added in rank order until the first one that would exceed 400 tokens.
- R lists: "does not exist" entries name a public name of another parent of the same libraries that is absent from the drawn parent;
  modelling-rule-type entries are library exception classes with their first docstring line (a random symbol has no failure message). Each R list is
  filled up to the errata's token count without exceeding it (R 323 / 295 / 337 vs E 355 / 300 / 395 tokens).
- X lists are the donor's E text unchanged; their length is under the 400 cap in the donor's tokenizer. The receiving model's count is
  visible in the X-CHEAP rows' in_tokens.
- Build charge: E- and R- arms are charged the model's own build; X- arms are charged the donor's build (the prereg names the charge for
  E- arms only). Uncharged tokens are reported next to the charged ones.
- gain_lcb is as registered: the point gain minus the 95th percentile, over draws, of max_P (draw gain_P - point gain_P). This uses upward
  deviations.

## Problems / what a fix round needs
- Smoke scoring used E-0232's raw2 rows as they were on disk during its fix round; the decision scoring (exec_3) ran after it closed
  (finalize.sh runs sanity (2) against E-0232's final metrics.json).
- jobs.jsonl also has CPU debug jobs (E-0233-dev-debug*, -debugR) and E-0233-sanity1-fixtures (its first, failing fixture run, rc 0 but
  sanity fail; replaced by -fixtures2), plus the first smoke E-0233-smoke-q32b-gpu-server, whose fixture check failed on the R lists (rc 1;
  checker bug, fixed; superseded by smoke2).
