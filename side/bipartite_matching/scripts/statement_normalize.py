#!/usr/bin/env python3
"""Erase only unused universal finite-set declarations from validated statements.

This is a separate, explicit posthoc replay policy. It does not repair types,
premises, conclusions, or model output. Every declared object denotes a finite
set; that domain is inhabited by the empty set. Therefore a universally
quantified variable absent from every hypothesis and conclusion may be dropped.

The strict parser and faithfulness policy remain unchanged.
"""
from statement_lang import parse_statement


def _sum_references(items):
    return {item if isinstance(item, str) else item["set"] for item in items}


def _goal_references(goal):
    if "all" in goal:
        used = set()
        for comparison in goal["all"]:
            used.update(_goal_references(comparison))
        return used
    return _sum_references(goal["left"]) | _sum_references(goal["right"])


def erase_unused_symbols(statement):
    """Return a validated copy with only genuinely unused declarations removed.

    All references are collected from typed logical slots. In particular, use
    only in an assumption, cardinality expression, or image retains a symbol.
    The returned removed_symbols list follows declaration order. No reference
    statement, task-specific audit, or filesystem content is consulted.
    """
    parsed = parse_statement(statement)
    used = _goal_references(parsed["goal"])
    for assumption in parsed["assumptions"]:
        predicate = assumption["predicate"]
        if predicate == "matching":
            used.update((assumption["edges"], assumption["matching"]))
        elif predicate == "cover":
            used.update((assumption["edges"], assumption["left"], assumption["right"]))
        elif predicate == "subset":
            used.update((assumption["small"], assumption["large"]))
        elif predicate == "card_le":
            used.update(_sum_references(assumption["left"]))
            used.update(_sum_references(assumption["right"]))
        else:
            # The parser currently rejects this case; fail closed on extension.
            raise ValueError("Unsupported predicate in unused-symbol normalization.")
    removed = [symbol["name"] for symbol in parsed["symbols"] if symbol["name"] not in used]
    parsed["symbols"] = [symbol for symbol in parsed["symbols"] if symbol["name"] in used]
    return {"statement": parse_statement(parsed), "removed_symbols": removed}
