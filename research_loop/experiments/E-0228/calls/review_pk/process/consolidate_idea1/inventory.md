# Idea 1 inventory: measured results for the recipe and its baselines

Compiled 2026-12-06 from records only: `docs/FINDINGS.md`, `PROJECT.md`, `docs/prereg/*.md` and `docs/notes/RELATED_WORK.md`. No `*.jsonl` or log files were opened.
Numbers are copied as recorded. Uncertain readings are marked **(?)**.

**FINDINGS.md was not read in full.** It is 7.8k lines. I read the dated headings and the entries named below, and took most numbers
from the preregs. Cells sourced only from FINDINGS headings are marked as such. A cell left empty here was not found in the files I
read, so some may exist in parts I did not open (notably PREREG_HON, PREREG_SAMP, PREREG_MODEL/PX2, PREREG_ESCT, PREREG_FRESH,
PREREG_SPEC, PREREG_B4 and PREREG_U1 beyond its tables).

## 0. Legend

**Facts** (what the prompt carries):
- *none* = `mip` / `free`.
- *card* = the hand-written usage snippet or card (`mipf` / `freef`).
- *mined* = the model's own shortest check-passing program from the other benchmark (`mips`).
- *library* = `formx`: the program of the most similar OTHER problem of the same benchmark, taken from a pool of five (MAMO) or three (held-out sets) models' strict-check-passing programs.
  - **Caveat (FINDINGS 2026-11-20 13:25):** the pool's tokens are not counted in any arm, and the related-work baselines never had it.

**Policies** (accuracy @ mean output tokens per problem):

| code | meaning |
|---|---|
| CHEAP | one non-thinking program (gpt-oss: low effort) |
| THINK | always think, no fact (thinkfree / think) |
| THINK+F | always think with the same fact (formxt / thinkf / thinks / thinkfact). This is the fair ALWAYS-THINK. |
| FF / FF+F | OURS v1: the fact program, then think only on a visible failure (crash, no value, 'No Best Solution'; geometry: the metamorphic check fails). FF+F escalates to THINK+F. |
| FFR | FF, but accept only when two cheap programs agree |
| FF-R0 | FF with one cheap repair turn before thinking (HO7) |
| SB+F | 2k-token budget-forced think with the fact first, then the full think on a visible failure |
| T→T | THINK+F, retried with the next seed's think on a visible failure (check-matched think) |
| SB→T→T | OURS, later no-label default: short think, then full think, then retry |
| FF+SB+F | cheap program, then short think, then full think |
| gates | FF-V (solution checker), FF-R+F (2k self-review gate), FF-VA |
| SC-k | majority of k (the 3 seeds used as 3 samples) |
| DIFF | Snell-style: think on low-agreement items; SNELL-BINNED = best arm per difficulty bin |
| cascade | FrugalGPT / MoT-style escalation between models or modes |
| PEER | Qwen3-8B → gpt-oss-20b quick program agrees → keep, else SB→T→T (XPEER) |

**Seeds / n:** "3s" means 3 seeds. Every number uses the project reader `run_nlopt.correct` unless marked otherwise.
"%tok" = tokens as a share of the comparison arm's.

**Models:**

| short name | model |
|---|---|
| o20 | gpt-oss-20b |
| o120 | gpt-oss-120b |
| q8 | Qwen3-8B |
| q14 | Qwen3-14B-AWQ |
| q32 | Qwen3-32B(-AWQ) |
| q35 | Qwen3.5-9B |
| q36 | Qwen3.6-35B-A3B |
| n3n | Nemotron-3-Nano |
| seed | Seed-OSS-36B-AWQ |

**Sources:**

| short name | where |
|---|---|
| HO / OB / OB-F / HO2 … | sections of PREREG_HO.md |
| HOG | PREREG_HOG.md |
| X7 / FORM / FORM2 | PREREG_X7.md |
| X6 | PREREG_X3.md |
| XPEER | PREREG_XPEER.md |
| TYPED | PREREG_TYPED.md |
| CLEAN / CLEAN-X | PREREG_DIFF.md (2026-11-25) |
| U1 | PREREG_U1.md |
| X1 / ADAPT | PREREG_X1.md |
| F-date | a FINDINGS.md heading |

---

## 1. Matrices per task

### 1a. OptiBench: full set (605 problems), 3 seeds, no thinking-side fact (OB / OB-F, 2026-10-20 00:36)

| policy | o20 | q14 | q8 |
|---|---|---|---|
| CHEAP none / card / library | 58.8% @ 0.49k / 62.7 / 66.1 | 41.7 / 55.3 / 58.8 | 27.4 / 34.0 / 51.6 |
| THINK (no fact) | 68.9% @ 2.09k | 48.3% @ 6.52k | 57.9% @ 7.65k |
| FF (none) | 70.7% @ 1.18k | 59.3% @ 3.39k | 57.5% @ 4.89k |
| FF card | 72.7% @ 1.01k | 65.2% @ 2.24k | 60.1% @ 4.28k |
| FF library | 73.0% @ 0.96k | 63.9% @ 1.83k | 63.1% @ 2.74k |
| FFR | +0.6 to +1.5 over FF at 1.5–1.8× its tokens (all three models) | | |
| SC-3 cheap (library) | 68.9% @ 1.4k | 57.9% @ 1.1k | 56.7% @ 1.2k |
| SC-3 THINK (no fact) | 75.0% @ 6.3k | 64.1% @ 19.5k | 65.6% @ 22.9k |
| FF library, SC-3 think as fallback | 74.6% @ 1.9k | 65.6% @ 4.8k | 66.1% @ 7.5k |
| FF library, STORM on failure (offline, same seed) | 76.3% @ 2.3k | 69.8% @ 2.4k | 71.2% @ 3.0k |
| FF(formxv) − THINK (HO4) | +5.0 [+3.2, +6.8] at 55% (FF 73.9%) | +15.0 at 36% (63.3%) | +7.2 at 45% (65.1%) |
| FF-V / FF-VA (HO4) | +5.5 at 86% / 74.7% @ 84% | +14.1 at 65% / 64.3% @ 51% | +5.4 at 79% / 65.8% @ 61% |
| FF-R0 − THINK (HO7, library) | +4.8 [+2.7, +6.9] (FF +4.1); 93% of FF's tokens | +16.3 (FF +15.6); 90% | +6.2 (FF +5.2); 84% |

