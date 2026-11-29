"""EUL-T600 scorer (PREREG_DIFF, 2026-11-29): S0 with a 600 s cell limit (results/x44/t600/) vs the stored S0 rows (60 s), Project Euler 170
(euler + eulert), seeds 1-4 averaged per problem, corrected reader (ma_effort.ans + RC.norm), bootstrap by problem. Beyond accuracy: time-outs,
tool wall-seconds, tokens, finish reasons, unsubmitted attempts, and the change on problems whose 60 s attempts timed out.
usage: ESEEDS=1,2,3,4 python eul_t600_score.py"""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
R = S.R; U = S.U; SEEDS = tuple(int(x) for x in os.environ.get("ESEEDS", "1,2,3,4").split(","))


def load(path, gold):
    out = {}
    for l in open(path):
        z = json.loads(l)
        if z["id"] not in out:
            a = M.ans(z.get("final") or "") or ""; z["correct"] = bool(a) and RC.norm(a) == RC.norm(gold[z["id"]]); out[z["id"]] = z
    return out


rows = {"S0": {}, "T600": {}}
for st in ("euler", "eulert"):
    gold = {p["id"]: p["answer"] for p in RC.problems(st)}
    for s in SEEDS:
        for arm, f in (("S0", f"{R}/tirsub3_S0_{st}_medium_s{s}.jsonl"), ("T600", f"{R}/t600/tirsub3_S0_{st}_medium_s{s}.jsonl")):
            if os.path.exists(f):
                for k, z in load(f, gold).items():
                    rows[arm].setdefault((st, k), {})[s] = z
ks = sorted(k for k in set(rows["S0"]) & set(rows["T600"]) if len(rows["S0"][k]) == len(SEEDS) == len(rows["T600"][k]))
to60 = lambda z: any("timed out" in str(o) for o in z.get("outs") or [])
arm = {a: {k: (sum(z["correct"] for z in rows[a][k].values()) / len(SEEDS), sum(int(z.get("out_tokens") or 0) for z in rows[a][k].values()) / len(SEEDS)) for k in ks} for a in rows}
print(f"EUL-T600 seeds {SEEDS}: {len(ks)} problems")
for a, d in arm.items():
    print(f"  {a:5s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:5.2f}k utility {sum(U(*x) for x in d.values())/len(ks):6.2f}")
print("  T600 − S0 accuracy", S.ci([100 * (arm["T600"][k][0] - arm["S0"][k][0]) for k in ks]), "utility", S.ci([U(*arm["T600"][k]) - U(*arm["S0"][k]) for k in ks]))
for name, kk in (("dev", [k for k in ks if k[0] == "euler"]), ("fresh", [k for k in ks if k[0] == "eulert"])):
    if kk:
        print(f"  {name}: T600 − S0 accuracy", S.ci([100 * (arm["T600"][k][0] - arm["S0"][k][0]) for k in kk]))
# where did the 60 s attempts time out, and what happened there with 600 s
hit = [k for k in ks if any(to60(z) for z in rows["S0"][k].values())]
print(f"  problems with a 60 s time-out in some S0 attempt: {len(hit)}; T600 − S0 on them", S.ci([100 * (arm["T600"][k][0] - arm["S0"][k][0]) for k in hit]) if hit else "",
      "; on the rest", S.ci([100 * (arm["T600"][k][0] - arm["S0"][k][0]) for k in ks if k not in hit]))
for a in rows:
    Z = [z for k in ks for z in rows[a][k].values()]
    fin = collections.Counter((str(z["finish"])[:9], z["correct"]) for z in Z)
    tos = [z for z in Z if (z.get("timeouts", 0) > 0 if a == "T600" else to60(z))]
    print(f"  {a}: attempts {len(Z)}; with a time-out {len(tos)} (wrong {100*sum(not z['correct'] for z in tos)/max(1,len(tos)):.0f}%); finish {dict(fin)}")
    if a == "T600":
        ts = sorted(z.get("tool_s", 0) for z in Z)
        print(f"    tool wall-seconds per attempt: median {ts[len(ts)//2]:.0f}, p90 {ts[int(.9*len(ts))]:.0f}, max {ts[-1]:.0f}; right attempts median {sorted(z.get('tool_s',0) for z in Z if z['correct'])[sum(z['correct'] for z in Z)//2]:.0f}")
