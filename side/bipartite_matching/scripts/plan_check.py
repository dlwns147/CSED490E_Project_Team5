#!/usr/bin/env python3
"""Infer every plan conclusion from typed rule premises; Lean remains authoritative."""
import argparse
from dataclasses import dataclass
import json
from types import MappingProxyType

from proof_plan import (Plan, PlanError, Term, Fact, ROOTS, GOAL, card, add, image,
                        load_plan, parse_plan, to_dict, check_expression_size,
                        task_context, task_goal)

# ref means an earlier node or a fixed root; side and bool are finite literals.
RULES = {
    "filter": {"source": "ref", "side": "side", "target": "ref", "positive": "bool"},
    "matching_subset": {"matching": "ref"},
    "matching_injective": {"matching": "ref", "side": "side"},
    "filter_subset": {"set": "ref"},
    "subset_trans": {"first": "ref", "second": "ref"},
    "restrict_injective": {"injective": "ref", "subset": "ref"},
    "filter_image": {"set": "ref"},
    "cover_image": {"set": "ref", "cover": "ref", "subset": "ref"},
    "card_bound": {"injective": "ref", "image_subset": "ref"},
    "partition_card": {"positive": "ref", "negative": "ref"},
    "add_bounds": {"left": "ref", "right": "ref"},
    "rewrite_card": {"equality": "ref", "bound": "ref"},
    "commute_bound": {"bound": "ref"},
    "image_card": {"injective": "ref"},
    "and_intro": {"left": "ref", "right": "ref"},
}


@dataclass(frozen=True)
class CheckedPlan:
    plan: Plan
    values: object


def require(condition, message):
    if not condition:
        raise PlanError(message)


def term(value, sort=None, op=None):
    require(isinstance(value, Term), "Expected a set or arithmetic term.")
    require(sort is None or value.sort == sort, "Term type mismatch.")
    require(op is None or value.op == op, "Unexpected term constructor.")
    return value


def fact(value, kind):
    require(isinstance(value, Fact) and value.kind == kind, "Expected " + kind + " fact.")
    return value.args


def derive(rule, a):
    if rule == "filter":
        source = term(a["source"], "edges")
        target = term(a["target"], a["side"])
        return Term("filter", "edges", (source, a["side"], target, a["positive"]))
    if rule == "matching_subset":
        edges, matching = fact(a["matching"], "matching")
        return Fact("subset", (matching, edges))
    if rule == "matching_injective":
        _, matching = fact(a["matching"], "matching")
        return Fact("injective", (a["side"], matching))
    if rule == "filter_subset":
        s = term(a["set"], "edges", "filter")
        return Fact("subset", (s, s.args[0]))
    if rule == "subset_trans":
        x, y = fact(a["first"], "subset")
        y2, z = fact(a["second"], "subset")
        require(y == y2, "Subset chain has different middle sets.")
        return Fact("subset", (x, z))
    if rule == "restrict_injective":
        side, domain = fact(a["injective"], "injective")
        smaller, larger = fact(a["subset"], "subset")
        require(larger == domain, "Injectivity and subset have different domains.")
        return Fact("injective", (side, smaller))
    if rule == "filter_image":
        s = term(a["set"], "edges", "filter")
        _, side, target, positive = s.args
        require(positive, "Direct image inclusion requires a positive filter.")
        return Fact("subset", (image(side, s), target))
    if rule == "cover_image":
        s = term(a["set"], "edges", "filter")
        _, side, target, positive = s.args
        edges, left, right = fact(a["cover"], "cover")
        smaller, larger = fact(a["subset"], "subset")
        require(not positive, "Cover elimination requires a negative filter.")
        require(smaller == s and larger == edges, "Cover requires this filter to be inside E.")
        require(target == (left if side == "left" else right),
                "The negated membership must refer to the corresponding cover side.")
        other = "right" if side == "left" else "left"
        return Fact("subset", (image(other, s), right if side == "left" else left))
    if rule == "card_bound":
        side, domain = fact(a["injective"], "injective")
        source, target = fact(a["image_subset"], "subset")
        require(source == image(side, domain), "Image, projection, and injectivity domain must agree.")
        require(target.sort == side, "Image target has the wrong endpoint type.")
        return Fact("le", (card(domain), card(target)))
    if rule == "partition_card":
        positive = term(a["positive"], "edges", "filter")
        negative = term(a["negative"], "edges", "filter")
        require(positive.args[3] is True and negative.args[3] is False
                and positive.args[:3] == negative.args[:3],
                "Partition requires complementary filters on the same source and predicate.")
        return Fact("eq", (card(positive.args[0]), add(card(positive), card(negative))))
    if rule == "add_bounds":
        a1, a2 = fact(a["left"], "le")
        b1, b2 = fact(a["right"], "le")
        return Fact("le", (add(a1, b1), add(a2, b2)))
    if rule == "rewrite_card":
        x, y = fact(a["equality"], "eq")
        y2, z = fact(a["bound"], "le")
        require(y == y2, "Equality does not rewrite the bound's left side.")
        return Fact("le", (x, z))
    if rule == "commute_bound":
        lhs, rhs = fact(a["bound"], "le")
        term(rhs, "nat", "add")
        return Fact("le", (lhs, add(rhs.args[1], rhs.args[0])))
    if rule == "image_card":
        side, domain = fact(a["injective"], "injective")
        require(side in ("left", "right"), "Unknown endpoint projection.")
        term(domain, "edges")
        return Fact("eq", (card(image(side, domain)), card(domain)))
    if rule == "and_intro":
        require(isinstance(a["left"], Fact) and isinstance(a["right"], Fact),
                "Conjunction introduction requires two proved facts.")
        return Fact("and", (a["left"], a["right"]))
    raise PlanError("Unknown rule: " + rule)


def validate_plan(plan):
    # Revalidate even a programmatically constructed Plan at the public boundary.
    plan = parse_plan(to_dict(plan))
    values = task_context(plan.task)
    for node in plan.nodes:
        spec = RULES.get(node.rule)
        require(spec is not None, "Unknown rule: " + node.rule)
        params = node.fields
        require(set(params) == set(spec), node.id + ": missing or unexpected rule parameters.")
        args = {}
        for key, kind in spec.items():
            value = params[key]
            if kind == "bool":
                require(type(value) is bool, node.id + ": expected a boolean.")
                args[key] = value
            elif kind == "side":
                require(value in ("left", "right"), node.id + ": side must be left or right.")
                args[key] = value
            else:
                require(isinstance(value, str) and value in values,
                        node.id + ": unknown or forward premise reference: " + str(value))
                args[key] = values[value]
        try:
            value = derive(node.rule, args)
            check_expression_size(value)
            values[node.id] = value
        except PlanError as exc:
            raise PlanError(node.id + ": " + str(exc)) from exc
    require(plan.result in values, "Unknown result reference.")
    require(values[plan.result] == task_goal(plan.task),
            "Final fact does not equal the frozen " + plan.task + " goal.")
    return CheckedPlan(plan, MappingProxyType(values))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan")
    args = parser.parse_args()
    try:
        checked = validate_plan(load_plan(args.plan))
        print(json.dumps({"status": "PLAN_VALID", "task": checked.plan.task,
                          "nodes": len(checked.plan.nodes), "lean_verified": False}))
        return 0
    except (PlanError, OSError) as exc:
        print(json.dumps({"status": "PLAN_REJECTED", "reason": str(exc)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