Single-arm specialists and references on the full 605:
- **STORM-4B:** 78.7% @ 7.9k (official TIR, 3 samples; its own grader 82.4%) (HO, 10-20 00:54).
- **LLMOPT-14B:** 66.1% (3 seeds; its card 66.4%). Tokens not recorded overall; on linear problems without tables 81.9% @ 2.4k (TYPED reg. I).
- **OptiMind-SFT (20B):** 72.7% @ 1.80k (seed 1) (CLEAN-X).
- **SIRL-32B:** 62.6% @ 0.83k (CLEAN-X).
- **o120 one program**, medium think, corrected environment: 74.3% @ 1.77k (2 seeds) (CLEAN-X).
- **Cheap-program gains only** (WF / WF2, 3 seeds; no policy rows):

  | model | card | library |
  |---|---|---|
  | q32 | +17.2 | +13.2 |
  | Qwen3-4B | +19.1 | +23.2 |
  | Qwen3-1.7B | +12.5 | +33.8 |
  | o120 | +2.7 | +1.7 |
  | q36 | +8.7 | +9.6 |

Against LLMOPT, full word-problem method (typed menu → own program → repair → peer → think) minus LLMOPT, utility at λ = 0.5 (TYPED, F-11-20 / 11-21):

| method version | q8 | o20 |
|---|---|---|
| W3 | **−5.0 [−7.5, −2.4]** | +4.5 |
| with repair (J) | −2.1 [−4.5, +0.4] | +4.8 |
| with repair, audited labels | **−3.9 [−6.8, −1.1]** | +1.7 [−1.2, +4.7] |
| with retry (ESCT) | +5.5 raw; +2.4 [−0.3, +5.1] audited | ahead (F-11-21 09:46) |

### 1b. OptiBench third (problems 0, 3, …, 603; n = 202), 3 seeds, **fact-matched** (library in every arm)

| policy | o20 | q8 | q14 | q32 | o120 | q35 | n3n | seed |
|---|---|---|---|---|---|---|---|---|
| THINK (no fact) | 66.7% | 55.3% | 44.1% | | | | | |
| THINK+F | 71.6% @ 2.26k | 67.5% | 66.7% | 70.5% @ 5.59k | 75.6% (1.7–3.1k) | 64.0% @ 17.0k | 67.8% @ 6.6k | 69.6% @ 5.93k |
| T→T | 74.9% @ 2.59k | (?) | (?) | 72.8% @ 6.33k | | | | 73.3% @ 7.11k |
| FF+F | 74.1% @ 1.09k (48%) | 63.0% (39%) | 62.4% (33%) | 67.5% @ 1.96k | −1.0 vs THINK+F at 50% | 68.0% @ 5.0k | | 67.2% @ 3.03k |
| SB+F (2k) | 75.9% @ 2.13k | −0.3 vs THINK+F @ 62% | +0.5 @ 68% (exploratory) | 71.7% @ 3.59k | | 70.0% @ 8.3k | 71.6% (72%) | 70.8% @ 4.30k |
| SB→T→T | **76.9% @ 2.26k** | (?) | utility 66.0 @ 4.69k | 72.0% @ 4.06k | | utility 66.0 @ 10.61k | | 72.6% @ 5.13k |
| FF+SB+F | | | | 68.0% @ 1.72k | | 69.5% @ 4.2k | | 68.3% @ 2.94k |
| FF-V+F − THINK+F | | +1.0 (79%) | +0.7 (71%) | | | | | |
| FF-R+F (review gate) − THINK+F | | −1.0 (73%) | −0.7 (70%) | | | +5.1 (67%) | 69.3% (94%) | |
| THINK+F at 2k / 6k budget − THINK+F | | −3.6 @ 36% / −1.7 @ 79% | −2.3 @ 41% / −2.3 @ 83% | | | | | |
| SB at 1k / 4k − THINK+F (HO-SB4) | | −3.1 @ 51% / +1.3 @ 86% | | | | | +3.8 @ 64% / +4.0 @ 77% | |
| SB→T→T with a 4k first think (HO-4K) | | | utility 65.2 @ 6.14k | utility 70.8 @ 5.10k | | utility 64.9 @ 13.69k | | |
| FF+F − T→T (HO-CM supplement) | −0.8 [−3.0, +1.5] | | | | −2.3 [−4.1, −0.7] | | | |
| SBn→T→T (native budget) | | | | | | | | 73.3% @ 5.97k |

The (?) cells are HO-CM's T→T and SB→T→T for q8 / q14. They exist in the 54-cell analysis (`analyze_hop.py --cm`), but only aggregate regrets are recorded (SB→T→T regret 1.74, T→T 3.40, THINK+F 7.64).

**Fresh OptiBench (403 problems, 3 seeds; XPEER part 2).** The default here is SB→T→T.
- q8: PEER − default +0.94 [+0.19, +1.75] utility. Default is right 72.4%.
- q14: PEER − default +0.48 (not shown).
- **Audited labels** (F-11-13 05:2x): q8 default 68.5% → 84.3%; cascade − thinking +3.24 → +4.14. "127 of 202 audited" is recorded there; which set this refers to is unclear **(?)**.

### 1c. MAMO (863 problems: EasyLP 652 + ComplexLP 211). In X7 the THINK arm carries the same fact as the cheap arm.

