# mamo_easy-101 seed 2 (mamo) group NOT_FIXED_same_wrong
gold 340000 | CHEAP answer 590000.0 | THINK answer 590000.0

## Problem
A Human Resources manager is planning to hire new employees for two different positions: position X, with a salary of $\$5000$ per month, and position Y, with a salary of $\$8000$ per month. Due to budget constraints, the company can only afford to hire a total of $100$ new employees for these two positions. However, in order to meet the department's operational needs, at least $20$ employees must be hired for position X and at least $30$ employees must be hired for position Y. If all the number of hires has to be whole numbers (as you can't hire fractional parts of an employee), what is the minimum total monthly salary cost (in dollars) that the company would need to pay if they are hiring optimally? Please round your answer to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: number of hires for X and Y (integer)
    x = solver.IntVar(20, 70, 'x')  # at least 20, at most 70 (from constraints)
    y = solver.IntVar(30, 100, 'y')  # at least 30

    # Total employees constraint
    solver.Add(x + y == 100)

    # Objective: minimize total monthly salary cost
    objective = solver.Minimize(5000 * x + 8000 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (570 tokens)
We need to write a Python 3 program that sets up the MILP: minimize cost = 5000*x + 8000*y subject to x + y = 100, x >=20, y >=30, x,y integer nonnegative. Since x+y fixed, we can solve manually: x=100-y, cost = 5000*(100-y)+8000*y = 500000 -5000y +8000y = 500000 +3000y. Minimize cost => minimize y. But y>=30, so min y=30 => x=70. Cost = 500000 +3000*30 = 500000+90000=590000. So optimum cost $590,000. Need to print only that number.

We need to use OR-Tools solver SCIP. Setup solver = pywraplp.Solver.CreateSolver('SCIP'). Variables integer. Add constraints. Solve. If solution found, print int of objective value. Ensure rounding to nearest dollar (already integer). If infeasible or unbounded print "No Best Solution". In OR-Tools, solver.Optimize() returns status. We check status: pywraplp.Solver.OPTIMAL, or maybe 4? We can check if status != OPTIMAL then print message. For unbounded, status maybe pywraplp.Solver.UNBOUNDED. For infeasible, status pywraplp.Solver.INFEASIBLE. So we can check if status == pywraplp.Solver.OPTIMAL. Then get objective value. Print as integer.

Edge: solver may not find solution if solver is not set? We'll use solver = pywraplp.Solver.CreateSolver('SCIP'). That returns solver. If None, we can fallback to default? But problem says use SCIP. We'll do that.

We need to output only the number. No extra text. So print int.

We need to format: print(int(solver.Objective().Value())).

But objective value might be float, but integer. Use round? But we can cast to int.

We also need to round to nearest dollar. But integer. So fine.

Check for unbounded: In linear programming with equality and lower bounds, bounded. So fine.

We should also ensure that variable type is integer. Use solver.IntVar(0, solver.infinity(), 'x'). But solver.infinity() returns float('inf')? Or we can set large upper bound like 100? Since we know x <=100? But we can set big number.

We'll add constraints: x + y == 100. x >=20, y >=30.

Let's code.

Note: Use import sys? Not needed.

Print only objective.

Edge: if no solution, print "No Best Solution". Use print("No Best Solution") exactly.

Ok.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables: number of hires for positions X and Y
    x = solver.IntVar(0.0, solver.infinity(), 'x')
    y = solver.IntVar(0.0, solver.infinity(), 'y')

    # Constraints
    solver.Add(x + y == 100)
    solver.Add(x >= 20)
    solver.Add(y >= 30)

    # Objective: minimize total monthly salary cost
    solver.Minimize(5000 * x + 8000 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Objective value is already in dollars and integer
        print(int(round(solver.Objective().Value())))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
