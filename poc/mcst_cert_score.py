"""MCST-CERT scorer (PREREG_DIFF addendum MCST-CERT, 2026-11-29).
split: writes mcst_CERTONE_s<seed>.jsonl (the ONE arm of the fork: one_final, one_tokens) next to mcst_CERT_s<seed>.jsonl so both can be graded
by poc/mcst_grade.py.  score: CERT − ONE utility per model pooled over its seeds (instance means over seeds, bootstrap clustered by problem type),
both graders (FIX=1 = the fixed verifier); the premise check (wrong rate of ONE's UNSAT claims without vs with a proof in the ledger);
what returned claims became; tokens per returned claim; families.
usage: python mcst_cert_score.py split <sub> <seed>... | score <sub> <seed>...   (<sub> = '' for gpt-oss-120b, 'oss20' for gpt-oss-20b)"""
import collections, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import tir_score as S
U = S.U; FIX = bool(os.environ.get("FIX")); ARM = os.environ.get("ARM", "CERT")   # MCST-CERT2: ARM=CERT2
P = {p["name"]: p for p in map(json.loads, open(os.environ.get("MCST_DATA", "/dev/shm/sj_nlp/mcst/Math-Constraint/mathconstraint/problems.jsonl")))}


def path(sub, arm, seed, g=""):
    return os.path.join(S.R, sub, f"mcst_{arm}_s{seed}{g}.jsonl")


def split(sub, seeds):
    for s in seeds:
        with open(path(sub, ARM + "ONE", s), "w") as f:
            for z in map(json.loads, open(path(sub, ARM, s))):
                f.write(json.dumps({"id": z["id"], "final": z["one_final"], "out_tokens": z["one_tokens"]}) + "\n")


def load(sub, arm, s):
    Z = {z["id"]: z for z in map(json.loads, open(path(sub, arm, s)))}; G = {g["id"]: g for g in map(json.loads, open(path(sub, arm, s, ".graded")))}
    return {k: {**Z[k], "ok": float(bool(G[k]["correct_fix" if FIX else "correct"])), "claim": G[k]["claim"]} for k in G}


def boot_diff(a, b, ka, kb, n=4000):
    """difference of two rates (lists of 0/1) with a bootstrap clustered by problem type within each group"""
    rng = random.Random(1); ga, gb = collections.defaultdict(list), collections.defaultdict(list)
    for x, k in zip(a, ka): ga[k].append(x)
    for x, k in zip(b, kb): gb[k].append(x)
    ga, gb = list(ga.values()), list(gb.values()); d = []
    for _ in range(n):
        A = [x for v in (rng.choice(ga) for _ in ga) for x in v]; B = [x for v in (rng.choice(gb) for _ in gb) for x in v]
        d.append(sum(A) / len(A) - sum(B) / len(B))
    d.sort(); m = sum(a) / len(a) - sum(b) / len(b)
    return f"{100*m:+.1f} [{100*d[int(.025*n)]:+.1f}, {100*d[int(.975*n)-1]:+.1f}] points"


def score(sub, seeds):
    C = {s: load(sub, ARM, s) for s in seeds}; O = {s: load(sub, ARM + "ONE", s) for s in seeds}
    ks = sorted(set.intersection(*(set(C[s]) & set(O[s]) for s in seeds))); n = len(ks); key = [P[k]["problem_type"] for k in ks]
    m = lambda X, k: (sum(X[s][k]["ok"] for s in seeds) / len(seeds), sum(X[s][k]["out_tokens"] for s in seeds) / len(seeds))
    one = {k: m(O, k) for k in ks}; cert = {k: m(C, k) for k in ks}
    print(f"== {ARM} {sub or 'gpt-oss-120b'} seeds {seeds} {'FIXED' if FIX else 'official'} grader: {n} instances")
    for a, d in (("ONE", one), ("CERT", cert)):
        print(f"  {a:5s} {100*sum(d[k][0] for k in ks)/n:5.1f}% @ {sum(d[k][1] for k in ks)/n/1000:5.2f}k utility {sum(U(*d[k]) for k in ks)/n:6.2f}")
    print(f"  CERT − ONE: utility {S.ci([U(*cert[k]) - U(*one[k]) for k in ks], key)}  accuracy {S.ci([100*(cert[k][0]-one[k][0]) for k in ks], key)}")
    # premise: ONE's UNSAT claims, by whether the ledger held a proof when the claim was made (first cert entry)
    pr, un, kp, ku = [], [], [], []; fate = collections.Counter(); tok = []; fam = collections.Counter()
    for s in seeds:
        for k in ks:
            z, o = C[s][k], O[s][k]
            if not z.get("cert"):
                continue
            first = z["cert"][0]; wrong = 1.0 - o["ok"]
            (pr if first.get("accepted") == "proof" else un).append(wrong); (kp if first.get("accepted") == "proof" else ku).append(P[k]["problem_type"])
            if first.get("accepted") is None:            # returned
                tok.append(z["out_tokens"] - z["one_tokens"])
                f2 = ("proof" if any(x.get("accepted") == "proof" for x in z["cert"][1:]) else "repeat" if any(x.get("accepted") == "repeat" for x in z["cert"][1:])
                      else "solution" if z["final"].strip() != z["one_final"].strip() else "no new submission")
                fate[(f2, "SAT instance" if P[k]["satisfiable"] else "UNSAT instance", f"ONE {'right' if o['ok'] else 'wrong'}", f"CERT {'right' if z['ok'] else 'wrong'}")] += 1
                if z["ok"] != o["ok"]:
                    fam[P[k]["problem_type"]] += 1
    print(f"  premise: ONE UNSAT claims without a proof {len(un)} (wrong {100*sum(un)/max(1,len(un)):.1f}%), with a proof {len(pr)} (wrong {100*sum(pr)/max(1,len(pr)):.1f}%)"
          + (f"; difference {boot_diff(un, pr, ku, kp)}" if un and pr else ""))
    print(f"  returned claims {len(tok)}; extra tokens per returned claim median {sorted(tok)[len(tok)//2]/1000 if tok else 0:.2f}k mean {sum(tok)/max(1,len(tok))/1000:.2f}k")
    for f2, v in sorted(fate.items(), key=lambda kv: -kv[1]):
        print(f"    {v:3d}  {' | '.join(f2)}")
    print("  families where the outcome changed:", fam.most_common(10))


if __name__ == "__main__":
    mode, sub, seeds = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]]
    split(sub, seeds) if mode == "split" else score(sub, seeds)
