"""MENU-PROBE (PREREG_DIFF, 2026-12-01; collab cycle 02a — the automatic half of Codex's oracle-family probe, host/collab/proposals/c02_decision_by_codex.md):
does showing a generic menu of reduction families help the model on the never-right Project Euler problems?
Arms (one round each, same sampling seed per problem, S0 arm of tir_submit unchanged, the stored seed-5 base answer as PHP's hint in both):
  P  PHP hint + the reduction-artifact instruction;   M  P + the frozen generic family menu (Codex's eight families) and an instruction to choose one or none.
Both arms must end with the same REDUCTION block (FAMILY / REDUCTION / JUSTIFICATION / COMPLEXITY) in the final message; it is stored for a later blind audit
(the oracle arm O and the validity endpoint need an independent human labeller and are not part of this run).
Population (frozen at first run): the 57 problems never right in S0 seeds 1–6, plus 19 controls from the other 113: base (seed 5) wrong and right in at least one
of seeds 1–4 or 6; matched greedily, in a fixed order, on set (euler / eulert), size band of the largest number in the statement (<= 1e6, <= 1e9, > 1e9) and the
tercile of the base attempt's tokens; ties broken by problem id. Topic matching (Codex's request) is not done (no frozen topic labels) — stated.
usage: TIR_ENV=1 POC_BASE_URL=... python menu_probe.py run <P|M>   |   python menu_probe.py score     Rows: results/x44/agg/menuprobe_<arm>.jsonl
Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, math, os, re, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import run_compute as RC
import ma_effort as M_
SEED = 91; HINT = "\n\n(Hint: The answer is near to {h}.)"
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M_.ans(f or "") or "")
FAMILIES = ["Divisor decomposition / Dirichlet convolution", "Generating functions / coefficient extraction", "Finite-state compression / transfer matrices",
            "Structural recurrence / recursive block decomposition", "Bijection / arithmetic or geometric parametrization", "Inclusion-exclusion / subset transforms",
            "Game-state quotient / exact minimax decomposition", "Linear or spectral equations for stochastic or numerical quantities"]
ARTIFACT = ("\n\nBefore you call submit, run one python cell that assigns your reduction to a variable, exactly in this form:\n"
            'REDUCTION = """FAMILY: <the reduction family you used, or none>\nREDUCTION: <the identity, characterization or decomposition that makes the asked size computable>\n'
            'JUSTIFICATION: <why it holds on the whole asked domain>\nCOMPLEXITY: <time and memory at the asked size>"""')
ART_RE = re.compile(r'REDUCTION\s*=\s*(?:r|R)?("""|\'\'\')(.*?)\1', re.S)
MENU = ("\n\nProblems like this are usually solved by reducing them to one of these generic families (none may apply):\n" + "\n".join(f"- {f}" for f in FAMILIES) +
        "\nDecide which family applies before computing, and name it in FAMILY.")
def BAND(txt):
    """size band of the largest number stated: plain integers (with thousands separators) and powers 10^k / 10^{k} / a\\times 10^{k}"""
    txt = re.sub(r"(?<=\d)(?:\\,|\\ |\s|,)(?=\d{3}(?!\d))", "", txt)          # thousands separators: \\, , "\\ ", space, comma
    vals = [int(x) for x in re.findall(r"\d{4,}", txt)]
    vals += [10 ** int(k) for k in re.findall(r"10\s*\^\s*\{?\s*(\d+)", txt)]
    m = max(vals or [0])
    return 0 if m <= 10**6 else 1 if m <= 10**9 else 2


