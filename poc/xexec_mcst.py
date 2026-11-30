"""XEXEC (PREREG_DIFF, 2026-11-30): cross-execution of MathConstraint candidates' own check functions on the other candidate's answer (offline, no model).
For each (seed pair, problem) with differing OWN-EF answers (the 503 MCST-AGG instances): from each candidate's session take the code cells that
define functions or import modules (no other statements), find the last defined function whose name contains verify / check / valid, and call it
on each of the two parsed answers in a fresh subprocess (20 s limit). A result is True / False if the call returns a bool or a tuple / list whose
first element is a bool; anything else (exception, time-out, other type) is no result.
usage (gs15 container, the sandbox interpreter): /root/venvs/mcsbx/bin/python xexec_mcst.py run | score
Temporary files: each call writes a script to a TemporaryDirectory that is removed when the call returns."""
import ast, json, os, re, subprocess, sys, tempfile, collections
from concurrent.futures import ThreadPoolExecutor
R = "/NAS/SJ/POSTECH/nlp/results/x44"; OUT = f"{R}/agg/xexec_mcst.jsonl"; PAIRS = ((1, 2), (3, 4), (5, 6))
norm = lambda s: re.sub(r"\s+", "", s or "").upper()
NAME = re.compile(r"(verify|check|valid)", re.I)


def parse(s):
    s = (s or "").strip()
    if re.search(r"(?i)\bunsat", s):
        return "UNSAT"
    for f in (json.loads, ast.literal_eval):
        try:
            v = f(s)
            if isinstance(v, (list, dict)):
                return v
        except Exception:
            pass
    return None


def defs_only(cell):
    """keep the top-level def / import / from / class statements of a cell"""
    try:
        t = ast.parse(cell)
    except SyntaxError:
        return "", []
    keep = [n for n in t.body if isinstance(n, (ast.FunctionDef, ast.Import, ast.ImportFrom, ast.ClassDef))]
    names = [n.name for n in keep if isinstance(n, ast.FunctionDef)]
    return "\n".join(ast.get_source_segment(cell, n) or "" for n in keep), names


def checker(z):
    src, fn = [], None
    for c in z.get("codes") or []:
        s, names = defs_only(c)
        if s:
            src.append(s)
        for n in names:
            if NAME.search(n):
                fn = n
    return ("\n\n".join(src), fn) if fn else (None, None)


RUN = r'''
import json, sys
{src}
ans = json.loads(sys.argv[1])
try:
    r = {fn}(ans)
except TypeError:
    r = None
if isinstance(r, (tuple, list)) and r and isinstance(r[0], bool):
    r = r[0]
print("XRES", json.dumps(r if isinstance(r, bool) else None))
'''


def call(src, fn, ans):
    if src is None or ans is None or ans == "UNSAT":
        return None
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "x.py"); open(p, "w").write(RUN.format(src=src, fn=fn))
        try:
            o = subprocess.run([sys.executable, p, json.dumps(ans)], capture_output=True, text=True, timeout=20, cwd=d).stdout
        except Exception:
            return None
    m = re.findall(r"XRES (.*)", o)
    return json.loads(m[-1]) if m else None


def run():
    jobs = []
    for sa, sb in PAIRS:
        A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{sa}.jsonl"))}; B = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{sb}.jsonl"))}
        for k in sorted(set(A) & set(B)):
            if norm(A[k]["final"]) != norm(B[k]["final"]):
                jobs.append((sa, sb, k, A[k], B[k]))

    def one(j):
        sa, sb, k, a, b = j; (sA, fA), (sB, fB) = checker(a), checker(b); pa, pb = parse(a["final"]), parse(b["final"])
        return {"pair": [sa, sb], "id": k, "fnA": fA, "fnB": fB, "A_on_A": call(sA, fA, pa), "A_on_B": call(sA, fA, pb), "B_on_A": call(sB, fB, pa), "B_on_B": call(sB, fB, pb),
                "unsatA": pa == "UNSAT", "unsatB": pb == "UNSAT"}
    with ThreadPoolExecutor(int(os.environ.get("XW", 8))) as ex, open(OUT, "w") as f:
        for r in ex.map(one, jobs):
            f.write(json.dumps(r) + "\n")
    print("XEXEC rows", len(jobs))


