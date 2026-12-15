# mamo_complex-201 seed 3 (mamo) group FIXED
gold 148.6 | CHEAP answer 149.0 | THINK answer 148.61089494163426

## Problem
International Wool Company operates a large farm on which sheep are raised. The farm manager determined that for the sheep to grow in the desired fashion, they need at least minimum amounts of four nutrients (the nutrients are nontoxic so the sheep can consume more than the minimum without harm). The manager is considering three different grains to feed the sheep. The nutrients listed are A, B, C, and D. For Grain 1: Nutrient A is present in the amount of 20 units per pound. Nutrient B is present in the amount of 10 units per pound. Nutrient C is present in the amount of 50 units per pound. Nutrient D is present in the amount of 6 units per pound. The cost of Grain 1 is 41 cents per pound. For Grain 2: Nutrient A is present in the amount of 30 units per pound. Nutrient B is present in the amount of 10 units per pound. Nutrient C is present in the amount of 30 units per pound. Nutrient D is present in the amount of 2.5 units per pound. The cost of Grain 2 is 36 cents per pound. For Grain 3: Nutrient A is present in the amount of 70 units per pound. Nutrient B is present in the amount of 0 units per pound. Nutrient C is present in the amount of 0 units per pound. Nutrient D is present in the amount of 10 units per pound. The cost of Grain 3 is 96 cents per pound. The minimum daily requirement for each nutrient is also listed: Nutrient A requires 110 units daily. Nutrient B requires 18 units daily. Nutrient C requires 90 units daily. Nutrient D requires 14 units daily. The manager believes that as long as a sheep receives the minimum daily amount of each nutrient, it will be healthy and produce a standard amount of wool. The manager wants to raise the sheep at minimum cost. Find the minimum cost in cents.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: pounds of each grain (continuous, non‑negative)
    x1 = solver.NumVar(0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0, solver.infinity(), 'x3')

    # Nutrient constraints
    solver.Add(20 * x1 + 30 * x2 + 70 * x3 >= 110)  # A
    solver.Add(10 * x1 + 10 * x2 + 0  * x3 >= 18)   # B
    solver.Add(50 * x1 + 30 * x2 + 0  * x3 >= 90)   # C
    solver.Add( 6 * x1 + 2.5 * x2 +10 * x3 >= 14)   # D

    # Objective: minimize cost in cents
    objective = solver.Objective()
    objective.SetCoefficient(x1, 41)
    objective.SetCoefficient(x2, 36)
    objective.SetCoefficient(x3, 96)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(objective.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (978 tokens)
We need to formulate LP: decision variables: amounts of each grain in pounds, presumably continuous (non-negative). The problem is linear programming. Mixed-integer? Not necessary, but we can use continuous. They ask for mixed-integer but not needed. Use OR-Tools.

Constraints: For each nutrient i: sum_j (nutrient_i_j * x_j) >= required_i. Variables non-negative.

Objective: minimize sum_j cost_j * x_j.

Check feasibility: Should be feasible. But we need to produce code that prints optimal objective value in cents.

The objective value is in cents because costs are given in cents per pound. So the objective value will be in cents.

Potential nuance: The solver uses integer variables if we set them as integer. But we can use continuous. They said mixed-integer but we can still use continuous. It's okay.

We need to use SCIP solver. Provide code:

```
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('SCIP not available')
        return
    # variables
    x1 = solver.NumVar(0.0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0.0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0.0, solver.infinity(), 'x3')
    # constraints
    solver.Add(20*x1 + 30*x2 + 70*x3 >= 110) # A
    solver.Add(10*x1 + 10*x2 + 0*x3 >= 18)   # B
    solver.Add(50*x1 + 30*x2 + 0*x3 >= 90)   # C
    solver.Add(6*x1 + 2.5*x2 + 10*x3 >= 14)  # D
    # objective
    solver.Minimize(41*x1 + 36*x2 + 96*x3)
    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')
if __name__ == '__main__':
    main()
```

We need to print only objective value. But they may want a float. But "print ONLY the optimal objective value." So just print the numeric value. If objective is not integer, we should print float. But costs are integer, but objective may be fractional due to fractional variables. So maybe print as integer? The cost is in cents. But fractional pounds can lead to fractional cents? Actually cost per pound is in cents, times fractional pounds gives fractional cents. But maybe they want decimal. It's ambiguous. But we can print as integer if we round? But better print as integer if objective value is integer, else print as integer? They didn't specify rounding. Probably they expect integer because all costs are integers and constraints coefficients are integers except 2.5 for nutrient D in grain 2. So objective can be fractional. But they might want decimal.

Better print with maybe round to 0 decimal? But I'd print as integer if it's close to integer. But safer to print as integer if objective is close to integer. But we can print as integer if it's integer, else print as float with maybe 6 decimal places.

Simpler: print objective value with no formatting: `print(solver.Objective().Value())`. That will print a float.

But they said "print ONLY the optimal objective value." So just printing float is fine.

However, we need to ensure that if no solution, print exactly "No Best Solution". So we need to check status: `pywraplp.Solver.OPTIMAL` or `pywraplp.Solver.FEASIBLE`. The solver may return FEASIBLE for optimum? Usually if unbounded returns `UNBOUNDED`, if infeasible returns `INFEASIBLE`. For optimal we check status == OPTIMAL. If status == OPTIMAL or FEASIBLE? For minimization, if optimum found, status is OPTIMAL. So we check.

Edge: if unbounded, status is UNBOUNDED. Print "No Best Solution".

Thus code.

Also they want "single python code block". Provide as:

```
```python
...
```

```

Ok.

Check constraints: B: 10*x1 + 10*x2 >= 18. C: 50*x1 + 30*x2 >= 90. D: 6*x1 + 2.5*x2 + 10*x3 >= 14.

Ok.

Potential improvement: we might want to set variables as continuous. Already.

Thus final answer.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: pounds of each grain
    x1 = solver.NumVar(0.0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0.0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0.0, solver.infinity(), 'x3')

    # Nutrient constraints
    solver.Add(20 * x1 + 30 * x2 + 70 * x3 >= 110)  # Nutrient A
    solver.Add(10 * x1 + 10 * x2 + 0 * x3  >= 18)   # Nutrient B
    solver.Add(50 * x1 + 30 * x2 + 0 * x3  >= 90)   # Nutrient C
    solver.Add(6  * x1 + 2.5 * x2 + 10 * x3 >= 14)  # Nutrient D

    # Objective: minimize cost in cents
    solver.Minimize(41 * x1 + 36 * x2 + 96 * x3)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