def population():
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    P = {(st, p["id"]): p for st in ("euler", "eulert") for p in RC.problems(st)}
    hist = collections.defaultdict(dict)
    for st in ("euler", "eulert"):
        for s in range(1, 7):
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); k = (st, z["id"])
                if s not in hist[k]:
                    hist[k][s] = (ans(z.get("final")), int(z.get("out_tokens") or 0))
    ks = [k for k in sorted(hist) if len(hist[k]) == 6]
    assert len(ks) == 170 and len(hist) == 170, f"incomplete histories: {len(ks)} of {len(hist)}"
    right = lambda k, s: bool(hist[k][s][0]) and hist[k][s][0] == gold[k]
    never = [k for k in ks if not any(right(k, s) for s in range(1, 7))]
    assert len(never) == 57, f"never-right population is {len(never)}, registered 57"
    pool = [k for k in ks if k not in never and not right(k, 5) and any(right(k, s) for s in (1, 2, 3, 4, 6))]
    toks = sorted(hist[k][5][1] for k in ks); terc = lambda t: 0 if t <= toks[len(toks) // 3] else 1 if t <= toks[2 * len(toks) // 3] else 2
    key = lambda k: (k[0], BAND(P[k]["problem"]), terc(hist[k][5][1]))
    target = collections.Counter(key(k) for k in never); controls = []; avail = sorted(pool)
    # 19 controls: one per 3 residue problems, allocated to keys in proportion to the residue's key counts (largest remainder), greedy within key
    want = {kk: 19 * c / 57 for kk, c in target.items()}; base = {kk: math.floor(v) for kk, v in want.items()}
    for kk in sorted(want, key=lambda x: -(want[x] - base[x]))[:19 - sum(base.values())]:
        base[kk] += 1
    for kk in sorted(base):
        cand = [k for k in avail if key(k) == kk][:base[kk]]; controls += cand; avail = [k for k in avail if k not in cand]
    short = 19 - len(controls)
    for kk in sorted(base):                                      # unfilled slots: the nearest available key by an explicit distance (set 10, band 3, tercile 1), ties by id
        need = base[kk] - sum(1 for k in controls if key(k) == kk)
        for _ in range(max(0, need)):
            if not avail:
                break
            k = min(avail, key=lambda k: (10 * (k[0] != kk[0]) + 3 * abs(key(k)[1] - kk[1]) + abs(key(k)[2] - kk[2]), k[1])); controls.append(k); avail.remove(k)
    assert len(controls) == 19, f"controls {len(controls)}"
    return never, controls, gold, P, hist, key


def run(arm):
    import tir_submit as TS
    never, controls, gold, P, hist, key = population()
    ids = [list(k) + [g, hist[k][5][0] or "unknown", list(key(k))] for g, L in (("never", never), ("control", controls)) for k in L]   # frozen: hint and matching inputs too
    idf = f"{T.R}/agg/menuprobe_ids.json"
    if os.path.exists(idf):
        assert json.load(open(idf)) == ids, "population changed since the first run"
    else:
        json.dump(ids, open(idf, "w"))
    path = f"{T.R}/agg/menuprobe_{arm}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path) if "error" not in json.loads(l)} if os.path.exists(path) else set()
    prompts = {st: T.task(st)[1] for st in ("euler", "eulert")}

    def one(row):
        st, pid, grp, hint, _key = row; k = (st, pid)
        try:
            q = prompts[st](P[k]) + HINT.format(h=hint) + (MENU if arm == "M" else "") + ARTIFACT
            f = TS.solve(q, "medium", SEED * 1000 + zlib.crc32(pid.encode()) % 997, "S0", None)
            a = ans(f["final"]) if f["finish"] == "submitted" else ""
            arts = [m.group(2) for c in (f.get("codes") or []) for m in ART_RE.finditer(c)]
            art = arts[-1:] ; fam = re.findall(r"FAMILY:\s*(.+)", art[0]) if art else []
            return {"set": st, "id": pid, "group": grp, "arm": arm, "pred": a, "correct": bool(a) and a == gold[k], "family": fam[-1].strip()[:120] if fam else "",
                    "artifact": art[0] if art else "", "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"], "final": (f.get("final") or "")[-6000:]}
        except Exception as e:
            return {"set": st, "id": pid, "group": grp, "arm": arm, "error": repr(e)[:200]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, r) for r in ids if (r[0], r[1]) not in done]):
            fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"MENU-PROBE {arm}: rows {len(Z)}, errors {sum('error' in z for z in Z)}, right {sum(z.get('correct', False) for z in Z)}", flush=True)


def score():
    from math import comb
    ids = [tuple(x[:3]) for x in json.load(open(f"{T.R}/agg/menuprobe_ids.json"))]
    L = {a: {(z["set"], z["id"]): z for z in map(json.loads, open(f"{T.R}/agg/menuprobe_{a}.jsonl")) if "error" not in z} for a in ("P", "M")}
    miss = {a: sum(1 for st, pid, _ in ids if (st, pid) not in L[a]) for a in L}
    if any(miss.values()):
        print("MENU-PROBE: REFUSING, missing rows", miss); return
    for grp in ("never", "control"):
        ks = [(st, pid) for st, pid, g in ids if g == grp]
        p, m = (sum(L[a][k]["correct"] for k in ks) for a in ("P", "M"))
        b = sum(L["M"][k]["correct"] and not L["P"][k]["correct"] for k in ks); c = sum(L["P"][k]["correct"] and not L["M"][k]["correct"] for k in ks)
        pv = sum(comb(b + c, i) for i in range(b, b + c + 1)) / 2 ** (b + c) if b + c else 1.0      # one-sided exact McNemar, M > P
        verdict = ("SHOWN (M > P)" if (pv <= 0.05 and b - c >= 4) else "benefit not demonstrated under this protocol") if grp == "never" else "(controls, reported)"
        print(f"MENU-PROBE {grp} ({len(ks)}): P right {p}, M right {m}; discordant M-only {b}, P-only {c}; one-sided exact McNemar p = {pv:.3f} -> {verdict}")
        for a in ("P", "M"):
            fams = collections.Counter(L[a][k]["family"].split("/")[0].strip()[:40] or "(none)" for k in ks)
            print(f"  {a}: median tokens {sorted(L[a][k]['tokens'] for k in ks)[len(ks)//2]/1000:.1f}k, artifacts {sum(bool(L[a][k]['artifact']) for k in ks)}, families {dict(fams.most_common(5))}")


if __name__ == "__main__":
    score() if sys.argv[1] == "score" else run(sys.argv[2])
