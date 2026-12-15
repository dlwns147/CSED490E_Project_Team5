# mamo_complex-105 seed 1 (mamo) group FIXED
gold 62.0 | CHEAP answer 45.0 | THINK answer 62.0

## Problem
Welcome to the challenge of optimizing the digital traffic flow in CyberCity, a bustling metropolis of the future. In this city, data packets travel through a sophisticated network of 8 digital relay stations, from the primary source node to a key destination node, facilitating seamless communication across the city.

The network is structured as follows, with each connection representing the maximum data capacity (measured in terabits per second, Tbps) that can flow from one relay station to another:

- From Relay Station 0 (Source): Data can flow to Station 1 (3 Tbps), Station 2 (3 Tbps), Station 3 (5 Tbps), Station 4 (13 Tbps), Station 5 (7 Tbps), Station 6 (14 Tbps), and Station 7 (17 Tbps).
- From Relay Station 1: Data can flow to Station 0 (5 Tbps), Station 3 (2 Tbps), Station 4 (18 Tbps), Station 5 (20 Tbps), Station 6 (1 Tbps), and Station 7 (17 Tbps).
- From Relay Station 2: Data can flow to Station 0 (2 Tbps), Station 1 (18 Tbps), Station 3 (10 Tbps), Station 4 (14 Tbps), Station 5 (15 Tbps), Station 6 (8 Tbps), and Station 7 (18 Tbps).
- From Relay Station 3: Data can flow to Station 0 (20 Tbps), Station 1 (7 Tbps), Station 2 (11 Tbps), Station 4 (13 Tbps), Station 5 (2 Tbps), Station 6 (8 Tbps), and Station 7 (12 Tbps).
- From Relay Station 4: Data can flow to Station 0 (20 Tbps), Station 1 (20 Tbps), Station 2 (12 Tbps), Station 3 (7 Tbps), Station 5 (11 Tbps), Station 6 (2 Tbps), and Station 7 (14 Tbps).
- From Relay Station 5: Data can flow to Station 0 (5 Tbps), Station 1 (16 Tbps), Station 2 (15 Tbps), Station 3 (19 Tbps), Station 4 (11 Tbps), Station 6 (1 Tbps), and Station 7 (8 Tbps).
- From Relay Station 6: Data can flow to Station 0 (10 Tbps), Station 1 (3 Tbps), Station 2 (14 Tbps), Station 3 (18 Tbps), Station 4 (13 Tbps), Station 5 (6 Tbps), and Station 7 (7 Tbps).
- From Relay Station 7 (Destination): Data can loop back to Station 0 (9 Tbps), Station 1 (3 Tbps), Station 2 (14 Tbps), Station 3 (13 Tbps), Station 4 (6 Tbps), Station 5 (5 Tbps), and Station 6 (9 Tbps).

In this system, a capacity of "0" means there is no direct data link between those two stations. The objective of this problem is to find the maximum amount of data that can be transmitted from Station 0 (the source) to Station 7 (the destination) per second, while ensuring the data flow through each connection doesn't exceed its maximum capacity.

What is the maximum data flow, in terabits per second, that can be achieved from the source to the destination in this network?

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
from ortools.linear_solver import pywraplp

# adjacency list with capacities
capacities = {
    0: {1:3, 2:3, 3:5, 4:13, 5:7, 6:14, 7:17},
    1: {0:5, 3:2, 4:18, 5:20, 6:1, 7:17},
    2: {0:2, 1:18, 3:10, 4:14, 5:15, 6:8, 7:18},
    3: {0:20, 1:7, 2:11, 4:13, 5:2, 6:8, 7:12},
    4: {0:20, 1:20, 2:12, 3:7, 5:11, 6:2, 7:14},
    5: {0:5, 1:16, 2:15, 3:19, 4:11, 6:1, 7:8},
    6: {0:10, 1:3, 2:14, 3:18, 4:13, 5:6, 7:7},
    7: {0:9, 1:3, 2:14, 3:13, 4:6, 5:5, 6:9},
}

source = 0
sink   = 7

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# flow variables for each directed edge
flow = {}
for u, nbrs in capacities.items():
    for v, cap in nbrs.items():
        flow[(u, v)] = solver.NumVar(0.0, cap, f'f_{u}_{v}')

# conservation constraints
for node in range(8):
    if node == source or node == sink:
        continue
    inflow = solver.Sum([flow[(u, node)] for u in capacities if node in capacities[u]])
    outflow = solver.Sum([flow[(node, v)] for v in capacities[node]])
    solver.Add(inflow == outflow)

# net flow out of source = net flow into sink
source_out = solver.Sum([flow[(source, v)] for v in capacities[source]])
sink_in   = solver.Sum([flow[(u, sink)] for u in capacities if sink in capacities[u]])
solver.Add(source_out - sink_in == solver.Sum([flow[(source, v)] for v in capacities[source]]))  # redundant but ensures flow definition

# objective: maximize flow out of source
solver.Maximize(source_out)

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(solver.Objective().Value()))
else:
    print('No Best Solution')

