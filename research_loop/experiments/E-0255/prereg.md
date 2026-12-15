# E-0255 · Why tool-loop OR specialists are wrong (STORM-4B, PEARL-4B), per task (descriptive, CPU; D-076)

- Id: E-0255
- Type: descriptive (no decision rule, no predictions block)
- Gap: STORM's wrong answers are almost all "runs, wrong value" (E-0235: E 91-154 rows per task, D <= 28); PEARL's are mostly
  visible (E-0240: status C 50-111, contract D 29-108, API A up to 36). Neither has been read beyond the category.
- Units: problem x seed rows: STORM E-0235 (stored: progs list with status + last 300 chars per tool output, final boxed
  answer, last 600 chars) and E-0253's instrumented FULL traces where they exist (full texts, per-call tokens); PEARL E-0240.
  Tasks OptiBench 202, MAMO 656, BWOR 82, LogiOR 92, optc 128. No pooled numbers.
- Measures per model x task (wrong rows; right rows as contrast):
  (1) categories (E-0231 / E-0238 classifier) and E sub-labels (sense, integrality, scale, "No Best Solution" printed although
      an optimum exists, other = formulation);
  (2) loop trajectory: number of tool turns; did ANY tool output during the loop print the gold value (answer found then
      lost) vs never; did the final answer differ from the first printed number; last tool status (optimal / infeasible /
      error); finish reason (length cut);
  (3) self-check behaviour (instrumented traces only): turns spent re-running the same model vs changing it; tokens after
      the first printed number on wrong vs right rows;
  (4) cross-seed: problems wrong on all 3 seeds vs some (systematic vs sampling errors);
  (5) reading: 20 wrong rows per task for STORM and 20 for PEARL (Random(0)), one-line quote of the error each.
- Outputs: results/fail.md (tables), results/read.md, report.md one page with a proposal section written by the executor
  ONLY as facts that a method could target (shares and counts), no recommendation.
- Budget: CPU only; executor Sonnet / medium, $8.
