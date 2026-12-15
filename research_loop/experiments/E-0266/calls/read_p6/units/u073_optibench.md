# optibench-63 seed 3 (optibench) group FIXED
gold 14000.0 | CHEAP answer 140000.0 | THINK answer 14000.0

## Problem
A music company produces two types of digital keyboards, one is full-weighted and another is semi-weighted. Both keyboards are sold for $2800 and $2400 respectively. There are about 3500 oscillator chips available every day from which the full-weighted version requires 20 chips while the semi-weighted version requires 15 chips. The company has a total of 6 working hours a day. Both of these keyboards require a production time of 1.2 hours. What should be the manufacturing quantity for each of the keyboards to maximize the total revenue?

## CHEAP code (no reasoning)
```python
import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of keyboards to produce
    x = model.NewIntVar(0, 1000, 'full_weighted')
    y = model.NewIntVar(0, 1000, 'semi_weighted')

    # Constraints
    model.Add(20 * x + 15 * y <= 3500)          # oscillator chips
    model.Add(12 * x + 12 * y <= 600)           # time in minutes (1.2h = 72min, 6h = 360min)
                                            # scaled by 12 to keep integers

    # Objective: maximize revenue
    model.Maximize(2800 * x + 2400 * y)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (389 tokens)
We need to formulate optimization: maximize revenue = 2800*x1 + 2400*x2 subject to constraints: oscillator chips: 20 x1 + 15 x2 <= 3500. Time: 1.2 x1 + 1.2 x2 <= 6. Variables nonnegative integers? Likely integer manufacturing quantity. Could be continuous but usually integer. We'll treat as integer.

We need to use a solver. Use OR-Tools CP-SAT or linear solver. Let's use OR-Tools linear solver with integer variables. Solve. Then print objective value.

We need to consider unbounded? Not possible due to constraints.

Let's compute optimum manually: Solve linear programming: maximize revenue. Since both have same time per unit, time constraint is 1.2(x1+x2)<=6 -> x1+x2<=5. So at most 5 units total. Also chips constraint: 20x1+15x2<=3500 -> basically large, not binding (since 5 units * 20=100 <3500). So time constraint is binding. So maximize revenue by making all 5 units of higher revenue type: full-weighted 2800 > 2400. So x1=5, x2=0. Revenue=14000. If integer, that's optimum. If continuous, same.

Thus solver will find 5 and 0. Print 14000. But must output only objective value.

Need to handle no solution: if solver status not optimal, print "No Best Solution".

We need to import ortools.linear_solver import pywraplp. Let's write code. We'll use GLOP or CBC? Let's use SCIP or CBC. Use solver = pywraplp.Solver.CreateSolver('SCIP'). If None, fallback to 'CBC'.

Implement.

Edge: solver may not find integer solution? But with integer variables it's fine.

Let's produce code.

## THINK code
```python
#!/usr/bin/env python3
from ortools.linear_solver import pywraplp

def main():
    # Create the solver (SCIP preferred, fallback to CBC)
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if solver is None:
        solver = pywraplp.Solver.CreateSolver('CBC')
    if solver is None:
        print("No Best Solution")
        return

    # Decision variables: number of full-weighted (x1) and semi-weighted (x2) keyboards
    x1 = solver.IntVar(0, solver.infinity(), 'x1')
    x2 = solver.IntVar(0, solver.infinity(), 'x2')

    # Constraints
    # Oscillator chips: 20*x1 + 15*x2 <= 3500
    solver.Add(20 * x1 + 15 * x2 <= 3500)
    # Production time: 1.2*(x1 + x2) <= 6
    solver.Add(1.2 * x1 + 1.2 * x2 <= 6)

    # Objective: maximize revenue
    objective = solver.Objective()
    objective.SetCoefficient(x1, 2800)
    objective.SetCoefficient(x2, 2400)
    objective.SetMaximization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value
        print(int(objective.Value()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
