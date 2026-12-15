# optibench-363 seed 2 (optibench) group FIXED
gold 23.5 | CHEAP answer 22.75 | THINK answer 23.5

## Problem
A car manufacturing company makes hamburgers and chicken wraps for workers. They need to ensure workers get at least 2200 calories, 50 grams of protein, and 70 grams of carbs. One hamburger costs $6.5 and contains 800 calories, 19 grams of protein, and 20 grams of carbs. One chicken wrap costs $4 and contains 450 calories, 12 grams of protein, and 10 grams of carbs. What is the minimum cost diet that the company can provide for its workers?

## CHEAP code (no reasoning)
```python
import sys
import numpy as np
from scipy.optimize import linprog

# Decision variables: x = hamburgers, y = chicken wraps
c = np.array([6.5, 4])  # costs

# Constraints: A_ub x >= b_ub -> -A_ub x <= -b_ub
A = np.array([
    [-800, -450],   # calories
    [-19,  -12],    # protein
    [-20,  -10]     # carbs
])
b = np.array([-2200, -50, -70])

res = linprog(c, A_ub=A, b_ub=b, bounds=(0, None), method='highs')

if res.success:
    print(f"{res.fun:.6f}")
else:
    print("No Best Solution")

```

## THINK reasoning (655 tokens)
We need to write a Python program that sets up linear programming: minimize cost subject to constraints. Variables: number of hamburgers x, chicken wraps y, presumably nonnegative integers? It says "minimum cost diet". Could be fractional? Usually diet problems allow fractional amounts, but since these are discrete items, we might consider integer. But the problem statement: "makes hamburgers and chicken wraps for workers" and "they need to ensure workers get at least 2200 calories, 50 grams of protein, and 70 grams of carbs." Could be fractional? But each item is a hamburger or chicken wrap, can't buy fractional. So integer variables. But solver library: Google OR-Tools pywraplp with SCIP for linear / mixed-integer models, CP-SAT. We can use OR-Tools CP-SAT or linear solver. Let's use pywraplp for linear solver with integer variables.

Constraints: calories: 800x + 450y >= 2200; protein: 19x + 12y >= 50; carbs: 20x + 10y >= 70. Minimize cost: 6.5x + 4y. Variables integer >= 0.

We need to output only the optimal objective value. If infeasible or unbounded, print "No Best Solution".

We need to handle if solver cannot find a solution: status.

We need to import ortools.linear_solver pywraplp.

Let's write code:

```
from ortools.linear_solver import pywraplp
solver = pywraplp.Solver.CreateSolver('SCIP')
```

Set integer variables: x = solver.IntVar(0, solver.infinity(), 'hamburger')
y = solver.IntVar(0, solver.infinity(), 'wrap')

Constraints: solver.Add(800*x + 450*y >= 2200)
protein: solver.Add(19*x + 12*y >= 50)
carbs: solver.Add(20*x + 10*y >= 70)

Objective: solver.Minimize(6.5*x + 4*y)

Solve.

Check status: if status == pywraplp.Solver.OPTIMAL or status == pywraplp.Solver.FEASIBLE? But we want optimal. If status == OPTIMAL, get objective value: solver.Objective().Value().

If status != OPTIMAL: print "No Best Solution".

Edge: If unbounded? But constraints are >=, objective is positive, so bounded below by 0? Actually if no constraints, min cost 0 by 0 variables. But constraints require at least some amounts, so bounded. So unbounded unlikely.

Let's implement.

We need to print only objective value, no formatting.

Edge: If solver returns optimum but objective is floating point, print as is? Should we format? Problem says "Print ONLY the optimal objective value." So just print the number. The solver returns float. We'll print as is.

But we must ensure the output matches expected format: maybe integer or float? Let's print with default python print. If it's integer, prints int. If float, prints float with decimals. That should be fine.

Also we need to handle if solver cannot find solution: print "No Best Solution".

Let's write final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Decision variables (number of hamburgers and chicken wraps)
    x = solver.IntVar(0, solver.infinity(), 'hamburger')
    y = solver.IntVar(0, solver.infinity(), 'wrap')

    # Constraints
    solver.Add(800 * x + 450 * y >= 2200)   # Calories
    solver.Add(19 * x + 12 * y >= 50)       # Protein
    solver.Add(20 * x + 10 * y >= 70)       # Carbohydrates

    # Objective: minimize cost
    solver.Minimize(6.5 * x + 4.0 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
