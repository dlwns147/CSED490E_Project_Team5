status: blocked

# E-0201 — exec report (rerun after the quota loss, 2026-12-05 14:46 KST)

## Why blocked (prereg step 1 "freeze inputs and verify capacity" fails)
The prereg requires: "The PI designates blinded human proof readers before generation", with 64 dry bundles + up to 200
evaluation bundles + 80 second/adjudication reads (at most 872 reads). The primary metrics are human-corrected
(IPW human residuals; the synthesis says "no judge-only verdict"), and the dry precision gate (2.80 × full-design SE ≤ 0.024)
includes the human sampling phase. No reader has been designated:
- `decisions.jsonl` D-labels ("Human labels for E-0137/E-0140 packets and the E-0163 66-proof packet") is still `open`;
- ESCALATIONS.md 2026-12-04T21:51 shows the E-0137 16-proof blind packet still waiting for labels;
- nothing in `process/directives.md` or RESEARCH.md names readers or a read allocation for E-0201.
The prereg's order is capacity check → smoke → dry, so I did not start smoke or dry generation. The decision table routes a
capacity failure to "Return as infeasible". If no readers can be committed, the PI should record this run as infeasible.

**Smallest fix:** the PI names the blinded reader(s) and commits the read budget (≤ 872 reads, of which 64 dry bundles of
≤ 3 proofs come first) in a directive or decision. Then re-dispatch exec after the code fixes below.

## Code defects found (must be fixed before smoke; not changed in this run)
Code in `code/` was written by the earlier attempt (13:59). I did not edit it, because I could not smoke-test the changes.
1. **Wrong policy model.** C-0363 and the synthesis (`iterations/0434-T30-P/synthesis.md` lines 13, 87, 160) specify gpt-oss-20b
   as the generator, with 120b only as the offline auxiliary grader. `code/lane.sh` serves `M=/SSD/huggingface/openai/gpt-oss-120b`
   and `code/e0201.py` generates base/branches on that server (and `B.ckpt_digest` defaults to 120b). This changes what the
   win and kill rows compare. Fix: serve 20b for generation; run the 120b judge as a separate offline pass.
2. **Dry base reuses archived 120b traces.** `e0201.py base_unit` (split == "dry") loads stored E-0163 seed-1 120b draws
   (`code/inputs/base/*.json.gz`). Per the synthesis, the dry split "tests transfer from the archived gpt-oss-120b traces to
   gpt-oss-20b", so dry base attempts must be live 20b 32k draws. `prep` also limits dry candidates to problems that
   have a stored E-0163 draw. That is a selection rule the prereg does not state. Fix: draw dry from the free pool with the
   order seed, and generate the dry base live.
3. **Raw outputs under results/.** `gpu()` writes to `results/raw_<mode>`. Site rules require
   `~/SJ/POSTECH/nlp_data/rloop_raw/E-0201/` (compressed). The earlier smoke lost all of its outputs when
   copying them back to results/ hit the quota.
4. **Missing artifacts:** `code/finalize.sh` does not exist. The human bundle packet / IPW step (`analyze201.py packet`)
   has no reader input path yet.

## What has run (all by the earlier attempt; nothing new launched in this run)
| job | profile | rc | GPU-h | note |
|---|---|---|---|---|
| 20261205-135800_f28a35_prep | cpu | 0 | 0 | manifest: free pool 676 (flags: 36 archived E-0114, 34 judge fixtures, 5 duplicates, 1 malformed); dry 64, eval 560, spare 52; dry∩eval = ∅; manifest sha 54e9f48e… |
| 20261205-140120_7344f4_tests | cpu | 0 | 0 | `results/tests.json`: 6/6 pass (mixture weight 0.5 for costs 10/30 at 20; rescue gain 0.5; HT and charge; routing; grader failure; bootstrap) |
| 20261205-140221_1d591c_smoke | gpu (Slurm n94) | 1 | 0.112 | generation finished (2 dry units, 120b, lex rate 0.0), then the rsync back failed with "Disk quota exceeded" (`results/jobs/20261205-140221_1d591c_smoke.log`); no smoke outputs survive |

GPU-hours charged so far: 0.112 of the 2 allowed before release (16 total).

## Checks
- Sanity test (known-answer pair and mixture): passes (`results/tests.json`, from the earlier attempt's code).
- Smoke check (`rloop smoke E-0201`): not run. There is no `results/metrics.json` / `per_unit.jsonl`, and the existing
  smoke ran the wrong model (defect 1).
- Quota now: `quota -s` 475G / 500G on /dev/sdb1 (writes succeed again).

## Other notes (facts)
- 352 of the 560 eval problems and all 64 dry problems appear in E-0163's manifest pool. The prereg excludes "archived"
  problems, and the code treats only E-0114 as archived. The synthesis says the new test uses E-0163's problems for
  fresh 20b comparators. The PI should confirm that E-0163 problems are not "archived".
- The engine bridge `tools/manual_exec.py` (pid 1822337, iteration 0483-S7) is waiting for `iterations/0483-S7/claude.md.done`.

## Changed files outside the experiment
None. In this run I wrote only this report.
