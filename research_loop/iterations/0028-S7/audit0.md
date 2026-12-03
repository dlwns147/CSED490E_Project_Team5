E-0050 (the stored MathConstruct matching-metadata inventory) still fails audit: the resubmission preserves the implementation defects that prevent trusting its metadata-feasibility conclusion. [OBS:experiment/exec_stdout.md:1] The recorded fixture passed, but it does not test the required distinction between explicit and derived truncation. [OBS:~/SJ/POSTECH/nlp/poc/e0050_mcmeta.py:137] The result remains an unresolved inventory, not established infeasibility or a falsification of a scientific hypothesis. [INFER]

Source paths below are relative to `~/SJ/POSTECH/nlp/`.

**Verified checks.** The preregistration matches its lock, and the inspected implementation hash matches the manifest. Both official jobs have matching records and recoverable logs in the original experiment directory; the fixture log reports success, and the inventory log agrees with `report.json`. [OBS:experiment/prereg.lock] [OBS:experiment/results/manifest.json] [OBS:experiment/results/jobs.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0050/results/jobs/]

Manual consistency checks agree: 3,307 valid-token rows plus 5 unmeasured-token rows equal the reported 3,312 rows across 12 stored inference seeds; 16,798 submitted pairs plus 238 stop pairs plus 2 length pairs equal the reported 17,038 relaxed pairs. These checks validate arithmetic, not eligibility or reconstruction from original inputs. [OBS:experiment/results/report.json]

**Blocking findings**

1. **Session-lineage absence is asserted rather than established.** `poc/e0050_mcmeta.py:240` supplies an empty session mapping unconditionally. The schema inspection at lines 248–250 checks selected row fields, but the retained package lacks the linked-source search evidence needed to establish that session metadata cannot be recovered. Consequently, zero strict pairs follows from the supplied mapping and does not prove completed inspection. Retain the inspected linked sources and bounded search record, or report lineage recovery as unresolved. [OBS:~/SJ/POSTECH/nlp/poc/e0050_mcmeta.py:240] [OBS:experiment/results/run_mapping.json] [INFER]

2. **The configuration mapping cannot establish provenance for every row.** `poc/e0050_mcmeta.py:220` treats one logged invocation and a final file-wide count as sufficient. However, `poc/tir_submit_fmt.py:80` reads existing IDs, lines 88–90 append only missing attempts, and lines 91–92 summarize the accumulated file. A resumed invocation can therefore pass this criterion without having generated every row. Establish each contributing invocation’s provenance or mark affected configurations unresolved and regenerate eligibility. The disclosed missing historical generator revision remains relevant. [OBS:~/SJ/POSTECH/nlp/poc/e0050_mcmeta.py:220] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py:80] [OBS:experiment/exec_stdout.md:34] [INFER]

3. **Derived truncation incorrectly satisfies an explicit-metadata requirement.** `poc/e0050_mcmeta.py:89–92` substitutes a finish-string lookup when an explicit Boolean is absent; line 101 then accepts that value for eligibility. The stored schema contains no truncation field, and the fixture at lines 137–146 supplies no explicit truncation Boolean. Thus the claimed non-lineage eligibility and relaxed inventory do not implement the registered requirement. Separate recorded and derived status, repair the fixture, and regenerate the affected artifacts. [OBS:~/SJ/POSTECH/nlp/poc/e0050_mcmeta.py:89] [OBS:experiment/results/schema.json] [OBS:experiment/prereg.md] [INFER]

**Nonblocking findings and limits**

- The entry point permits inventory execution without checking fixture success, and `host/rloop/tools/gpu-server_job.sh:6` imposes no execution timeout. The official fixture did precede this inventory, and both recorded durations were within budget; enforce the safeguards before reuse. [OBS:~/SJ/POSTECH/nlp/poc/e0050_mcmeta.py:273] [OBS:~/SJ/POSTECH/nlp/host/rloop/tools/gpu-server_job.sh:6] [OBS:experiment/results/jobs.jsonl]
- The report now restores the implementation-path change, outside-directory file creation, scratch fixture execution and historical-version uncertainty. The scratch execution still lacks a retained job record, and its disclosure should also appear in the machine-readable deviations. [OBS:experiment/exec_stdout.md:30] [OBS:experiment/exec_stdout.md:45]
- No training, accuracy endpoint or utility comparison is implemented by this inventory. Baseline fairness, model evaluation mode and statistical power are therefore inapplicable to this registration. Missing accounting inputs are disclosed rather than assigned zero. [OBS:experiment/prereg.md] [OBS:~/SJ/POSTECH/nlp/poc/e0050_mcmeta.py] [OBS:experiment/results/report.json]
- No `metrics.json` or `figures.yaml` is supplied, and no figures are claimed. The original input panel was unavailable locally, so raw-input reconstruction and exhaustive verification of outside-directory changes remain unverified. [OBS:context/code_pointers.md] [OBS:experiment/results/] [OBS:experiment/exec_stdout.md]

```verdict
pass: false
blocking:
  - "The empty session mapping does not establish a completed search for linked session metadata. Retain the inspected sources and search record, or classify lineage recovery as unresolved."
  - "One logged invocation and a final accumulated-file count do not establish row-level configuration provenance for a generator that resumes existing files. Establish all contributing invocations or mark configurations unresolved and regenerate eligibility."
  - "Finish-derived truncation is accepted as explicit metadata, and the fixture contains no explicit truncation Boolean inputs. Separate recorded and derived status, repair the fixture, and regenerate eligibility and pair artifacts."
nonblocking:
  - "The entry point and wrapper do not enforce fixture success and the registered execution timeout. Recorded execution satisfied the ordering and duration limits, but enforce these safeguards before reuse."
  - "The disclosed scratch fixture execution has no retained job record. Include the provenance gap in machine-readable deviations and retain records for future executions."
prereg_deviations:
  - "The implementation uses poc/e0050_mcmeta.py instead of the proposed poc/t01_fields.py."
  - "Explicit truncation eligibility was replaced by a finish-derived mapping."
  - "The fixture omits the registered explicit truncation inputs."
  - "The completed-inventory conclusion lacks retained evidence establishing the linked metadata search and row-level configuration provenance."
  - "A scratch fixture execution was performed without a retained matching job record."
  - "The registered execution cap and fixture prerequisite are not enforced by the inspected execution path."
```