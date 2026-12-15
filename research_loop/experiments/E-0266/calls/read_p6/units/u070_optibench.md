# optibench-180 seed 2 (optibench) group FIXED
gold 133200.0 | CHEAP answer 133333.33333333334 | THINK answer 133200.0

## Problem
An appliance company sells and installs refrigerators and stoves. Each refrigerator takes 60 minutes of mover time and 20 minutes of setup time. Each stove takes 45 minutes of mover time and 25 minutes of setup time. The company has available 20000 minutes of mover time and 13000 minutes of setup time. If the profit per refrigerator is $400 and the profit per stove is $260, how many of each should they sell in order to maximize profit?

## CHEAP code (no reasoning)
```python
import sys
from scipy.optimize import linprog

# Decision variables: x = refrigerators, y = stoves
# Objective: maximize 400x + 260y  -> minimize -400x -260y
c = [-400, -260]

# Constraints:
# 60x + 45y <= 20000  (mover time)
# 20x + 25y <= 13000  (setup time)
A = [[60, 45],
     [20, 25]]
b = [20000, 13000]

# Bounds for variables: x, y >= 0
bounds = [(0, None), (0, None)]

res = linprog(c, A_ub=A, b_ub=b, bounds=bounds, method='highs')

if res.success:
    # Objective value is the negative of the minimized value
    print(-res.fun)
else:
    print("No Best Solution")

```

## THINK reasoning (436 tokens)
We need to write a Python 3 program that solves the linear programming problem: maximize profit subject to constraints. Variables are integer? Usually number of refrigerators and stoves can be fractional? In a business, integer. But linear programming solver can handle integer variables. But we can use linear integer programming. Since constraints are linear, objective linear. Use OR-Tools CP-SAT or pywraplp. Since simple, use OR-Tools CP-SAT. Print only optimal objective value. If infeasible or unbounded, print "No Best Solution".

We need to handle unbounded? Not here. But we implement generic.

The constraints:

Let r, s be integers >=0. Maximize 400 r + 260 s.

Constraints: 60 r + 45 s <= 20000 (mover time). 20 r + 25 s <= 13000 (setup time). Non-negative integers.

Solve with CP-SAT.

Need to print only objective value.

Edge: if no solution, print No Best Solution.

So code:

from ortools.sat.python import cp_model

model = cp_model.CpModel()
r = model.NewIntVar(0, 1000000, 'r')
s = model.NewIntVar(0, 1000000, 's')
model.Add(60 * r + 45 * s <= 20000)
model.Add(20 * r + 25 * s <= 13000)
model.Maximize(400 * r + 260 * s)
solver = cp_model.CpSolver()
status = solver.Solve(model)
if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(solver.ObjectiveValue())
else:
    print("No Best Solution")

But objectiveValue returns float. Print integer? The objective is integer because coefficients integer. Might be integer. Print as integer. Use int(solver.ObjectiveValue()). But if fractional? Not. We'll cast.

Edge: unbounded? Not possible due to constraints. But we keep generic.

Return only objective value.

Wrap in main guard? Not required. Just code.

Let's produce final answer.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of refrigerators (r) and stoves (s)
    r = model.NewIntVar(0, 1000000, 'r')
    s = model.NewIntVar(0, 1000000, 's')

    # Constraints
    model.Add(60 * r + 45 * s <= 20000)   # mover time
    model.Add(20 * r + 25 * s <= 13000)   # setup time

    # Objective: maximize profit
    model.Maximize(400 * r + 260 * s)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
