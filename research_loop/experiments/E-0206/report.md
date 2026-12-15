status: done

# E-0206 — preference (NLL + DPO on survivor / refuted pairs) vs compute-matched SFT, Qwen3-4B, one-shot

Three detached gpu48 jobs are running (started 2026-12-05 15:29 KST, Slurm 1731547 / 1731548 / 1731550 on n86). Each arm trains if
it needs to, then generates 8 samples × 2 wordings for the 24 dev and 128 eval theorems of E-0171's split. When they end,
`rloop verdict E-0206` runs `code/finalize.sh`. That script processes the outputs (CPU jobs), runs the dev gate that picks m, and
scores eval at that m only if the gate passes. It then writes results/metrics.json, per_unit.jsonl and summary.json, and gzips the raw generations.

## Results (finalize job E-0206-finalize, Slurm 1733077, rc 0; `scripts/score.py` run, verdict.json written)
Dev gate: chosen m = 16 (s_D 0.187 at m = 16; gate passes, m = 4 and 8 fail). Eval: 128 theorems, 2 wordings, 8 samples per wording (first m/2 of each), 2,048 outputs per arm. Zero content retries.

| arm | success (faithful, Lean-proved) | tokens / output | survival | stop / length |
|---|---|---|---|---|
| preference | 0.3105 | 3,929 | 0.329 | 2032 / 16 |
| sft_double | 0.2524 | 3,781 | 0.271 | 2016 / (see summary_eval.json) |
| sft_survivors | 0.2476 | 3,807 | 0.264 | see summary_eval.json |

Registered rows:
| role | metric | value | threshold | status |
|---|---|---|---|---|
| win | gain_vs_sft_double_point | 0.0581 | above 0.05 | met |
| win | gain_vs_sft_double_lcb | 0.0234 | above 0.0 | met |
| win | token_ratio_vs_sft | 1.0393 | below 1.10 | met |
| kill | gain_vs_sft_double_ucb | 0.0918 | below 0.02 | not met |

Other contrasts: preference − sft_survivors +0.0630 (CI 0.0269, 0.0986); sft_double − sft_survivors +0.0049 (CI −0.0166, 0.0264). Token ratio vs sft_survivors 1.032.
By family (pref − sft_double): pair-proj −0.063 (CI −0.113, −0.015); tree-bound +0.192; tree-imgbound +0.160; tree-proj −0.061 (CI −0.125, 0.004). By wording: wording 1 pref 0.462 / sftd 0.388; wording 2 pref 0.159 / sftd 0.117.
Wrong-class shares (of all outputs), pref / sft_double / sft_survivors: structure_error 0.594 / 0.532 / 0.524; refuted_drops_ambient 0.065 / 0.179 / 0.196; refuted_other 0.004 / 0.003 / 0.002; truncated 0.008 / 0.016 / 0.014; unfaithful survivor 0.019 / 0.018 / 0.017. Faithful share of survivors 0.944 / 0.933 / 0.937. Dominant pooled class: structure_error (not semantic).
Training compute (summary.json): gradient-target tokens ratio pref / sft_double 0.836; forward units 0.978; optimizer steps 66 vs 132; train seconds 4,111 vs 4,426.
Blind audit: results/audit_blind.jsonl and audit_key.json written; not read.

Finalize: code/finalize.sh rewritten with no rloop call (the three processing steps run directly inside one Slurm CPU job, code/finalize.sbatch; jobs.jsonl row E-0206-finalize). Changed files outside the experiment: none.

## What was run
- Stage 0 (`code/build_pairs.py`, login node, under 1 s; results/stage0.json). Positives are E-0171's survivor-arm targets exactly
  (346 sources). Negative: one sample per source, drawn uniformly (seed 0) from the same prompt's teacher samples that are stop-finished,
  structure-valid and vetoed by a countermodel witness. 255 of 346 sources have one; the other 91 keep only the NLL term.
  **Share of negatives that drop the ambient graph: 0.965 (246/255) ≥ 0.15, so stage 0 passes.**
- Sanity (planted negative-only batch, inside the smoke job; raw/E-0206/smoke/sanity.json): 2 pairs, 10 steps of the negative's
  DPO term only. lp(neg) went −548.7 → −1211.8 and −373.2 → −1035.4. **pass.**
- Smoke (`--smoke` job `smoke_gpu`, rc 0, 0.17 GPU-h): first the sanity test, then 10 preference steps on 2 pairs (`train206.py`, peak 14.5 GiB). The resulting adapter
  was served as pref and sftd, and E-0171's adapter as sfts. Then 2 eval theorems (EV0900, EV0905) × 2 wordings × 1 sample each went through
  `gen206.py` → `proc206.py` (cpu job `smoke_proc`) → `analyze206.py` → `finish206.py`. **`rloop smoke E-0206` printed OK** (code_sha
  e882854f4a390218). The smoke outputs are archived in results/smoke/.