```

## THINK reasoning (1120 tokens)
We need to produce a Python program using OR-Tools linear solver (SCIP). We need to model maximum flow problem with 8 nodes, capacities given. Solve and print optimal objective value.

We need to ensure no extraneous output. The solver may have some overhead printing? We must not print anything else. We must use pywraplp. The solver is SCIP. We need to formulate max flow. We can create variables for each directed edge (i,j). The capacities are given. We need flow conservation: For each node except source and sink, inflow = outflow. For source: outflow - inflow = flow value. For sink: inflow - outflow = flow value. The objective is to maximize flow value.

We need to handle zero capacities: skip those edges.

We need to parse capacities. The list is given. We'll create adjacency list.

Also, we need to handle the solver. Use solver = pywraplp.Solver.CreateSolver('SCIP'). It may default to continuous variables. We don't need integer, just continuous. But they said mixed-integer; but we can treat as continuous. But we can also set variable bounds 0 <= flow <= capacity. Use solver.NumVar(0.0, capacity, f'flow_{i}_{j}'). The flow variable.

We need a variable for the total flow value: F = solver.NumVar(0.0, solver.infinity(), 'F'). For source: sum of outflow - sum of inflow == F. For sink: sum of inflow - sum of outflow == F. For others: sum inflow == sum outflow.

Set objective: maximize F.

Solve. If solver.Solve() == pywraplp.Solver.OPTIMAL: print int or float? Print only value. Should we print integer? The capacities are integers. The optimum flow is integer? In max flow with capacities integers, optimum is integer. But we can print integer. But print as integer. But maybe some fractional due to solver? But we can cast to int if close to integer. Let's just print the value as integer if it's close to integer, else print float with maybe 6 decimals. But problem likely expects integer.

Better: print int(round(F.solution_value())).

But if solver returns no solution or unbounded, print "No Best Solution". For unbounded: solver.Solve() returns INF? Actually returns pywraplp.Solver.OPTIMAL, INFEASIBLE, or UNBOUNDED. So we check status. If not OPTIMAL: print "No Best Solution".

Ok.

Edge list: We'll create capacities as dictionary.

The capacities given: For each node i, list of (j, capacity). We need to skip capacity 0.

Let's parse manually: Node 0: edges to 1:3,2:3,3:5,4:13,5:7,6:14,7:17.

Node 1: edges to 0:5,3:2,4:18,5:20,6:1,7:17.

Node 2: edges to 0:2,1:18,3:10,4:14,5:15,6:8,7:18.

Node 3: edges to 0:20,1:7,2:11,4:13,5:2,6:8,7:12.

Node 4: edges to 0:20,1:20,2:12,3:7,5:11,6:2,7:14.

Node 5: edges to 0:5,1:16,2:15,3:19,4:11,6:1,7:8.

Node 6: edges to 0:10,1:3,2:14,3:18,4:13,5:6,7:7.

Node 7: edges to 0:9,1:3,2:14,3:13,4:6,5:5,6:9.

Ok.

We can store adjacency as dict of dict.

Implementation: edges = {i: {j:cap, ...}, ...}. Then iterate.

We must ensure we don't duplicate edges? We treat directed edges separately.

Ok.

Now we must produce code that prints only the optimal objective value.

Edge case: If solver fails to find solution, print "No Best Solution".

Testing: We can approximate optimum? But we don't need to compute.

We just produce code.

But we might need to set solver parameters? Not necessary.

Let's produce final code.

But we should also handle potential unbounded: but with capacity constraints, it's bounded.

Ok.

Now produce final code.

But we must ensure we import pywraplp and create solver. Should we use 'SCIP'? It is available. If not, fallback to 'CBC'? But they said solver SCIP. We'll use 'SCIP'.

Also, we need to ensure we set solver.NumVar(0, capacity, name). In OR-Tools, the second argument is ub. So we do solver.NumVar(0.0, capacity, f'flow_{i}_{j}').

Also, we need to set objective: solver.Maximize(F).

Then solver.Solve().

If status == pywraplp.Solver.OPTIMAL: print value.

Else: print "No Best Solution".

Ok.

Now produce final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    # Define capacities for each directed edge
    capacities = {
        0: {1: 3, 2: 3, 3: 5, 4: 13, 5: 7, 6: 14, 7: 17},
        1: {0: 5, 3: 2, 4: 18, 5: 20, 6: 1, 7: 17},
        2: {0: 2, 1: 18, 3: 10, 4: 14, 5: 15, 6: 8, 7: 18},
        3: {0: 20, 1: 7, 2: 11, 4: 13, 5: 2, 6: 8, 7: 12},
        4: {0: 20, 1: 20, 2: 12, 3: 7, 5: 11, 6: 2, 7: 14},
        5: {0: 5, 1: 16, 2: 15, 3: 19, 4: 11, 6: 1, 7: 8},
        6: {0: 10, 1: 3, 2: 14, 3: 18, 4: 13, 5: 6, 7: 7},
        7: {0: 9, 1: 3, 2: 14, 3: 13, 4: 6, 5: 5, 6: 9}
    }

    source = 0
    sink = 7
    num_nodes = 8

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if solver is None:
        print('No Best Solution')
        return

    # Flow variables for each directed edge
    flow_vars = {}
    for i in range(num_nodes):
        for j, cap in capacities.get(i, {}).items():
            if cap > 0:
                flow_vars[(i, j)] = solver.NumVar(0.0, cap, f'flow_{i}_{j}')

    # Total flow variable
    total_flow = solver.NumVar(0.0, solver.infinity(), 'total_flow')

    # Flow conservation constraints
    for v in range(num_nodes):
        inflow = solver.Sum([flow_vars[(u, v)] for (u, v2) in flow_vars if v2 == v])
        outflow = solver.Sum([flow_vars[(v, w)] for (v2, w) in flow_vars if v2 == v])
        if v == source:
            solver.Add(outflow - inflow == total_flow)
        elif v == sink:
            solver.Add(inflow - outflow == total_flow)
        else:
            solver.Add(inflow == outflow)

    # Objective: maximize total flow
    solver.Maximize(total_flow)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print the optimal objective value as an integer if it is close to an integer
        value = total_flow.solution_value()
        if abs(value - round(value)) < 1e-6:
            print(int(round(value)))
        else:
            print(value)
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
