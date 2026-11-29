"""CERT-OR scorer (PREREG_DIFF addendum CERT-OR, 2026-11-29): CERT − ONE on the eleven OR sets pooled (problem-level mean over seeds;
bootstrap clustered by set, and by problem), per set; premise check (wrong rate of ONE's No Best Solution claims without vs with a solver proof);
fates of returned claims, ledger status at return, extra tokens, ONE-right claims CERT loses.
usage: OCSEEDS=3,4 python opt_cert_score.py   (GPU-server container; rows from poc/opt_cert.py, already graded)"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
from opt_cert import SETS
R, U = S.R, S.U; SEEDS = [int(x) for x in os.environ.get("OCSEEDS", "3,4").split(",")]


def load(st, s):
    p = f"{R}/optcert_{st}_s{s}.jsonl"
    return {z["id"]: z for z in map(json.loads, open(p))} if os.path.exists(p) else {}


D = {st: [load(st, s) for s in SEEDS] for st in SETS}
rows = []          # (set, id, one_acc, one_tok, cert_acc, cert_tok)
for st, L in D.items():
    if not all(L):
        print("missing rows:", st); continue
    for k in sorted(set.intersection(*(set(d) for d in L))):
        zs = [d[k] for d in L]; n = len(zs)
        rows.append((st, k, sum(bool(z["one_correct"]) for z in zs) / n, sum(z["one_tokens"] for z in zs) / n,
                     sum(bool(z["correct"]) for z in zs) / n, sum(z["out_tokens"] for z in zs) / n))
n = len(rows); key_set = [r[0] for r in rows]; key_prob = [r[1] for r in rows]
du = [U(r[4], r[5]) - U(r[2], r[3]) for r in rows]; da = [100 * (r[4] - r[2]) for r in rows]
print(f"CERT-OR seeds {SEEDS}: {n} problems, {len(set(key_set))} sets")
print(f"  ONE  {100*sum(r[2] for r in rows)/n:5.2f}% @ {sum(r[3] for r in rows)/n/1000:.2f}k  utility {sum(U(r[2], r[3]) for r in rows)/n:.2f}")
print(f"  CERT {100*sum(r[4] for r in rows)/n:5.2f}% @ {sum(r[5] for r in rows)/n/1000:.2f}k  utility {sum(U(r[4], r[5]) for r in rows)/n:.2f}")
print(f"  CERT − ONE accuracy {S.ci(da, key_set)} (by set)  {S.ci(da, key_prob)} (by problem)")
print(f"  CERT − ONE utility  {S.ci(du, key_set)} (by set)  {S.ci(du, key_prob)} (by problem)")
print("  per set: n, ONE → CERT accuracy, Δ, returned claims")
for st in SETS:
    rr = [(r, a, u) for r, a, u in zip(rows, da, du) if r[0] == st]
    if not rr:
        continue
    ret = sum(z["cert_n"] > 0 for d in D[st] for z in d.values())
    print(f"    {st:9s} {len(rr):4d}  {100*sum(r[2] for r, _, _ in rr)/len(rr):5.1f} → {100*sum(r[4] for r, _, _ in rr)/len(rr):5.1f}  {sum(a for _, a, _ in rr)/len(rr):+5.2f}  {ret}")
# premise and mechanism, attempt level
prem = collections.Counter(); fate = collections.Counter(); stat = collections.Counter(); ext = []
for st, L in D.items():
    for d in L:
        for z in d.values():
            if z.get("one_pred") != "NBS":
                continue
            first = (z.get("cert") or [{}])[0]; proof = first.get("accepted") == "proof"
            prem[("with proof" if proof else "without proof", "right" if z["one_correct"] else "wrong")] += 1
            if z["cert_n"] > 0:
                led = first.get("ledger", ""); ext.append(z["out_tokens"] - z["one_tokens"])
                stat[("none" if led.startswith("no solver") else "OPTIMAL seen" if re.search(r"OPTIMAL|optimal", led) else
                      "limit / not solved" if re.search(r"FEASIBLE|NOT_SOLVED|LIMIT|UNKNOWN|ABNORMAL|Not Solved|Undefined", led) else "other", "ONE " + ("right" if z["one_correct"] else "wrong"))] += 1
                later = z["cert"][1:]
                f2 = ("proof" if any(x.get("accepted") == "proof" for x in later) else "repeat" if any(x.get("accepted") == "repeat" for x in later)
                      else "value" if z.get("pred") not in (None, "NBS") else "no new submission")
                fate[(f2, "ONE " + ("right" if z["one_correct"] else "wrong"), "CERT " + ("right" if z["correct"] else "wrong"))] += 1
w = lambda a: prem[(a, "wrong")]; t = lambda a: prem[(a, "wrong")] + prem[(a, "right")]
print(f"  premise: ONE No Best Solution claims without a proof {t('without proof')} (wrong {100*w('without proof')/max(1, t('without proof')):.1f}%), "
      f"with a proof {t('with proof')} (wrong {100*w('with proof')/max(1, t('with proof')):.1f}%)")
ext.sort()
print(f"  returned claims {len(ext)}; extra tokens median {ext[len(ext)//2]/1000 if ext else 0:.2f}k mean {sum(ext)/max(1, len(ext))/1000:.2f}k")
for k, v in sorted(fate.items(), key=lambda kv: -kv[1]):
    print(f"    fate {v:3d}  {' | '.join(k)}")
for k, v in sorted(stat.items(), key=lambda kv: -kv[1]):
    print(f"    ledger at return {v:3d}  {' | '.join(k)}")
