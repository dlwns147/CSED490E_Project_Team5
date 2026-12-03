The synthesis preserves most substantive contributions and explicitly explains its major omissions. However, the replacement preregistration still contains validity problems that prevent approval. [OBS:synthesis.md] [INFER]

1. **C-0039 does not provide the claimed independence test.** Comparing a direct all-tuples statistic with its algebraically equivalent, same-seed U-statistic expansion checks implementation consistency; it cannot independently test the sampling model. Moreover, the ASC-2 formula assumes a single correct answer value, which is not established for MathConstruct’s multiple valid constructions. Remove the proposed model-refutation update, retain the identity as an accounting check, and either generalize the formula or restrict its domain. [OBS:synthesis.md, C-0039 and Part I Model] [INFER]

2. **Conflicting duplicates are both excluded and retained.** Seed eligibility requires unique rows or identical duplicates, disqualifying seeds with conflicting versions. The cost section instead promises to retain those versions through worst-case intervals. Specify one rule and apply it consistently to the manifest, estimand, and uncertainty bounds; otherwise B’s safeguard against silent exclusions remains weakened. [OBS:synthesis.md, Part I Populations and Cost provenance] [OBS:candidates/B.md] [INFER]

3. **The power gate is replaced by permission to decide anyway.** Part I allows LOW-POWER and UNKNOWN-POWER cells to drive claim decisions. This reverses the candidates’ restrictions and PROMPT.md’s redesign requirement without a resolving action. Restore the gate or explicitly resolve the proposed decision-rule change before registration. [OBS:synthesis.md, Part I Power] [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:PROMPT.md] [INFER]

4. **Execution readiness remains overstated.** The computation manifest and driver hashes remain pending, PHP-OR lacks an exact file-selection specification, and several supposedly frozen SHA-256 values are abbreviated. Supply the missing artifacts and complete hashes before declaring the preregistration executable; a future manifest procedure does not establish that the reviewers’ readiness objection has been resolved. [OBS:synthesis.md, prereg opening and Part I Design] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

5. **The claimed error guarantee exceeds the specified validation.** Bonferroni allocation and a hypergeometric audit bound do not make percentile-bootstrap intervals exact. The synthetic checks permit coverage below the asserted joint guarantee and do not explicitly validate the complete simultaneous decision procedure. Describe the guarantee as nominal/approximate and validate the actual combined procedure before using it for claim updates. [OBS:synthesis.md, Part I Inference and KA-1–KA-6] [INFER]

```verdict
approved: false
issues:
  - "Reclassify C-0039's same-seed algebraic comparison as an implementation check; remove independence-refutation decisions and address multiple distinct correct answers."
  - "Resolve the contradiction between excluding conflicting-duplicate seeds and retaining conflicting versions through uncertainty intervals."
  - "Restore the preregistered power gate or explicitly resolve the proposed change before allowing LOW-POWER or UNKNOWN-POWER claim decisions."
  - "Complete the computation manifest, exact PHP-OR source selection, executable driver artifacts, and full source hashes before declaring execution readiness."
  - "Replace the unconditional FWER guarantee with an appropriately qualified claim and validate the complete simultaneous bootstrap-plus-audit decision procedure."
```