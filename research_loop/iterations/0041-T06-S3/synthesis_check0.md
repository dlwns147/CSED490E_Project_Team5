Faithfulness check on the iteration-41 (T06, C-0101) S3 synthesis. I found three problems, so I reject it. I read the synthesis against `candidates/A.md`, `candidates/B.md`, `reviews/R1.md` and `reviews/R2.md`, and against the P01 and E-0050 reports it cites. I could not run a script to validate the `claims-jsonl`, `refs-jsonl` and `threads` blocks, because the shell required approval. I read them by eye instead: the JSON lines look well formed, and the new claim ids C-0103 to C-0106 are sequential from the given next free id. The synthesis is otherwise faithful and carefully scoped, but it has one overlooked drop, one ledger readability failure and one overstatement.

## What checks out

- **P01 numbers.** The P01 README gives raw covariance 0.0103 [0.0047, 0.0162] and termination-adjusted 0.0054 [0.0007, 0.0101], as the synthesis says. The README also does not define the rank normalization, as the synthesis says.
- **E-0050.** The synthesis's account of the audit matches `audit_codex.md`. The audit fails the experiment for three reasons: an empty session mapping, resumed files without row-level provenance, and derived truncation accepted as explicit metadata. It calls the result an unresolved inventory. The brief and research overview carry this correctly as "failed audit, absence not established".
- **Review flaws.** Every fatal flaw and misattribution the reviews flagged is handled in the Dropped table or the Conflicts table. That covers B's invalid tail falsifier, B's unpowered multi-mechanism claim, B's mislabelled FACT on 2505.17813, and A's underpowered headline screen.
- **Not wrongly dropped:**
  - Both candidates' mathematics (law of total covariance, the wrong-mode derivative, the tilt model) is reproduced correctly.
  - A's supervision accounting for ShorterBetter and L1 and A's family-transfer hypothesis are kept.
  - B's capability floor, shuffled-reward control and neutral compression are kept.
  - The graveyard is not revived, and all 12 graveyard entries appear in the research overview.
- **Brief.** It is in English and contains no tags, JSON or A/B labels. Its IDs are explained, and it says E-0050's audit failed.

## Problems

1. **A discriminating item from B was dropped without a reason.**
   - B's H1 (escape from the token cap) names a training arm that rewards only "finish before the cap", to separate termination composition from correctness alignment. The synthesis drops this arm. It is not in the Dropped table, and the "Actual matched updates" cell for termination composition in the discrimination table has no arm that separates the two.
   - Only B's ≥80% threshold for that arm falls under the "arbitrary numerical gates" exclusion. The arm itself is still a defensible design element.
   - The synthesis also drops B's derived accuracy prediction, about +0.27 accuracy points at η = 0.5 (a tilt-strength parameter in the exponential-reweighting model). R1 verified it against `review_codex.md`. It matters because it is the reason the thread aims at "fewer tokens at stable accuracy" rather than higher accuracy.
   - B's note that Qwen3-8B may be run with or without tools is also lost. That choice changes what "termination" means and how far P01 transfers. B had put it in its parking lot.
   - Each should be restored or dropped with a stated reason.

2. **Ledger entry C-0103 is not readable on its own.** Its `predictions` field uses G_train, G_new, H_train, H_new and u_R without saying what they are. They are the directional derivatives of training-family and unseen-family accuracy and tokens along the reward-driven update direction. The rule that ledger text must stand alone, and item 6 here, treat this as a validity problem. The same notation is explained only in the synthesis body, which the ledger will outlive. The `predictions` field should be rewritten in words.

3. **The research overview overstates C-0031.** It says E-0026 "establishes no utility advantage over the agreement baseline". The ledger claim says PHP "does not demonstrate a utility gain or a difference from ASC-2". The overview's wording reads absence of evidence as evidence of absence. The text was inherited from the previous overview, but it should match the ledger wording under "established".

## Minor, not grounds for rejection

- The synthesis says "Both candidates retain C-0073 … C-0075". Neither candidate cited those IDs; the mapping came from R1. It should say the synthesis maps them.
- The Conflicts and Dropped tables refer to "R1" and "R2" without saying these are the two reviewers.
- The `matrix-csv` rows have 8 fields against a 9-column header. The existing rows include an `added_iter` value, so the engine may need to fill it.

```verdict
approved: false
issues:
  - "B's finish-before-cap-only reward arm (the training arm that separates termination composition from correctness alignment), B's derived expected accuracy gain (about +0.27 accuracy points at tilt strength 0.5, verified by R1 against review_codex.md), and B's open design question of running Qwen3-8B with or without tools were dropped without a stated reason and are absent from the Dropped table. Restore them (the arm without B's arbitrary 80% threshold) or list them as dropped with a reason. The discrimination table's 'Actual matched updates' cell for termination composition currently names no arm that separates it from correctness alignment."
  - "The `predictions` field of the new ledger claim C-0103 uses G_train, G_new, H_train, H_new and u_R without defining them (directional derivatives of training-family and unseen-family accuracy and token count along the reward-driven update direction). Rewrite that field in plain words so it stands alone, as the ledger-text rule requires."
  - "The research-md block says C-0031 (E-0026) 'establishes no utility advantage over the agreement baseline', but the ledger claim says only that PHP 'does not demonstrate a utility gain or a difference from ASC-2'. Reword it to match the ledger so absence of demonstrated gain is not presented as established absence."
```