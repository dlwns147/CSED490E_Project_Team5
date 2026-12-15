# E-0291: fact probe on G-25 (persistent FACT failures vs THINK rescues), from the Codex Result reading of the G-25 chain

Source: process/readings/G25-chain/reading.md `next` (decisions.jsonl D-g25-reading). Not a method test: a stored-rows measurement that decides whether G-25 keeps a specific opportunity for the value gate or the add-on directions are deprioritized.

## Fact probe brief (PI)
- Data: stored aligned problem-seeds of E-0258 (CHEAP, FACT-1..3, THINK), E-0273 / E-0278 / E-0281 (FACT-4..7), seeds 1-3, 5 tasks (MAMO, OptiBench corrected 127 IDs, BWOR, LogiOR, optc) x Qwen3-4B, Qwen3-8B, gpt-oss-20b; reuse E-0282 p1 tables and labels where they cover the same units (say which). CPU only, no model calls; heavy parsing on a Slurm CPU job.
- Per task x model (never pooled): units wrong at FACT-3, at FACT-5 and at FACT-7 (the cell's reference round), split into persistent invented API / other runtime failure / wrong NBS accepted / silent wrong number; suspect keys flagged (corrected keys where they exist).
- Overlap with THINK: of the persistent wrong units, how many THINK solves (THINK-only rescues); of those, how many have (a) a correct answer from another stored cheap arm on the same unit (CHEAP draw, FRESH, FB-1>T, DET where stored), (b) a single visible defect a deterministic or one-repair fix could address (named by category, with the evidence), (c) only a broad reformulation. Report counts, full-cell gross reach (pt), problem-clustered 95% intervals, and the THINK reasoning tokens at stake per cell.
- Terminal NBS: per cell, the share of persistent wrong units ending in NBS after the reference round and how many THINK solves.
- Decision (pre-set): a cell with gross reach of (a)+(b) >= 3 pt of all units and a lower bound > 1 pt -> that cell and mechanism go to the value gate as a G-25 candidate (one repair design). Reach < 3 pt with an upper bound < 3 pt in every cell -> G-25 add-ons deprioritized (moves D-g25-spent to the user with this table). Otherwise: report as unresolved.
- Oracle overlap is a diagnostic only, never an answer-time selector or an extra FACT round.
