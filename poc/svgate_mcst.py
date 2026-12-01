"""SV-GATE (descriptive offline read, 2026-12-01): self-verification-gated sequential sampling on MathConstraint vs PHP-MCST, stored rows only.
Policy SV-K: attempts in a fixed seed order (13, 14, 1, 2, ..., up to K); stop at the first attempt whose own verifier (XEXEC extraction) accepts
its own parsed object; if none does, answer with the last attempt (K) — and, as a variant, with the first attempt.  Every attempt used is charged.
Closest published form: Sample, Scrutinize and Scale (arXiv 2502.01839) — sampling + self-verification; here with the model's own code verifier.
Compared with PHP-MCST (s75, base s13) and one attempt (s13), official and corrected grading.  CPU only (verifier calls through
mutverify_mcst.call: TemporaryDirectory removed per call).  Run in poc/ on gs15 with /root/venvs/mcsbx/bin/python.  No other files written."""
import json, os, sys, collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xexec_mcst as X, mutverify_mcst as MV, tir_score as S
R = X.R; ORDER = (13, 14, 1, 2, 3, 4, 5, 6)
G = {s: {g["id"]: g for g in map(json.loads, open(f"{R}/mcst_OWNEF_s{s}.graded.jsonl"))} for s in ORDER}
A = {s: {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{s}.jsonl"))} for s in ORDER}
GP = {g["id"]: g for g in map(json.loads, open(f"{R}/mcst_PHP_s75.graded.jsonl"))}; PH = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_PHP_s75.jsonl"))}
ks = sorted(k for k in GP if all(k in G[s] and k in A[s] for s in ORDER)); key = [k.rsplit("__", 1)[0] for k in ks]


def selfok(sk):
    s, k = sk; z = A[s][k]; a = X.parse(z.get("final"))
    if not isinstance(a, (list, dict)):
        return sk, False
    src, fn = X.checker(z)
    return sk, bool(src) and MV.call(src, fn, a)[0] is True
with ThreadPoolExecutor(8) as ex:
    OK = dict(ex.map(selfok, [(s, k) for s in ORDER for k in ks]))
print(f"SV-GATE: {len(ks)} instances; self-accepted rate per seed:", {s: round(sum(OK[(s, k)] for k in ks) / len(ks), 3) for s in ORDER})
for gk in ("correct", "correct_fix"):
    c = lambda s, k: float(bool(G[s][k][gk])); t = lambda s, k: int(A[s][k].get("out_tokens") or 0)
    arms = {"one (s13)": [(c(13, k), t(13, k)) for k in ks], "PHP-MCST": [(float(bool(GP[k][gk])), PH[k]["out_tokens"]) for k in ks]}
    for K in (2, 3, 4, 8):
        for fb in ("last", "first"):
            r = []
            for k in ks:
                used = 0; ans = None
                for s in ORDER[:K]:
                    used += t(s, k)
                    if OK[(s, k)]:
                        ans = c(s, k); break
                if ans is None:
                    ans = c(ORDER[K - 1] if fb == "last" else ORDER[0], k)
                r.append((ans, used))
            arms[f"SV-{K} ({fb})"] = r
    print(f"[{gk}]")
    for a, r in arms.items():
        print(f"  {a:16s} acc {100*sum(x for x,_ in r)/len(r):.2f}%  tokens {sum(t_ for _,t_ in r)/len(r)/1000:.2f}k  U {sum(S.U(*x) for x in r)/len(r):.2f}")
    for a in ("SV-2 (first)", "SV-3 (first)", "SV-4 (first)"):
        print(f"  {a} − PHP: acc {S.ci([100*(x[0]-y[0]) for x, y in zip(arms[a], arms['PHP-MCST'])], key)}  U {S.ci([S.U(*x)-S.U(*y) for x, y in zip(arms[a], arms['PHP-MCST'])], key)}")
