# mamo_easy-477 seed 3 (mamo) group NOT_FIXED_same_wrong
gold 65000 | CHEAP answer 61000.0 | THINK answer 61000.0

## Problem
A tourism company needs to allocate resources between two types of services, X and Y. The total resources allocated cannot exceed 200 units due to budget constraints. To meet the company's strategic objectives, the combined effort of these services must yield a minimum performance score, calculated as 3 times the resources for service X plus 2 times the resources for service Y, of at least 400 points. Additionally, the difference in resources between service X and service Y must be at least 50 units to maintain a balanced portfolio.\n\nThe cost associated with each unit of resource for service X is $500 and for service Y is $300. The company aims to minimize the total cost while meeting all constraints (X, Y are integers). Given these conditions:\nWhat is the minimum total cost required for this operation in dollars? Provide your answer rounded to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')
    b = solver.IntVar(0, 1, 'b')  # binary variable for the disjunction

    M = 200  # big M (larger than any feasible X or Y)

    # Constraints
    solver.Add(X + Y <= 200)
    solver.Add(3 * X + 2 * Y >= 400)

    # Disjunction: either X - Y >= 50 or Y - X >= 50
    solver.Add(X - Y >= 50 - M * (1 - b))
    solver.Add(Y - X >= 50 - M * b)

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetCoefficient(X, 500)
    objective.SetCoefficient(Y, 300)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(objective.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (412 tokens)
We need to produce a Python program that uses OR-Tools linear solver SCIP, defines integer variables X and Y (non-negative? presumably non-negative resources). Constraints: X+Y <= 200; 3X + 2Y >= 400; |X - Y| >= 50 (difference at least 50). That is X - Y >= 50 or Y - X >= 50. So we need to enforce difference >= 50. That is either X >= Y + 50 or Y >= X + 50. We can model with binary variable b: if b=0, X >= Y+50; if b=1, Y >= X+50. Use big-M. Or we can use two inequalities with binary: X - Y >= 50 - M*b; Y - X >= 50 - M*(1-b). M large enough, say 200. Also we need integer variables. Objective: minimize 500X + 300Y. Solve. Print objective. If no solution, print "No Best Solution". Use solver SCIP. Must import pywraplp. Use solver.Solver('SCIP')? Actually pywraplp.Solver.CreateSolver('SCIP'). We'll set integer variables. Use solver.IntVar. Set lower bound 0. Use constraint X+Y <=200. Constraint 3X+2Y >=400. Difference constraints with binary. Then solve. Check status: if status == pywraplp.Solver.OPTIMAL: print int value of objective? It says print only optimal objective value. Should print integer dollars. If not optimal, print "No Best Solution". Also need rounding to nearest dollar? The objective is integer because coefficients integer and X,Y integer. So no rounding needed. But still print as integer. Use int(round(obj_value)). Use solver.Objective().Value().

Edge: Might be unbounded? Not here because bounds. So print value.

Let's produce program. Use main guard. Print only objective. No other output. Let's produce final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (integer, non‑negative)
    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')

    # Binary variable to model |X - Y| >= 50
    b = solver.IntVar(0, 1, 'b')   # b = 0 -> X >= Y + 50
                                    # b = 1 -> Y >= X + 50

    M = 200  # Big‑M large enough for the constraints

    # Resource limit
    solver.Add(X + Y <= 200)

    # Performance requirement
    solver.Add(3 * X + 2 * Y >= 400)

    # Difference constraints
    solver.Add(X - Y >= 50 - M * b)
    solver.Add(Y - X >= 50 - M * (1 - b))

    # Objective: minimize cost
    solver.Minimize(500 * X + 300 * Y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```
