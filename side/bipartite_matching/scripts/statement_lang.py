#!/usr/bin/env python3
"""Data-only theorem statements, structural validation, and a separate task audit.

Structural validation never reads a reference statement or checks whether the
translation is the intended theorem. The offline weak-duality audit recognizes
only a conservative equivalence class: alpha-renaming, declaration/assumption
ordering, and commutation of cardinality sums. It is not a semantic solver.
"""
import json
from pathlib import Path
import re

MAX_STATEMENT_BYTES = 16 * 1024
IDENTIFIER_PATTERN = r"[A-Za-z][A-Za-z0-9_]{0,47}"
SORTS = frozenset(("edges", "left", "right"))
PREDICATE_FIELDS = {
    "matching": {"predicate", "edges", "matching"},
    "cover": {"predicate", "edges", "left", "right"},
    "subset": {"predicate", "small", "large"},
    "card_le": {"predicate", "left", "right"},
}


class StatementError(ValueError):
    """The input is outside the statement language or supported task."""


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise StatementError("Duplicate JSON key: " + key)
        result[key] = value
    return result


def _exact_fields(value, fields, label):
    if not isinstance(value, dict) or set(value) != set(fields):
        raise StatementError(label + " requires exactly: " + ", ".join(sorted(fields)) + ".")


def _identifier(value, label):
    if not isinstance(value, str) or not re.fullmatch(IDENTIFIER_PATTERN, value):
        raise StatementError(label + " must be a 1-48 character ASCII identifier.")
    return value


def _reference(value, symbols, label, sort=None):
    name = _identifier(value, label)
    if name not in symbols:
        raise StatementError(label + " references an undeclared symbol: " + name)
    if sort is not None and symbols[name] != sort:
        raise StatementError(label + " requires a symbol of type " + sort + ".")
    return name


def _sum_refs(value, symbols, label):
    if not isinstance(value, list) or not 1 <= len(value) <= 4:
        raise StatementError(label + " must contain 1-4 symbol references.")
    for name in value:
        _reference(name, symbols, label)


def _sum_key(names):
    # Multiplicity matters: |A| + |A| is not identified with |A|.
    return tuple(sorted(names))


def parse_statement(raw):
    """Parse strict UTF-8 JSON (or a JSON-compatible dict) and check structure.

    A returned dict may describe a false, stronger, or unrelated mathematical
    statement. Call the separate offline audit before this task's compiler.
    """
    try:
        if isinstance(raw, dict):
            encoded = json.dumps(raw, ensure_ascii=False, allow_nan=False).encode("utf-8")
        elif isinstance(raw, str):
            encoded = raw.encode("utf-8")
        elif isinstance(raw, bytes):
            encoded = raw
        else:
            raise StatementError("Expected a JSON object, UTF-8 string, or bytes.")
        if len(encoded) > MAX_STATEMENT_BYTES:
            raise StatementError("Statement exceeds 16 KiB.")
        statement = json.loads(encoded.decode("utf-8"), object_pairs_hook=_unique_object)
    except (TypeError, UnicodeError, json.JSONDecodeError, RecursionError, ValueError) as exc:
        if isinstance(exc, StatementError):
            raise
        raise StatementError("Invalid UTF-8 JSON statement: " + str(exc)) from exc

    _exact_fields(statement, {"schema_version", "symbols", "assumptions", "goal"}, "Statement")
    if type(statement["schema_version"]) is not int or statement["schema_version"] != 1:
        raise StatementError("Only integer schema_version 1 is supported.")
    declarations = statement["symbols"]
    if not isinstance(declarations, list) or not 1 <= len(declarations) <= 8:
        raise StatementError("symbols must contain 1-8 declarations.")
    symbols = {}
    for symbol in declarations:
        _exact_fields(symbol, {"name", "type"}, "Symbol declaration")
        name = _identifier(symbol["name"], "Symbol name")
        if name in symbols:
            raise StatementError("Duplicate symbol name: " + name)
        if not isinstance(symbol["type"], str) or symbol["type"] not in SORTS:
            raise StatementError("Symbol type must be edges, left, or right.")
        symbols[name] = symbol["type"]

    assumptions = statement["assumptions"]
    if not isinstance(assumptions, list) or len(assumptions) > 8:
        raise StatementError("assumptions must contain 0-8 predicates.")
    for assumption in assumptions:
        if not isinstance(assumption, dict):
            raise StatementError("Each assumption must be an object.")
        predicate = assumption.get("predicate")
        if not isinstance(predicate, str) or predicate not in PREDICATE_FIELDS:
            raise StatementError("Unknown predicate; use matching, cover, subset, or card_le.")
        _exact_fields(assumption, PREDICATE_FIELDS[predicate], "Assumption")
        if predicate == "matching":
            _reference(assumption["edges"], symbols, "matching.edges", "edges")
            _reference(assumption["matching"], symbols, "matching.matching", "edges")
        elif predicate == "cover":
            _reference(assumption["edges"], symbols, "cover.edges", "edges")
            _reference(assumption["left"], symbols, "cover.left", "left")
            _reference(assumption["right"], symbols, "cover.right", "right")
        elif predicate == "subset":
            small = _reference(assumption["small"], symbols, "subset.small")
            large = _reference(assumption["large"], symbols, "subset.large")
            if symbols[small] != symbols[large]:
                raise StatementError("subset requires two symbols of the same type.")
        else:
            _sum_refs(assumption["left"], symbols, "card_le.left")
            _sum_refs(assumption["right"], symbols, "card_le.right")

    goal = statement["goal"]
    _exact_fields(goal, {"relation", "left", "right"}, "Goal")
    if not isinstance(goal["relation"], str) or goal["relation"] not in ("le", "eq", "ge"):
        raise StatementError("Goal relation must be le, eq, or ge.")
    _sum_refs(goal["left"], symbols, "goal.left")
    _sum_refs(goal["right"], symbols, "goal.right")
    if goal["relation"] in ("le", "ge"):
        left, right = goal["left"], goal["right"]
        if goal["relation"] == "ge":
            left, right = right, left
        for assumption in assumptions:
            if (assumption["predicate"] == "card_le"
                    and _sum_key(assumption["left"]) == _sum_key(left)
                    and _sum_key(assumption["right"]) == _sum_key(right)):
                raise StatementError("The goal is already an explicit card_le assumption.")
    return statement


