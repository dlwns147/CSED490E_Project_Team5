"""E-0042 bounded audit export (prereg 'Evaluation validity'): per family, the up-to-30 distinct contributing disagreement pairs (attempt-1 silent
and wrong, attempt 2 right -> nonzero S1 contribution) ranked by absolute per-pair S1 contribution, ties by sorted problem id then seeds.
Writes host/rloop/experiments/E-0042/results/audit_pairs.json (statement, gold, both finals tails) for Claude's audit.  Reads frozen inputs."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stratledger as SL, tir_native as T, run_compute as RC, vsimpl_or as V
data = SL.load(); raw = collections.defaultdict(dict)
for fam, L in SL.files().items():
    for st, s_, f in L:
        for l in open(f):
            z = json.loads(l); raw[fam][((st, z["id"]) if fam != "MathConstruct" else z["id"], s_)] = z
stm = {}
for st in ("euler", "eulert"):
    for p in RC.problems(st): stm[("Euler", (st, p["id"]))] = (p["problem"], p["answer"])
for st in V.SETS:
    os.environ["NLOPT_SET"] = st; P, _, _ = T.task(st)
    for p in P: stm[("OR", (st, p["id"]))] = (p.get("q", ""), p.get("gold"))
for p in RC.problems("mcong"): stm[("MathConstruct", p["id"])] = (p.get("problem", "") or p.get("statement", ""), "checker")
out = {}
for fam, (inst, clus, bad) in data.items():
    pairs = []
    for k in sorted(inst, key=str):
        for a in inst[k]:
            for b in inst[k]:
                if a is b or not a["q"] or a["y"] or not b["y"]: continue
                pairs.append((-(100 - b["c"]), str(k), a["seed"], b["seed"], k))
    pairs.sort(); sel, seen = [], set()
    for _, ks, s1, s2, k in pairs:
        key = (ks, frozenset((s1, s2)))
        if key in seen: continue
        seen.add(key); st_, gold = stm[(fam, k)]
        sel.append({"problem": ks, "seed_wrong": s1, "seed_right": s2, "statement": str(st_)[:3000], "gold": str(gold),
                    "final_wrong": (raw[fam][(k, s1)].get("final") or "")[-1500:], "final_right": (raw[fam][(k, s2)].get("final") or "")[-1500:]})
        if len(sel) >= 30: break
    out[fam] = sel
json.dump(out, open(os.path.join(SL.OUT, "results", "audit_pairs.json"), "w"), indent=1)
print({f: len(v) for f, v in out.items()})
