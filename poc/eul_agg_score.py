"""EUL-AGG scorer (PREREG_DIFF, 2026-11-30). usage: AGGSEEDS=41,42 python eul_agg_score.py
Arms on the same 170 Project Euler problems: S0 (mean of stored seeds 1-6), MAJ4 (seeds 1-4, the pool the aggregator reads), MAJ5 (seeds 1-5, about
equal compute), MAJ6; AGG (aggregator's submitted value, MAJ4 when it submits nothing; tokens = 4 attempts + aggregator); AGG-D (MAJ4 where >= 2
of the 4 agree, else AGG; aggregator tokens charged only there). Bootstrap by problem (tir_score.S.ci)."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
R = S.R; U = S.U; SEEDS = [int(x) for x in os.environ.get("AGGSEEDS", "41,42").split(",")]
gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
S0 = collections.defaultdict(dict)
for st in ("euler", "eulert"):
    for s in range(1, 7):
        for l in open(f"{R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
            z = json.loads(l); k = (st, z["id"])
            if s not in S0[k]:
                a = M.ans(z.get("final") or "") or ""; S0[k][s] = (RC.norm(a) if a else "", int(z.get("out_tokens") or 0))
G = {s: {} for s in SEEDS}
for s in SEEDS:
    for l in open(f"{R}/agg/eulagg_s{s}.jsonl"):
        z = json.loads(l); G[s].setdefault((z["set"], z["id"]), z)
ks = sorted(k for k in set.intersection(*[set(G[s]) for s in SEEDS]) if len(S0[k]) == 6)


def maj(k, seeds):
    v = [S0[k][s][0] for s in seeds]; c = collections.Counter(x for x in v if x)
    a = next((x for x in v if x and c[x] == max(c.values())), "") if c else ""
    return float(bool(a) and a == gold[k]), sum(S0[k][s][1] for s in seeds)


arms = {"S0": {k: (sum(S0[k][s][0] == gold[k] for s in range(1, 7)) / 6, sum(S0[k][s][1] for s in range(1, 7)) / 6) for k in ks}}
for n in (4, 5, 6):
    arms[f"MAJ{n}"] = {k: maj(k, range(1, n + 1)) for k in ks}
t4 = {k: sum(S0[k][s][1] for s in (1, 2, 3, 4)) for k in ks}
for s in SEEDS:
    arms[f"AGG{s}"] = {k: (float(G[s][k]["correct"]), G[s][k]["out_tokens"]) for k in ks}
    arms[f"AGGD{s}"] = {k: (arms["MAJ4"][k][0], t4[k]) if G[s][k].get("top", 0) >= 2 else (float(G[s][k]["correct"]), G[s][k]["out_tokens"]) for k in ks}
for a in ("AGG", "AGGD"):
    arms[a] = {k: (sum(arms[f"{a}{s}"][k][0] for s in SEEDS) / len(SEEDS), sum(arms[f"{a}{s}"][k][1] for s in SEEDS) / len(SEEDS)) for k in ks}
print(f"EUL-AGG seeds {SEEDS}: {len(ks)} problems, errors {sum(G[s][k]['how'].startswith('error') for s in SEEDS for k in ks)}")
for a, d in arms.items():
    print(f"  {a:7s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:6.2f}k utility {sum(U(*x) for x in d.values())/len(ks):7.2f}")
for a in [f"AGG{s}" for s in SEEDS] + ["AGG"]:
    print(f"  {a} − MAJ5 accuracy", S.ci([100 * (arms[a][k][0] - arms["MAJ5"][k][0]) for k in ks]), "; − MAJ4", S.ci([100 * (arms[a][k][0] - arms["MAJ4"][k][0]) for k in ks]),
          "; utility − MAJ4", S.ci([U(*arms[a][k]) - U(*arms["MAJ4"][k]) for k in ks]))
for a in [f"AGGD{s}" for s in SEEDS] + ["AGGD"]:
    print(f"  {a} − MAJ4 accuracy", S.ci([100 * (arms[a][k][0] - arms["MAJ4"][k][0]) for k in ks]), "utility", S.ci([U(*arms[a][k]) - U(*arms["MAJ4"][k]) for k in ks]))
for s in SEEDS:
    st = collections.Counter(); cp = collections.Counter()
    for k in ks:
        z = G[s][k]; v = z["cand"]; p4 = gold[k] in v
        grp = ("agree" if z["top"] >= 2 else "split") + ("/maj-right" if z["maj4_correct"] else ("/pass4-maj-wrong" if p4 else "/fail4"))
        st[(grp, "right" if z["correct"] else "wrong")] += 1
        if z.get("pred"):
            kind = "=maj4" if z["pred"] == z["maj4"] else ("=minority" if z["pred"] in v else "new")
            cp[(kind, z["pred"] == gold[k])] += 1
        else:
            cp[("no submission", None)] += 1
    print(f"  seed {s} strata {dict(sorted(st.items()))}")
    print(f"  seed {s} aggregator value vs candidates (kind, right) {dict(sorted(cp.items(), key=str))}")
    ag = [G[s][k]["agg"] for k in ks]; tok = sorted(x["out_tokens"] for x in ag); cl = sorted(x["calls"] for x in ag)
    print(f"  seed {s} aggregator: median tokens {tok[len(tok)//2]/1000:.1f}k, calls {cl[len(cl)//2]}, zero-call sessions {sum(x['calls'] == 0 for x in ag)}, finish {dict(collections.Counter(x['finish'] for x in ag))}")
    for grp in ("agree", "split"):
        sel = [k for k in ks if (G[s][k]["top"] >= 2) == (grp == "agree")]
        tk = sorted(G[s][k]["agg"]["out_tokens"] for k in sel)
        print(f"    {grp}: n {len(sel)}, median aggregator tokens {tk[len(tk)//2]/1000:.1f}k, calls median {sorted(G[s][k]['agg']['calls'] for k in sel)[len(sel)//2]}")
