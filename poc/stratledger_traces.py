"""STRAT-LEDGER descriptive trace supplement (E-0042; Codex pre-flight 3).  This reports only what the prereg lists as descriptive. It decides
nothing and reads no correctness.  It is a separate file so that the KA-bound stratledger.py stays unchanged.  Per family:
  * stored-code truncation: attempts with any stored code block at the producer's 3,000-character cap (tir_native.py:196);
  * available lineage metadata: the distribution of prefill_tokens, unsubmitted_messages and any parent / base_seed / continuation field.
Uses stratledger.files() and the same rows.  usage: python stratledger_traces.py   (writes nothing)"""
import json, collections, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stratledger as SL
for fam, L in SL.files().items():
    n = cut = 0; lin = collections.defaultdict(list); other = collections.Counter()
    for st, s_, f in L:
        for l in open(f):
            z = json.loads(l); n += 1
            cut += any(len(str(c)) >= 3000 for c in (z.get("codes") or []))
            for k in ("prefill_tokens", "unsubmitted_messages"):
                if isinstance(z.get(k), (int, float)):
                    lin[k].append(z[k])
            for k in ("parent", "base_seed", "continuation", "lineage"):
                if k in z:
                    other[k] += 1
    q = {k: [int(np.percentile(v, p)) for p in (10, 50, 90)] + [int(max(v))] for k, v in lin.items()}
    print(f"[{fam}] rows {n}; stored-code truncation (a code block >= 3,000 chars) {cut} ({100 * cut / n:.1f}%); "
          f"lineage: {', '.join(f'{k} p10/p50/p90/max {v}' for k, v in q.items()) or 'no numeric lineage fields'}; "
          f"parent/base_seed/continuation fields: {dict(other) or 'none (independent S0 seeds)'}")
