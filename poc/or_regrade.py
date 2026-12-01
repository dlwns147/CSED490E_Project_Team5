"""OR-REGRADE (descriptive correction, 2026-12-01): the OR grader (tir_native.task gw) takes the LAST number inside \\boxed{}, so an exact symbolic
answer such as \\boxed{158/27} or \\boxed{15*sqrt(15)/2} is read as 27 / 2 and marked wrong.  This script re-grades stored S0 attempts with a
fallback that evaluates a symbolic boxed expression (fractions, sqrt, pi, \\frac) with sympy and applies the same RN.correct rule to its value,
then re-does the comparisons that matter: one attempt, ASC-2 (independent stop-at-agreement, PHP's last-non-empty rule), and PHP-OR.
PHP-OR rows keep only parsed numbers (no finals), so PHP cannot be re-graded; we report an UPPER bound for PHP: a PHP row counts right if it was
graded right OR its base attempt was symbolic-and-equal (the hint would then have carried the right value).
Run in poc/ on gs15 (stored rows there).  No temporary files."""
import json, os, sys, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_native as T, tir_score as S, vsimpl_or as V
import sympy as sp


def symval(final):
    m = re.findall(r"\\boxed\{(.*)\}", final or "")
    if not m:
        return None
    s = m[-1]
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = s.replace("\\pi", "pi").replace("\\sqrt", "sqrt").replace("\\cdot", "*").replace("\\times", "*").replace("^", "**").replace("{", "(").replace("}", ")").replace("\\,", "").replace(",", "")
    if not re.search(r"/|sqrt|pi|\*\*", s):
        return None
    try:
        return float(sp.N(sp.sympify(s)))
    except Exception:
        return None


def grader(st):
    os.environ["NLOPT_SET"] = st
    import run_nlopt as RN
    P, prompt, grade = T.task(st); PP = {p["id"]: p for p in P}

    def g(k, final):
        r = grade(PP[k], final or "")
        if r["correct"]:
            return True, r["pred"]
        v = symval(final)
        return (bool(RN.correct(v, PP[k]["gold"])), v) if v is not None else (False, r["pred"])
    return P, PP, grade, g


if __name__ == "__main__":
    seeds = (1, 2, 5); res = collections.defaultdict(list); key = []; flips = collections.Counter()
    for st in V.SETS:
        P, PP, grade, g = grader(st)
        A = {s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))} for s in seeds}
        PH = {z["id"]: z for z in map(json.loads, open(f"{T.R}/agg/php_or_{st}_s71.jsonl"))}
        for k in PH:
            if not all(k in A[s] for s in seeds):
                continue
            old = [grade(PP[k], A[s][k].get("final") or "") for s in seeds]; new = [g(k, A[s][k].get("final")) for s in seeds]
            toks = [int(A[s][k].get("out_tokens") or 0) for s in seeds]
            for s, o, n in zip(seeds, old, new):
                flips[(s, bool(o["correct"]), n[0])] += 1
            for tag, gr in (("old", [(bool(o["correct"]), o["pred"]) for o in old]), ("new", new)):
                vals = [p for _, p in gr]; ok = [c for c, _ in gr]
                ne = lambda v: v is not None and v != ""
                same = lambda a, b: V.same({"one_pred": a}, {"one_pred": b})
                if ne(vals[0]) and ne(vals[1]) and same(vals[0], vals[1]):
                    asc_c, used = ok[1], toks[0] + toks[1]
                else:
                    i = next((j for j in (2, 1, 0) if ne(vals[j])), None); asc_c, used = (ok[i] if i is not None else False), sum(toks)
                res[f"one_{tag}"].append((float(ok[0]), toks[0])); res[f"asc_{tag}"].append((float(asc_c), used))
            ph = PH[k]; base_art = (not old[0]["correct"]) and new[0][0]
            res["php_old"].append((float(ph["correct"]), ph["tokens"])); res["php_upper"].append((float(ph["correct"] or base_art), ph["tokens"]))
            key.append(st)
    n = len(key); print(f"OR-REGRADE: {n} problems (PHP-OR s71 population); re-grade flips per seed (seed, old, new): " + "; ".join(f"{k}: {v}" for k, v in sorted(flips.items()) if k[1] != k[2]))
    for a in ("one_old", "one_new", "asc_old", "asc_new", "php_old", "php_upper"):
        r = res[a]; print(f"  {a:10s} acc {100*sum(x for x,_ in r)/n:.2f}%  tokens {sum(t for _,t in r)/n/1000:.2f}k  U {sum(S.U(*x) for x in r)/n:.2f}")
    for a, b in (("php_old", "one_old"), ("php_upper", "one_new"), ("asc_old", "php_old"), ("asc_new", "php_upper")):
        print(f"  {a} − {b}: accuracy {S.ci([100*(x[0]-y[0]) for x, y in zip(res[a], res[b])], key)}  utility {S.ci([S.U(*x)-S.U(*y) for x, y in zip(res[a], res[b])], key)}")
