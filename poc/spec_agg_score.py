"""SPEC-AGG scorer (PREREG_DIFF registration + amendment; exploratory): on the 55 fresh-OEIS sequences citing omitted definitions, compare original
prompt seeds 1-3 (tir_oeisf_medium_s1..3) with REF seeds 4-6 (agg/oeisref_REF_s4..6).  Prediction identity = exact equality of the stored pred vector
over all available terms (<= 20, offset as stored); empty / error vectors are invalid and never agree.  pass@1 = mean correctness over 3 attempts;
pass@3 = any correct; plurality = most frequent valid vector, ties resolved uniformly (expected correctness); gain = plurality − pass@1;
agreement = all three valid vectors identical.  Paired bootstrap by sequence.  usage (gs15): python spec_agg_score.py      No files written."""
import json, os, sys, random, collections, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_native as T, oeis_ref as O
P, prompt, grade = T.task("oeisf"); want = sorted(p["id"] for p in P if O.cites(p)); assert len(want) == 55
def load(path):
    rows = [json.loads(l) for l in open(path)]; c = collections.Counter(z["id"] for z in rows if z["id"] in want)
    assert set(c) == set(want) and all(v == 1 for v in c.values()), path
    return {z["id"]: z for z in rows if z["id"] in want}
ORIG = [load(f"{T.R}/tir_oeisf_medium_s{s}.jsonl") for s in (1, 2, 3)]
REF = [load(f"{T.R}/agg/oeisref_REF_s{s}.jsonl") for s in (4, 5, 6)]
def vec(z):
    # audit fix (rloop import audit E-0019, 2026-12-02): run_seq stores execution statuses ("timeout", "error", ...) inside the
    # vector, so identical error vectors used to count as agreement.  Registered rule: a vector with any non-integer entry is invalid.
    p = z.get("pred")
    if not (isinstance(p, list) and p) or not all(re.fullmatch(r"-?\d+", str(x).strip()) for x in p):
        return None
    return tuple(str(x).strip() for x in p)
def stats(A):
    out = {}
    for k in want:
        zs = [a[k] for a in A]; ok = [bool(z["correct"]) for z in zs]; vs = [vec(z) for z in zs]
        valid = [(v, o) for v, o in zip(vs, ok) if v is not None]
        c = collections.Counter(v for v, _ in valid)
        if c:
            top = max(c.values()); cands = [v for v, n in c.items() if n == top]
            right = {v: o for v, o in valid}
            plur = sum(right[v] for v in cands) / len(cands)
        else:
            plur = 0.0
        out[k] = {"p1": sum(ok) / 3, "p3": float(any(ok)), "plur": plur, "agree": float(len(valid) == 3 and len(c) == 1),
                  "tok": sum(int(z["out_tokens"]) for z in zs) / 3}   # audit: a missing token count now fails loudly
    return out
S = {"original (s1-3)": stats(ORIG), "REF (s4-6)": stats(REF)}
for nm, st in S.items():
    m = lambda f: sum(v[f] for v in st.values()) / 55
    print(f"{nm}: pass@1 {100*m('p1'):.1f}%  pass@3 {100*m('p3'):.1f}%  plurality-of-3 {100*m('plur'):.1f}%  gain {100*(m('plur')-m('p1')):+.1f}  agreement {100*m('agree'):.1f}%  tokens/attempt {m('tok')/1000:.2f}k")
rng = random.Random(1)
def boot(f):
    d = [(S["REF (s4-6)"][k][f] - S["REF (s4-6)"][k]["p1"]) - (S["original (s1-3)"][k][f] - S["original (s1-3)"][k]["p1"]) for k in want] if f == "plur" else [S["REF (s4-6)"][k][f] - S["original (s1-3)"][k][f] for k in want]
    b = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(4000)); return sum(d) / len(d), b[100], b[3899]
g, glo, ghi = boot("plur"); a, alo, ahi = boot("agree")
print(f"REF − original: plurality gain difference {100*g:+.1f} [{100*glo:+.1f}, {100*ghi:+.1f}]; agreement difference {100*a:+.1f} [{100*alo:+.1f}, {100*ahi:+.1f}]")
print("H (gain smaller under REF AND agreement higher under REF):", "SUPPORTED (exploratory)" if g < 0 and a > 0 else "NOT SUPPORTED")
