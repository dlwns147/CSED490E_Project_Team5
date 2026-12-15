# E-0250 · Idea 1 on Ministral 3 8B (non-Qwen, 2026; instruct = CHEAP, reasoning variant = THINK), per task

**In plain words**: FB-1>T beats THINK on Qwen3-4B/8B MAMO (E-0243) but no non-Qwen family has been tested with a THINK
fallback (E-0242/E-0244 had no THINK for most models). Ministral 3 8B (Mistral, 2026-01) ships an instruct and a reasoning
model of the same size and base (user D-063). Win -> the method holds on a current non-Qwen family; kill -> the claim stays
Qwen3.

- Id: E-0250
- Type: discriminative
- Models: mistralai/Ministral-3-8B-Instruct-2512 (CHEAP and every repair / re-solve call; non-thinking) and
  mistralai/Ministral-3-8B-Reasoning-2512 (THINK; vLLM --reasoning-parser mistral; reasoning + answer tokens charged).
  Same max tokens, temperature, seeds formula and strict contract as E-0239. Weights into /SSD/huggingface (D-060).
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; unit = problem; seeds 1..3 averaged.
- Code change: small (copy E-0246 harness: gen.py incl. fresh mode, feedback.py, build246.py; add the two models to lane.sh;
  prompts byte-identical except the server's chat template).
- Arms (all tokens charged):
  single pass CHEAP, THINK; one repair FB-1, SD-1, SD+C-1, SYM-C-1, RESAMPLE-1; fresh re-solve FRESH+FB, FRESH+SYM (E-0246
  prompts). Policies replayed offline from the rows: CHEAP>T, FB-1>T, SD-1>T, SD+C-1>T, SYM-C-1>T, RESAMPLE-1>T, FRESH+FB>T,
  FRESH+SYM>T (fallback = THINK when the extra call is still a visible failure).
- Primary decision (per task, 5 cells, two tested policies: FB-1>T and FRESH+FB>T, 10 tests): gain = policy minus the upper
  hull of every other arm and policy above (+ null point, randomized mixtures, free disposal) at the policy's in+out tokens;
  paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt per draw), studentized max-t over the 10 tests. A test
  WINS iff gain >= +0.01 and simultaneous lcb > 0; FUTILE iff ucb < +0.01; E-0246's boundary rule for all-zero cells.
  - Decision rows: cells_won (tasks with >= 1 winning policy). WIN iff cells_won >= 1; KILL iff all 10 tests FUTILE; else HOLD.
- Secondary (reported, every task): each arm's (accuracy, tokens); policy vs THINK alone (paired difference, 95%); fact use
  FRESH+FB - FRESH+SYM on informative attempts (E-0246 rule); FB-1 - SYM-C-1; CHEAP failure categories (E-0231) and fix rate
  per category per arm.
- Hypothesis: Ministral, like Qwen3-8B, misuses solver APIs and can use exact facts; with a reasoning sibling as fallback,
  FB-1>T or FRESH+FB>T beats the hull on MAMO (as Qwen3) and possibly OptiBench.
- Rival: like gemma / llama (E-0244), Ministral cannot use facts and the hull's CHEAP>T / RESAMPLE-1>T match the tested
  policies (all cells futile or unresolved).
- Sanity: (0) both servers start, one CHEAP and one THINK row parse per task; (1) prompt byte check vs E-0246 on 5 failures;
  (2) smoke: 2 tasks x 5 problems x every arm through the production scorer.
- Budget: ~6 GPU-h; executor $12. Where: gpu-server + gs11 queue (Slurm draining); 8B: one server per GPU.
- Actions: win -> the named tasks are claimed for Ministral; slides show it beside Qwen3; hold -> named cells only; kill -> claim
  stays Qwen3-4B/8B MAMO.

```predictions
- {role: win, metric: cells_won, group: policy, direction: above, threshold: 0.5, p: 0.35}
- {role: kill, metric: tests_not_futile, group: policy, direction: below, threshold: 0.5, p: 0.25}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; override the lines above where they differ):
- Common hull (issue 1): both tested policies are judged against ONE hull that excludes both tested policies (FB-1>T,
  FRESH+FB>T) and keeps every control, arm and policy listed (incl. FB-1 and FRESH+FB alone, and the new ones below);
  simultaneous bounds over the 10 tests unchanged; the paired FB-1>T vs FRESH+FB>T difference only chooses an implementation.
- Fact to the reasoning sibling (issue 2): new arm THINK+FB = on the same visible CHEAP failures, the reasoning model gets the
  FRESH+FB input (original prompt + the same fact block); policy CHEAP->THINK+FB charges CHEAP + all reasoning input and output
  tokens; in the common hull.
- AGREE (issue 3): E-0243's AGREE policies (X-1-AGREE for X = FB, SD, SD+C, SYM-C, RESAMPLE: two CHEAP draws, one repair in
  total, disagree -> THINK) replayed with E-0243's routing and token accounting (second draw = the seed+1 CHEAP row as in
  E-0243), in the common hull, rebuilt per draw.
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).