| policy | o20 | q14 | q8 | q32 | q36 (seed 1 only) |
|---|---|---|---|---|---|
| CHEAP none | 73.2% | 59.7% | 45.5% | | |
| CHEAP card / mined | 76.1% @ 0.5k / 74.4% | 68.0 / 68.4% | 57.5 / 67.7% | | |
| CHEAP library (formx) | 78.0–78.7% (3s) | 73.5–74.4% | 74.0–74.6% | | |
| THINK+F, card | 77.4% @ 2.5k | 65.5% @ 6.5k | 69.2% @ 7.9k | | |
| THINK+F, mined | 76.0% @ 2.7k | 68.8% @ 6.6k | 65.1% @ 7.7k | 63–64% @ 7.0k (fact?) | 70.7–71.8% @ 27–29k |
| FF card | 79.3% @ 0.6k | 71.4% @ 0.9k | 70.2% @ 1.8k | | |
| FF mined | 77.3% @ 0.6k | 70.7% @ 0.8k | 69.5% @ 1.0k (3s: 68.8–71.1%) | 76.7–78.3% @ 0.6k (3s) | 75.0% @ 3.2k |
| FFR mined (3s) | 78.8 / 78.6 / 78.4% @ 1.8–1.9k | 71.7 / 73.5 / 72.4% @ 2.6–2.8k | 71.0 / 72.2 / 73.1% @ 3.1–3.2k | 75.3–76.2% | 75.0% @ 8.6k |
| FFR card (3s) | 78.9 / 79.4 / 79.6% | 71.4 / 71.8 / 72.2% | 72.0 / 70.6 / 70.9% @ 4.5–4.6k | 70.7–71.1% | 73.6% @ 9.1k |
| FFR library (3s) | 79.8–80.5% @ 1.5–1.6k | 76.8–77.5% @ 2.0–2.1k | 77.6–78.0% @ 2.1–2.2k | | |
| FFR library, streamed (formo) | 79.0% @ 1.59k | 76.4% @ 2.06k | 75.9% @ 2.34k | | |
| SB→T→T (XPEER default D) | | 75.2% @ 3.06k | 76.1% @ 3.51k | | |
| PEER (o20 as peer) | | 79.0% @ 1.90k | **79.8% @ 2.11k** (+4.37 utility [+3.34, +5.46]) | | |
| FFR → STORM on disagreement (offline) | 79.5–80.4% @ 3.0–3.1k | 77.3–79.7% @ 2.9–3.2k | 74.9–76.1% @ 2.9–3.1k | | |

Pilot regret (30 labels): o20 1.27, q14 0.82, q8 1.35, q36 1.25.

**Specialists** (same harness unless noted):
- **STORM-4B:** 81.8% @ 8.4k per sample (3 samples; Easy 85.7 / Complex 69.5).
- **ORLM-8B:** 69.5% @ 1.1k greedy (Easy 80.5 / Complex 35.5; sampled 64.2, 65.6).
- **LLMOPT-14B:** EasyLP 87.0%, ComplexLP 40.5% (SIRL-corrected labels).

**Corrected keys.**
- **Xiao-audited subset** (`OR_CLEAN=1`: EasyLP 545, ComplexLP 111): re-graded for q8 only (F-11-13 05:2x).

  | q8 arm | all problems | audited |
  |---|---|---|
  | default | 76.1% | **91.0%** |
  | thinking | 76.9% | 91.6% |
  | PEER | 80.2% | **94.8% @ 2.0k** |

  PEER − default on audited labels: +4.31 [+3.11, +5.63].
- **OptiMind-cleaned Mamo-Complex** (mamoc, 210; CLEAN; corrected environment):

  | arm | accuracy @ tokens |
  |---|---|
  | OptiMind-SFT | **88.6% @ 3.89k** |
  | o120 one program | 81.4% @ 2.89k |
  | SIRL-32B | 72.4% @ 1.16k |
  | o20 one program (medium) | 61.4% @ 3.80k |
  | cheap plurality of 3 o20 programs | 71.9% @ 2.16k |

  o120 − OptiMind = −7.14 [−11.43, −2.62].
- **SIRL-corrected EasyLP** (easyc, 642): OptiMind 93.5% @ 1.93k, o120 92.5% @ 1.99k (seed 1).

### 1d. BWOR (82) and LogiOR (92), 3 seeds. Cells read "BWOR / LogiOR".

