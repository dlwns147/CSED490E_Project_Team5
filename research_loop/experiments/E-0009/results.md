# Results — E-0009

Source: `docs/prereg/PREREG_DIFF.md` lines [2600, 2617]

### SWI — result (written 2026-12-01 13:34 UTC; registered scorer, MCOP_ARM=SWI)
| group | arm | accuracy | mean tokens | calls | U |
|---|---|---|---|---|---|
| HARD (38) | OWN (stored, seed 21) | 7.9% | 9.46k | 20.2 | 3.17 |
| HARD | SWI | **15.8%** | 9.11k | 19.8 | **11.23** |
| CONTROL (29) | OWN | 89.7% | 3.57k | 9.3 | 87.87 |
| CONTROL | SWI | **100.0%** | 3.83k | 10.3 | **98.09** |
| HARD without the 3 defect families (29) | OWN / SWI | 6.9% / 17.2% | 10.71k / 9.56k | | 1.54 / 12.46 |
HARD SWI − OWN: net **+3**, accuracy +7.89 [−5.56, +21.05], utility +8.07 [−5.51, +21.75]; CONTROL net +3, +10.34 [0.00, +20.69], U +10.22 [−0.07, +20.43]; sensitivity without defect families net +3, +10.34 [−7.41, +25.93]. **REGISTERED: NOT SHOWN** (HARD net +3 < +4; intervals include 0). Clues: all 10 flipped instances have stored 12-seed OWN-EF rates 0.17–0.92 (none of the 0-rate instances flipped), so the flips are within single-seed sampling variation; 3 of the 5 HARD wins show a small-instance search cue (keyword proxy), 2 do not; SWI used fewer tokens on most HARD wins (e.g. tot-2018-1 g4 7.4k vs 13.2k). **Reading:** the first positive direction this window, on both panels and at no extra tokens, but one seed cannot separate it from sampling noise. **Next (registered below): a prospective replication on two fresh seeds.**

### SWI-R — result (written 2026-12-01 14:27 UTC; registered score_pool; the re-run of the crashed session completed normally)
| group | seed | OWN acc / tokens / U | SWI acc / tokens / U |
|---|---|---|---|
| HARD (38) | 22 | 13.2% / 10.21k / 8.05 | 13.2% / 10.09k / 8.11 |
| HARD | 23 | 5.3% / 9.83k / 0.35 | 13.2% / 9.94k / 8.19 |
| HARD | pooled | 9.2% / 10.02k / 4.20 | 13.2% / 10.01k / 8.15 |
| CONTROL (29) | pooled | 98.3% / 4.23k / 96.16 | 91.4% / 4.22k / 89.27 (3 sessions ended without submitting) |
HARD pooled SWI − OWN: net **+3**, accuracy +3.95 [−4.17, +11.84], utility +3.95 [−4.86, +12.02]; CONTROL net **−4**, accuracy −6.90 [−15.00, 0.00], **utility −6.89 [−14.53, −0.02]**. **REGISTERED: NOT SHOWN** (HARD +3 < +6; CONTROL −4 < −2). Clues: all HARD flips are on instances with stored 12-seed rates 0.08–0.42 and go both ways (7 SWI, 4 OWN); the "small"-instance keyword appears about as often in OWN sessions as in SWI ones on HARD (30 vs 28), so the instruction barely changes what the sessions do on the hard families, while on easy families it costs submissions. **Reading:** seed 21's +3 / +3 does not replicate; small-witness induction as a prompt instruction is not a method. The every-size-failing MathConstruct families remain unsolved by every interface tried (OWN, OPER, SWI; 9–16% around the 14% base rate). gpu-server: GPUs 6–7 empty, no sandboxes left.
