"""OPT-S scorer (PREREG_DIFF, 2026-11-28): S0 (answer submitted from the session) vs NE (native tool) on an OR word-problem set, seeds averaged,
bootstrap by problem; grades are the runners' own (the set's reader: value or "No Best Solution", run_nlopt.correct). Also the lost-answer rate
(no box; or boxed, never printed by a tool run, and wrong). usage: OSET=optibench OSEEDS=1,2 python opt_s_score.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import run_compute as RC
R = S.R; U = S.U; ST = os.environ.get("OSET", "optibench"); SEEDS = [int(x) for x in os.environ.get("OSEEDS", "1,2").split(",")]


def load(p):
    o = {}
    for l in open(p):
        z = json.loads(l); o.setdefault(z["id"], z)
    return o


def lost(z):
    fin = z.get("final") or ""; b = RC.boxed(fin) if "\\boxed" in fin else None
    if not b:
        return True
    v = re.sub(r"[,_ ]|\\[a-z]+|[{}$]", "", b)
    return (not any(v and v in re.sub(r"[,_ ]", "", o) for o in (z.get("outs") or []))) and not z.get("correct")


A = {a: [load(f"{R}/{pre}_s{s}.jsonl") for s in SEEDS] for a, pre in (("NE", f"tir_{ST}_mediumNE"), ("S0", f"tirsub3_S0_{ST}_medium"))}
ks = sorted(set.intersection(*[set(d) for v in A.values() for d in v]))
arm = {a: {k: (sum(bool(d[k].get("correct")) for d in v) / len(v), sum(int(d[k].get("out_tokens") or 0) for d in v) / len(v)) for k in ks} for a, v in A.items()}
print(f"OPT-S {ST} seeds {SEEDS}: {len(ks)} problems")
for a in arm:
    print(f"  {a}: {100*sum(x for x, _ in arm[a].values())/len(ks):.1f}% @ {sum(t for _, t in arm[a].values())/len(ks)/1000:.2f}k utility {sum(U(*x) for x in arm[a].values())/len(ks):.2f}; lost {100*sum(lost(d[k]) for d in A[a] for k in ks)/(len(ks)*len(SEEDS)):.1f}%")
print("  S0 − NE utility", S.ci([U(*arm['S0'][k]) - U(*arm['NE'][k]) for k in ks]), "accuracy", S.ci([100 * (arm['S0'][k][0] - arm['NE'][k][0]) for k in ks]))
