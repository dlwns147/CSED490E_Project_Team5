# Audit {id}  (Codex, read-only, blind: no report, no PI notes)

## Recomputed verdict
<!-- from results/per_unit.jsonl and the locked prereg rows; value and its 95% interval per row -->

## Validity (applies to KILL as much as to PROMOTE)
- coverage (units per arm vs the prereg):
- scorer is the production path:
- no leakage between fit and evaluation units:
- baseline matched; rival as registered:
- every run in jobs.jsonl has an exit record matching its log / sacct:
- prereg.lock matches prereg.md:

```audit
pass: true            # false if any blocking issue
verdict: promote      # your recomputed promote | kill | hold | unscorable (say why)
interval: ""
blocking: []      # - {class: D, flip: "promote -> hold", bound: "...", finding: "...", fix: "..."}
nonblocking: []   # same fields; 1-3 findings in all, finding 1 = the weakest point
```
