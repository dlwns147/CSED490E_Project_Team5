"""MCST-20 (PREREG_DIFF, 2026-11-29): the MathConstraint interface test with gpt-oss-20b. Same code as mcst_run.py (OWNEF) and mcst_tir2.py
(TIR2, raw message kept); only the output folder differs: results/x44/oss20/ (so no 120B row is touched).
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_m20.py OWNEF|TIR2 <seed>
Temporary files: sandboxes removed by Tool.close() in the called solvers."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mcst_run as M
M.R = os.path.join(M.R, "oss20"); os.makedirs(M.R, exist_ok=True)
import mcst_tir2 as T2            # uses M.R at call time

if __name__ == "__main__":
    arm, seed = sys.argv[1], int(sys.argv[2])
    if arm == "OWNEF":
        M.run("OWNEF", seed)
    elif arm == "TIR2":
        T2.main(seed)
