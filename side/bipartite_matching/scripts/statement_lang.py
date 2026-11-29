#!/usr/bin/env python3
"""Data-only theorem statements, structural validation, and a separate task audit.

Structural validation never reads a reference statement or checks whether the
translation is the intended theorem. Task audits recognize only conservative
equivalence classes: alpha-renaming and ordering; cardinality-sum commutation
for weak duality; conjunct ordering and equality symmetry for projections.
They are not general semantic solvers. V1 behavior is explicitly preserved.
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


# Preserve the complete v1 implementations for historical behavior. V2 dispatch
# adds expressivity without rewriting the accepted v1 representation.
_parse_statement_v1 = parse_statement
_audit_weak_duality_v1 = audit_weak_duality
_compile_search_context_v1 = compile_search_context


def _set_expr(value, symbols, label):
    if isinstance(value, str):
        _reference(value, symbols, label)
        return
    _exact_fields(value, {"image", "set"}, label + " image")
    if not isinstance(value["image"], str) or value["image"] not in ("left", "right"):
        raise StatementError(label + ".image must be left or right.")
    _reference(value["set"], symbols, label + ".set", "edges")


def _sum_exprs(value, symbols, label):
    if not isinstance(value, list) or not 1 <= len(value) <= 4:
        raise StatementError(label + " must contain 1-4 set expressions.")
    for item in value:
        _set_expr(item, symbols, label)


def _expr_sum_key(items):
    return tuple(sorted(json.dumps(item, sort_keys=True) for item in items))


def _comparison(value, symbols, label):
    _exact_fields(value, {"relation", "left", "right"}, label)
    if not isinstance(value["relation"], str) or value["relation"] not in ("le", "eq", "ge"):
        raise StatementError(label + ".relation must be le, eq, or ge.")
    _sum_exprs(value["left"], symbols, label + ".left")
    _sum_exprs(value["right"], symbols, label + ".right")


def _validate_v2(statement):
    _exact_fields(statement, {"schema_version", "symbols", "assumptions", "goal"}, "Statement")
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
            _sum_exprs(assumption["left"], symbols, "card_le.left")
            _sum_exprs(assumption["right"], symbols, "card_le.right")
    goal = statement["goal"]
    if isinstance(goal, dict) and "all" in goal:
        _exact_fields(goal, {"all"}, "Conjunction goal")
        if not isinstance(goal["all"], list) or not 2 <= len(goal["all"]) <= 4:
            raise StatementError("Conjunction goal must contain 2-4 comparisons.")
        comparisons = goal["all"]
    else:
        comparisons = [goal]
    assumed_bounds = {
        (_expr_sum_key(a["left"]), _expr_sum_key(a["right"]))
        for a in assumptions if a["predicate"] == "card_le"
    }
    for comparison in comparisons:
        _comparison(comparison, symbols, "Goal comparison")
        lhs, rhs = _expr_sum_key(comparison["left"]), _expr_sum_key(comparison["right"])
        relation = comparison["relation"]
        if ((relation == "le" and (lhs, rhs) in assumed_bounds)
                or (relation == "ge" and (rhs, lhs) in assumed_bounds)
                or (relation == "eq" and (lhs, rhs) in assumed_bounds and (rhs, lhs) in assumed_bounds)):
            raise StatementError("A goal comparison is already explicit in the card_le assumptions.")
    return statement


def parse_statement(raw):
    """Version dispatch; v1 remains unchanged, v2 adds images and conjunctions."""
    try:
        if isinstance(raw, dict):
            encoded = json.dumps(raw, ensure_ascii=False, allow_nan=False).encode("utf-8")
        elif isinstance(raw, str):
            encoded = raw.encode("utf-8")
        elif isinstance(raw, bytes):
            encoded = raw
        else:
            return _parse_statement_v1(raw)
        if len(encoded) > MAX_STATEMENT_BYTES:
            raise StatementError("Statement exceeds 16 KiB.")
        statement = json.loads(encoded.decode("utf-8"), object_pairs_hook=_unique_object)
    except (TypeError, UnicodeError, json.JSONDecodeError, RecursionError, ValueError) as exc:
        if isinstance(exc, StatementError):
            raise
        raise StatementError("Invalid UTF-8 JSON statement: " + str(exc)) from exc
    if (isinstance(statement, dict) and type(statement.get("schema_version")) is int
            and statement["schema_version"] == 2):
        return _validate_v2(statement)
    return _parse_statement_v1(raw)


def audit_weak_duality(statement):
    """The same conservative weak-duality audit, accepting its v2 encoding."""
    try:
        parsed = parse_statement(statement)
    except StatementError as exc:
        return {"faithful": False, "reason": "Invalid structure: " + str(exc)}
    goal = parsed["goal"]
    if ("all" in goal or any(not isinstance(item, str)
                            for key in ("left", "right") for item in goal[key])):
        return {"faithful": False,
                "reason": "Weak duality requires one comparison of declared set cardinalities."}
    return _audit_weak_duality_v1(parsed)


def audit_matching_projections(statement):
    """Offline canonical agreement, not feedback or general semantic equivalence.

    Accept alpha-renaming, declaration/conjunct order and equality symmetry.
    Require both distinct endpoint projections of the same matching; reject extra
    symbols/premises, graph projections, changed bounds and missing conjuncts.
    """
    try:
        parsed = parse_statement(statement)
    except StatementError as exc:
        return {"faithful": False, "reason": "Invalid structure: " + str(exc)}
    symbols = {s["name"]: s["type"] for s in parsed["symbols"]}
    if sorted(symbols.values()) != ["edges", "edges"]:
        return {"faithful": False, "reason": "The task requires exactly two edge-set symbols."}
    assumptions = parsed["assumptions"]
    if len(assumptions) != 1 or assumptions[0]["predicate"] != "matching":
        return {"faithful": False, "reason": "The task has one matching assumption and no extra premises."}
    matching = assumptions[0]
    if matching["edges"] == matching["matching"]:
        return {"faithful": False, "reason": "Graph and matching must be distinct symbols."}
    goal = parsed["goal"]
    if "all" not in goal or len(goal["all"]) != 2:
        return {"faithful": False, "reason": "The task requires exactly two endpoint-cardinality equalities."}
    match_name = matching["matching"]
    by_side = {}
    for comparison in goal["all"]:
        if comparison["relation"] != "eq":
            return {"faithful": False, "reason": "Both endpoint-cardinality conclusions must be equalities."}
        lhs, rhs = comparison["left"], comparison["right"]
        if lhs == [match_name]:
            lhs, rhs = rhs, lhs
        if (rhs != [match_name] or len(lhs) != 1 or not isinstance(lhs[0], dict)
                or lhs[0]["set"] != match_name):
            return {"faithful": False, "reason": "Each equality must compare a projection of the matching with its own cardinality."}
        side = lhs[0]["image"]
        if side in by_side:
            return {"faithful": False, "reason": "The two conclusions must cover distinct left and right projections."}
        by_side[side] = {"relation": comparison["relation"], "left": lhs, "right": rhs}
    if set(by_side) != {"left", "right"}:
        return {"faithful": False, "reason": "Both left and right projections are required."}
    renaming = {matching["edges"]: "E", match_name: "M"}
    canonical_symbols = sorted(
        ({"name": renaming[name], "type": sort} for name, sort in symbols.items()),
        key=lambda item: ("E", "M").index(item["name"]))

    def rename_item(item):
        if isinstance(item, str):
            return renaming[item]
        return {"image": item["image"], "set": renaming[item["set"]]}

    normalized_goals = [
        {"relation": by_side[side]["relation"],
         "left": [rename_item(item) for item in by_side[side]["left"]],
         "right": [rename_item(item) for item in by_side[side]["right"]]}
        for side in ("left", "right")]
    canonical = {
        "schema_version": parsed["schema_version"], "symbols": canonical_symbols,
        "assumptions": [{key: value if key == "predicate" else renaming[value]
                         for key, value in matching.items()}],
        "goal": {"all": normalized_goals}}
    return {"faithful": True,
            "reason": "Agreement under alpha-renaming, declaration/conjunct ordering, and equality symmetry.",
            "canonical": canonical, "renaming": renaming}


def audit_statement(statement, task="weak_duality"):
    if task == "weak_duality":
        return audit_weak_duality(statement)
    if task == "matching_projections":
        return audit_matching_projections(statement)
    raise StatementError("Unsupported statement task: " + str(task))


def compile_search_context(statement, task="weak_duality"):
    """Compile actual audited data; never replace a rejected candidate."""
    if task == "weak_duality":
        return _compile_search_context_v1(statement)
    from proof_plan import Term, Fact, card, add, image
    audit = audit_statement(statement, task)
    if not audit["faithful"]:
        raise StatementError("Statement is outside the audited task: " + audit["reason"])
    canonical = audit["canonical"]
    context = {symbol["name"]: Term("symbol", symbol["type"], (symbol["name"],))
               for symbol in canonical["symbols"]}
    for assumption in canonical["assumptions"]:
        if assumption["predicate"] == "matching":
            context["hM"] = Fact("matching", (context[assumption["edges"]],
                                               context[assumption["matching"]]))

    def cardinality_sum(items):
        terms = [card(context[item]) if isinstance(item, str)
                 else card(image(item["image"], context[item["set"]])) for item in items]
        total = terms[0]
        for term in terms[1:]:
            total = add(total, term)
        return total

    def compile_goal(goal):
        if "all" in goal:
            facts = [compile_goal(part) for part in goal["all"]]
            # The offline task audit currently admits exactly two conjuncts.
            return Fact("and", tuple(facts))
        return Fact(goal["relation"], (cardinality_sum(goal["left"]),
                                      cardinality_sum(goal["right"])))

    return context, compile_goal(canonical["goal"])