| policy | o20 | q14 | q8 | q32 | o120 | q35 | n3n | seed |
|---|---|---|---|---|---|---|---|---|
| CHEAP none | 41.9 / 37.3% | 13.4 / 7.2% | 9.8 / 9.4% | | 61.8% @ 1.08k / 57.2% @ 1.04k | | | |
| CHEAP gain: card / library | +7.7 / +7.3 · +10.1 / +5.8 | +10.6 / +11.0 · +13.0 / +14.9 | +0.0 / +5.7 · +0.7 / +6.2 | | +6.5 / +3.3 · +2.5 / −3.3 | | | |
| THINK (no fact) | 59.3% @ 4.3k / 51.4% @ 4.5k | 30.1% @ 9.9k / 27.9% @ 9.8k | 38.2% @ 11.6k / 34.8% @ 11.4k | | | | | |
| FF (none) − THINK | +1.2 at 53% / −1.1 at 63% | +1.2 at 75% / −2.2 at 88% | **−8.1** at 74% / −2.9 at 91% | | | | | |
| FF library − THINK | +0.8 at 48% / −1.1 at 59% | +4.1 at 55% / **+10.1** at 74% | −4.9 at 65% / −2.2 at 80% | | | | | |
| FFR library − THINK | +3.7 at 112% / +2.5 at 118% | +5.3 at 91% / +8.7 at 102% | +0.8 at 100% / +1.8 at 108% | | | | | |
| FF-V (checker) − THINK | +3.7 at 109% / +4.3 at 107% | +3.3 / +1.8 | −2.0 / +0.4 | | | | | |
| FF-R (checker → repair → think) − THINK | +5.7 at 82% / +6.5 at 90% | +7.3 at 70% / +4.3 at 81% | −7.3 / −5.8 | | | | | |
| THINK+F | 60.2% @ 4.51k / 50.7% @ 4.69k | 52.4 / 42.8% | 46.7 / 44.6% | 53.3% @ 8.57k / 42.8% @ 8.98k | 70.7 / 62.7% | 41.9% @ 19.3k / 38.8% @ 23.8k | 49.2% @ 11.9k / 44.6% @ 12.8k | 53.3% @ 11.19k / 48.6% @ 11.10k |
| T→T | **69.1% @ 5.73k** / 58.0% @ 6.70k | (?) | (?) | 61.8% @ 11.24k / 53.6% @ 13.68k | | | | 63.8% @ 14.65k / 55.1% @ 15.69k |
| FF+F | 58.9% @ 2.10k / 50.0% @ 2.98k | 40.2 / 40.9% | 35.8 / 37.0% | 50.0% @ 4.53k / 44.2% @ 6.28k | +3.7 at 52% / 0.0 at 63% (vs THINK+F) | 41.9% @ 12.7k / 46.4% @ 18.7k | | 51.6% @ 7.82k / 44.6% @ 8.86k |
| SB+F (2k) | 65.4% @ 3.39k / 58.3% @ 4.26k | +1.2 @ 83% / +1.1 @ 90% (exploratory) | +2.4 @ 86% / −4.0 @ 92% | 60.2% @ 6.43k / 50.0% @ 7.72k | | 50.0% @ 15.2k / 48.9% @ 19.5k | 54.5% (79%) / 47.8% (92%) | 57.3% @ 9.85k / 53.3% @ 9.61k |
| SB→T→T | 67.1% @ 3.93k / **61.2% @ 5.54k** | utility 51.3 @ 10.33k / 44.3 @ 12.21k | (?) | **64.2% @ 7.83k / 56.2% @ 11.21k** | | utility 43.4 / 37.2 | | **64.2% @ 12.64k / 55.8% @ 13.24k** |
| FF+SB+F | | | | 52.8% @ 4.09k / 46.7% @ 6.12k | | 45.1% @ 12.0k / 51.8% @ 17.2k | | 52.0% @ 8.07k / 50.0% @ 8.99k |
| gates vs THINK+F: FF-V+F / FF-R+F | | −1.6 (101%) / +0.4 (103%) · — / +2.9 (99%) | −1.2 (108%) / +0.4 (102%) · 0.0 (111%) / −1.1 (103%) | | | FF-R+F +3.3 (96%) / +4.3 (96%) | gate 49.2 / 46.7% | |
| FF+F − T→T | **−10.2** / **−8.0** at 37–44% | | | −11.8 / −9.4 | −0.8 / −4.7 at 47–51% | | | −12.2 / −10.5 |
| o120 one program, medium, corrected env (2 seeds) | | | | | 70.7% @ 3.24k / 62.5% @ 2.98k | | | |

Further cells:
- **q35 LogiOR, 64k think (HO-CAP):** THINK+F 47.8% @ 29.5k; T64→T64 60.9% @ 45.7k; SB+F 51.8% @ 23.9k.
- **n3n SB budget sweep, BWOR / LogiOR, vs THINK+F:** 1k +4.1 / +2.2; 4k +10.2 / +4.0.
- **q8 SB budget sweep:** 1k −0.8 / −6.2; 4k +2.4 / +0.7.
- **Specialists:**

  | specialist | BWOR | LogiOR |
  |---|---|---|
  | LLMOPT-14B (3 seeds) | 24.4% | 20.3% |
  | OptiMind-SFT (seed 1) | 69.5% @ 2.78k | 66.3% @ 2.87k |
  | SIRL-32B | 43.9% | 43.5% |

- **Full method − LLMOPT (utility):** q8 +9.4 / +16.9; o20 +35.5 / +33.3.

### 1e. OptMATH-Bench (100; "unseen OptMATH" = 93), 3 seeds unless noted

| policy | o20 | q14 | q8 | q32 | q35 | n3n | seed |
|---|---|---|---|---|---|---|---|
| CHEAP none / mined / library | 32.0% @ 1.09k (s1) / 26.0% @ 1.1k / 24.7% | — / 8.7% @ 1.3k / 10.0% | — / 8.7% @ 1.6k / 14.3% | | | | |
| CHEAP, solver choice (free) | 25.3% @ 1.0k | | | | | | |
| THINK (thinkfree, solver choice) | 36.6% @ 4.4k | | | | | | |
| THINK+F (mined: thinks) | 32.7% @ 5.4k | 26.3% @ 10.5k | 26.3% @ 11.7k | | | | |
| THINK+F (library: formxt) | none stored | 23.0% @ 9.9k | 23.3% @ 10.9k | 27.7% @ 9.84k | 29.0% @ 22.6k (64k: 31.7% @ 24.4k) | 29.7% @ 19.1k | 28.0% @ 10.74k |
| FF mined | **38.3% @ 3.7k** | 26.3% @ 8.7k | 28.0% @ 10.3k | | | | |
| FF solver choice | 39.3% @ 3.1k | | | | | | |
| FF library | 36.7% @ 3.9k | 24.0% @ 7.2k | 28.7% @ 7.6k | 32.0% @ 6.79k | 31.7% @ 13.7k | | 30.7% @ 7.08k |
| FFR mined / solver choice | 34.7% @ 6.7k / 37.3% @ 5.5k | 27.0% @ 12.2k | 28.0% @ 14.1k | | | | |
| SB+F (2k) | | +2.3 vs THINK+F (85%) | +3.3 (90%) | 32.0% @ 8.09k | 34.0% @ 19.3k (vs 64k think: +4.3) | 36.0% (73%) | 33.0% @ 9.84k |
| T→T | | | | 31.7% @ 13.50k | T64→T64 40.7% @ 34.3k | | 32.3% @ 14.98k |
| SB→T→T | | utility 22.0 @ 11.95k | | 33.3% @ 10.99k | utility 24.4 | | **36.0% @ 13.43k** |
| FF+SB+F | | +0.3 at 77% (exploratory) | +6.7 at 77% (exploratory) | **33.7% @ 7.08k** | 36.3% @ 13.6k | | 31.3% @ 8.31k |
| FF-V (checker) − FF | −2.3 | −1.4 | −1.4 | | | | |
| FF-R0 (repair) − THINK | +6.3 (FF +3.0) | +8.7 (FF +4.7) | +3.0 (FF +2.0) | | | | |
| FF-R+F (review) − THINK+F (thinks) | | +1.0 (107%) | +2.7 (109%) | | | gate 30.3% | |
| SC-3 cheap / SC-3 THINK / FF with SC-3 fallback | 34.0% @ 3.2k / 35.0% @ 16.2k / 36.3% @ 8.9k | | | | | | |
| FF, STORM on failure (offline) | 43.3% @ 7.0k | | | | | | |

