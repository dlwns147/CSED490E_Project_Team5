# mamo_easy-130 seed 2 (mamo) group FIXED
gold 50 | CHEAP answer 30.0 | THINK answer 50.0

## Problem
An environmental organization is planning to initiate two projects for the conservation of nature: Project $X$ and Project $Y$. These projects could involve activities like tree plantation, clean-up drives, awareness campaigns, etc. The total cost associated with these projects are $0.5$ units per activity for project $X$ and $0.3$ units per activity for project $Y$, respectively.\n\nHowever, there are certain constraints on how many activities can be carried out due to limited resources and manpower:\n- The combined number of activities for 2 times Project X and 3 times Project Y cannot exceed 5000.\n- Additionally, the difference in activities between Project X and Project Y must be at least 100 to maintain a balance in initiatives.\n\nGiven that the number of activities undertaken in each project should be integers (as we cannot have fractional activities), what is the minimum possible total cost (in units) required to conduct these projects while adhering to these constraints? Provide your answer rounded off to nearest integer.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (integers)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    # Binary variable for the disjunction
    b = solver.IntVar(0, 1, 'b')

    # Constraint: 2x + 3y <= 5000
    solver.Add(2 * x + 3 * y <= 5000)

    # Big‑M for the difference constraint
    M = 5000

    # If b = 1: x - y >= 100
    # If b = 0: y - x >= 100
    solver.Add(x - y >= 100 - M * (1 - b))
    solver.Add(y - x >= 100 - M * b)

    # Objective: minimize 0.5x + 0.3y
    objective = solver.Objective()
    objective.SetCoefficient(x, 0.5)
    objective.SetCoefficient(y, 0.3)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Round to nearest integer as requested
        print(round(objective.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (661 tokens)
We need to create program. Problem: minimize cost: 0.5 x + 0.3 y subject to:

2x + 3y <= 5000
x - y >= 100
x,y integers >=0.

Goal: minimal cost. Since coefficients positive, we want smallest x,y satisfying constraints. So minimize cost. Let's analyze manually: cost per activity: X 0.5, Y 0.3. So Y cheaper per activity. But constraint 2x+3y <=5000 and x - y >= 100. We need minimal cost. Likely use as many Y as possible subject to constraints, but x must be at least y+100. So we can set x = y+100. Then 2(x)+3y = 2(y+100)+3y = 5y+200 <= 5000 => 5y <= 4800 => y <= 960. So y max 960. We want minimize cost: cost = 0.5x+0.3y = 0.5(y+100)+0.3y = 0.8y+50. So cost increases with y. So we want smallest y that satisfies constraints. Lower bound for y? Since x-y>=100, and x>=0, y can be negative? No, activities nonnegative, so y>=0. Also x=y+100 must be >=0. So y>=0. So minimal y is 0? Let's check constraint 2x+3y <=5000 with y=0 gives x=100. Then 2*100+0=200 <=5000 OK. So feasible. So minimal cost occurs at y=0, x=100. cost = 0.5*100+0.3*0=50. So optimum cost 50 units.

Thus program should output 50. But we need to produce program that solves using OR-Tools and prints the optimal objective value (rounded to nearest integer). They say "rounded off to nearest integer" but since cost 50 exactly integer, no rounding needed. But we need to print only the optimal objective value. So we just print 50.

But we need to implement integer variables, constraints, objective. Use pywraplp.

Also if no solution print "No Best Solution". But we have solution. So output 50.

Edge: solver SCIP may give floating objective. We should round. So print round(solution.ObjectiveValue()).

Ok.

Let's craft code.

Important: Use solver = pywraplp.Solver.CreateSolver('SCIP'). Then define variables: x = solver.IntVar(0, solver.infinity(), 'x'); y = solver.IntVar(0, solver.infinity(), 'y'); constraints: 2x + 3y <= 5000; x - y >= 100; objective: minimize 0.5*x + 0.3*y. Solve. Check status: if status == solver.OPTIMAL: print round(solver.Objective().Value()); else print "No Best Solution".

Ok.

Edge: Need to set variable bounds: infinite is solver.infinity().

Let's write code.

Also we need to import pywraplp.

Return code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: number of activities for projects X and Y (integers)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(2 * x + 3 * y <= 5000)   # resource limit
    solver.Add(x - y >= 100)            # balance constraint

    # Objective: minimize total cost
    solver.Minimize(0.5 * x + 0.3 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print the optimal objective value rounded to nearest integer
        print(round(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
