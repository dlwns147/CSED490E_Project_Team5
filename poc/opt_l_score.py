"""OPT-L scorer (PREREG_DIFF, 2026-11-28): per set S0 − NE accuracy / utility and lost_NE / lost_S0 (opt_s_score.lost), the predicted gain
0.17 × lost_NE, and the size-weighted slope of gain on lost_NE through the origin with a bootstrap over problems within sets.
usage: OSEEDS=1,2 python opt_l_score.py"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("OSET", "optibench")
import opt_s_score as O          # module import prints optibench's line first (its own registered result)
SETS = "bwor easyc indc logior mamoc nl4c omtf optc optmath optnew".split()
R, U, SEEDS = O.R, O.U, O.SEEDS
per = {}
for st in SETS:
    A = {a: [O.load(f"{R}/{pre}_s{s}.jsonl") for s in SEEDS] for a, pre in (("NE", f"tir_{st}_mediumNE"), ("S0", f"tirsub3_S0_{st}_medium"))}
    ks = sorted(set.intersection(*[set(d) for v in A.values() for d in v]))
    if not ks:
        continue
    acc = {a: {k: sum(bool(d[k].get("correct")) for d in v) / len(v) for k in ks} for a, v in A.items()}
    tok = {a: {k: sum(int(d[k].get("out_tokens") or 0) for d in v) / len(v) for k in ks} for a, v in A.items()}
    los = {a: {k: sum(O.lost(d[k]) for d in v) / len(v) for k in ks} for a, v in A.items()}
    per[st] = (ks, acc, tok, los)
print(f"OPT-L seeds {SEEDS}:")
rows = []
for st, (ks, acc, tok, los) in per.items():
    n = len(ks); g = 100 * sum(acc["S0"][k] - acc["NE"][k] for k in ks) / n; lne = 100 * sum(los["NE"].values()) / n; ls0 = 100 * sum(los["S0"].values()) / n
    ut = sum(U(acc["S0"][k], tok["S0"][k]) - U(acc["NE"][k], tok["NE"][k]) for k in ks) / n
    rows.append((st, n, g, lne, ls0, ut))
    print(f"  {st:9s} n={n:4d} NE {100*sum(acc['NE'].values())/n:5.1f}% S0 {100*sum(acc['S0'].values())/n:5.1f}%  gain {g:+5.2f} (pred {0.17*lne:+5.2f})  lost NE {lne:5.1f}% S0 {ls0:5.1f}%  conversion {g/max(1e-9, lne-ls0):+.2f}  utility {ut:+5.2f}  tokens NE {sum(tok['NE'].values())/n/1000:.2f}k S0 {sum(tok['S0'].values())/n/1000:.2f}k")


def slope(sample):
    num = sum(n * g * l for n, g, l in sample); den = sum(n * l * l for n, g, l in sample)
    return num / den if den else float("nan")


b0 = slope([(n, g, l) for _, n, g, l, _, _ in rows]); rng = random.Random(1); B = []
for _ in range(2000):
    smp = []
    for st, (ks, acc, tok, los) in per.items():
        kk = [rng.choice(ks) for _ in ks]; n = len(kk)
        smp.append((n, 100 * sum(acc["S0"][k] - acc["NE"][k] for k in kk) / n, 100 * sum(los["NE"][k] for k in kk) / n))
    B.append(slope(smp))
B.sort()
miss = sum(abs(g - 0.17 * l) > 2 for _, _, g, l, _, _ in rows)
print(f"slope of gain on lost_NE (size-weighted, through 0): {b0:.3f} [{B[50]:.3f}, {B[1949]:.3f}] (predicted 0.17); per-set predictions missing by > 2 points: {miss} of {len(rows)}")
N = sum(r[1] for r in rows)
print(f"pooled over {len(rows)} sets ({N} problems): accuracy gain {sum(r[1]*r[2] for r in rows)/N:+.2f}, utility {sum(r[1]*r[5] for r in rows)/N:+.2f}")