Specialists and others:
- **STORM-4B:** 40.3% @ 14.1k (3 samples; its own grader 47.0%).
- **LLMOPT-14B:** 18.7%; unseen OptMATH 15.4%.
- **OptiMind-SFT:** 43.0% @ 3.06k (seed 1).
- **SIRL-32B:** 34.0% @ 2.37k.
- **o120 one program:** 47.5% @ 2.35k (2 seeds).
- **Full method − LLMOPT (utility):** q8 +5.7 (seed-1 own program; not shown); o20 +24.7.
- **Policy choice over 15 HO cells:** always FF costs ≤ 1.1 utility in any cell.
- **Label problem:** OptMATH is partly broken; OptiMind's authors report errors in 41% of its test problems.

**Corrected keys: OptiMind-cleaned OptMATH** (optc, 128; CLEAN; corrected environment):

| arm | accuracy @ tokens |
|---|---|
| OptiMind | 86.7% @ 3.56k |
| o120 one program | 86.3% @ 2.55k |
| SIRL-32B | 61.7% @ 1.71k |
| o20 one program | 66.4% @ 4.63k |
| cheap plurality | 72.7% @ 3.48k |

**Fresh OptMATH-Train (300 × 3; PREREG_FRESH, F-11-22):**

| arm | q8 | o20 |
|---|---|---|
| final method | 76.7% @ 6.9k | 82.6% @ 3.7k |
| THINK | 57.8% | 77.4% |
| LLMOPT-14B | 51.2% @ 5.1k | 51.2% @ 5.1k |

### 1f. NL4OPT + IndustryOR (X6 pool 345 × 3 seeds; X3)

| policy | q32 | q8 | q36 (80k cap) | o20 | q14 |
|---|---|---|---|---|---|
| CHEAP none | 65.4% @ 0.38k | 34.3% @ 0.53k | 68.6% @ 0.9k | NL4OPT 76.1 / IndOR 46.3% (529 tok) (?) | |
| CHEAP card | 66.2% @ 0.35k | 51.7% @ 0.45k | 74.6% @ 0.8k | 70.1% (FORM2) | 66.0% |
| CHEAP mined / library | 66.0% (mipv) | 51.0% (mipv), 52.1% (mips), 66.2% (formx) | | 69.9% (formx) | 67.8% (formx) |
| THINK (no fact) | 52.0% @ 6.2k | 67.7% @ 7.5k | 59.6% @ 22.0k | | |
| THINK+F card | 72.0% @ 5.5k | 72.2% @ 7.2k | 79.1% @ 22.6k | | |
| FF card | **72.4% @ 1.3k** | 68.3% @ 2.45k | 78.2% @ 3.0k | | |
| FF mined (similar) | 70.8% @ 1.0k | 60.0% @ 2.4k | | | |
| FFR card | 75.2% @ 3.0k | 72.9% @ 5.4k | | 75.6% @ 2.07k (73.6–76.8%) | 76.0% @ 3.20k (74.5–76.5%) |
| FFR mined / library | 75.8% @ 3.0k | 65.7% @ 4.9k / 71.5% @ 3.50k | | 75.1% @ 1.97k | 74.9% @ 2.72k |

- **Fact gain on the cheap program by size** (SIZE): q32 +0.8, q14 +7.9, q8 +17.4, Qwen3-4B +31.3, Qwen3-1.7B +44.4.
- **Specialists:**

  | specialist | result |
  |---|---|
  | STORM-4B | 73.6% @ 7.9k |
  | ORLM-8B (greedy) | NL4OPT 78.8 / IndustryOR 27.0% |
  | LLMOPT-14B | 66.5% |

- **Full method − LLMOPT (utility):** q8 +5.1, o20 +9.1.
- **Corrected keys** (CLEAN / CLEAN-X):
  - cleaned IndustryOR (indc, 99): OptiMind 70.7% @ 2.47k; o120 **75.3%** @ 2.78k; SIRL 59.6%; o20 one program 62.6%; cheap plurality 60.6%.
  - nl4c (245): OptiMind 87.8% @ 1.63k; o120 88.2% @ 1.51k.
  - Xiao-audited NL4OPT / IndustryOR (42 of 100 kept): "not yet applied" as of F-11-13.

### 1g. Held-out geometry (HOG: overlap / convex / tri / clip; 96 items × 3 seeds)