def score():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import tir_score as S
    G = lambda f: {g["id"]: g for g in map(json.loads, open(f"{R}/{f}.graded.jsonl"))}
    X = [json.loads(l) for l in open(OUT)]; c = collections.Counter(); auc = []; arms = collections.defaultdict(list); dk = []
    GR = {s: G(f"mcst_OWNEF_s{s}") for s in range(1, 7)}
    J = {(sa, sb): {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_judge_s{sa}_{sb}.jsonl"))} for sa, sb in PAIRS}
    AG = {(sa, sb): G(f"mcst_AGG{sa}{sb}_s49") for sa, sb in PAIRS}
    for x in X:
        sa, sb = x["pair"]; k = x["id"]; ca, cb = bool(GR[sa][k]["correct"]), bool(GR[sb][k]["correct"])
        passA = [v for v in (x["A_on_A"], x["B_on_A"]) if v is not None]; passB = [v for v in (x["A_on_B"], x["B_on_B"]) if v is not None]
        cross = [v for v in (x["B_on_A"], x["A_on_B"]) if v is not None]
        c["any check ran"] += bool(passA or passB); c["cross result"] += bool(cross)
        okA = bool(passA) and all(passA); okB = bool(passB) and all(passB)
        dec = None
        if passA and passB and okA != okB:
            dec = "A" if okA else "B"
        if x["unsatA"] != x["unsatB"] and (okA if not x["unsatA"] else okB):
            dec = "A" if not x["unsatA"] else "B"       # a candidate object that passes the checks beats an UNSATISFIABLE claim
        t = "one-right" if ca != cb else ("both-right" if ca else "both-wrong")
        if x["B_on_A"] is not None:
            auc.append((x["B_on_A"], ca))
        if x["A_on_B"] is not None:
            auc.append((x["A_on_B"], cb))
        j = J[(sa, sb)][k]; pj = cb if j.get("chosen_seed") == sb else ca; pg = bool(AG[(sa, sb)][k]["correct"])
        px = (ca if dec == "A" else cb) if dec else pj
        arms["JUDGE"].append(pj); arms["AGG"].append(pg); arms["XPICK|judge"].append(px); arms["AGG if decisive else JUDGE"].append(pg if dec else pj)
        dk.append(k)
        c[(t, "decisive" if dec else "not decisive")] += 1
        if dec and t == "one-right":
            c[("decisive one-right pick right", (dec == "A") == ca)] += 1
        c[("decisive" if dec else "not decisive", "AGG−JUDGE")] += int(pg) - int(pj)
    pos = [v for v, y in auc if y]; neg = [v for v, y in auc if not y]
    a = (sum(1.0 if p and not n else 0.5 if p == n else 0.0 for p in pos for n in neg) / max(1, len(pos) * len(neg)))
    print(f"XEXEC: {len(X)} instances; " + "; ".join(f"{k}: {v}" for k, v in sorted(c.items(), key=str)))
    print(f"  AUROC of 'passes the other candidate's check' for correctness: {a:.3f} (n {len(auc)}: right {len(pos)}, wrong {len(neg)}; pass rate right {sum(pos)/max(1,len(pos)):.2f}, wrong {sum(neg)/max(1,len(neg)):.2f})")
    for nm, v in arms.items():
        print(f"  {nm:26s} {100*sum(v)/len(v):.1f}%  − JUDGE {S.ci([100*(p - q) for p, q in zip(v, arms['JUDGE'])], dk)}")


if __name__ == "__main__":
    run() if sys.argv[1] == "run" else score()
