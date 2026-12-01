"""LOSSY-HINT (PREREG_DIFF registration, cycle 15, Codex-2): a lossy channel from the earlier answer H to the re-solve — the hint states only H's
digit count and H mod 9, so H itself can never be copied.  Model: P(A = a | C) ∝ pi(a) exp{kappa log L_C(a) + gamma 1[a satisfies C]}; a raw hint
lets the session ADOPT H (ADOPT-FIT: c_BASE 0.54; HINT-DIST: even absurd values are copied), a lossy one removes adoption and keeps only conditioning.
Arms on the Euler problems of HINT-PROBE whose base answer H is an integer >= 10 (seed 81, the same prompt prefix and harness as the stored arms):
  LOSSY  "(Hint: The answer has {d} digits and leaves remainder {r} when divided by 9.)" from this problem's H
  LCTRL  the same sentence computed from ANOTHER problem's H (a fixed derangement, random.Random(15)) — same format, no information about this answer
Compared with the stored NONE and BASE rows (paired).  Registered readout (fixed before running): LOSSY − LCTRL correctness >= +5 with paired 95% lower
bound > 0 -> the channel carries usable information without copying; and LOSSY vs BASE in utility (U = 100 acc − 0.5 ktok) reported as the
price of removing adoption.  Reported: correctness by base right / wrong, constraint satisfaction of the final, copy of H (should be 0 unless computed),
no-answer rate, tokens, U.
usage (gs15, TIR_ENV=1): python lossy_hint.py run <LOSSY|LCTRL> | score      Rows: results/x44/agg/hintprobe_euler_<arm>.jsonl
Temporary files: tir_submit.solve closes its Tool (sbx_tir_* removed)."""
import json, os, re, sys, zlib, random, collections, time
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hint_probe as HP
T = HP.T
TXT = "\n\n(Hint: The answer has {d} digits and leaves remainder {r} when divided by 9.)"


def _int(v):
    """exact integer parse of a stored answer string (no float round-trip); only positive integers >= 10 are eligible"""
    t = str(v).strip().replace(",", "") if v is not None else ""
    return int(t) if re.fullmatch(r"\d+", t) and int(t) >= 10 else None


def population():
    J = HP.jobs("euler"); assert len(J) == 170
    stored = {(z["set"], z["id"]) for z in map(json.loads, open(f"{T.R}/agg/hintprobe_euler_BASE.jsonl")) if "correct" in z}
    P = [j for j in J if _int(j[4]) is not None and (j[0], j[1]["id"]) in stored]
    keys = [(j[0], j[1]["id"]) for j in P]
    kf = f"{T.R}/agg/lossyhint_ids.json"
    if os.path.exists(kf):
        assert json.load(open(kf)) == [list(k) for k in keys], "LOSSY-HINT population changed since registration"
    else:
        json.dump([list(k) for k in keys], open(kf, "w"))
    perm = keys[:]; rng = random.Random(15)
    while True:
        rng.shuffle(perm)
        if all(a != b for a, b in zip(keys, perm)):
            break
    H = {(j[0], j[1]["id"]): _int(j[4]) for j in P}
    return P, {k: H[p] for k, p in zip(keys, perm)}, H


def channel(h):
    h = abs(h); return len(str(h)), h % 9


