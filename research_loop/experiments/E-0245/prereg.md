# E-0245 · Why non-Qwen small models do not repair with the facts (descriptive, CPU only; D-057)

- Id: E-0245
- Gap: E-0242 / E-0244 (HOLD): on gemma-3-4b, Phi-4-mini, Llama-3.1-8B, Nemotron-3-Nano-4B the fix rate of a visible
  CHEAP failure is the same under FB-1, SD-1, SYM-C-1 (e.g. MAMO API fix 3/4/4%, 7/6/7%, 4/3/4%) while Qwen3-8B MAMO is
  49/24/30%. "Fix" counts only a final correct answer. Two untested explanations:
  H1 (error chain): the repair fixes the named call but the program then fails at a NEW error (or runs to a wrong value);
     Qwen3-8B programs more often have a single error.
  H2 (uninformative fact): for the most frequent failing calls the delivered fact carries no corrective content (e.g.
     MPSolver.MakeRowConstraint introspected as '(self, *args)', E-0233 audit), so the model did not receive a usable fact.
- Estimand (per task x model, no pooled number; models: the 5 non-Qwen of E-0242/E-0244 + Qwen3-1.7B/4B/8B of E-0239 as
  contrast; tasks OptiBench, MAMO, BWOR, LogiOR, optc; arms FB-1, SD-1, SYM-C-1, RESAMPLE-1):
  (a) outcome of the repair attempt on a CHEAP visible failure, as shares summing to 100%: same failing call (same
      symbol / same error key) fails again; named call changed/fixed but a DIFFERENT error (category A-D/X of E-0231);
      runs but wrong value (E); correct; repair output identical or near-identical to the CHEAP program (normalized
      text, ratio >= 0.95); empty / no code.
  (b) for category-A failures under FB-1: per failure key, whether the delivered fact is informative: signature with
      named parameters, or explicit non-existence + real names = informative; '(self, *args)', '(*args, **kwargs)',
      empty, or truncated = uninformative. Share of A failures with an uninformative fact, per task x model, and the fix
      rate split by informative / uninformative. Top 10 failure keys per model with counts, fact text (first 120 chars),
      fix rate.
  (c) for contract (D) failures: share where the repair output's last line is byte-identical to the CHEAP one.
- Code change: small (analysis of stored rows only; no generation; no GPU)
- Inputs (read-only): raw rows under nlp_data/rloop_raw/{E-0239,E-0242,E-0244}/raw; the feedback text as built by
  experiments/E-0239/code/feedback.py (re-render from the stored traceback if the prompt text is not stored; state which);
  E-0231 classifier as used in E-0239/E-0244 build scripts (copy, do not edit); E-0244/results/table_e0244.md for the
  CHEAP-failure counts to reconcile against.
- Sanity: the per-cell count of CHEAP visible failures and the FB-1 / SD-1 fix rates reproduce table_e0244.md /
  table_e0242.md / table_e0239.md mechanism rows exactly (else stop and report the mismatch).
- Outputs: results/chain.md (a, c), results/fact_info.md (b), results/examples.md (5 FB-1 repair pairs per non-Qwen model:
  failing line, fact given, repaired line, next error; seed Random(0)), report.md one page. No decision rule, no
  predictions block (descriptive).
- Budget: CPU only on the login node or one Slurm CPU job; executor Sonnet/medium, $8.