| policy | o20 | q14 | q8 | q35 | n3n |
|---|---|---|---|---|---|
| CHEAP, 8-helper toolbox (BASE) | 81.2% @ 1.13k | 48.6% @ 0.96k | 42.4% @ 1.30k | | |
| CHEAP with fact (FACT) | 95.5% @ 0.68k | 80.6% @ 0.62k | 45.8% @ 0.56k | | |
| THINK (toolbox, no hint) | 93.1% @ 1.69k | 76.7% @ 8.58k | **74.0% @ 9.82k** | | |
| FF | **99.0% @ 0.82k** | 84.4% @ 2.92k | 59.7% @ 4.55k | | |
| THINK+F (thinkfact) | THINK +3.5 | 87.8% @ 6.8k | 78.1% @ 7.8k | 92.0% @ 18.1k | 93.1% @ 1.7k |
| FF+F − THINK+F | +3.1 [+1.0, +5.6] at 59% | 90.3% @ 2.6k (+2.4) | **−16.7** at 53% | 91.7% @ 5.4k (−0.3) | 93.1% @ 1.1k |
| SB+F (2k) | | 91.3% @ 6.4k (+3.5) | −0.3 (98%) | 94.8% @ 8.9k | **97.2% @ 2.3k** |
| FF+SB+F | | 92.4% @ 2.5k | | 92.7% @ 4.1k | 94.1% @ 1.4k |
| FF-R+F (review) − THINK+F | | +3.5 (84%) | −6.6 (98%) | | |

- **T→T / SB→T→T on geometry:** they enter HO-CM's 54 cells, but only aggregates are recorded **(?)**.
- **Budget-cap worst case (HO-B):** FF − THINK for o20 stays +5.9.

### 1h. Development suites (U1: generated geometry 108 + optimization 100). These are the only Snell-style DIFFICULTY cells.

| policy | q8 geo / opt | q32 geo / opt | q36 geo / opt |
|---|---|---|---|
| uniform (think when the check fails) | 88.0% @ 3.0k / 35.0% @ 8.1k | 87.0% @ 2.5k / 70.0% @ 4.5k | 98.1% @ 1.5k / 81.0% @ 6.2k |
| DIFFICULTY | 94.4% @ 5.7k / 27.0% @ 4.8k | 88.0% @ 4.8k / 60.0% @ 2.3k | 97.2% @ 3.4k / 72.0% @ 3.4k |
| SNELL-BINNED | 88.9% @ 8.7k / 29.0% @ 7.5k | 87.0% @ 6.6k / 69.0% @ 2.1k | 98.1% @ 3.5k / 97.0% @ 2.8k |
| ALWAYS-FACT (cheap) | 80.6% @ 0.3k / 41.0% @ 0.5k | 83.3% @ 0.3k / 74.0% @ 0.5k | 98.1% @ 0.5k / 97.0% @ 0.6k |
| MECHANISM | 95.4% @ 5.7k / 36.0% @ 4.9k | 94.4% @ 4.9k / 72.0% @ 2.4k | 99.1% @ 3.4k / 95.0% @ 3.6k |

- **q8, 3 seeds, pooled over 208 items:**

  | policy | seed 1 / 2 / 3 |
  |---|---|
  | FACT-FIRST-THEN-THINK (hand fact) | 73.6 / 72.6 / 72.1% @ 4.4–4.6k |
  | RETRIEVED-FIRST (BM25) | 72.1 / 68.3 / 68.8% |
  | DIFFICULTY | 62.0 / 60.6 / 62.0% |

- **Pooled over 3 models (624 items):** FACT-FIRST 86.5–87.3% @ 2.4–2.6k; MECHANISM 82.2–83.5%; SNELL-BINNED 78.7–82.5%; uniform 76.6–77.1%; DIFFICULTY 73.9–75.5%.
- **DRoC-style retrieval (B4)** was measured only on the synthetic OR-Tools routing suite (Qwen3-32B, Llama-70B). It is +.12 / +.15 over BM25 and −.12 / −.40 below the exact snippet, and fails on VRPTW. No DRoC cell exists on any target benchmark.
- **FrugalGPT-style cascade (N3)** exists only on contest geometry (below). MoT exists only on grids and math (below).

### 1i. Contest geometry (311 Codeforces problems; hidden tests). No fact, except H4's helper toolbox.

| policy | q32 | o20 | o120 | q14 (HO-CC, 3s) | n3n (HO-CC, 3s) | q36 |
|---|---|---|---|---|---|---|
| CHEAP | 12.1% @ 0.7k | low 37.7% @ 1.5k | low 46.1% @ 3.2k | | | 42.6% @ 3.4k |
| CHEAP + helpers (H4) | 13.7% | 33.4% | | | | |
| CHEAP + repair | 18.0% @ 1.5k | 44.8% @ 2.3k | | | | |
| SC-3 + example check | 21.2% @ 2.1k | 47.9% @ 4.5k | medium ×3 + MBR-exec 62.4% @ 20.3k | | | 54.0% @ 10.3k |
| cascade (FrugalGPT-style, N3) | 23.7% @ 3.2k | 49.8% @ 7.6k | | | | |
| THINK | 29.9% @ 13.7k | medium 47.1% @ 8.7k | medium 56.8% @ 6.8k | 40.8% @ 16.6k (32k) | 34.9% @ 26.9k (32k); 55.4% (64k) | |
| T→T | | | | 45.3% @ 24.6k | 41.4% @ 44.9k; 58.5% @ 40.3k (64k) | |
| SB→T→T | | | | 43.8% (94%) | 40.8% (82%); 55.4% @ 33.7k (64k: −3.1) | |
| FF+T − T→T (cheap first) | | | | −7.8 | −5.5; −6.0 (64k) | |

- Source rows: H2c (F-10-14 10:41), H4, H7, HO-CC, HO-CAP.
- Seed counts for H2c: 3 samples per problem **(?)**.

### 1j. MATH-500 / AIME 24+25 (560 × 3 seeds; X1, X1-SIZE, ADAPT). No fact. OURS here = "text == program, else think".

