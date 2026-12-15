# optibench-552 seed 2 (optibench) group FIXED
gold 2190.0 | CHEAP answer NBS | THINK answer 2190.0

## Problem
A lighting company makes desk-lamps and night-lamps. There is an expected demand of at least 30 desk-lamps and 50 night-lamps each day. However, due to the size of their factory, they can make at most 150 desk-lamps and 180 night-lamps per day. To satisfy a contract, a minimum of 100 lamps must be made each day. If the profit per desk-lamp sold is $5 and the profit per night-lamp sold is $8, how many lamps of each type should be made to maximize profit?

## CHEAP code (no reasoning)
```python
import cvxpy as cp

# Decision variables
x = cp.Variable(integer=True)  # desk-lamps
y = cp.Variable(integer=True)  # night-lamps

# Objective: maximize profit
profit = 5 * x + 8 * y
objective = cp.Maximize(profit)

# Constraints
constraints = [
    x >= 30,            # minimum desk-lamps
    y >= 50,            # minimum night-lamps
    x <= 150,           # factory capacity for desk-lamps
    y <= 180,           # factory capacity for night-lamps
    x + y >= 100        # minimum total lamps
]

# Problem definition
problem = cp.Problem(objective, constraints)

# Solve using a suitable solver
try:
    problem.solve(solver=cp.GLPK_MI)  # Mixed‑integer linear solver
except Exception:
    print("No Best Solution")
    exit()

# Check feasibility and boundedness
if problem.status in ["infeasible", "unbounded"]:
    print("No Best Solution")
else:
    # Print only the optimal objective value
    print(int(round(problem.value)))

```

## THINK reasoning (705 tokens)
We need to write a Python 3 program that solves this linear programming problem. We need to output only optimal objective value. If no optimal solution, print 'No Best Solution'. Use suitable solver library. It's a linear programming with integer variables? Problem: They can produce at most 150 desk-lamps and 180 night-lamps per day. Demand at least 30 desk-lamps and 50 night-lamps each day. Minimum 100 lamps must be made each day. Profit per desk-lamp $5, per night-lamp $8. The decision variables: number of desk-lamps x, number of night-lamps y. All integer? They are counts of lamps, so integer. But LP can be solved as integer. However, if we treat as continuous, optimum will be integer because coefficients are positive and constraints are linear. But we can use integer solver. Use OR-Tools CP-SAT for integer programming, or use linear programming with continuous. The constraints: x >= 30, y >= 50, x <= 150, y <= 180, x + y >= 100. Also x and y nonnegative. Objective: maximize 5x + 8y.

We need to compute optimum. Let's solve manually: Since profit per night-lamp is higher ($8 > $5), we want to produce as many night-lamps as possible. But we have constraints: y <= 180, and must produce at least 50 night-lamps. Also x >= 30. x + y >= 100. Since we want maximize profit, we set x minimal (30) and y maximal (180). Check if constraints satisfied: x=30, y=180, x+y=210 >=100, x>=30 satisfied, y>=50 satisfied, x<=150 satisfied, y<=180 satisfied. So optimum likely at x=30, y=180. Profit = 5*30 + 8*180 = 150 + 1440 = 1590. Check if any other combination could yield higher? Since night-lamp profit is higher, we want max y. But y is bounded by 180. So optimum is at y=180. x minimal 30 because increasing x reduces y if we had limit on total? But we have no total limit except each individually. So we can set x=30, y=180. That satisfies all. So optimum profit 1590.

So we need to print 1590.

We need to write a program that sets up the problem, solves, prints optimum objective value. Use OR-Tools CP-SAT. Let's write code accordingly.

Edge cases: If problem infeasible? But there is feasible solution. But we need to handle general. We will use cp-sat.

Implementation: from ortools.sat.python import cp_model. Create model, variables x, y as IntVar. Add constraints. Add objective maximize 5*x + 8*y. Solve. If status is OPTIMAL or FEASIBLE, get objective value. Print it. Else print 'No Best Solution'.

But note cp-sat returns solution as integer. Print the objective value as integer. Should be 1590.

We need to print only objective value. So print objective_value. Should not print anything else.

Edge: if unbounded? cp-sat will detect? For unbounded, we could treat as not feasible? But we can ignore.

Ok.

Now produce final code block.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of desk-lamps (x) and night-lamps (y)
    x = model.NewIntVar(0, 150, 'desk_lamps')
    y = model.NewIntVar(0, 180, 'night_lamps')

    # Constraints
    model.Add(x >= 30)          # at least 30 desk-lamps
    model.Add(y >= 50)          # at least 50 night-lamps
    model.Add(x + y >= 100)     # at least 100 lamps total

    # Objective: maximize profit
    profit = 5 * x + 8 * y
    model.Maximize(profit)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```
