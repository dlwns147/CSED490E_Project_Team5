status: done

# E-0171 report: countermodel-veto self-training vs valid-sample self-training

**Outcome: kill.** The kill condition fired (gain_vs_valid_ci_high 0.066 < 0.10). Training Qwen3-4B on its own veto-surviving translations adds no worthwhile faithful one-shot accuracy over training on merely well-formed ones. C-0314 is refuted in this scope (one family set, one training seed).

**Numbers** (128 unseen-structure evaluation theorems, faithful and Lean-verified one-shot):
| Arm | success | tokens/theorem | survival |
|---|---|---|---|
| untrained | 0.215 | 3,716 | 0.229 |
| valid-sample student | 0.223 | 3,711 | 0.238 |
| veto student | 0.244 | 3,812 | 0.264 |
| gpt-oss-20b (reference, not registered) | 0.711 | 2,550 | 0.727 |

Veto minus valid: +0.021 [-0.021, +0.066] (win needed > 0.10 and CI above 0). Frontier gain of the veto student +0.007 [-0.043, +0.054]; the valid student is -0.009. Survival rose slightly with no gain in faithful share among survivors (0.926 vs 0.934), so no sign of reward hacking, but also no gain. Dev gate passed (s_D 0.239, MDE 0.059). Repaying teacher and training cost would take about 132,781 deployed theorems for the veto student; never for the valid student.

**Checks.** Known-answer tests pass (T056 grading, planted +0.10 gain recovered). Strict veto replay: 60/60 fixtures parse and are rejected with an explicit countermodel (0 exceptions). Wording audit: 552 theorems, 0 mismatches. Hand audit of 40 of 127 disagreeing cells found no grading error. The accuracy-tokens figure now uses the registered frontier (upper hull with the zero-token policy), names the answer-time check, and shows student markers as point estimates.

**Deviations.** Only 35 tree-bound classes admitted (family counts 29/36/33/30; no row affected). Node n63 failures: some jobs ran with an explicit sbatch script and GPU-h was estimated from logs (6.2 GPU-h total, cap 14). Dev gate used 100 bootstrap draws. One training seed. Details in exec_report.md.


## Fix round (audit_codex blocking issue), CPU only, no new generation
1. **Type-aware scorer.** `code/grading.py`: `nf()` now includes the (name, type) pairs of used symbols (`TYPED=True`; `False` reproduces the registered scorer). `code/regrade_typed.py` regraded every normal-form-accepted candidate (dev+eval, all arms, reparsed from the stored raw generations) -> `results/candidates_typed.jsonl`, `results/regrade_typed.json`. Rows accepted by normal form: eval base 416, valid student 114, veto student 125, gpt-oss-20b 364 (dev: base 78, valid 20, veto 27). Rows changed: **eval base 1, valid student 0, veto student 0, gpt-oss-20b 0**; dev: base 1, veto 1. The one eval row (EV1421 w1 sample 2) is a frontier-stream draw, not a one-shot draw, so no success count changes: students 0.2227 / 0.2441, base 0.2148 (identical). The dev one-shot gate was not rerun (one dev veto row changed; the gate ran before evaluation and passed with MDE 0.059; not recomputed).
2. **Blind review.** Reviewer is an **LLM** (OpenAI Codex CLI `codex exec`, read-only, fresh session per batch, empty scratch dir), not a human. It saw only anonymised packets: gold statement, English wording, candidate statements as X/Y in random order; no arm names, no hypothesis, no grades. Sample: 40 of 127 eval student-disagreement cells (seeded, `code/blind_packets.py`) and 30 wording/gold pairs (15 per wording). Dated 2026-12-05 adjudications with the hidden key: `results/blind_review/adjudications.json` (packets, key, outputs). 28 of the 40 disagreement packets have one side with no parseable statement (reviewer skipped it); 52 candidates were judged. Agreement with the pipeline grade: 51/52 (40 faithful-agree, 11 unfaithful-agree); wording packets: 30/30 faithful. One disagreement: D31 = EV1368 w1 draw 0, veto student, pipeline `unfaithful` (small-model difference on 3x3), reviewer said equivalent. Sensitivity: counting that output as a veto success (Lean-proved assumed) gives veto 0.2461, gain +0.0234 [-0.0195, +0.0664], frontier gain +0.0093 [-0.0408, +0.0559] (`results/typed_sens/`). The reviewer is a single LLM pass, not an independent human check; the preregistered review was hand-audit by Claude, so this is a substitute.
3. **Intervals after regrade** (`results/typed/summary_eval.json`, 10,000 theorem-clustered draws, same seed): veto minus valid +0.0215 [-0.0215, +0.0664]; frontier gain of veto +0.0073 [-0.0428, +0.0539]; valid student frontier gain -0.0091. Identical to the original. **Kill row holds**: upper end 0.0664 < 0.10 (also 0.0664 in the sensitivity run).
Changed files: `code/grading.py` (typed nf), new `code/regrade_typed.py`, `code/blind_packets.py`; results listed above. Original `results/summary*.json` and `metrics.json` left as they were (equal to the typed values).
