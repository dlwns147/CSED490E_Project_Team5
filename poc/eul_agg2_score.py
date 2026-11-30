"""EUL-AGG-R scorer (PREREG_DIFF, 2026-11-30). usage: python eul_agg2_score.py   (env RUNS="NE:4:43,NE:2:44")
Baselines from the NE pool (tir_<set>_mediumNE_s1..s6): S0 (mean of seeds 1-6), MAJn (seeds 1..n, plurality, first-seen tie break). AGG<K>: the
aggregator over attempts 1..K (MAJK when it submits nothing). Two registered tests, Bonferroni: 97.5% paired bootstrap by problem (and the 95% one)."""
import json, os, sys, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
R = S.R; U = S.U
RUNS = [tuple(x.split(":")) for x in os.environ.get("RUNS", "NE:4:43,NE:2:44").split(",")]
gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
A = collections.defaultdict(dict)
for st in ("euler", "eulert"):
    for s in range(1, 7):
        for l in open(f"{R}/tir_{st}_mediumNE_s{s}.jsonl"):
            z = json.loads(l); k = (st, z["id"])
            if s not in A[k]:
                a = M.ans(z.get("final") or "") or ""; A[k][s] = (RC.norm(a) if a else "", int(z.get("out_tokens") or 0))
G = {}
for pool, k_, sd in RUNS:
    G[int(k_)] = {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(f"{R}/agg/eulagg2_{pool}_k{k_}_s{sd}.jsonl")}
ks = sorted(k for k in set.intersection(*[set(g) for g in G.values()]) if len(A[k]) == 6)


def maj(k, n):
    v = [A[k][s][0] for s in range(1, n + 1)]; c = collections.Counter(x for x in v if x)
    a = next((x for x in v if x and c[x] == max(c.values())), "") if c else ""
    return float(bool(a) and a == gold[k]), sum(A[k][s][1] for s in range(1, n + 1))


def ci2(d, lvl=0.975, n=4000):
    rng = random.Random(1); b = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(n)); lo = (1 - lvl) / 2
    return f"{sum(d)/len(d):+.2f} [{b[int(lo*n)]:+.2f}, {b[int((1-lo)*n)-1]:+.2f}]"


arms = {"S0": {k: (sum(A[k][s][0] == gold[k] for s in range(1, 7)) / 6, sum(A[k][s][1] for s in range(1, 7)) / 6) for k in ks}}
for n in range(2, 7):
    arms[f"MAJ{n}"] = {k: maj(k, n) for k in ks}
for K, g in G.items():
    arms[f"AGG{K}"] = {k: (float(g[k]["correct"]), g[k]["out_tokens"]) for k in ks}
print(f"EUL-AGG-R runs {RUNS}: {len(ks)} problems, errors {sum(g[k]['how'].startswith('error') for g in G.values() for k in ks)}")
for a, d in arms.items():
    print(f"  {a:6s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:6.2f}k utility {sum(U(*x) for x in d.values())/len(ks):7.2f}")
for K, ref in ((4, "MAJ5"), (2, "MAJ3")):
    if f"AGG{K}" not in arms:
        continue
    d = [100 * (arms[f"AGG{K}"][k][0] - arms[ref][k][0]) for k in ks]
    print(f"  TEST AGG{K} − {ref} accuracy 97.5%: {ci2(d)}   95%: {S.ci(d)}")
    print(f"     AGG{K} − MAJ{K} accuracy {S.ci([100 * (arms[f'AGG{K}'][k][0] - arms[f'MAJ{K}'][k][0]) for k in ks])}; AGG{K} − S0 accuracy {S.ci([100 * (arms[f'AGG{K}'][k][0] - arms['S0'][k][0]) for k in ks])}, "
          f"utility {S.ci([U(*arms[f'AGG{K}'][k]) - U(*arms['S0'][k]) for k in ks])}")
    for st in ("euler", "eulert"):
        kk = [k for k in ks if k[0] == st]
        print(f"     {st}: AGG{K} − {ref} {S.ci([100 * (arms[f'AGG{K}'][k][0] - arms[ref][k][0]) for k in kk])}")
    g = G[K]; stc = collections.Counter(); vk = collections.Counter()
    for k in ks:
        z = g[k]; p = gold[k] in z["cand"]
        grp = ("agree" if z["top"] >= 2 else "split") + ("/maj-right" if z["maj_correct"] else ("/some-right" if p else "/none-right"))
        stc[(grp, z["correct"])] += 1
        vk[("no submission", z["maj_correct"]) if not z["pred"] else ("=maj" if z["pred"] == z["maj"] else ("=minority" if z["pred"] in z["cand"] else "new"), z["pred"] == gold[k])] += 1
    print(f"     strata (group, right) {dict(sorted(stc.items(), key=str))}")
    print(f"     value kind (kind, right; for no submission: MAJ right) {dict(sorted(vk.items(), key=str))}")
    ag = [g[k]["agg"] for k in ks]; tok = sorted(x["out_tokens"] for x in ag)
    print(f"     aggregator median tokens {tok[len(tok)//2]/1000:.1f}k, calls median {sorted(x['calls'] for x in ag)[len(ag)//2]}, finish {dict(collections.Counter(x['finish'] for x in ag))}")
