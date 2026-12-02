"""Gold-independent OR answer reader (rloop E-0026, 2026-12-02; Codex pre-flight of E-0025 found or_regrade.grader gold-dependent:
it returns the old last-number value when that matches gold and only otherwise evaluates the symbolic expression, so identical
answer text could yield different hint values / agreement depending on gold).  read(final) never sees gold:
  boxed content (last \\boxed{}) -> "NBS" if it says no best solution / infeasible;
  else, if it is symbolic (a fraction, sqrt, pi, power or \\frac), its sympy value; if sympy fails, the old last-number value;
  else the old last-number value (identical to tir_native's gw reader).
correct(p, final) = run_nlopt.correct(read(final), gold).  Used for the base, the hint, agreement and grading alike."""
import os, re
import sympy as sp
import run_compute as RC

SYM = re.compile(r"/|sqrt|pi|\*\*")


def _old(a):
    import run_nlopt as RN
    s = re.sub(r"\\text\{|\\[,;! ]|\\\$|\\%|[$,{}]", "", a)
    return RN.value_of((re.findall(r"-?\d+\.?\d*(?:[eE][-+]?\d+)?", s) or [""])[-1])


def _sym(a):
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", a)
    s = s.replace("\\pi", "pi").replace("\\sqrt", "sqrt").replace("\\cdot", "*").replace("\\times", "*").replace("^", "**").replace("{", "(").replace("}", ")").replace("\\,", "").replace(",", "")
    if not SYM.search(s):
        return None
    try:
        return float(sp.N(sp.sympify(s)))
    except Exception:
        return None


def read(final):
    a = RC.boxed(final or "")
    if not a:
        return None
    if re.search(r"no\s*best\s*solution|infeasible", a, re.I):
        return "NBS"
    v = _sym(a)
    return v if v is not None else _old(a)


def correct(p, final):
    import run_nlopt as RN
    v = read(final)
    return v, (RN.correct(v, p["gold"]) if v is not None else False)
