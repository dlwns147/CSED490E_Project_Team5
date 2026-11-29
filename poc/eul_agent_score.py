"""EUL-AGENT scorer (PREREG_DIFF, 2026-11-30). Agent rows: results/x44/agent/eulagent_s<seed>_shard*.jsonl. Baselines from the stored S0 rows
(tirsub3_S0_euler(t)_medium_s1..6, corrected reader ma_effort.ans + RC.norm): S0 single (mean of six seeds per problem), MAJ4 (plurality of the
submitted values of seeds 1-4, ties to the earliest seed; tokens = sum of the four), MAJ6. Bootstrap by problem (tir_score.S.ci).
Beyond accuracy: stage tokens, synthesis route and its precision, branch pass@3 vs S0 pass@3 (seeds 1-3), distinct values, abstentions, report format.
usage: AGSEED=31 python eul_agent_score.py"""
import json, os, sys, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
R = S.R; U = S.U; SEED = int(os.environ.get("AGSEED", 31))
AG = {}
for f in glob.glob(f"{R}/agent/eulagent_s{SEED}_shard*.jsonl"):
    for l in open(f):
        z = json.loads(l); AG.setdefault((z["set"], z["id"]), z)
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
ks = sorted(k for k in AG if len(S0.get(k, {})) == 6)
print(f"EUL-AGENT seed {SEED}: {len(ks)} problems ({sum(k[0]=='euler' for k in ks)} dev, {sum(k[0]=='eulert' for k in ks)} fresh)")


def maj(k, seeds):
    v = [S0[k][s] for s in seeds]; c = collections.Counter(x[0] for x in v if x[0])
    if not c:
        return 0.0, sum(x[2] for x in v)
    best = max(c.values()); a = next(x[0] for x in v if x[0] and c[x[0]] == best)
    return float(any(x[1] for x in v if x[0] == a)), sum(x[2] for x in v)


arms = {"S0": {k: (sum(S0[k][s][1] for s in range(1, 7)) / 6, sum(S0[k][s][2] for s in range(1, 7)) / 6) for k in ks},
        "MAJ4": {k: maj(k, (1, 2, 3, 4)) for k in ks}, "MAJ6": {k: maj(k, range(1, 7)) for k in ks},
        "AGENT": {k: (float(AG[k]["correct"]), AG[k]["out_tokens"]) for k in ks}}
for a, d in arms.items():
    print(f"  {a:6s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:6.2f}k utility {sum(U(*x) for x in d.values())/len(ks):7.2f}")
for a, b in (("AGENT", "MAJ4"), ("AGENT", "S0"), ("AGENT", "MAJ6")):
    print(f"  {a} − {b}: accuracy", S.ci([100 * (arms[a][k][0] - arms[b][k][0]) for k in ks]), " utility", S.ci([U(*arms[a][k]) - U(*arms[b][k]) for k in ks]))
for name, kk in (("dev", [k for k in ks if k[0] == "euler"]), ("fresh", [k for k in ks if k[0] == "eulert"])):
    if kk:
        print(f"  {name}: AGENT − MAJ4 accuracy", S.ci([100 * (arms["AGENT"][k][0] - arms["MAJ4"][k][0]) for k in kk]), "; AGENT − S0", S.ci([100 * (arms["AGENT"][k][0] - arms["S0"][k][0]) for k in kk]))
# mechanism: do strategy-guided branches cover more than i.i.d. attempts?
br = {k: AG[k].get("branches") or [] for k in ks}
p3b = sum(any(b.get("correct") for b in br[k]) for k in ks); p3s = sum(any(S0[k][s][1] for s in (1, 2, 3)) for k in ks)
print(f"  pass@3: branches {p3b} / {len(ks)}, S0 seeds 1-3 {p3s} / {len(ks)};  branch accuracy {100*sum(b.get('correct', False) for k in ks for b in br[k])/max(1, sum(len(br[k]) for k in ks)):.1f}% (S0 single {100*sum(x for x, _ in arms['S0'].values())/len(ks):.1f}%)")
print("  pass@3 branches − S0 (per problem)", S.ci([100 * (any(b.get("correct") for b in br[k]) - any(S0[k][s][1] for s in (1, 2, 3))) for k in ks]))
dv = collections.Counter(len({b["pred"] for b in br[k] if b.get("pred")}) for k in ks); ds = collections.Counter(len({S0[k][s][0] for s in (1, 2, 3) if S0[k][s][0]}) for k in ks)
print(f"  distinct submitted values among 3: branches {dict(sorted(dv.items()))}; S0 seeds 1-3 {dict(sorted(ds.items()))}")
print(f"  branch abstentions (no submission) {sum(not b.get('pred') for k in ks for b in br[k])} of {sum(len(br[k]) for k in ks)}; S0 seeds 1-3 {sum(not S0[k][s][0] for k in ks for s in (1, 2, 3))} of {3*len(ks)}")
hw = collections.defaultdict(list)
for k in ks:
    hw[AG[k]["how"].split()[0]].append(AG[k]["correct"])
print("  synthesis route -> right:", {h: f"{sum(v)}/{len(v)}" for h, v in hw.items()})
fs = [AG[k]["final_stage"] for k in ks if AG[k].get("final_stage")]
if fs:
    print(f"  final stage: {len(fs)} problems, submitted {sum(bool(f.get('pred')) for f in fs)}, right {sum(f.get('correct', False) for f in fs)}; on those, some branch right {sum(any(b.get('correct') for b in br[k]) for k in ks if AG[k].get('final_stage'))}")
ag2 = [k for k in ks if AG[k]["how"] == "agree"]
print(f"  agreement (>= 2 branches same value): {len(ag2)} problems, right {sum(AG[k]['correct'] for k in ag2)}")
E = [AG[k]["explorer"] for k in ks if AG[k].get("explorer")]
print(f"  explorer: median tokens {sorted(e['out_tokens'] for e in E)[len(E)//2]/1000:.1f}k, calls {sorted(e['calls'] for e in E)[len(E)//2]}, reports with STRATEGY 1-3 {sum(all(f'STRATEGY {i}' in e['report'] for i in (1, 2, 3)) for e in E)} / {len(E)}, empty {sum(e['report'].startswith('(the exploration') for e in E)}")
st = [(AG[k]["explorer"]["out_tokens"], sum(b["out_tokens"] for b in br[k]), (AG[k]["final_stage"] or {}).get("out_tokens", 0)) for k in ks if AG[k].get("explorer")]
print(f"  tokens per problem by stage: explorer {sum(x[0] for x in st)/len(st)/1000:.2f}k, branches {sum(x[1] for x in st)/len(st)/1000:.2f}k, final {sum(x[2] for x in st)/len(st)/1000:.2f}k")
print("  errors", sum(AG[k]["how"].startswith("error") for k in ks))