def load_statement(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(MAX_STATEMENT_BYTES + 1)
    return parse_statement(raw)


def audit_weak_duality(statement):
    """Offline agreement with the audited task, not repair feedback.

    The supported agreement is deliberately narrower than mathematical
    equivalence. Extra premises are rejected even when independently provable.
    """
    try:
        statement = parse_statement(statement)
    except StatementError as exc:
        return {"faithful": False, "reason": "Invalid structure: " + str(exc)}
    symbols = {symbol["name"]: symbol["type"] for symbol in statement["symbols"]}
    if sorted(symbols.values()) != ["edges", "edges", "left", "right"]:
        return {"faithful": False, "reason": "The task requires exactly two edge-set, one left-set, and one right-set symbols."}
    assumptions = statement["assumptions"]
    if len(assumptions) != 2 or sorted(a["predicate"] for a in assumptions) != ["cover", "matching"]:
        return {"faithful": False, "reason": "The task has exactly one matching and one cover assumption, with no additional premises."}
    matching = next(a for a in assumptions if a["predicate"] == "matching")
    cover = next(a for a in assumptions if a["predicate"] == "cover")
    if matching["edges"] != cover["edges"] or matching["edges"] == matching["matching"]:
        return {"faithful": False, "reason": "Matching and cover must refer to the same graph, distinct from the matching set."}
    goal = statement["goal"]
    if (goal["relation"] != "le"
            or goal["left"] != [matching["matching"]]
            or _sum_key(goal["right"]) != _sum_key([cover["left"], cover["right"]])):
        return {"faithful": False, "reason": "The goal does not agree with matching cardinality at most the two cover cardinalities."}

    renaming = {matching["edges"]: "E", matching["matching"]: "M",
                cover["left"]: "CL", cover["right"]: "CR"}
    role_order = {"E": 0, "M": 1, "CL": 2, "CR": 3}
    canonical_symbols = sorted(
        ({"name": renaming[name], "type": sort} for name, sort in symbols.items()),
        key=lambda symbol: role_order[symbol["name"]])
    canonical_assumptions = []
    for assumption in (matching, cover):
        canonical_assumptions.append({
            key: value if key == "predicate" else renaming[value]
            for key, value in assumption.items()})
    canonical_goal = {
        "relation": goal["relation"],
        "left": sorted((renaming[name] for name in goal["left"]), key=role_order.get),
        "right": sorted((renaming[name] for name in goal["right"]), key=role_order.get),
    }
    canonical = {"schema_version": statement["schema_version"],
                 "symbols": canonical_symbols, "assumptions": canonical_assumptions,
                 "goal": canonical_goal}
    return {"faithful": True,
            "reason": "Agreement under alpha-renaming, ordering, and cardinality-sum commutation.",
            "canonical": canonical, "renaming": renaming}


def compile_search_context(statement):
    """Interpret audited model data into fresh roots for the frozen backend.

    No human statement or reference file is substituted for a rejected output.
    Normalization makes the accepted alpha-renamed input compatible with the
    existing proof-plan checker and Lean declaration.
    """
    from proof_plan import Term, Fact, card, add
    audit = audit_weak_duality(statement)
    if not audit["faithful"]:
        raise StatementError("Statement is outside the audited task: " + audit["reason"])
    canonical = audit["canonical"]
    context = {symbol["name"]: Term("symbol", symbol["type"], (symbol["name"],))
               for symbol in canonical["symbols"]}
    for assumption in canonical["assumptions"]:
        if assumption["predicate"] == "matching":
            context["hM"] = Fact("matching", (context[assumption["edges"]],
                                               context[assumption["matching"]]))
        elif assumption["predicate"] == "cover":
            context["hC"] = Fact("cover", (context[assumption["edges"]],
                                           context[assumption["left"]],
                                           context[assumption["right"]]))

    def cardinality_sum(names):
        terms = [card(context[name]) for name in names]
        total = terms[0]
        for term in terms[1:]:
            total = add(total, term)
        return total

    goal = canonical["goal"]
    return context, Fact(goal["relation"], (cardinality_sum(goal["left"]),
                                            cardinality_sum(goal["right"])))
