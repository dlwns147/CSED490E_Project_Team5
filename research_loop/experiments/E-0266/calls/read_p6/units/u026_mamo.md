# mamo_complex-193 seed 2 (mamo) group FIXED
gold 3918 | CHEAP answer 4590.0 | THINK answer 3918.0

## Problem
A company produces two kinds of products. A product of the first type requires 1/4 hours of assembly labor, 1/8 hours of testing, and $1.2 worth of raw materials. A product of the second type requires 1/3 hours of assembly, 1/3 hours of testing, and $0.9 worth of raw materials. Given the current personnel of the company, there can be at most 90 hours of assembly labor and 80 hours of testing each day. Suppose that up to 50 hours of overtime assembly labor can be scheduled, at a cost of $9 per hour. Products of the first and second type have a market value of $9 and $8 respectively. Try to maximize the daily profit of the company. Provide your answer rounded to the nearest dollar.

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    x1 = solver.NumVar(0.0, solver.infinity(), 'x1')  # first product
    x2 = solver.NumVar(0.0, solver.infinity(), 'x2')  # second product
    O  = solver.NumVar(0.0, 50.0, 'O')              # overtime assembly hours

    # Constraints
    solver.Add(0.25 * x1 + (1/3.0) * x2 <= 90.0 + O)   # assembly capacity
    solver.Add(0.125 * x1 + (1/3.0) * x2 <= 80.0)      # testing capacity

    # Objective: maximize profit
    profit = 9.0 * x1 + 8.0 * x2 - 9.0 * O
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        obj_val = solver.Objective().Value()
        print(int(round(obj_val)))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (663 tokens)
We need to formulate LP: decision variables: x1 quantity of product type1, x2 quantity of product type2. These can be continuous? Likely integer? The problem says mixed-integer? It says "mixed-integer" but variables likely integer units of products. Could also be continuous but we can treat as integer. Use SCIP solver. We'll define integer variables x1, x2 >=0. Overtime assembly labor variable overtime >=0 continuous? Hours of overtime up to 50. Overtime is continuous variable. Constraint: assembly labor: 0.25*x1 + 0.333...*x2 <= 90 + overtime. Overtime <=50. Testing: 0.125*x1 + 0.333...*x2 <= 80. Raw material costs: 1.2*x1 + 0.9*x2 <= ??? There's no limit given. So not needed. Profit: revenue minus cost. Revenue: 9*x1 + 8*x2. Cost: raw materials: 1.2*x1 + 0.9*x2 plus overtime cost: 9*overtime. So objective: maximize 9x1+8x2 -1.2x1 -0.9x2 -9*overtime = (9-1.2)x1 + (8-0.9)x2 -9*overtime = 7.8x1 +7.1x2 -9*overtime. So maximize that.

We need to round to nearest dollar. Print only objective value rounded. If infeasible or unbounded, print "No Best Solution".

We need to handle unbounded: but given constraints, objective bounded because overtime cost reduces profit, assembly limited. Might be bounded. But if unbounded due to negative overtime cost? No.

Implement using OR-Tools.

Use solver = pywraplp.Solver.CreateSolver('SCIP'). If None, print No Best Solution.

Define x1 = solver.IntVar(0, solver.infinity(), 'x1'), x2 similar. overtime = solver.NumVar(0, 50, 'overtime'). Add constraints. Solve. If status is optimal: get objective value = solver.Objective().Value(). Round to nearest integer: round(value). Print int.

If status is solver.OPTIMAL? Yes. If infeasible or unbounded: print "No Best Solution".

Return.

Edge: solver status: status = solver.Solve(); if status == pywraplp.Solver.OPTIMAL: ... else: print No Best Solution.

Need to import pywraplp.

Also note to round to nearest dollar: round(value). In Python round ties to even. That's acceptable. Print integer.

We need to output only the objective value, no other text.

Let's write code. Ensure to use SciPy? No.

Double-check assembly labor coefficient for type2: 1/3 hours = 0.3333333333333333. Use fraction 1.0/3.

Testing: 1/8 = 0.125, 1/3 = 0.3333333333333333.

Define constraints accordingly.

Potential issue: using floating point may cause small errors. But fine.

Now produce code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if solver is None:
        print('No Best Solution')
        return

    # Decision variables
    x1 = solver.IntVar(0.0, solver.infinity(), 'x1')  # product type 1
    x2 = solver.IntVar(0.0, solver.infinity(), 'x2')  # product type 2
    overtime = solver.NumVar(0.0, 50.0, 'overtime')   # overtime assembly hours

    # Constraints
    solver.Add(0.25 * x1 + (1.0 / 3.0) * x2 <= 90.0 + overtime)   # assembly labor
    solver.Add(0.125 * x1 + (1.0 / 3.0) * x2 <= 80.0)              # testing

    # Objective: maximize profit
    profit = (9.0 - 1.2) * x1 + (8.0 - 0.9) * x2 - 9.0 * overtime
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        value = solver.Objective().Value()
        print(int(round(value)))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
