# mamo_complex-192 seed 2 (mamo) group FIXED
gold 4018 | CHEAP answer 5040.0 | THINK answer 4018.0

## Problem
A company produces two kinds of products. A product of the first type requires 1/4 hours of assembly labor, 1/8 hours of testing, and $1.2 worth of raw materials. A product of the second type requires 1/3 hours of assembly, 1/3 hours of testing, and $0.9 worth of raw materials. Given the current personnel of the company, there can be at most 90 hours of assembly labor and 80 hours of testing each day. Suppose that up to 50 hours of overtime assembly labor can be scheduled, at a cost of $7 per hour. Products of the first and second type have a market value of $9 and $8 respectively. Try to maximize the daily profit of the company. Provide your answer rounded to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    x1 = solver.NumVar(0, solver.infinity(), 'x1')  # product type 1
    x2 = solver.NumVar(0, solver.infinity(), 'x2')  # product type 2
    overtime = solver.NumVar(0, 50, 'overtime')    # overtime assembly hours

    # Constraints
    solver.Add(0.25 * x1 + 0.3333333333 * x2 + overtime <= 90 + 50)  # total assembly capacity
    solver.Add(0.125 * x1 + 0.3333333333 * x2 <= 80)                # testing capacity
    solver.Add(overtime <= 50)                                      # overtime limit

    # Objective: maximize profit
    profit = 9 * x1 + 8 * x2 - 7 * overtime
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (644 tokens)
We need to formulate a linear programming problem: maximize profit. Variables: x1 number of product type 1, x2 number of product type 2. Are these integers? Problem says "mixed-integer" but product counts likely integer. However, not explicitly stated. Usually number of products must be integer. We'll treat as integer variables. Also overtime assembly labor variable: o (hours). O can be up to 50. So constraints:

Assembly: 1/4 x1 + 1/3 x2 <= 90 + o
Testing: 1/8 x1 + 1/3 x2 <= 80
Raw materials: 1.2 x1 + 0.9 x2 <= ??? Not specified. Actually raw materials cost; no limit given. So not constraint.

Profit: revenue - cost of raw materials - overtime cost. Revenue: 9 x1 + 8 x2. Raw material cost: 1.2 x1 + 0.9 x2. Overtime cost: 7 o. So objective: maximize 9x1 + 8x2 - 1.2x1 - 0.9x2 - 7o = (9-1.2)x1 + (8-0.9)x2 - 7o = 7.8 x1 + 7.1 x2 - 7o. So linear.

Constraints: x1, x2 >=0 integers. o >=0 continuous? Overtime hours could be fractional? Usually hours may be fractional. We'll treat as continuous variable, bounded [0,50]. Assembly constraint: 0.25 x1 + 0.333333333 x2 <= 90 + o. Testing: 0.125 x1 + 0.333333333 x2 <= 80.

We also need to set solver to SCIP. We'll use pywraplp.Solver.CreateSolver('SCIP'). For integer variables, use IntVar. For continuous, use NumVar.

Set objective maximize. Solve.

If solver returns OPTIMAL, print round to nearest integer. Use int(round(solution)). Note: may be negative? We'll print as integer.

If infeasible or unbounded, print "No Best Solution".

Edge: The solver may produce solution with fractional x1 or x2 if not integer? We'll use IntVar to enforce integer. Overtime can be fractional.

Potential issue: using 1/3 etc. Use fractions rational numbers. Use exact fractions: 1/4, 1/8, 1/3 etc. We'll use float representation.

Now produce code. Ensure we only print the objective value. No other prints.

We also need to import sys? Not necessary.

We must handle rounding to nearest dollar: round(profit). The profit may be float; round returns nearest even? Python's round uses bankers rounding. We might want to use int(profit + 0.5) for positive. But we can just use round(profit). It returns integer if no decimals. But may produce 0 decimal. Print int(round(profit)). But if negative? Not relevant.

Now produce code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Decision variables
    x1 = solver.IntVar(0, solver.infinity(), 'x1')   # product type 1
    x2 = solver.IntVar(0, solver.infinity(), 'x2')   # product type 2
    o  = solver.NumVar(0, 50, 'o')                   # overtime assembly hours

    # Constraints
    solver.Add(0.25 * x1 + (1/3) * x2 <= 90 + o)      # assembly labor
    solver.Add(0.125 * x1 + (1/3) * x2 <= 80)          # testing time

    # Objective: maximize profit
    profit = (9 - 1.2) * x1 + (8 - 0.9) * x2 - 7 * o
    solver.Maximize(profit)

    status = solver.Solve()

    if status == solver.OPTIMAL:
        optimal_value = solver.Objective().Value()
        # Round to nearest dollar
        print(int(round(optimal_value)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