- Full run, all with `python -m rloop job --exp E-0206 --profile gpu48 --detach --name full_<arm> -- bash poc/slurm/job.sh
  host/rloop/experiments/E-0206/code/lane206.sh <arm> dev,eval 8`:
  - `full_pref`: `train206.py --mode pref --epochs 3 --beta 0.1` (NLL coef 1.0, reference = base, ref log-probs precomputed), then generation.
  - `full_sftd`: `train206.py --mode sft --epochs 6` (twice E-0171's 3; same recipe, seed and permutation), then generation.
  - `full_sfts`: E-0171's survivor adapter (raw/E-0171/adapters/veto, read-only), generation only.
  - Generation: vLLM with LoRA, E-0171 sampling settings (T 0.6, top_p 0.95, top_k 20, 8192 cap, thinking on, seed per
    theorem/wording/sample with tag E206). Zero retries on content; transport retries are counted. Top-2 logprob margins are summarised per output.
- Expected cost: about 1.3 h training for sft_double and about 1.5 h for preference. E-0171 took 41 min for 66 steps; preference also has a negative pass and a value pass. Generation adds roughly 1–1.5 h per arm at 16 concurrent requests. Well under the 20 GPU-h budget.
- Raw data and adapters are in ~/SJ/POSTECH/nlp_data/rloop_raw/E-0206/ (train_data/, adapters/, train_*.json, G_*.jsonl, P_*.jsonl, cls/).

## Deviations from the prereg
1. **Training-token match.** The prereg registers "twice the epochs" for sft_double and "training tokens within 10%" of
   preference. Both cannot hold with this data, because only 255/346 sources have a negative and negatives average 2,387 vs 2,615 tokens.
   I ran what is registered as the arm (6 epochs). On gradient-target tokens the ratio preference / sft_double is 0.836 (4.54M vs 5.43M, stage0.json): outside 10%.
   Counted as forward-pass units it is about 0.98 by my estimate, within 10%: fwd+bwd with checkpointing = 4 units, plus preference's no-grad negative value pass and reference pass. finish206.py writes the
   measured value to summary.json["train_compute"]. Optimizer steps are 66 (preference) vs 132 (sft_double).
   Affects the decision: possibly. The control gets about 20% more gradient tokens and twice the steps. That works against preference on
   both the win rows and the kill row. Smallest fix if the PI wants a token match: sft_double at 5 epochs (ratio 1.004).
2. **Order of gate and evaluation.** The dev gate's m is chosen after the jobs end. The eval generations are produced blind for the maximum m = 16
   beforehand (one job per arm). finalize.sh scores eval only if the gate passes, using the first m/2 samples per wording. Affects
   the decision: no.
3. **sft_survivors.** E-0171's checkpoint is reused as registered, but its eval / dev outputs are regenerated with this run's seeds and up to
   16 draws, instead of reusing E-0171's 4 draws. Affects the decision: no (sft_survivors is not in any registered row).
4. **Operational definitions** (the prereg does not spell these out):
   - "Drops the ambient graph": the reference has matching(G, M) with G ≠ M, and the
     negative has neither matching(G, M) nor subset(M ⊆ G). A looser variant (no matching(G, M)) gives the same 0.965.
   - "Validated-witness-refuted" = E-0171 `vetoed: true`.
   - `token_ratio_vs_sft` is taken against sft_double (the matched control). The ratio against sft_survivors is in summary_eval.json.
   - "Structure" for the clustered bootstrap is the theorem, since each theorem is its own isomorphism class.
   - Wrong classes, per output: structure failure, truncated, refuted (drops ambient / other), unfaithful survivor, faithful but not Lean-proved.

   Affects the decision: no.
5. **Interval rows** (`gain_vs_sft_double_lcb` / `_ucb`, `token_ratio_vs_sft`) are single per_unit rows (unit = bootstrap / ratio of
   means), the same convention as E-0171. The verdict's "Units per arm: 128" count will list them as short.
6. **Blind audit** (at least 20% of the outputs where preference and sft_double differ): finalize writes results/audit_blind.jsonl (arm labels
   hidden as A/B) and results/audit_key.json. Nobody has read it yet; the executor ends before results exist.
7. DPO gradient: computed exactly, in three passes per pair (no-grad value of the negative, positive backward with NLL − c·lp_pos, negative
   backward with +c·lp_neg). The LoRA-dropout masks of the value pass and the gradient pass differ.
8. 16 concurrent requests (site rule) vs 128 in E-0171. No effect on scores.

## Facts noted during the smoke
- Preference training: the DPO term saturates fast on full-trace sequence sums. On the 2 smoke pairs the log-ratio margin was 55 after 1 step and 520
  after 10, and step-1 grad norm was 42 before clipping to 1.0. Logged per step in train_pref.json (dpo, pref_acc, margin).
- The same smoke adapter served under two names (pref, sftd) with identical per-request seeds gave different completions (vLLM batch
  nondeterminism): pref 0/4 successes, sftd 1/4.

## Changed files outside the experiment
None. E-0171 code, inputs and raw data are read only (imported from experiments/E-0171/code). proc206 uses its own class cache, seeded with a copy of E-0171's.

## Engine notes for the PI
- `experiments/E-0206/lease.json` lists exec PID 1443280 (`tools/manual_exec.py`, iteration 0478-S7). It is still alive and sleeping until
  `iterations/0478-S7/claude.md.done` exists. It is the pre-session-mode exec bridge for this same experiment. I left it alone; it
  will wait forever unless the PI finishes or kills it.
- `rloop verdict` runs finalize.sh with a 1800 s timeout. Processing goes through `rloop job --profile cpu` (3 parallel jobs; E-0171's
  equivalent took under 40 s each with a warm cache). If the CPU partition is congested, rerun `bash experiments/E-0206/code/finalize.sh`.

## Files
code/: build_pairs.py, train206.py, gen206.py, lane206.sh, proc206.py, analyze206.py, finish206.py, finalize.sh.
results/: stage0.json, smoke_check.json, smoke/, jobs/, jobs.jsonl. After finalize: gate.json, summary_eval.json, summary.json,
metrics.json, per_unit.jsonl, candidates.jsonl, audit_blind.jsonl, audit_key.json, finalize.log.