def run(arm):
    import tir_submit as TS
    assert os.environ.get("TIR_ENV") == "1"
    P, Hctrl, H = population(); path = f"{T.R}/agg/hintprobe_euler_{arm}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path) if "correct" in json.loads(l)} if os.path.exists(path) else set()
    t0 = time.monotonic(); DEADLINE = float(os.environ.get("LH_DEADLINE_S", 2700))

    def one(j):
        st, p, prompt, grade, base, gold, eq, base_ok = j; k = (st, p["id"])
        if time.monotonic() - t0 > DEADLINE:
            return None
        try:
            d, r = channel(H[k] if arm == "LOSSY" else Hctrl[k])
            f = TS.solve(prompt(p) + TXT.format(d=d, r=r), "medium", HP.SEED * 1000 + zlib.crc32(p["id"].encode()) % 997, "S0", None)
            g = grade(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
            a = _int(g["pred"]) if g["pred"] is not None else None
            return {"set": st, "id": p["id"], "arm": arm, "hint_d": d, "hint_r": r, "base": base, "base_correct": base_ok, "pred": g["pred"], "correct": bool(g["correct"]),
                    "satisfies": bool(a is not None and channel(a) == (d, r)), "equals_base": bool(g["pred"] is not None and eq(g["pred"], base)),
                    "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"], "outs": [o[:2000] for o in f.get("outs", [])], "codes": [c[:20000] for c in f.get("codes", [])]}
        except Exception as e:
            return {"set": st, "id": p["id"], "arm": arm, "error": repr(e)[:200]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in P if (j[0], j[1]["id"]) not in done]):
            if fu.result() is not None:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    print("LOSSY-HINT", arm, "rows", sum(1 for _ in open(path)), flush=True)


def score():
    import math, tir_score as S
    P, _, _ = population(); want = {(j[0], j[1]["id"]) for j in P}
    L = {}
    for a in ("NONE", "BASE", "LOSSY", "LCTRL"):
        rows = [z for z in map(json.loads, open(f"{T.R}/agg/hintprobe_euler_{a}.jsonl")) if "correct" in z and (z["set"], z["id"]) in want]
        c = collections.Counter((z["set"], z["id"]) for z in rows)
        if set(c) != want or any(v != 1 for v in c.values()) or any(not isinstance(z.get("tokens"), (int, float)) or not math.isfinite(z["tokens"]) for z in rows):
            print(f"LOSSY-HINT: INCONCLUSIVE — arm {a} covers {len(c)} / {len(want)} (dups or bad tokens)"); return
        L[a] = {(z["set"], z["id"]): z for z in rows}
    ks = sorted(want); print(f"LOSSY-HINT: {len(ks)} Euler problems with an integer base answer >= 10")
    for grp, sel in (("all", ks), ("base right", [k for k in ks if L["BASE"][k]["base_correct"]]), ("base wrong", [k for k in ks if not L["BASE"][k]["base_correct"]])):
        line = []
        for a in ("NONE", "BASE", "LOSSY", "LCTRL"):
            r = [L[a][k] for k in sel]
            extra = f" sat {sum(bool(z.get('satisfies')) for z in r)} =base {sum(bool(z.get('equals_base', z.get('equals_hint'))) for z in r)}" if a in ("LOSSY", "LCTRL") else ""
            line.append(f"{a} {100*sum(z['correct'] for z in r)/len(r):.1f}% none {sum(z.get('pred') in (None, '') for z in r)}{extra} tok {sum(z['tokens'] for z in r)/len(r)/1000:.2f}k U {sum(S.U(float(z['correct']), z['tokens']) for z in r)/len(r):.2f}")
        print(f"  {grp} ({len(sel)}): " + " | ".join(line))
    d = lambda a, b: [100 * (float(L[a][k]["correct"]) - float(L[b][k]["correct"])) for k in ks]
    u = lambda a, b: [S.U(float(L[a][k]["correct"]), L[a][k]["tokens"]) - S.U(float(L[b][k]["correct"]), L[b][k]["tokens"]) for k in ks]
    lc = S.ci(d("LOSSY", "LCTRL"))
    print(f"  LOSSY − LCTRL {lc}; LOSSY − NONE {S.ci(d('LOSSY', 'NONE'))}; LOSSY − BASE {S.ci(d('LOSSY', 'BASE'))}, utility {S.ci(u('LOSSY', 'BASE'))}")
    m, lo = _boot(d("LOSSY", "LCTRL"))
    print("  REGISTERED:", "LOSSY beats the matched control (usable information without copying, or avoided misinformation from the control: read with LOSSY − NONE)" if m >= 5 and lo > 0 else "NOT SHOWN")


def _boot(d, n=4000):
    rng = random.Random(1); b = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(n)); return sum(d) / len(d), b[int(.025 * n)]


if __name__ == "__main__":
    run(sys.argv[2]) if sys.argv[1] == "run" else score()
