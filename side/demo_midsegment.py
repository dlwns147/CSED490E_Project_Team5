"""A small executable walkthrough of the existing geometry proof pipeline.

From the repository root:
    python side/demo_midsegment.py

Artifacts go to ignored side/local/midsegment_demo/. No LLM or GPU is used.
The DSL is supplied by hand. Lean code is exported, not compiled.
"""
from __future__ import annotations
import copy
import json
import os
from pathlib import Path

os.environ["GT_STRICT"] = "1"
for option in ("GT_SQ", "GT_NOREAD"):
    os.environ.pop(option, None)

import numpy as np
import geo_closure as GC
import geo_check as CK
import geo_lean as GL
import kit_h409 as KIT

OUT = Path(__file__).resolve().parent / "local/midsegment_demo"
DSL = ("a b c = triangle a b c; "
       "d = midpoint d a b; "
       "e = midpoint e a c ? para d e b c")


def draw(coords):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans"})
    fig, ax = plt.subplots(figsize=(7.2, 5.5), layout="constrained")
    points = {k: np.asarray(v) for k, v in coords.items()}
    triangle = np.array([points[k] for k in ("a", "b", "c", "a")])
    ax.plot(triangle[:, 0], triangle[:, 1], color="#334155", linewidth=2)
    for first, second, color, width in (("b", "c", "#d97706", 3.5),
                                       ("d", "e", "#0284c7", 3.5)):
        p, q = points[first], points[second]
        ax.plot([p[0], q[0]], [p[1], q[1]], color=color, linewidth=width)
    offsets = {"a": (-14, -17), "b": (10, -8), "c": (0, 12),
               "d": (9, -17), "e": (-19, 2)}
    for name, p in points.items():
        ax.scatter(*p, s=45, color="#0f172a", zorder=4)
        ax.annotate(name.upper(), p, xytext=offsets[name],
                    textcoords="offset points", weight="bold", fontsize=15)
    ax.set_title("Midsegment theorem: DE is parallel to BC", pad=20, weight="bold")
    ax.text(0.5, -0.04, "D = midpoint(A, B)    E = midpoint(A, C)",
            transform=ax.transAxes, ha="center", color="#475569")
    ax.set_aspect("equal")
    ax.margins(0.18)
    ax.axis("off")
    fig.savefig(OUT / "figure.png", dpi=160, facecolor="white")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    np.random.seed(0)

    # 1. A hand-written formal statement; no model translation is claimed.
    (OUT / "statement.txt").write_text(DSL + "\n", encoding="utf-8")

    # 2. The same figure builder used by the project.
    names, xy, facts, goals = GC.figure(DSL, seed=0)
    coords = dict(zip(names, xy))
    goal = goals[0]
    numeric_goal = KIT.fact_ok(goal, coords)

    # 3. Observe the closure before and after deduction.
    engine = GC.build(names, xy, facts, timeout=10, seed=0)
    before = bool(engine.holds(*goal) and engine.zgoal(goal))
    proved, rounds = engine.run(goal)

    # 4. The standard one-problem harness, with no extra auxiliary candidates.
    row = {"id": "midsegment", "tag": "demo", "sample": 0, "dsl": DSL}
    run = GC.one(row, k=0, timeout=10, proofs=str(OUT), fresh=8)
    proof_path = OUT / "demo_midsegment_0_k0.txt"

    # 5. Recover a certificate from the proof file.
    cert_path = OUT / "midsegment.cert.json"
    GC.cert_file(str(proof_path), str(cert_path))
    cert = json.loads(cert_path.read_text())

    # 6. Independent exact checker + binding to the DSL + fresh figures.
    # CK.check mutates its input, so every check receives a separate copy.
    checked = CK.check(copy.deepcopy(cert))
    binding = KIT.bound(copy.deepcopy(cert), DSL)
    built, held = KIT.fresh(copy.deepcopy(cert), n=8)

    # 7. Negative control: claim perpendicularity with the parallelism proof.
    bad = copy.deepcopy(cert)
    bad["goal"] = ["perp", "d", "e", "b", "c"]
    for chase in bad["chases"]:
        if chase["ctx"] == -1:
            chase["fact"] = list(bad["goal"])
    (OUT / "tampered.cert.json").write_text(json.dumps(bad, indent=2) + "\n")
    try:
        CK.check(copy.deepcopy(bad))
    except CK.Bad as error:
        negative = {"rejected": True, "reason": str(error)}
    else:
        negative = {"rejected": False}
    conditions = CK.conditions(copy.deepcopy(cert))

    # 8. This demonstration exports Lean source but does not compile it.
    lean_source = GL.export(str(cert_path), lift=True)
    (OUT / "Midsegment.lean").write_text(lean_source, encoding="utf-8")
    lean = {"exported": True, "compiled": False, **GL.export.info}

    # 9. A picture of the exact seed-0 coordinates returned above.
    draw(coords)
    trace = {"dsl": DSL, "coordinates": coords, "facts": facts, "goal": goal,
             "numeric_goal": numeric_goal, "before_deduction": before,
             "proved": bool(proved), "rounds": rounds, "run": run,
             "checker": checked, "binding_error": binding,
             "fresh": {"built": built, "held": held}, "negative_control": negative,
             "conditions": conditions, "lean": lean}
    (OUT / "trace.json").write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(trace, indent=2))
    print("\nCERTIFICATE ROWS")
    for r in cert["rows"]:
        print(r["j"], r["tag"], r["prem"], "=>", r["concl"])
    print("\nPROOF\n" + proof_path.read_text())
    assert not before and proved and run["proved"] and binding is None
    assert built == held == 8 and negative["rejected"]
    print(f"Artifacts: {OUT}")


if __name__ == "__main__":
    main()
