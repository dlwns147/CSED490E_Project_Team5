# mamo_easy-101 seed 1 (mamo) group FIXED
gold 340000 | CHEAP answer 590000.0 | THINK answer 340000.0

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

    # Decision variables: number of hires for X and Y (integers)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(x + y == 100)          # total hires
    solver.Add(x >= 20)               # at least 20 for X
    solver.Add(y >= 30)               # at least 30 for Y

    # Objective: minimize total monthly salary cost
    cost = 5000 * x + 8000 * y
    solver.Minimize(cost)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value, rounded to nearest dollar
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (568 tokens)
We need to write a Python program that sets up an ILP: maximize? minimize cost. Variables: x and y integer >=0. Constraints: x + y <= 100, x >=20, y >=30. Objective: minimize 5000x + 8000y. Solve with OR-Tools pywraplp with SCIP solver. Print optimal objective value. If infeasible/unbounded, print "No Best Solution". Also rounding to nearest dollar: objective is integer multiple of 1000, but we can round anyway.

Edge cases: The solver may return optimal solution. We need to check status. In OR-Tools, solver.Solve() returns status. Use solver.OPTIMAL, solver.FEASIBLE? For integer programming, we check if status == pywraplp.Solver.OPTIMAL. If not, print No Best Solution.

We must import only what needed.

Also ensure we set integer variables: solver.IntVar.

Implement.

Check constraints: x + y <= 100, x >=20, y >=30. Also x and y >=0? Already implied by >=20 and >=30.

Thus solution exists: min cost likely at minimal x and y? Wait objective: minimize cost, but cost per person: X=5000, Y=8000. So cheaper to hire X. But need at least 20 X and 30 Y. So minimal cost occurs at x=20, y=30, total hires=50 <=100. So cost = 20*5000 + 30*8000 = 100000 + 240000 = 340000. Yes.

But check if any constraint requires exactly 100 hires? Only total <=100. So can hire less. So solution is 20 and 30.

Thus program prints 340000.

We need to round to nearest dollar: it's integer.

Return only objective value.

Thus code.

Potential pitfalls: OR-Tools pywraplp uses solver.Solver.Create... Actually we use solver = pywraplp.Solver('solver', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING). Then add variables: x = solver.IntVar(0, solver.infinity(), 'x') etc.

Then constraints: solver.Add(x >= 20), etc.

Solve: status = solver.Solve().

Check status == pywraplp.Solver.OPTIMAL or solver.OPTIMAL? In OR-Tools, status is integer, use solver.OPTIMAL.

Thus:

if status == pywraplp.Solver.OPTIMAL: print(int(round(solver.Objective().Value()))). else print('No Best Solution').

Thus final answer.

Make sure code prints only objective value.

Wrap in a code block.

Also we need to ensure import pywraplp. Provide full program.

Let's produce.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver('solver', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)

    # Variables: number of hires for positions X and Y
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(x + y <= 100)   # Total hires limit
    solver.Add(x >= 20)         # Minimum hires for X
    solver.Add(y >= 30)         # Minimum hires for Y

    # Objective: minimize total monthly salary cost
    solver.Minimize(5000 * x + 8000 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
