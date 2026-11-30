"""MCST-AGG (PREREG_DIFF, 2026-11-30): EUL-AGG's aggregation step (RSA 2509.26626 / AggLM 2509.06870, untrained) on MathConstraint, against the
code-running judge of MCST (mcst_run.judge, run on every differing pair of OWN-EF seeds). A prospective test of the boundary written after OR-AGG:
aggregation should pay where the candidates can be checked by computation in the session (here: the constraints), unlike OR encodings.
Per seed pair (sa, sb) in (1,2), (3,4), (5,6) and per problem whose two OWN-EF answers differ (the judge's rule), one OWN-EF session
(mcst_run.solve_own, unchanged: submit(s), the solver's own check, the format check) gets the problem plus, per candidate, its submitted answer
and its last two code cells that are not only a submit() call, with their outputs; told either or both may be wrong; it may submit any answer.
Pairs with equal answers are not aggregated (every arm keeps the shared answer).
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_agg.py run <sa> <sb> <seed>   -> results/x44/mcst_AGG<sa><sb>_s<seed>.jsonl (graded by mcst_grade.py)
       python mcst_agg.py score   (MAGG="1,2,49;3,4,49;5,6,49")
Temporary files: every session's sandbox is removed by Tool.close() inside mcst_run.solve_own."""
import json, os, re, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("TIR_ENV", "1")
import mcst_run as MR
R = MR.R
AGG = ("\n\nBelow are two candidate answers to this problem, produced independently by other sessions (their variables do not exist in yours). "
       "They differ, and either or both may be wrong (a candidate may be the word UNSATISFIABLE, which claims that no solution exists). Examine them and "
       "their code, find their errors, combine what is correct in them or correct their mistakes, and determine a correct answer. You may recompute anything.\n{c}")
norm = lambda s: re.sub(r"\s+", "", s or "").upper()


CONTENT = os.environ.get("CONTENT", "code")      # values: each candidate's submitted answer only (2026-11-30, MCST-AGGV)


def cands(a, b):
    out = []
    if CONTENT == "values":
        return "\n".join(f"----- CANDIDATE {i} -----\nSubmitted answer: {(z.get('final') or '(no answer)')[-2500:]}" for i, z in enumerate((a, b), 1)) + "\n----- END OF CANDIDATES -----"
    for i, z in enumerate((a, b), 1):
        cs, os_ = z.get("codes") or [], z.get("outs") or []
        sub = [j for j, c in enumerate(cs) if len(c) > 200 or "submit(" not in c][-2:]
        body = "".join(f"\nCode cell {j + 1} of {len(cs)}:\n```python\n{cs[j][:2000]}\n```\nIts output: {(os_[j] if j < len(os_) else '')[:300]}" for j in sub)
        out.append(f"----- CANDIDATE {i} -----\nSubmitted answer: {(z.get('final') or '(no answer)')[-2500:]}" + body)
    return "\n".join(out) + "\n----- END OF CANDIDATES -----"


def L(s):
    return {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{s}.jsonl"))}


def run(sa, sb, seed):
    A, B = L(sa), L(sb); P = {p["name"]: p for p in MR.problems()}; path = f"{R}/mcst_AGG{'V' if CONTENT == 'values' else ''}{sa}{sb}_s{seed}.jsonl"
    ks = [k for k in sorted(set(A) & set(B) & set(P)) if norm(A[k]["final"]) != norm(B[k]["final"])]
    done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(k):
        try:
            z = MR.solve_own(P[k]["prompt"] + AGG.format(c=cands(A[k], B[k])), "medium", seed * 1000 + zlib.crc32(k.encode()) % 997 + 4100)
        except Exception as e:
            z = {"final": "", "out_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200]}
        z["id"] = k; z["final"] = (z.get("final") or "")[-6000:]; z["codes"] = [c[:3000] for c in z.get("codes", [])]; z["outs"] = [o[:300] for o in z.get("outs", [])]
        return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, k) for k in ks if k not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"MCST-AGG {sa},{sb} s{seed}: {len(Z)} of {len(ks)} differing pairs @ {sum(z['out_tokens'] for z in Z)/len(Z)/1000:.2f}k; finish {dict(collections.Counter(z['finish'][:9] for z in Z))}", flush=True)


def score():
    import tir_score as S
    U = S.U; FIX = bool(os.environ.get("FIX")); runs = [tuple(int(x) for x in r.split(",")) for r in os.environ.get("MAGG", "1,2,49;3,4,49;5,6,49").split(";")]
    G = lambda f: {g["id"]: g for g in map(json.loads, open(f"{R}/{f}.graded.jsonl"))}
    cor = lambda g: bool(g.get("correct_fix", g["correct"]) if FIX else g["correct"])
    P = {p["name"]: p for p in MR.problems()}; typ = lambda k: P[k].get("type") or P[k].get("problem_type") or k.rsplit("_", 1)[0]
    d, dk, util, within, bw, br, kinds, tokA, tokJ = [], [], [], collections.defaultdict(list), collections.Counter(), collections.Counter(), collections.Counter(), [], []
    for sa, sb, seed in runs:
        A, B, GA, GB = L(sa), L(sb), G(f"mcst_OWNEF_s{sa}"), G(f"mcst_OWNEF_s{sb}")
        J = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_judge_s{sa}_{sb}.jsonl"))}
        Z = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_AGG{sa}{sb}_s{seed}.jsonl"))}; GZ = G(f"mcst_AGG{sa}{sb}_s{seed}")
        for k, z in Z.items():
            ca, cb = cor(GA[k]), cor(GB[k]); j = J[k]; pj = cb if j.get("chosen_seed") == sb else ca; pa = cor(GZ[k])
            t = "one-right" if ca != cb else ("both-right" if ca else "both-wrong")
            d.append(100 * (pa - pj)); dk.append(k); tokA.append(z["out_tokens"]); tokJ.append(j["out_tokens"])
            util.append(U(pa, z["out_tokens"]) - U(pj, j["out_tokens"]))
            within[t].append((pa, pj))
            kind = "=A" if norm(z["final"]) == norm(A[k]["final"]) else ("=B" if norm(z["final"]) == norm(B[k]["final"]) else ("UNSAT" if re.search(r"(?i)unsat", z["final"] or "") else "new"))
            kinds[(t, kind, "right" if pa else "wrong")] += 1
    print(f"MCST-AGG runs {runs}, grader {'fixed' if FIX else 'official'}: {len(d)} differing (pair, problem) instances")
    print(f"  DECISIVE AGG − JUDGE accuracy on differing instances, by problem: {S.ci(d, dk)}; by type: {S.ci(d, [typ(k) for k in dk])}")
    print(f"  extra tokens per instance: aggregator {sum(tokA)/len(tokA)/1000:.2f}k, judge {sum(tokJ)/len(tokJ)/1000:.2f}k; utility AGG − JUDGE per instance {S.ci(util, dk)}")
    for t, v in within.items():
        print(f"  {t}: n {len(v)}, AGG right {sum(a for a, _ in v)}, JUDGE right {sum(b for _, b in v)}")
    print("  (pair type, value kind, outcome):", dict(sorted(kinds.items())))


if __name__ == "__main__":
    run(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])) if sys.argv[1] == "run" else score()