| policy | o20 | q8 | q14 | q32 | Qwen3-4B | R1-Distill-7B |
|---|---|---|---|---|---|---|
| CHEAP text (MATH / AIME) | 91.0 / 46.1% (757 tok) | 84.3 / 23.9% @ 1.1k | 85.9 / 26.1% | 86.1 / 19.4% | | 80.5% @ 0.65k / 17.2% |
| CHEAP program | 73.4 / 39.4% | 65.5 / 21.7% @ 0.27k | 66.4 / 18.9% | 68.5 / 24.4% | | |
| THINK | medium 95.4 / 68.9% (2.2k) | 97.0 / 68.3% @ 6.6k | 97.3 / 73.3% @ 5.9k | 97.4 / 77.2% @ 5.4k | 96.6 / 66.7% | 92.9% @ 3.59k / 42.2% @ 10.7k |
| gate (text == program → think), MATH | 95.7% @ 1.9k (AIME 69.4% @ 8.9k) | 96.7% @ 4.3k | 97.1% @ 3.7k | 97.2% @ 3.4k | 95.7% (81% of tokens) | 93.0% @ 3.92k / 41.1% @ 14.0k |
| gate text == text (next seed) | 95.5% @ 1.9k / 69.4% @ 9.3k | | | | | |
| AdaptThink-7B | | | | | | 91.7% @ 1.88k / 47.8% @ 8.4k |
| AdaptThink + our check | | | | | | 93.9% @ 3.35k / 46.7% @ 8.7k |

- **MoT cascade:** "cheaper on MATH-500, dearer than thinking on AIME" (RELATED_WORK). The numbers were not found in the files read **(?)**.

### 1k. Pooled, cross-task records (no per-cell numbers)

- **MODEL** (63 development cells): FF is the best default, regret 1.4; always-think 8.4; a 30-label pilot 0.6.
- **HO policy choice** (15 held-out cells): FF ≤ 1.1 regret everywhere.
- **HO-CM** (54 cells, λ = 0.5): regret of each policy if always used:

  | policy | regret |
  |---|---|
  | SB→T→T | 1.74 |
  | SB+F | 3.00 |
  | T→T | 3.40 |
  | FF+SB+F | 7.28 |
  | THINK+F | 7.64 |
  | FF-R0 | 9.15 |

  The pilot's regret is 1.35.
- **PX2** (PROJECT §2): the no-label default is 1.7 below each cell's best over 54 cells; the 30-label pilot does not beat it.
- **Held-out pool** (NL4OPT + IndustryOR, OptMATH, OptiBench, BWOR, LogiOR; final method with ESCT / ADJ; F-11-22 12:4x):

  | | q8 | o20 |
  |---|---|---|
  | final method | 71.3% @ 6.7k (audited 76.9%) | 73.2% @ 3.8k (audited 79.3%) |
  | thinking | 60.6% | 67.6% |
  | full − thinking, pool-free (utility) | +3.6 | +0.8 |

---

## 2. Coverage status

**Measured: matched fact, same reader, 3 seeds, accuracy and tokens.**
- OptiBench third, BWOR, LogiOR × {o20, q32, seed} for THINK+F / T→T / FF+F / SB+F / SB→T→T (and FF+SB+F where listed).
- The same three sets × {q8, q14} for THINK+F / FF+F / SB+F (and gates). For q8 / q14, T→T and SB→T→T are absolute only as utilities, or only inside HO-CM's aggregate.
- q35 and n3n on THINK+F / SB+F (q35 also FF+F and FF+SB+F).
- OptMATH × {q32, seed, q35} for the full ladder; × {q8, q14} for THINK+F and SB+F.
- Held-out geometry × {q14, q8} fact-matched (q35, n3n partly).
- MAMO × {o20, q14, q8} for CHEAP / FF / FFR / THINK+F (mined or card).
- NL4OPT + IndustryOR × {q32, q8, q36} with the card.

**Partially measured** (with the reason):
- **ALWAYS-THINK without the fact only:** OptiBench full 605 (OB); BWOR / LogiOR "THINK" (HO2); HOG "THINK". Fact-matched versions exist only on the third, or on HO-TF2.
- **MAMO:** the THINK arm carries the mined or card fact, not the library, while the best FFR uses the library. There is no library-matched THINK+F on MAMO, except through XPEER's D (SB→T→T) for q8 / q14.
- **Corrected keys:** only q8 was re-graded on the Xiao-audited OptiBench and MAMO subsets (two verdicts). OptiMind-cleaned sets (optc / indc / mamoc) and easyc / nl4c hold only single-program arms: o120 one program (1–2 seeds), OptiMind (seed 1), SIRL, o20 one program, plurality. No OURS ladder and no ALWAYS-THINK+F there.
- **Seeds below 3:**
  - OptiMind-SFT and SIRL: 1 seed everywhere.
  - o120 one program: 1–2 seeds.
  - q36 MAMO: 1 seed.
  - o20 OptMATH mip: seed 1.
  - o20 MAMO hand / automatic cheap arms: seeds 1–2 in the first table.
  - LLMOPT: 3 seeds.
- **Grader differences:** STORM is graded with ours, but also has its own 5%-tolerance grader (different numbers recorded). Mamo-Complex uses SIRL-corrected labels for LLMOPT / TYPED and OptiMind-cleaned labels for CLEAN. The corrected CP-SAT environment (ENV32) changes only o120 rows (+0 to +9 points); earlier o120 rows were taken without it.
- **Fact pool:** formx draws on a 3- or 5-model pool whose tokens are uncounted. Pool-free versions exist only for q8 / o20 in TYPED / FRESH.
- **o20 OptMATH:** no library THINK+F and no 2k SB (OSB: "OptMATH has no stored medium think for gpt-oss").
- **o120:** THINK+F and FF+F only (OptiBench third, BWOR, LogiOR); no SB and no OptMATH ladder.
- **HO-CM per-cell T→T / SB→T→T for q8 / q14 / q35 / n3n:** computed but not tabulated in the records.

