# Results — E-0015

Source: `docs/prereg/PREREG_DIFF.md` lines [2703, 2713]

### LOSSY-HINT — result (written 2026-12-01 19:24 UTC; registered scorer, complete 107 / 107 in all four arms)
| arm (107 Euler, seed 81) | correct | no answer | final satisfies the constraint | final = H | tokens | U |
|---|---|---|---|---|---|---|
| NONE | 60.7% | 14 | — | — | 9.06k | 56.22 |
| BASE (raw H) | 71.0% | 5 | — | — | 8.18k | 66.94 |
| LOSSY (digits, H mod 9) | 66.4% | 16 | 76 | 68 | 9.80k | 61.45 |
| LCTRL (another problem's digits / mod 9) | 65.4% | 16 | **9** | 69 | 10.60k | 60.12 |
LOSSY − LCTRL **+0.93 [−7.48, +10.28]** → **REGISTERED: NOT SHOWN**; LOSSY − NONE +5.61 [−1.87, +14.02]; LOSSY − BASE −4.67 [−14.02, +4.67], utility −5.49 [−14.67, +3.84]. Base wrong (30): NONE 16.7%, BASE 23.3%, LOSSY 20.0%, LCTRL 13.3%.
**Reading (against the κ / γ model).** (i) γ ≈ 0: under a FALSE constraint (LCTRL) the final satisfies it only 9 / 107 times — the model does not bend its answer to a stated constraint that conflicts with its computation (it reaches the same answer as with the true constraint: = H 69 vs 68). (ii) κ is not separable from zero: the true constraint adds +0.9 points over the false one. (iii) What BASE has that the lossy channel lacks is the **fallback**: non-submissions return to the no-hint level (16 vs 5 under BASE) once H cannot be copied. Together with HINT-DIST and ADOPT-FIT: on Euler, the earlier answer's value helps a re-solve almost entirely by being *copyable* — as the answer of last resort where the session fails, and as a stop on agreement — not by informing the computation. Both arms with a hint sentence sit ≈ +5 over NONE (n.s.) with the same seeds, a prompt-text effect we cannot separate here.

### P-PHP — result (written 2026-12-01 19:29 UTC; registered scorer, complete 170 / 170 after resume)
PHP 57.65% @ 25.21k (U 45.04); **P-PHP 59.41% @ 26.81k (U 46.01)**; P-PHP − PHP accuracy **+1.76 [0.00, +4.12]**, utility **+0.96 [−0.71, +3.08]** → **REGISTERED: NOT SHOWN** (utility lower bound < 0). **The model's prediction replicates out of sample:** round-1 agreements whose value was computed were right 91.6% (76 / 83; fitted 81.4%), uncomputed ones 26.9% (7 / 26; fitted 24.4%). Triggered 26 (15%, below the 32% assumed in the ΔU estimate); the independent attempt was submitted-and-computed on 11 and right on 9 → flips +3 / −0. Reading: the provenance likelihood ratio is real and stable; the policy's gain is limited by the trigger rate and by how often a fresh attempt recovers (9 / 26), so the utility effect (+0.96) is below what one seed can resolve.
