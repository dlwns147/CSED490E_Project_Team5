#!/usr/bin/env python3
"""A bounded data-only language for symbolic finite-set proof plans."""
from dataclasses import dataclass
import json
from pathlib import Path
import re

MAX_PLAN_BYTES = 65536
MAX_NODES = 128
MAX_EXPRESSION_NODES = 2048
MAX_EXPRESSION_DEPTH = 32
ROOT_NAMES = frozenset({"E", "M", "CL", "CR", "hM", "hC"})
SUPPORTED_TASKS = ("weak_duality", "matching_projections", "submatching_projections",
                   "submatching_cover_bound", "expanded_left_cover_bound")


class PlanError(ValueError):
    """The input is outside the supported proof-plan language."""


@dataclass(frozen=True)
class Term:
    op: str
    sort: str
    args: tuple


@dataclass(frozen=True)
class Fact:
    kind: str
    args: tuple


@dataclass(frozen=True)
class Node:
    id: str
    rule: str
    params: tuple

    @property
    def fields(self):
        return dict(self.params)


@dataclass(frozen=True)
class Plan:
    nodes: tuple
    result: str
    task: str = "weak_duality"
    schema_version: int = 1


# Symbol names and types belong to the fixed task, never to plan-supplied code.
E = Term("symbol", "edges", ("E",))
M = Term("symbol", "edges", ("M",))
CL = Term("symbol", "left", ("CL",))
CR = Term("symbol", "right", ("CR",))
ROOTS = {"E": E, "M": M, "CL": CL, "CR": CR,
         "hM": Fact("matching", (E, M)), "hC": Fact("cover", (E, CL, CR))}


def card(s):
    return Term("card", "nat", (s,))


def add(a, b):
    return Term("add", "nat", (a, b))


def image(side, s):
    return Term("image", side, (side, s))


GOAL = Fact("le", (card(M), add(card(CL), card(CR))))


def task_context(task_id):
    """Return this adapter's exact hypotheses; callers receive a fresh dict."""
    if task_id == "weak_duality":
        return dict(ROOTS)
    if task_id == "matching_projections":
        edges = Term("symbol", "edges", ("E",))
        matching = Term("symbol", "edges", ("M",))
        return {"E": edges, "M": matching,
                "hM": Fact("matching", (edges, matching))}
    if task_id == "submatching_projections":
        smaller = Term("symbol", "edges", ("N",))
        return {"E": E, "M": M, "N": smaller,
                "hM": Fact("matching", (E, M)), "hNM": Fact("subset", (smaller, M))}
    if task_id == "submatching_cover_bound":
        larger = Term("symbol", "edges", ("N",))
        return {"E": E, "N": larger, "M": M, "CL": CL, "CR": CR,
                "hN": Fact("matching", (E, larger)), "hMN": Fact("subset", (M, larger)),
                "hC": Fact("cover", (E, CL, CR))}
    if task_id == "expanded_left_cover_bound":
        expanded = Term("symbol", "left", ("DL",))
        return {"E": E, "M": M, "CL": CL, "CR": CR, "DL": expanded,
                "hM": Fact("matching", (E, M)), "hC": Fact("cover", (E, CL, CR)),
                "hL": Fact("subset", (CL, expanded))}
    raise PlanError("Unsupported frozen task: " + str(task_id))


def task_goal(task_id):
    if task_id == "weak_duality":
        return GOAL
    roots = task_context(task_id)
    if task_id == "submatching_cover_bound":
        return Fact("le", (card(roots["M"]), add(card(roots["CL"]), card(roots["CR"]))))
    if task_id == "expanded_left_cover_bound":
        return Fact("le", (card(roots["M"]), add(card(roots["DL"]), card(roots["CR"]))))
    matching = roots["N"] if task_id == "submatching_projections" else roots["M"]
    return Fact("and", (
        Fact("eq", (card(image("left", matching)), card(matching))),
        Fact("eq", (card(image("right", matching)), card(matching))),
    ))


def identifier(value, label):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,47}", value):
        raise PlanError(label + " must be a 1-48 character ASCII identifier.")
    return value


def parse_plan(raw):
    if not isinstance(raw, dict) or set(raw) != {"schema_version", "task", "nodes", "result"}:
        raise PlanError("Expected exactly schema_version, task, nodes, and result.")
    if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
        raise PlanError("Only schema_version 1 is supported.")
    if not isinstance(raw["task"], str) or raw["task"] not in SUPPORTED_TASKS:
        raise PlanError("Unsupported frozen proof task.")
    nodes = raw["nodes"]
    if not isinstance(nodes, list) or not 1 <= len(nodes) <= MAX_NODES:
        raise PlanError(f"Expected 1-{MAX_NODES} ordered nodes.")
    parsed, used = [], set(task_context(raw["task"]))
    for n in nodes:
        if not isinstance(n, dict) or not {"id", "rule"} <= set(n):
            raise PlanError("Each node requires id and rule.")
        name = identifier(n["id"], "Node id")
        if name in used:
            raise PlanError("Duplicate or reserved node id: " + name)
        used.add(name)
        rule = identifier(n["rule"], "Rule")
        params = []
        for key, value in n.items():
            if key in ("id", "rule"):
                continue
            identifier(key, "Parameter key")
            if not isinstance(value, str) and type(value) is not bool:
                raise PlanError("Parameters must be identifiers or booleans.")
            if isinstance(value, str):
                identifier(value, "Parameter value")
            params.append((key, value))
        parsed.append(Node(name, rule, tuple(sorted(params))))
    return Plan(tuple(parsed), identifier(raw["result"], "Result"), task=raw["task"])


def to_dict(plan):
    return {"schema_version": plan.schema_version, "task": plan.task,
            "nodes": [{"id": n.id, "rule": n.rule, **n.fields} for n in plan.nodes],
            "result": plan.result}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise PlanError("Duplicate JSON key: " + key)
        result[key] = value
    return result


def load_plan(path):
    with Path(path).open("rb") as stream:
        data = stream.read(MAX_PLAN_BYTES + 1)
    if len(data) > MAX_PLAN_BYTES:
        raise PlanError("Plan exceeds 64 KiB.")
    try:
        raw = json.loads(data.decode("utf-8"), object_pairs_hook=unique_object)
        return parse_plan(raw)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise PlanError("Invalid UTF-8 JSON plan: " + str(exc)) from exc


def check_expression_size(value):
    """Bound expanded formulas even when a small DAG shares growing subterms."""
    cache = {}

    def measure(item):
        if not isinstance(item, (Term, Fact)):
            return 0, 0
        key = id(item)
        if key in cache:
            return cache[key]
        size, depth = 1, 1
        for child in item.args:
            child_size, child_depth = measure(child)
            size += child_size
            depth = max(depth, 1 + child_depth)
            if size > MAX_EXPRESSION_NODES or depth > MAX_EXPRESSION_DEPTH:
                raise PlanError("Expanded expression exceeds the size or depth limit.")
        cache[key] = size, depth
        return size, depth

    measure(value)
