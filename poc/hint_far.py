"""HINT-DIST (PREREG_DIFF registration, cycle 14b): is the wrong-hint gain on Euler carried by the hint's CLOSENESS (content) or by being given
ANY number (commitment / fallback)?  Theory: Q(a | h) = c_d 1[a = h] + (1 - c_d) pi^h(a), pi^h(Y) = pi(Y) + kappa_d (1 - pi(Y)); ADOPT-FIT found
the near-wrong hint (PERT, a one-digit edit of the base answer) raises correct recomputation beyond the adoption-only model (66.9% vs 49.1%).
New arm FAR: the same hint sentence with a far value — the base answer x 1000 + 7 (integers) or x 1000 (non-integers), never equal to the base or
the gold — on exactly the 127 Euler problems where PERT exists, same prompt template, same seed 81 and harness as the stored NONE / BASE / PERT rows.
Registered readout (fixed before running): kappa is distance-driven if PERT − FAR correctness >= +5 points with paired 95% lower bound > 0;
"any number helps" if FAR − NONE >= +5 with lower bound > 0 and PERT − FAR not shown; neither -> no hint-content effect separable at this n.
Reported: correctness, copy rate (final == hint), no-answer rate, tokens, U per arm, split by base right / wrong.
usage (gs15, TIR_ENV=1): python hint_far.py run <half 0|1> | score     Rows: results/x44/agg/hintprobe_euler_FAR_h<half>.jsonl
Temporary files: tir_submit.solve closes its Tool (sbx_tir_* removed) in a finally block."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hint_probe as HP
T = HP.T


def far(base, gold, eq):
    v = HP._num(base)
    if v is None:
        return None
    h = str(int(round(v)) * 1000 + 7) if abs(v - round(v)) < 1e-9 else f"{v * 1000:.6f}"
    return None if eq(h, base) or eq(h, gold) else h


def population():
    J = HP.jobs("euler"); assert len(J) == 170
    P = [j for j in J if HP.perturb(j[4], j[5], j[6]) is not None and far(j[4], j[5], j[6]) is not None]
    stored = {(z["set"], z["id"]) for z in map(json.loads, open(f"{T.R}/agg/hintprobe_euler_PERT.jsonl")) if "correct" in z}
    P = [j for j in P if (j[0], j[1]["id"]) in stored]; assert len(P) == 127, len(P)
    return P


def run(half):
    import tir_submit as TS
    P = population()[half::2]; path = f"{T.R}/agg/hintprobe_euler_FAR_h{half}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path) if "error" not in json.loads(l)} if os.path.exists(path) else set()

    def one(j):
        st, p, prompt, grade, base, gold, eq, base_ok = j
        try:
            h = far(base, gold, eq)
            f = TS.solve(prompt(p) + HP.HINT.format(h=h), "medium", HP.SEED * 1000 + zlib.crc32(p["id"].encode()) % 997, "S0", None)
            g = grade(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
            return {"set": st, "id": p["id"], "arm": "FAR", "hint": h, "base": base, "base_correct": base_ok, "pred": g["pred"], "correct": bool(g["correct"]),
                    "equals_hint": bool(g["pred"] is not None and eq(g["pred"], h)), "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"],
                    "codes": [c[:20000] for c in f.get("codes", [])], "outs": [o[:2000] for o in f.get("outs", [])]}
        except Exception as e:
            return {"set": st, "id": p["id"], "arm": "FAR", "error": repr(e)[:200]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in P if (j[0], j[1]["id"]) not in done]):
            fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    print("HINT-DIST FAR half", half, "rows", sum(1 for _ in open(path)), flush=True)


def score():
    import random, tir_score as S
    want = {(j[0], j[1]["id"]) for j in population()}
    L = {a: {(z["set"], z["id"]): z for z in map(json.loads, open(f"{T.R}/agg/hintprobe_euler_{a}.jsonl")) if "correct" in z} for a in ("NONE", "BASE", "PERT")}
    F = [json.loads(l) for h in (0, 1) for l in open(f"{T.R}/agg/hintprobe_euler_FAR_h{h}.jsonl")]
    errs = [z for z in F if "error" in z]; L["FAR"] = {(z["set"], z["id"]): z for z in F if "correct" in z}
    if set(L["FAR"]) != want or errs or any(z.get("tokens") is None for z in L["FAR"].values()):
        print(f"HINT-DIST: INCONCLUSIVE — FAR rows {len(L['FAR'])} / 127, errors {len(errs)}"); return
    ks = sorted(want)
    for grp, sel in (("all", ks), ("base right", [k for k in ks if L["BASE"][k]["base_correct"]]), ("base wrong", [k for k in ks if not L["BASE"][k]["base_correct"]])):
        line = []
        for a in ("NONE", "BASE", "PERT", "FAR"):
            r = [L[a][k] for k in sel]
            line.append(f"{a} {100*sum(z['correct'] for z in r)/len(r):.1f}% copy {sum(bool(z.get('equals_hint')) for z in r)} none {sum(z.get('pred') in (None, '') for z in r)} tok {sum(z['tokens'] for z in r)/len(r)/1000:.2f}k U {sum(S.U(float(z['correct']), z['tokens']) for z in r)/len(r):.2f}")
        print(f"HINT-DIST {grp} ({len(sel)}): " + " | ".join(line))
    d = lambda a, b: [100 * (float(L[a][k]["correct"]) - float(L[b][k]["correct"])) for k in ks]
    pf, fn = S.ci(d("PERT", "FAR")), S.ci(d("FAR", "NONE"))
    lo = lambda s: float(s.split("[")[1].split(",")[0])
    mp, mf = sum(d("PERT", "FAR")) / 127, sum(d("FAR", "NONE")) / 127
    print(f"  PERT − FAR {pf};  FAR − NONE {fn};  PERT − NONE {S.ci(d('PERT', 'NONE'))}")
    v = ("DISTANCE-DRIVEN (content)" if mp >= 5 and lo(pf) > 0 else "ANY NUMBER HELPS" if mf >= 5 and lo(fn) > 0 else "NO SEPARABLE HINT-CONTENT EFFECT")
    print("  REGISTERED:", v)


if __name__ == "__main__":
    run(int(sys.argv[2])) if sys.argv[1] == "run" else score()
