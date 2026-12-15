# Report E-0265
status: infeasible

## Calls
- 2026-12-14 probe p1 (replay feasibility): wrote code/p1_probe.py, code/p1_report.py; results/probes/{p1.md,p1_cells.json,p1_split.json,p1_manifest_files.json}. No file outside experiments/E-0265 changed. Result: 0 of 20 cells eligible (see results/probes/p1.md).

## Cleanup
No temp files created; all outputs kept for audit.

## Close (PI, 12-14)
Probe p1 (results/probes/p1.md): no cell qualifies before review 1, so per the prereg's decision table evaluation scoring stops and the probe findings are the result. Projected MDE < 3.0 pt only in goss MAMO (2.32), whose NBS ceiling is 1.59 pt (WIN unreachable); every other usable cell MDE 3.5-10.0 pt; Nemo MAMO / LogiOR lack FACT rows; Nemo OptiBench / BWOR / optc degenerate (0 SD). Development-ID descriptive gains vs the no-signal frontier (not a test, n 16-131): q4b -6.2..+1.3 (MAMO -2.0, frontier = FB-1>T); q8b -9.3..+4.0 (MAMO +1.8); goss +2.2..+6.6 (MAMO +2.8, OptiBench +3.3, BWOR +6.2, LogiOR +6.6). No review, no lock, no evaluation grades opened.
## Breakdown and outputs
See results/probes/p1.md (coverage, dev gains, eval ceilings per model x task).
## Against published work
Not reached (no evaluation).
## Cleanup
No temp files; probe code in code/p1_probe.py, p1_report.py kept (cited).
