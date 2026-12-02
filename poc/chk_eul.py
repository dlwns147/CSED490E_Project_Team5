"""CHK-EUL (rloop E-0045, locked by the operator delegate after six S1 iterations failed to lock; claims C-0035 / C-0046 / C-0047).
Method PoC: an execution-based CHECKER for confident wrong answers, head-to-head with measured baselines on Project Euler (170 problems).

Method CHK (per problem, base attempt b, re-solve attempt r):
  1. take the base attempt b (a stored S0 attempt; its tokens are charged);
  2. CHECK: gpt-oss-120b, S0 tool arm, sees the problem, the base attempt's final answer and its last code blocks, and is told to TEST the answer
     without re-solving at full size (small-instance brute force against the same method, invariants, independent recomputation of a reduced
     case); it ends with \\boxed{PASS} or \\boxed{FAIL}.  Its tokens are charged.  No answer key is shown;
  3. if FAIL (or no verdict): pay for the re-solve attempt r (a stored independent S0 attempt of another seed: distributionally a fresh attempt)
     and answer with r if r has an answer, else b; if PASS: answer with b.
Model (C-0046 form):  E[U_CHK - U_ONE] = 100*[P(Y1=0, Y2=1, FAIL) - P(Y1=1, Y2=0, FAIL)] - E[c_check] - E[c_2 * 1{FAIL}].
Arms (paired by problem):
  ONE  = base attempt;  ASC-2 = stop-at-agreement on (b, r, third seed), stored;  PHP = stored php_eul_s73 (base seed 5);  CHK.
  Rotations: base seed s, re-solve seed s+1 (s = 1..6, wrapping 6 -> 1); the checker runs once per (problem, base seed) = 1,020 checks.
  The PHP comparison uses the rotation whose base equals PHP's base (s = 5, r = 6).
Registered reads (problem-clustered paired bootstrap, B = 20000, seed 20261203; utility U = 100*acc - 0.5*ktok, every stage charged):
  PRIMARY   CHK - PHP utility and accuracy on rotation 5 (n = 170);  CHK - ONE and CHK - ASC-2 utility averaged over the 6 rotations.
  Decision: CHK beats PHP if the 95% lower limit of CHK - PHP utility > 0; NOT SHOWN otherwise (with the MDE 2.80*SD/sqrt(170) reported,
  so 'not shown' is labelled IMPRECISE when the MDE exceeds |point| + 2 U).
  MECHANISM (descriptive): checker TPR = P(FAIL | base wrong), FPR = P(FAIL | base right), mean checker tokens, the decomposition above,
  verdict-missing rate, finish reasons; per-problem difficulty from the 6 stored seeds (p_hat) vs FAIL rate (inverted-U of C-0046).
Known-answer check (before the run, no model): the scorer on synthetic rows with a planted perfect checker reproduces the analytic gain
  100*P(Y1=0,Y2=1) - E[c_check] - E[c_2*1{Y1=0}] exactly, and a FAIL-always checker reproduces ONE-then-switch accounting.
usage (gs15): TIR_ENV=1 POC_BASE_URL=... python chk_eul.py run <shard> <nshards> | python chk_eul.py ka | python chk_eul.py score
Rows: results/x44/agg/chk_eul_s81_<shard>.jsonl.  Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, glob, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import run_compute as RC
import ma_effort as M
SEED = 81
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")
U = lambda y, t: 100.0 * y - 0.5 * t / 1000.0
CHECK = ("You are checking a proposed answer to the problem below. Do NOT re-solve the problem at full size. Instead, TEST the proposed answer: "
         "for example, write a brute-force solver for a small instance of the same problem and compare it with the method in the code below run on "
         "that small instance, check invariants or bounds the answer must satisfy, or recompute a reduced case independently. Use the python tool. "
         "If any test contradicts the proposed answer or its method, end with \\boxed{{FAIL}}; if the tests support it, end with \\boxed{{PASS}}.\n\n"
         "PROBLEM:\n{problem}\n\nPROPOSED FINAL ANSWER: {answer}\n\nCODE THAT PRODUCED IT (last blocks):{code}")


def code_block(codes, outs):
    sub = [j for j, c in enumerate(codes or []) if len(c) > 200 or "submit(" not in c][-2:]
    return "".join(f"\n```python\n{codes[j][:2500]}\n```\nIts output: {((outs or [''])[j] if j < len(outs or []) else '')[:300]}" for j in sub) or "\n(no code)"


def stored():
    A = collections.defaultdict(dict)
    for st in ("euler", "eulert"):
        for s in range(1, 7):
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); A[(st, z["id"])][s] = z
    return A


def run(shard, nsh):
    import tir_submit as TS
    A = stored(); jobs = []
    for st in ("euler", "eulert"):
        P, _, _ = T.task(st)
        jobs += [(st, p, s) for p in P for s in range(1, 7) if s in A[(st, p["id"])]]
    jobs = jobs[shard::nsh]; path = f"{T.R}/agg/chk_eul_s{SEED}_{shard}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"], json.loads(l)["base"]) for l in open(path)} if os.path.exists(path) else set()

    def one(j):
        st, p, s = j; b = A[(st, p["id"])][s]; a = ans(b.get("final"))
        q = CHECK.format(problem=p["problem"], answer=a or "(no answer)", code=code_block(b.get("codes"), b.get("outs")))
        f = TS.solve(q, "medium", SEED * 1000 + zlib.crc32(f"{p['id']}|{s}".encode()) % 997, "S0", None)
        txt = RC.boxed(f.get("final") or "").strip().upper()
        v = "FAIL" if "FAIL" in txt else "PASS" if "PASS" in txt else ""
        return {"set": st, "id": p["id"], "base": s, "verdict": v, "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"],
                "final": (f.get("final") or "")[-1500:]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"], j[2]) not in done]):
            try:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
            except Exception as e:
                print("ERROR row", repr(e)[:200], flush=True)
    print(f"CHK-EUL shard {shard}: {sum(1 for _ in open(path))} rows", flush=True)


def arms(rows_b, rows_r, rows_3, v, ct, gold):
    """utilities of ONE, ASC-2 and CHK for one (problem, rotation)"""
    yb, yr, y3 = [bool(ans(z.get("final"))) and ans(z.get("final")) == gold for z in (rows_b, rows_r, rows_3)]
    ab, ar, a3 = [ans(z.get("final")) for z in (rows_b, rows_r, rows_3)]
    tb, tr, t3 = [int(z["out_tokens"]) for z in (rows_b, rows_r, rows_3)]
    one = U(yb, tb)
    asc = U(yr, tb + tr) if ab and ar and ab == ar else U(next((y for y, a in ((y3, a3), (yr, ar), (yb, ab)) if a), False), tb + tr + t3)
    fail = v != "PASS"
    ychk = (yr if ar else yb) if fail else yb
    chk = U(ychk, tb + ct + (tr if fail else 0))
    return one, asc, chk, yb, yr, fail, ychk


def boot(d, keys, seed=20261203, B=20000):
    cl = collections.defaultdict(list)
    for x, k in zip(d, keys):
        cl[k].append(x)
    ks = list(cl); S = np.array([sum(cl[k]) for k in ks]); N = np.array([len(cl[k]) for k in ks], float)
    idx = np.random.default_rng(seed).integers(0, len(ks), (B, len(ks)), dtype=np.int32); m = S[idx].sum(1) / N[idx].sum(1)
    return float(np.mean(d)), float(np.quantile(m, .025)), float(np.quantile(m, .975)), float(np.std([np.mean(cl[k]) for k in ks]))


def score():
    A = stored(); gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    V = {(z["set"], z["id"], z["base"]): z for f in glob.glob(f"{T.R}/agg/chk_eul_s{SEED}_*.jsonl") for z in map(json.loads, open(f))}
    want = {(k[0], k[1], s) for k in gold for s in range(1, 7)}
    if set(V) != want:
        print(f"CHK-EUL: INCOMPLETE ({len(V)} of {len(want)} checks)"); return
    PHP = {(z["set"], z["id"]): z for f in glob.glob(f"{T.R}/agg/php_eul_s73_*.jsonl") for z in map(json.loads, open(f))}
    rot = collections.defaultdict(list); keys = []; mech = collections.Counter(); ctok = []
    p5 = []
    for k in sorted(gold):
        for s in range(1, 7):
            r = s % 6 + 1; t3 = r % 6 + 1; v = V[(k[0], k[1], s)]
            one, asc, chk, yb, yr, fail, ychk = arms(A[k][s], A[k][r], A[k][t3], v["verdict"], int(v["tokens"]), gold[k])
            rot["CHK-ONE"].append(chk - one); rot["CHK-ASC"].append(chk - asc); keys.append(k)
            mech[("wrong" if not yb else "right", "FAIL" if fail else "PASS")] += 1; mech["no verdict"] += v["verdict"] == ""; ctok.append(int(v["tokens"]))
            mech[("rescue" if (not yb and yr and fail) else "harm" if (yb and not yr and fail) else "")] += 1
            if s == 5:
                ph = PHP[k]; p5.append((chk - U(ph["correct"], ph["tokens"]), 100 * (ychk - ph["correct"]), chk, one))
    for name in ("CHK-ONE", "CHK-ASC"):
        m, lo, hi, sd = boot(rot[name], keys)
        print(f"  {name} utility (6 rotations, problem-clustered): {m:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    k5 = sorted(gold)
    m, lo, hi, sd = boot([x[0] for x in p5], k5); mde = 2.80 * sd / np.sqrt(len(k5))
    ma, la, ha, _ = boot([x[1] for x in p5], k5)
    verdict = "CHK BEATS PHP" if lo > 0 else ("NOT SHOWN — IMPRECISE (MDE %.1f U)" % mde if mde > abs(m) + 2 else "NOT SHOWN")
    print(f"  PRIMARY CHK - PHP (base seed 5, n = {len(k5)}): utility {m:+.2f} [{lo:+.2f}, {hi:+.2f}], accuracy {ma:+.2f} [{la:+.2f}, {ha:+.2f}]; MDE {mde:.1f} U -> {verdict}")
    nw = mech[("wrong", "FAIL")] + mech[("wrong", "PASS")]; nr = mech[("right", "FAIL")] + mech[("right", "PASS")]
    print(f"  mechanism: TPR P(FAIL|base wrong) {mech[('wrong', 'FAIL')] / max(nw, 1):.3f} ({nw} wrong bases); FPR P(FAIL|base right) {mech[('right', 'FAIL')] / max(nr, 1):.3f} ({nr}); "
          f"no verdict {mech['no verdict']}; rescues {mech['rescue']}, harms {mech['harm']}; checker tokens mean {np.mean(ctok) / 1000:.2f}k, p90 {np.percentile(ctok, 90) / 1000:.1f}k")


def ka():
    """scorer known-answer test on synthetic rows: perfect checker and FAIL-always checker, exact accounting"""
    rng = np.random.default_rng(1); ok = True
    for mode in ("perfect", "always"):
        tot = []; ana = []
        for i in range(2000):
            g = "7"; rows = [{"final": "\\boxed{%s}" % (g if rng.random() < 0.5 else "8"), "out_tokens": int(rng.integers(1000, 9000))} for _ in range(3)]
            yb = rows[0]["final"].endswith("{7}"); v = ("FAIL" if not yb else "PASS") if mode == "perfect" else "FAIL"; ct = 2000
            one, asc, chk, yb_, yr, fail, _ = arms(rows[0], rows[1], rows[2], v, ct, g)
            tot.append(chk - one)
            if mode == "perfect":
                ana.append(100 * ((not yb) and yr) - 0.5 * ct / 1000 - 0.5 * rows[1]["out_tokens"] / 1000 * (not yb))
            else:
                ana.append(100 * (yr - yb) - 0.5 * ct / 1000 - 0.5 * rows[1]["out_tokens"] / 1000)
        d = abs(np.mean(tot) - np.mean(ana)); ok &= d < 1e-9
        print(f"KA {mode}: scorer {np.mean(tot):+.4f} vs analytic {np.mean(ana):+.4f} (diff {d:.1e})")
    print("KA:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    a = sys.argv
    {"run": lambda: run(int(a[2]), int(a[3])), "score": score, "ka": ka}[a[1]]()
