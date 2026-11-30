"""ORDER scorer (PREREG_DIFF, 2026-11-30): candidate order in the values-only OR aggregator — original (seed 3's candidate first) vs swapped, seeds 48 / 50.
usage: python order_score.py"""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["CONTENT"] = "values"
import or_agg as O, vsimpl_or as V, tir_score as S
c = lambda z: float(bool(z["one_correct"]))
pairs = {(st, p["id"]): (a, b) for st, p, a, b, _, _ in O.jobs() if not V.same(a, b)}
for seed in (48, 50):
    L = lambda f: {(z["set"], z["id"]): z for z in map(json.loads, open(f"{O.OUT}/{f}"))}
    G0, G1 = L(f"oraggv_s{seed}.jsonl"), L(f"oraggvx_s{seed}.jsonl"); ks = sorted(set(G0) & set(G1) & set(pairs))
    def side(z, k):
        a, b = pairs[k]
        if z["how"] != "agg": return "none"
        return "A" if V.same({"one_pred": z["pred"]}, a) else ("B" if V.same({"one_pred": z["pred"]}, b) else "new")
    t = collections.Counter((side(G0[k], k), side(G1[k], k)) for k in ks)
    same = sum(v for (x, y), v in t.items() if x == y); one = [k for k in ks if c(pairs[k][0]) != c(pairs[k][1])]
    first0 = sum(1 for k in ks if side(G0[k], k) == "A"); first1 = sum(1 for k in ks if side(G1[k], k) == "B")
    acc = lambda G, kk: sum(float(G[k]["correct"]) if G[k]["how"] == "agg" else c(pairs[k][0]) for k in kk) / max(1, len(kk))
    print(f"seed {seed}: {len(ks)} pairs; same identity under swap {same} ({100*same/len(ks):.1f}%); picks of the candidate shown first: original {first0}, swapped {first1};"
          f" within one-right ({len(one)}): original {acc(G0, one):.3f}, swapped {acc(G1, one):.3f}; all 260: original {acc(G0, ks):.3f}, swapped {acc(G1, ks):.3f}")
    print("   (original, swapped) identity table:", dict(sorted(t.items())))
    print("   swapped − original within one-right:", S.ci([100 * ((float(G1[k]["correct"]) if G1[k]["how"] == "agg" else c(pairs[k][0])) - (float(G0[k]["correct"]) if G0[k]["how"] == "agg" else c(pairs[k][0]))) for k in one]))
