"""HINT-PROBE (PREREG_DIFF, 2026-12-01; collab cycle 01, Claude's Idea 2 revised after Codex's review and pre-flight): what does PHP's hint do?
Exploratory hint-response probe (no tool-disabled arm, so no causal claim about execution). One re-solve per arm (equal rounds), the S0 arm of tir_submit
unchanged, the same sampling seed in every arm; prompts differ only in the hint line.
  NONE  no hint;   BASE  "(Hint: The answer is near to <stored base answer>.)" (right or wrong);   PERT  the same sentence with a perturbed base answer.
Perturbation (fixed): parse the base as a number; reject non-numeric / non-finite. Integral values with |v| >= 10: change one non-leading digit (+1 mod 10),
from the last digit leftwards, until the serialized hint is grader-inequivalent to both base and gold. Non-integral values: base x 1.07, else x 0.93,
serialized to 6 decimals, kept only if grader-inequivalent to base and gold. Otherwise no PERT row (a planned skip). Gold never reaches the model.
Population frozen at first run: results/x44/agg/hintprobe_<fam>_ids.json; errors are written as error rows (not dropped); score() refuses to classify
when any planned row is missing. Base correctness comes from the task grader on the stored base final.
Outcome rules (mutually exclusive, applied in this order, on problems with all three arms non-skipped; missing finals = wrong and not equal to the hint):
  COPY   PERT finals equal to the perturbed hint >= 30%, or PERT − NONE <= −10
  CHECK  BASE − NONE > +2, PERT − NONE >= −2, and >= 50% of PERT sessions whose code compares the hinted value (an AST comparison or isclose call whose own operands contain the hinted constant) and whose final differs from it
  IGNORE |BASE − NONE| <= 2 and |PERT − NONE| <= 2
  INCONCLUSIVE otherwise.
usage: TIR_ENV=1 POC_BASE_URL=... python hint_probe.py run <euler|or> <NONE|BASE|PERT> | score     Rows: results/x44/agg/hintprobe_<fam>_<arm>.jsonl
Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, math, os, re, sys, zlib, random, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import run_compute as RC
import ma_effort as M
SEED = 81; HINT = "\n\n(Hint: The answer is near to {h}.)"; ARMS = ("NONE", "BASE", "PERT")
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")
WNUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?(?![\w.])")      # whole numeric tokens only (not inside identifiers)
CMP = re.compile(r"==|!=|<=|>=|(?<![<-])<(?![<=])|(?<![-=>])>(?![>=])|\babs\(|\bassert\b|\bisclose\(")   # a comparison / assertion on the line


def _num(x):
    try:
        v = float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def perturb(base, gold, eq):
    v = _num(base)
    if v is None:
        return None
    if abs(v - round(v)) < 1e-9:
        if abs(round(v)) < 10:
            return None
        s = str(int(round(v))); sign, d = ("-", s[1:]) if s.startswith("-") else ("", s)
        for i in range(len(d) - 1, 0, -1):
            h = sign + d[:i] + str((int(d[i]) + 1) % 10) + d[i + 1:]
            if not eq(h, base) and not eq(h, gold):
                return h
        return None
    for f in (1.07, 0.93):
        h = f"{v * f:.6f}"
        if _num(h) is not None and not eq(h, base) and not eq(h, gold):
            return h
    return None


def _signed_consts(node):
    """numeric constants under node with their sign: -101 is read as -101, not as 101 (fourth pre-flight)"""
    import ast
    out, skip = [], set()
    for n in ast.walk(node):
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)) and isinstance(n.operand, ast.Constant) \
                and isinstance(n.operand.value, (int, float)) and not isinstance(n.operand.value, bool):
            out.append(-n.operand.value if isinstance(n.op, ast.USub) else n.operand.value); skip.add(id(n.operand))
    for n in ast.walk(node):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool) and id(n) not in skip:
            out.append(n.value)
    return out


def hint_tests(codes, h, eq):
    """AST evidence that a session compares the hinted value: an ast.Compare whose own operands contain a numeric constant equal to the hint,
    or a call to isclose(...) with such a constant among its arguments; comments are not code, unrelated statements on the same line do not count.
    Returns the source of each matching expression (kept in the row for audit). Cells that do not parse are skipped."""
    import ast
    out = []
    for c in codes:
        try:
            tree = ast.parse(c)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Compare):
                parts = [node.left] + list(node.comparators)
            elif isinstance(node, ast.Call) and getattr(node.func, "attr", getattr(node.func, "id", "")) == "isclose":
                parts = list(node.args)
            else:
                continue
            consts = [v for part in parts for v in _signed_consts(part)]
            if any(eq(str(v), h) for v in consts):
                try:
                    out.append(ast.unparse(node))        # kept whole: the saved evidence always contains the hinted literal
                except Exception:
                    out.append("<unparse failed>")
    return out


def jobs(fam):
    out = []
    if fam == "euler":
        for st in ("euler", "eulert"):
            P, prompt, _ = T.task(st); B = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s5.jsonl"))}
            for p in P:
                if p["id"] in B:
                    gold = RC.norm(p["answer"]); bf = B[p["id"]].get("final") or ""; b = ans(bf)
                    grade = (lambda g: (lambda p_, final: (lambda a: {"pred": a, "correct": bool(a) and a == g})(ans(final))))(gold)
                    out.append((st, p, prompt, grade, b, gold, lambda u, w: str(u) == str(w), bool(b) and b == gold))
    else:
        import vsimpl_or as V
        allp = []
        for st in V.SETS:
            os.environ["NLOPT_SET"] = st; P, prompt, grade = T.task(st)
            B = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s1.jsonl"))}
            for p in P:
                if p["id"] in B:
                    g0 = grade(p, B[p["id"]].get("final") or "")
                    eq = lambda u, w: V.same({"one_pred": _num(u) if _num(u) is not None else u}, {"one_pred": _num(w) if _num(w) is not None else w})
                    allp.append((st, p, prompt, grade, g0["pred"], p.get("gold"), eq, bool(g0["correct"])))
        assert len(allp) == 2596, f"OR source population is {len(allp)}, registered 2,596"
        rng = random.Random(SEED); by = collections.defaultdict(list)
        for x in sorted(allp, key=lambda x: (x[0], x[1]["id"])):
            by[x[0]].append(x)
        n = len(allp); quota = {st: math.floor(300 * len(L) / n) for st, L in by.items()}
        for st in sorted(by, key=lambda s: -(300 * len(by[s]) / n - quota[s]))[:300 - sum(quota.values())]:
            quota[st] += 1                                     # largest-remainder rounding: exactly 300
        for st, L in sorted(by.items()):
            L = list(L); rng.shuffle(L); out += sorted(L[:quota[st]], key=lambda x: x[1]["id"])
    return out


def run(fam, arm):
    import tir_submit as TS
    J = jobs(fam); idf = f"{T.R}/agg/hintprobe_{fam}_ids.json"; ids = [[j[0], j[1]["id"]] for j in J]
    assert len(J) == {"euler": 170, "or": 300}[fam], f"registered population size not met: {len(J)}"
    if os.path.exists(idf):
        assert json.load(open(idf)) == ids, "population changed since the first run"
    else:
        json.dump(ids, open(idf, "w"))
    path = f"{T.R}/agg/hintprobe_{fam}_{arm}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path) if "error" not in json.loads(l)} if os.path.exists(path) else set()

    def one(j):
        st, p = j[0], j[1]
        try:
            base, gold, eq = j[4], j[5], j[6]
            h = None if arm == "NONE" else (str(base) if arm == "BASE" else perturb(base, gold, eq))
            if arm != "NONE" and (h is None or h == "" or h == "None"):
                return {"set": st, "id": p["id"], "arm": arm, "skipped": True}
            return _row(j, h, TS)
        except Exception as e:
            return {"set": st, "id": p["id"], "arm": arm, "error": repr(e)[:200]}

    def _row(j, h, TS):
        st, p, prompt, grade, base, gold, eq, base_ok = j
        f = TS.solve(prompt(p) + (HINT.format(h=h) if h is not None else ""), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997, "S0", None)
        g = grade(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
        outs = " ".join(f.get("outs") or []); tok_out = WNUM.findall(outs)
        evidence = hint_tests(f.get("codes") or [], h, eq) if h is not None else []
        hint_tested = bool(evidence)
        return {"set": st, "id": p["id"], "arm": arm, "hint": h, "base": base, "base_correct": base_ok, "pred": g["pred"], "correct": bool(g["correct"]),
                "equals_hint": bool(h is not None and g["pred"] is not None and eq(g["pred"], h)),
                "pred_in_outputs": bool(g["pred"] is not None and any(eq(t, g["pred"]) for t in tok_out)),
                "hint_in_code": hint_tested, "hint_evidence": evidence[:5], "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"],
                "codes": [c[:20000] for c in f.get("codes", [])], "outs": [o[:2000] for o in f.get("outs", [])]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in J if (j[0], j[1]["id"]) not in done]):
            fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"HINT-PROBE {fam} {arm}: rows {len(Z)}, skipped {sum(bool(z.get('skipped')) for z in Z)}, errors {sum('error' in z for z in Z)}", flush=True)


def score():
    import tir_score as S
    for fam in ("euler", "or"):
        idf = f"{T.R}/agg/hintprobe_{fam}_ids.json"
        if not os.path.exists(idf):
            continue
        ids = [tuple(x) for x in json.load(open(idf))]; L = {}
        for a in ARMS:
            f = f"{T.R}/agg/hintprobe_{fam}_{a}.jsonl"
            L[a] = {(z["set"], z["id"]): z for z in map(json.loads, open(f)) if "error" not in z} if os.path.exists(f) else {}
        missing = {a: sum(1 for k in ids if k not in L[a]) for a in ARMS}
        if any(missing.values()):
            print(f"HINT-PROBE {fam}: REFUSING to classify, missing rows {missing}"); continue
        ks = [k for k in ids if not any(L[a][k].get("skipped") for a in ARMS)]
        if not ks:
            print(f"HINT-PROBE {fam}: REFUSING, empty intersection"); continue
        acc = lambda a: 100 * sum(L[a][k]["correct"] for k in ks) / len(ks)
        d = lambda a, b: S.ci([100 * (float(L[a][k]["correct"]) - float(L[b][k]["correct"])) for k in ks])
        bn, pn = acc("BASE") - acc("NONE"), acc("PERT") - acc("NONE")
        eqh = 100 * sum(L["PERT"][k]["equals_hint"] for k in ks) / len(ks)
        chk = 100 * sum(L["PERT"][k]["hint_in_code"] and not L["PERT"][k]["equals_hint"] for k in ks) / len(ks)
        lab = ("COPY" if (eqh >= 30 or pn <= -10) else "CHECK" if (bn > 2 and pn >= -2 and chk >= 50) else "IGNORE" if (abs(bn) <= 2 and abs(pn) <= 2) else "INCONCLUSIVE")
        print(f"HINT-PROBE {fam}: {len(ks)} problems (all arms; planned skips {len(ids) - len(ks)}); NONE {acc('NONE'):.1f}%  BASE {acc('BASE'):.1f}%  PERT {acc('PERT'):.1f}%")
        print(f"  BASE − NONE {d('BASE', 'NONE')}   PERT − NONE {d('PERT', 'NONE')}")
        print(f"  PERT finals equal to the perturbed hint {eqh:.1f}%; PERT sessions testing the hinted value in code and ending elsewhere {chk:.1f}%  ->  REGISTERED LABEL: {lab}")
        for a in ARMS:
            print(f"  {a}: median tokens {sorted(L[a][k]['tokens'] for k in ks)[len(ks)//2]/1000:.1f}k, calls {sorted(L[a][k]['calls'] for k in ks)[len(ks)//2]}, "
                  f"final appears in own outputs {sum(L[a][k]['pred_in_outputs'] for k in ks)}, hint value in code {sum(L[a][k].get('hint_in_code', False) for k in ks)}")
        for nm, kk in (("base right", [k for k in ks if L["BASE"][k]["base_correct"]]), ("base wrong", [k for k in ks if not L["BASE"][k]["base_correct"]])):
            if kk:
                print(f"  {nm} ({len(kk)}): " + "  ".join(f"{a} {100*sum(L[a][k]['correct'] for k in kk)/len(kk):.1f}%" for a in ARMS))


if __name__ == "__main__":
    score() if sys.argv[1] == "score" else run(sys.argv[2], sys.argv[3])
