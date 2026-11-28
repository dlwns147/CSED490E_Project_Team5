# Deterministic Weak-Duality Search Control v1

Preregistered 2026-11-29 (Asia/Seoul) before the recorded search-and-Lean controls.

## Purpose

Demonstrate the missing algorithmic search stage on the existing rule language.
This is a separate deterministic CPU development control, not a repair of the
four rejected model candidates and not a model success.

The mathematical target and final Basic-only Lean audit remain unchanged.

## Search policy

Start from only the fixed symbolic roots E, M, CL, CR, hM, hC. Enumerate four
candidate filters of M: membership/nonmembership in CL through the left
projection and membership/nonmembership in CR through the right projection.

Forward-chain all 13 existing rules using compatible term/fact pools. Each rule
application must satisfy the existing rule inference code. Deduplicate identical
conclusions and previously attempted bindings. Admit no arbitrary assumptions.

For finite search, add_bounds applies only to inequalities with atomic
cardinality expressions on both sides. Filters are created only from the stated
four candidates. Other rules use the admitted facts. This domain-specific
candidate vocabulary supplies considerable human guidance; the experiment is
not unrestricted theorem discovery or a shortest-proof guarantee.

Use rounds over a snapshot of known facts. Stop when the exact goal is found,
the bounded closure saturates, or a resource budget is exhausted. Extract only
ancestors of the found goal into an ordered plan and independently submit that
plan to the existing Python validator and Lean pipeline.

## Budgets and controls

Default budgets: 5,000 attempted rule bindings, 128 new conclusions excluding
the six fixed roots, 20 rounds, and 10 wall seconds for search. Default side
priority is left then right. No model calls.

Record three controls with fresh run IDs:

1. Full rule set: expect a found plan; require final Lean ACCEPTED.
2. Disable cover_image: expect search saturation without a proof; do not invoke
   Lean when no plan is found.
3. Limit attempts to one: expect budget exhaustion without a proof.

If a control differs from expectations, record and diagnose it. Do not reinterpret
SATURATED or BUDGET_EXHAUSTED as a disproof of the theorem. Keep development
failures and resource limits explicit.

## Metrics and provenance

Record source hashes/commit, candidate policy, budgets, attempted and rejected
bindings, duplicate conclusions, admitted facts, rounds, extracted-plan size,
search time, final status, and Lean verification time if invoked.

The search report must distinguish FOUND from ACCEPTED. Zero local-model tokens
excludes human/assistant engineering effort. Compare algorithmic success and CPU
cost separately from the completed model experiments.

Commit the tested implementation and this protocol before recorded integration
controls. Keep full artifacts in ignored runs/search, runs/plans, and runs/proofs;
commit compact English results.
