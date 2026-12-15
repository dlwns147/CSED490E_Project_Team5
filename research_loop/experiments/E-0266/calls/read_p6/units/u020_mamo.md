# mamo_easy-167 seed 3 (mamo) group FIXED
gold 2250 | CHEAP answer 14245.0 | THINK answer 2250.0

## Problem
A marketing manager is planning to allocate the budget among three different campaigns: $X, Y$, and $Z$. The total combined budget for all three campaigns cannot exceed $\$1000$. Campaign $X$ requires at least $\$100$ more than campaign $Y$, and campaign $Y$ requires at least $\$50$ more than campaign $Z$. Each dollar spent on campaigns $X, Y$, and $Z$ generates an estimated return of 10, 15, and 20 units respectively. Given these conditions and aiming for whole dollar amounts due to budgeting practicalities, what is the minimum amount of returns the marketing manager can expect from these campaigns? Please provide your answer in unit returns rounded to the nearest whole number.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (whole dollars)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 1000)
    solver.Add(x >= y + 100)
    solver.Add(y >= z + 50)

    # Objective: maximize returns (10, 15, 20 units per dollar)
    solver.Maximize(10 * x + 15 * y + 20 * z)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (797 tokens)
We need to produce code. Problem: allocate budget among X, Y, Z with constraints: X + Y + Z <= 1000. X >= Y + 100. Y >= Z + 50. All variables are integers (whole dollars). Returns: 10X + 15Y + 20Z. We want to minimize returns? Wait: "minimum amount of returns the marketing manager can expect" - They want minimum. So minimize objective.

But also there is constraint that each dollar spent generates returns; we want minimal returns given constraints. Usually marketing wants maximize returns, but question: "minimum amount of returns ... can expect" meaning worst-case minimal returns subject to constraints. So minimize objective.

We need to formulate MILP. Variables integer. Use solver SCIP. Output optimal objective value. If infeasible/unbounded print "No Best Solution".

Edge: The solver returns optimum. We need to handle status. Use solver.Solver. For SCIP, solver = pywraplp.Solver.CreateSolver('SCIP'). For integer variables: solver.IntVar.

Constraints: sum <= 1000. X >= Y + 100 -> X - Y >= 100. Y >= Z + 50 -> Y - Z >= 50.

All variables >= 0? Not specified but budgets cannot be negative. So include var >= 0.

Objective: minimize 10 X + 15 Y + 20 Z.

We need to check for feasibility: if solver.Solver.OPTIMAL? Actually solver.Solve() returns status. For SCIP, statuses: pywraplp.Solver.OPTIMAL, INFEASIBLE, UNBOUNDED. If status not optimal, print "No Best Solution".

Return value: print integer objective value. The objective value may be non-integer? But variables integer, coefficients integer, so objective integer. Print as integer.

Edge: In case of multiple optimum, still just print objective value.

Ok. Let's produce code.

Potential pitfalls: The solver may treat objective as minimize. Use solver.Minimize.

Return value: int(objective_value). But objective_value is float. We can round to nearest integer? But objective is integer. But to be safe, round.

Ok. Provide code block.

Let's write:

```
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return
    # Variables
    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')
    Z = solver.IntVar(0, solver.infinity(), 'Z')
    # Constraints
    solver.Add(X + Y + Z <= 1000)
    solver.Add(X - Y >= 100)
    solver.Add(Y - Z >= 50)
    # Objective
    objective = solver.Minimize(10 * X + 15 * Y + 20 * Z)
    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()
```

But need to import pywraplp. Also solver.infinity() is method solver.infinity() or solver.infinity() returns float? In OR-Tools, it's solver.infinity(). Provide.

Also we need to ensure we didn't pass objective incorrectly. solver.Minimize returns None. So fine.

Ok. Print only objective. Good.

Edge: The solver may return status 3? Actually status constants: OPTIMAL = 4? Wait. Let's check: In OR-Tools, status: pywraplp.Solver.OPTIMAL, INFEASIBLE, UNBOUNDED, etc. Use status == pywraplp.Solver.OPTIMAL.

Ok.

Thus final.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: whole dollar amounts for campaigns X, Y, Z
    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')
    Z = solver.IntVar(0, solver.infinity(), 'Z')

    # Constraints
    solver.Add(X + Y + Z <= 1000)        # Total budget limit
    solver.Add(X - Y >= 100)             # X at least $100 more than Y
    solver.Add(Y - Z >= 50)              # Y at least $50 more than Z

    # Objective: minimize total returns
    solver.Minimize(10 * X + 15 * Y + 20 * Z)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