**Missing** (no cell found):
- **DIFFICULTY / Snell allocation** on every held-out benchmark (only U1 dev).
- **MoT / FrugalGPT-style cascades** on word problems and geometry. The closest are XPEER's peer cascade and STORM-on-failure.
- **DRoC retrieval** on every target set.
- **AdaptThink / trained budget** on any OR or geometry set. The trained budget exists only as Seed-OSS SBn on four sets; AdaptThink only on MATH-500 / AIME.
- **Budget forcing as an always-on policy:** only q8 / q14 THINK+Fb at 2k / 6k (HO-TB).
- **OptiMind-SFT** with 3 seeds; on MAMO-Easy (Xiao) or audited OptiBench; and as an escalation target.
- **STORM** on BWOR / LogiOR and on the cleaned sets.
- **ORLM** on held-out sets, except optnew / OptMATH (7.5% / 7.0%; CLEAN corrections).
- **Qwen3.6** on held-out OR sets (cheap gains only) and on held-out geometry.
- **SC-k with the fact** on BWOR / LogiOR / geometry (SC-3 exists only on OptiBench and OptMATH, and only without the fact on the thinking side).
- Any cell on MAMO for q32 with the library, q35, n3n or seed.

---

## 3. Recommended fixed grid

**Models (3).**
- **q8:** the leaky hybrid model, and the one with the most baselines (XPEER, LLMOPT, FRESH).
- **o20:** a second family, and OptiMind's base model, which gives a same-base specialist comparison.
- **q32-AWQ:** size; the HO-32 ladder is complete on four sets.

q14 is the alternative to q32: it has more cells but adds no new axis.

**Tasks (5), all with corrected keys:**

| task | n | stored rows | new generations needed? |
|---|---|---|---|
| OptiBench, Xiao-audited | 403 | re-grade only; the third's audited part is ~127 problems **(?)** | none for the third |
| MAMO, Xiao-audited | EasyLP 545 + ComplexLP 111 | re-grade only | none |
| BWOR | 82 | used as is | none |
| LogiOR | 92 | used as is | none |
| OptMATH, OptiMind-cleaned (optc) | 128 | new problem texts | yes |

- BWOR and LogiOR have no published audit. Report them with their HO raw labels and say so.
- The OptMATH original is called partly broken in PROJECT §2, which is why the cleaned version is used.
- Held-out geometry can be a 6th task at zero cost for q8 (complete); o20 lacks SB.

**Policies (7), all with the same library fact (formx) and the same reader. State the pool's tokens as excluded, or add them.**
1. CHEAP (formx)
2. ALWAYS-THINK+F (formxt)
3. T→T (check-matched think)
4. OURS v1: FF+F
5. OURS default: SB→T→T (o20: medium effort cut at 2k)
6. SC-3 of THINK+F (offline from 3 seeds; no new generations)
7. Trained specialist: OptiMind-SFT for all three models' rows (one column), plus LLMOPT-14B where stored

Optional 8th: DIFF (Snell-style; think on items where 2 cheap seeds disagree). It is offline from stored formx seeds, so it needs zero generations wherever CHEAP has 2+ seeds.

**Missing cells to generate.** Generations = problems × seeds. Re-grades and offline policies are 0.

| model | task | missing | generations |
|---|---|---|---|
| q8 | OptiBench audited | none to generate if the third's audited subset is accepted. For all 403: formx, formxt and SB2k on the 403 − ~127 not in the third. | 0, or ≈ 3 × 276 × 3 ≈ 2,500 **(?)** |
| q8 | MAMO audited | formxt (THINK+F with the library) | 656 × 3 ≈ 1,970 |
| q8 | MAMO audited | SB2k: only if XPEER's D used formx **(?)**. Check before running. | 0 or 1,970 |
| q8 | BWOR, LogiOR | none (HO-TF, SB, CM): tabulate T→T and SB→T→T | 0 |
| q8 | optc | formx, formxt, SB2k | 128 × 3 × 3 = 1,152 |
| o20 | OptiBench audited / BWOR / LogiOR | none on the third (OSB); full 403 as above | 0 / ≈ 2,500 |
| o20 | MAMO audited | formxt, SB2k (medium cut) | 2 × 1,970 = 3,940 |
| o20 | optc | formx, formxt, SB2k | 1,152 |
| q32 | OptiBench / BWOR / LogiOR | none (HO-32) | 0 |
| q32 | MAMO audited | formx (needs a pool), formxt, SB2k | 3 × 1,970 = 5,910 |
| q32 | optc | formx, formxt, SB2k | 1,152 |
| specialist | all 5 tasks | OptiMind seeds 2–3; seed 1 is missing on MAMO-Easy audited | (403 + 656 + 82 + 92 + 128) × 2 ≈ 2,720, plus 545 for Easy seed 1 |
| specialist | optc | LLMOPT-14B (stored on the original OptMATH only) | 384 |

**Total new generations:** about 18–23k, depending on the two **(?)** items (q8 MAMO SB, the full audited OptiBench).
- Think arms cost 2–15k output tokens each. Cheap arms cost about 0.5–1k.
- The largest blocks are the MAMO library-matched thinks, and q32 / MAMO (which also needs a formx pool).

**Fairness fixes that need no generation:**
- Re-grade every stored row with `OR_CLEAN=1`.
- Apply ENV32 to every o120 / CP-SAT row.
- Use THINK+F, never THINK, as ALWAYS-THINK.
- Report T→T beside every OURS row.
- Report the formx pool's tokens, or add a pool-free (`--nopool`) row for q8 / o20, which already exists in TYPED / FRESH for the held-out sets.
