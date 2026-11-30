"""EUL-AGG-C pooled scorer (PREREG_DIFF, 2026-11-30): aggregator seeds pooled per K on the NE pool (problem-level mean), as EUL-AGG was decided.
usage: SEEDS4=43,45 SEEDS2=44,46 python eul_agg2_pool.py"""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
R = S.R; U = S.U
SD = {4: [int(x) for x in os.environ.get("SEEDS4", "43,45").split(",")], 2: [int(x) for x in os.environ.get("SEEDS2", "44,46").split(",")]}
gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
A = collections.defaultdict(dict)
for st in ("euler", "eulert"):
    for s in range(1, 7):
        for l in open(f"{R}/tir_{st}_mediumNE_s{s}.jsonl"):
            z = json.loads(l); k = (st, z["id"])
            if s not in A[k]:
                a = M.ans(z.get("final") or "") or ""; A[k][s] = (RC.norm(a) if a else "", int(z.get("out_tokens") or 0))
G = {(K, s): {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(f"{R}/agg/eulagg2_NE_k{K}_s{s}.jsonl")} for K in SD for s in SD[K]}
ks = sorted(k for k in set.intersection(*[set(g) for g in G.values()]) if len(A[k]) == 6)


def maj(k, n):
    v = [A[k][s][0] for s in range(1, n + 1)]; c = collections.Counter(x for x in v if x)
    a = next((x for x in v if x and c[x] == max(c.values())), "") if c else ""
    return float(bool(a) and a == gold[k]), sum(A[k][s][1] for s in range(1, n + 1))


arms = {"S0": {k: (sum(A[k][s][0] == gold[k] for s in range(1, 7)) / 6, sum(A[k][s][1] for s in range(1, 7)) / 6) for k in ks}}
for n in (2, 3, 4, 5):
    arms[f"MAJ{n}"] = {k: maj(k, n) for k in ks}
for K in SD:
    for s in SD[K]:
        arms[f"AGG{K}_s{s}"] = {k: (float(G[(K, s)][k]["correct"]), G[(K, s)][k]["out_tokens"]) for k in ks}
    arms[f"AGG{K}"] = {k: (sum(G[(K, s)][k]["correct"] for s in SD[K]) / len(SD[K]), sum(G[(K, s)][k]["out_tokens"] for s in SD[K]) / len(SD[K])) for k in ks}
print(f"EUL-AGG-C pooled {SD}: {len(ks)} problems, errors {sum(g[k]['how'].startswith('error') for g in G.values() for k in ks)}")
for a, d in arms.items():
    print(f"  {a:9s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:6.2f}k utility {sum(U(*x) for x in d.values())/len(ks):7.2f}")
for K, ref in ((4, "MAJ5"), (2, "MAJ3")):
    for a in [f"AGG{K}_s{s}" for s in SD[K]] + [f"AGG{K}"]:
        print(f"  {a} − {ref} accuracy {S.ci([100 * (arms[a][k][0] - arms[ref][k][0]) for k in ks])}; − MAJ{K} {S.ci([100 * (arms[a][k][0] - arms[f'MAJ{K}'][k][0]) for k in ks])}; "
              f"utility − S0 {S.ci([U(*arms[a][k]) - U(*arms['S0'][k]) for k in ks])}")
    s1, s2 = SD[K][:2]
    print(f"  AGG{K} seed concordance {dict(collections.Counter((G[(K, s1)][k]['correct'], G[(K, s2)][k]['correct']) for k in ks))}; "
          f"abstentions {sum(not G[(K, s)][k]['pred'] for s in SD[K] for k in ks)} (plurality right on {sum((not G[(K, s)][k]['pred']) and G[(K, s)][k]['maj_correct'] for s in SD[K] for k in ks)})")
