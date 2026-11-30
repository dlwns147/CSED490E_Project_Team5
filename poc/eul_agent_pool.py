"""EUL-AGENT-C pooled scorer (PREREG_DIFF, 2026-11-30): the agent's problem-level mean over several seeds vs MAJ4 / S0 (stored S0 seeds),
plus per-seed mechanism counts (branch pass@3, distinct values, report inheritance). usage: AGSEEDS=31,32 python eul_agent_pool.py"""
import json, os, sys, glob, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
R = S.R; U = S.U; SEEDS = [int(x) for x in os.environ.get("AGSEEDS", "31,32").split(",")]
AG = {s: {} for s in SEEDS}
for s in SEEDS:
    for f in glob.glob(f"{R}/agent/eulagent_s{s}_shard*.jsonl"):
        for l in open(f):
            z = json.loads(l); AG[s].setdefault((z["set"], z["id"]), z)
S0 = collections.defaultdict(dict)
for st in ("euler", "eulert"):
    gold = {p["id"]: RC.norm(p["answer"]) for p in RC.problems(st)}
    for s in range(1, 7):
        seen = set()
        for l in open(f"{R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
            z = json.loads(l)
            if z["id"] in seen:
                continue
            seen.add(z["id"]); a = M.ans(z.get("final") or "") or ""; a = RC.norm(a) if a else ""
            S0[(st, z["id"])][s] = (a, bool(a) and a == gold[z["id"]], int(z.get("out_tokens") or 0))
ks = sorted(k for k in set.intersection(*[set(AG[s]) for s in SEEDS]) if len(S0.get(k, {})) == 6)


def maj(k, seeds):
    v = [S0[k][s] for s in seeds]; c = collections.Counter(x[0] for x in v if x[0])
    if not c:
        return 0.0, sum(x[2] for x in v)
    best = max(c.values()); a = next(x[0] for x in v if x[0] and c[x[0]] == best)
    return float(any(x[1] for x in v if x[0] == a)), sum(x[2] for x in v)


arms = {"S0": {k: (sum(S0[k][s][1] for s in range(1, 7)) / 6, sum(S0[k][s][2] for s in range(1, 7)) / 6) for k in ks},
        "MAJ4": {k: maj(k, (1, 2, 3, 4)) for k in ks}}
for s in SEEDS:
    arms[f"AGENT{s}"] = {k: (float(AG[s][k]["correct"]), AG[s][k]["out_tokens"]) for k in ks}
arms["AGENT"] = {k: (sum(AG[s][k]["correct"] for s in SEEDS) / len(SEEDS), sum(AG[s][k]["out_tokens"] for s in SEEDS) / len(SEEDS)) for k in ks}
print(f"EUL-AGENT pooled seeds {SEEDS}: {len(ks)} problems")
for a, d in arms.items():
    print(f"  {a:8s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:6.2f}k utility {sum(U(*x) for x in d.values())/len(ks):7.2f}")
for a in [f"AGENT{s}" for s in SEEDS] + ["AGENT"]:
    print(f"  {a} − MAJ4 accuracy", S.ci([100 * (arms[a][k][0] - arms["MAJ4"][k][0]) for k in ks]), "; − S0 accuracy", S.ci([100 * (arms[a][k][0] - arms["S0"][k][0]) for k in ks]),
          "utility", S.ci([U(*arms[a][k]) - U(*arms["S0"][k]) for k in ks]))
for s in SEEDS:
    br = {k: AG[s][k].get("branches") or [] for k in ks}
    p3b = sum(any(b.get("correct") for b in br[k]) for k in ks); dv = collections.Counter(len({b["pred"] for b in br[k] if b.get("pred")}) for k in ks)
    aw = [k for k in ks if AG[s][k]["how"] == "agree" and not AG[s][k]["correct"]]
    inh = sum(AG[s][k]["answer"] in re.sub(r"[,\s_]", "", AG[s][k]["explorer"]["report"]) for k in aw)
    print(f"  seed {s}: branch pass@3 {p3b} (S0 seeds 1-3: {sum(any(S0[k][x][1] for x in (1, 2, 3)) for k in ks)}); distinct values {dict(sorted(dv.items()))}; agree-wrong {len(aw)}, value in report {inh}; "
          f"routes {dict(collections.Counter(AG[s][k]['how'].split()[0] for k in ks))}; abstaining branches {sum(not b.get('pred') for k in ks for b in br[k])}")
