"""MCST-RT scorer (PREREG_DIFF, 2026-11-28): ONE, GJ-RT (round-trip flag gates the second attempt + judge), OPTV (Opt-Verifier refinement on
flagged attempts), GJ-PROC (judge everywhere) on seeds 3-4 (decisive) and the flag statistics on seeds 1-2 and 3-4; FIX=1 for the fixed
verifier. usage: [FIX=1] python mcst_rt_score.py"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
D = S.R + "/"; U = S.U; FIX = bool(os.environ.get("FIX"))
P = {p["name"]: p for p in map(json.loads, open(os.environ.get("MCST_DATA", "/dev/shm/sj_nlp/mcst/Math-Constraint/mathconstraint/problems.jsonl")))}


def rows(name):
    f = D + name
    if not os.path.exists(f + ".graded.jsonl"):
        return {}
    Z = {z["id"]: z for z in map(json.loads, open(f + ".jsonl"))}; G = {g["id"]: g for g in map(json.loads, open(f + ".graded.jsonl"))}
    out = {k: {**Z[k], **G[k]} for k in G}
    if FIX:
        for z in out.values():
            z["correct"] = z.get("correct_fix", z["correct"])
    return out


c = lambda z: float(bool(z["correct"]))
V = os.environ.get("RTV", "3")   # 2 = the first prompt with the corrected parser (answer form included); 3 = mathematical problem only (amendment 20:37 UTC)
RT = {s: {z["id"]: z for z in map(json.loads, open(D + f"mcst_rt{V}_s{s}.jsonl"))} for s in (1, 2, 3, 4) if os.path.exists(D + f"mcst_rt{V}_s{s}.jsonl")}
A = {s: rows(f"mcst_OWNEF_s{s}") for s in (1, 2, 3, 4)}
print(f"MCST-RT v{V}{' (fixed verifier)' if FIX else ''}")
for s, R_ in RT.items():
    X = [(R_[k]["flag"], c(A[s][k])) for k in R_ if k in A[s] and R_[k]["flag"] is not None]
    pos = [f for f, y in X if not y]; neg = [f for f, y in X if y]
    au = (sum(pos) / max(1, len(pos)) - sum(neg) / max(1, len(neg)) + 1) / 2          # AUROC of a binary flag = (TPR − FPR + 1) / 2
    print(f"  s{s}: flagged {sum(f for f, _ in X)} of {len(X)}; flags wrong {sum(pos)} of {len(pos)} wrong, right {sum(neg)} of {len(neg)} right; AUROC {au:.2f}; RT tokens {sum(z['tok'] for z in R_.values())/len(R_)/1000:.2f}k; no verdict {sum(z['flag'] is None for z in R_.values())}")
if 3 in RT and 4 in RT:
    J = {z["id"]: z for z in map(json.loads, open(D + "mcst_judge_s3_4.jsonl"))}; OV = {s: rows(f"mcst_OPTV{V}_s{s}") for s in (3, 4)}
    ks = sorted(set(A[3]) & set(A[4]) & set(J) & set(RT[3]) & set(RT[4])); arms = collections.defaultdict(dict)
    for k in ks:
        a, b, j = A[3][k], A[4][k], J[k]; pick = b if j.get("chosen_seed") == 4 else a; one = []; gr = []; ov = []; pr = []
        for (x, sx), (y, sy) in (((a, 3), (b, 4)), ((b, 4), (a, 3))):
            one.append((c(x), x["out_tokens"])); rt = RT[sx][k]; t_rt = rt["tok"]
            if rt["flag"]:
                gr.append((c(pick), x["out_tokens"] + t_rt + y["out_tokens"] + j["out_tokens"]))
                r = OV[sx].get(k); ov.append((c(r), x["out_tokens"] + t_rt + r["out_tokens"]) if r else (c(x), x["out_tokens"] + t_rt))
            else:
                gr.append((c(x), x["out_tokens"] + t_rt)); ov.append((c(x), x["out_tokens"] + t_rt))
            pr.append((c(pick), x["out_tokens"] + y["out_tokens"] + j["out_tokens"]))
        for n, v in (("ONE", one), ("GJ_RT", gr), ("OPTV", ov), ("GJ_PROC", pr)):
            arms[n][k] = (sum(p for p, _ in v) / 2, sum(t for _, t in v) / 2)
    key = [P[k]["problem_type"] for k in ks]; n = len(ks)
    for nme, d in arms.items():
        print(f"  {nme:8s} {100*sum(d[k][0] for k in ks)/n:5.1f}% @ {sum(d[k][1] for k in ks)/n/1000:5.2f}k utility {sum(U(*d[k]) for k in ks)/n:6.2f}")
    for x, y in (("GJ_RT", "ONE"), ("OPTV", "ONE"), ("GJ_RT", "OPTV"), ("GJ_RT", "GJ_PROC")):
        print(f"  {x} − {y}: utility {S.ci([U(*arms[x][k]) - U(*arms[y][k]) for k in ks], key)} accuracy {S.ci([100*(arms[x][k][0]-arms[y][k][0]) for k in ks], key)}")
    bw = [k for k in ks if not c(A[3][k]) and not c(A[4][k])]
    print(f"  both-wrong instances: {len(bw)}; flagged in at least one seed {sum(bool(RT[3][k]['flag']) or bool(RT[4][k]['flag']) for k in bw)}; OPTV rows {len(OV[3])} + {len(OV[4])}, right {sum(c(z) for z in OV[3].values())} + {sum(c(z) for z in OV[4].values())}")
