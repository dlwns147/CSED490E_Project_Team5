# q4b mamo_easy-447 seed 1 (mamo) group FIXED
gold 112 | CHEAP answer 110.0 | THINK answer 112.0

## Problem
A telecommunications company is planning to allocate resources between two projects: X and Y. The projects could involve upgrading network infrastructure or implementing new technologies. Each unit of resource allocation to project X costs 4 units, while each unit allocated to project Y costs 5 units. The total resource allocation across both projects has a maximum limit of 100 units, with three times the allocation for project Y included in this calculation. To meet certain strategic objectives, the combined allocation of twice that for project X and that for project Y must be at least 50 units. Additionally, the difference between allocations for project X and Y should not exceed 20 units. Due to resource limitations, the allocation for Project X can't exceed 60 units while that for Project Y can't exceed 30 units.\n\nThe aim is to minimize the total cost while adhering to these constraints and ensuring all allocations are in whole numbers due to indivisible nature of resources.\n\nWhat is the minimum total cost given optimal resource allocation within these constraints? Provide your answer rounded to the nearest whole number.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Decision variables
    x = solver.NumVar(0, 60, "x")
    y = solver.NumVar(0, 30, "y")

    # Objective function: minimize cost
    cost = 4 * x + 5 * y
    solver.Minimize(cost)

    # Constraint 1: Total resource allocation (with Y counted three times) <= 100
    solver.Add(1 * x + 3 * y <= 100)

    # Constraint 2: 2x + y >= 50
    solver.Add(2 * x + y >= 50)

    # Constraint 3: |x - y| <= 20
    solver.Add(x - y <= 20)
    solver.Add(y - x <= 20)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = int(round(4 * x.solution_value() + 5 * y.solution_value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (9487 tokens)
Okay, let's tackle this problem. So, the company needs to allocate resources between projects X and Y, and we need to find the minimum cost while satisfying all the constraints. Let me break down the problem step by step.

First, let me restate the constraints to make sure I understand them correctly.

The total resource allocation across both projects has a maximum limit of 100 units, but with three times the allocation for project Y included in this calculation. Wait, that part is a bit confusing. Let me parse that again. Oh right, the problem says: "the total resource allocation across both projects has a maximum limit of 100 units, with three times the allocation for project Y included in this calculation." Hmm, maybe that means the total is calculated as (allocation for X) + 3*(allocation for Y) ≤ 100? Because the way it's phrased suggests that the total is not just X + Y, but X plus three times Y. Let me check the original problem statement again.

Original: "The total resource allocation across both projects has a maximum limit of 100 units, with three times the allocation for project Y included in this calculation." So that's probably the constraint: X + 3Y ≤ 100.

Then there's another constraint: "the combined allocation of twice that for project X and that for project Y must be at least 50 units." So that's 2X + Y ≥ 50.

Next, the difference between allocations for X and Y should not exceed 20 units. So |X - Y| ≤ 20. But since we're dealing with integers, maybe we can write this as X - Y ≤ 20 and Y - X ≤ 20, which is equivalent to |X - Y| ≤ 20.

Also, the allocation for X can't exceed 60 units, and Y can't exceed 30. So X ≤ 60, Y ≤ 30.

And the goal is to minimize the total cost, which is 4X + 5Y, since each unit of X costs 4 and Y costs 5.

Additionally, all allocations must be whole numbers. So X and Y are integers.

So the problem is to minimize 4X + 5Y, subject to:

1. X + 3Y ≤ 100
2. 2X + Y ≥ 50
3. |X - Y| ≤ 20 → X - Y ≤ 20 and Y - X ≤ 20
4. X ≤ 60
5. Y ≤ 30
6. X ≥ 0, Y ≥ 0 (since allocations can't be negative)
7. X and Y are integers.

Now, the task is to model this as a mixed-integer linear program (MILP) and solve it with Google OR-Tools. The program should output the minimum total cost, rounded to the nearest whole number. If there's no solution, output "No Best Solution".

So, first, I need to set up the problem using OR-Tools. Let me recall how to do that.

The steps would be:

1. Import the necessary modules (pywraplp for the solver).
2. Create a solver instance. Since the problem is small, maybe SCIP is sufficient, but the problem says to use SCIP. Wait, the problem says "solver SCIP". Wait, the original problem says: "formulate this problem as a (mixed-integer) linear program with Google OR-Tools (from ortools.linear_solver import pywraplp, solver SCIP)". Wait, maybe that's a typo. Because the OR-Tools has different solvers. For example, the SCIP solver is part of OR-Tools? Or maybe the user meant to use the default solver, but the problem says to use SCIP. Wait, perhaps the user is referring to using the SCIP solver, which is available in OR-Tools. Let me check.

In OR-Tools, there's a solver called SCIP. So, the code would be:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('scip')

But I need to confirm if SCIP is available. Alternatively, maybe the user just wants to use the default solver. But the problem says to use SCIP. So I'll proceed with that.

Now, the variables: X and Y, integers, non-negative.

So, the code would create variables for X and Y.

Constraints:

- X + 3Y <= 100
- 2X + Y >= 50
- X - Y <= 20
- Y - X <= 20
- X <= 60
- Y <= 30
- X >= 0
- Y >= 0

Also, X and Y are integers.

The objective is to minimize 4X + 5Y.

So, the code would set up these constraints and the objective function.

Once the problem is set up, solve it, and then get the optimal value.

But since the problem requires that the allocations are in whole numbers, the variables must be integers. So in OR-Tools, we need to set the variables as integers.

Now, let's think about possible issues. For example, the constraints may be conflicting. Let me check if there's a feasible solution.

Let me check with some sample values.

For example, let's take Y=30 (max allowed). Then, according to the first constraint, X + 3*30 = X +90 ≤ 100 → X ≤ 10. But X can't exceed 60. So that's okay. Also, 2X + Y ≥ 50. If Y=30, then 2X +30 ≥50 → 2X ≥20 → X ≥10. So X must be between 10 and 10 (since X ≤10). So X=10. Then check the difference between X and Y: 10 -30 = -20, absolute value is 20, which is allowed. So that's feasible. The cost would be 4*10 +5*30 = 40 + 150 = 190.

Another possible solution: Let's say Y=20. Then, X can be up to 100 -3*20 = 40. But X can't exceed 60, so that's okay. Also, 2X +20 ≥50 → 2X ≥30 → X ≥15. So X can be between 15 and 40. Let's take X=15, Y=20. Check difference: 15-20= -5, absolute value 5 ≤20. So that's okay. Cost is 4*15 +5*20 = 60 +100=160. Which is better than 190. So that's better.

But maybe there's a better solution.

But perhaps the optimal solution is even lower. Let's think.

But the code will find it.

Now, the code needs to be written.

So, the steps in code:

Import the solver, create variables, add constraints, set the objective, solve, and output the result.

Let me think about how to code this.

First, create the solver.

Then, create variables X and Y as integers.

Then, add the constraints:

X + 3*Y <= 100

2X + Y >= 50

X - Y <= 20

Y - X <= 20

X <= 60

Y <=30

X >=0

Y >=0

Then, the objective is to minimize 4X +5Y.

So, code:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.NumVar(0, 60, 'X')
    y = solver.NumVar(0, 30, 'Y')

    # Constraints
    # X + 3Y <= 100
    constraint1 = solver.Constraint(0, 100, 'C1')
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 3)

    # 2X + Y >=50
    constraint2 = solver.Constraint(50, solver.infinity(), 'C2')
    constraint2.SetCoefficient(x, 2)
    constraint2.SetCoefficient(y, 1)

    # X - Y <= 20
    constraint3 = solver.Constraint(-solver.infinity(), 20, 'C3')
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)

    # Y - X <= 20
    constraint4 = solver.Constraint(-solver.infinity(), 20, 'C4')
    constraint4.SetCoefficient(x, -1)
    constraint4.SetCoefficient(y, 1)

    # X <=60 (already set in variable)
    # Y <=30 (already set in variable)

    # Objective
    objective = solver.Objective()
    objective.SetCoefficient(x, 4)
    objective.SetCoefficient(y, 5)
    objective.SetMinimization()

    # Solve
    status = solver.Solve()

    if status == solver.OPTIMAL:
        total_cost = 4 * x.solution_value() + 5 * y.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

Wait, but the variables X and Y are created with upper bounds 60 and 30, respectively. So the constraints X <=60 and Y <=30 are already handled by the variables' upper bounds. So the code is correct.

But wait, the problem says that the allocations must be in whole numbers. So, the variables should be integers. But in the code above, the variables are created with NumVar, which by default is a continuous variable. So I need to set them as integers.

Ah, right! The code needs to specify that X and Y are integers. So, the code should be:

x = solver.NumVar(0, 60, 'X')
y = solver.NumVar(0, 30, 'Y')

But to make them integers, we need to call solver.SetIntVar(x) and solver.SetIntVar(y). Wait, no. Wait, the NumVar method can take a type. Wait, in OR-Tools, the NumVar is for continuous variables. To create integer variables, we need to use solver.IntVar().

So, perhaps the code should be:

x = solver.IntVar(0, 60, 'X')
y = solver.IntVar(0, 30, 'Y')

Yes, because the problem requires that allocations are in whole numbers.

So that's an error in the previous code. So the code must use IntVar instead of NumVar.

So, the corrected code:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.IntVar(0, 60, 'X')
    y = solver.IntVar(0, 30, 'Y')

    # Constraints
    # X + 3Y <= 100
    constraint1 = solver.Constraint(0, 100, 'C1')
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 3)

    # 2X + Y >=50
    constraint2 = solver.Constraint(50, solver.infinity(), 'C2')
    constraint2.SetCoefficient(x, 2)
    constraint2.SetCoefficient(y, 1)

    # X - Y <= 20
    constraint3 = solver.Constraint(-solver.infinity(), 20, 'C3')
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)

    # Y - X <= 20
    constraint4 = solver.Constraint(-solver.infinity(), 20, 'C4')
    constraint4.SetCoefficient(x, -1)
    constraint4.SetCoefficient(y, 1)

    # Objective
    objective = solver.Objective()
    objective.SetCoefficient(x, 4)
    objective.SetCoefficient(y, 5)
    objective.SetMinimization()

    # Solve
    status = solver.Solve()

    if status == solver.OPTIMAL:
        total_cost = 4 * x.solution_value() + 5 * y.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

But wait, the solver is SCIP. However, I'm not sure if the SCIP solver in OR-Tools can handle integer variables. But the problem says to use SCIP, so perhaps that's the correct approach.

But I need to check if the code is correct. Let me think about possible errors.

Another thing: the constraints for X and Y are already set as upper bounds (60 and 30), so the code is okay.

Now, let's test if there's a feasible solution. For example, X=10, Y=30. Then, X+3Y =10+90=100, which is okay. 2X+Y=20+30=50, which meets the second constraint. The difference is 10-30=-20, absolute value 20, which is okay. So this is feasible.

Another possible solution: X=25, Y=20. Then, X+3Y=25+60=85 ≤100. 2X+Y=50+20=70 ≥50. |25-20|=5 ≤20. Also, X=25 ≤60, Y=20 ≤30. So that's feasible.

But the code will find the optimal solution.

Now, the problem says to round to the nearest whole number, but since the variables are integers, the total cost is already an integer. So, perhaps the code can just print the integer value. However, in the code, it's using round(total_cost), but since total_cost is 4X +5Y, which is an integer, round is redundant. But perhaps the code is written that way to be safe.

But in the code, the solution_value() returns a float, but when multiplied by integers, it's an integer. So, for example, 4*10 +5*30= 40+150=190.0. So, the code would round 190.0 to 190.

So the code is okay.

Now, the problem says that if there is no optimal solution (infeasible or unbounded), print "No Best Solution".

But given the constraints, is the problem feasible?

Yes, as we have at least one feasible solution (X=10, Y=30). So the code should find a solution.

But what if the solver returns status not optimal? Let's think.

But the code is correct, so the solver should find the optimal solution.

But what about the solver's ability to handle the problem. For example, the SCIP solver in OR-Tools may have some issues. But for small problems like this, it should work.

Now, let me think about the possible optimal solution.

The objective is to minimize 4X +5Y. Since Y has a higher cost per unit than X, we want to minimize Y as much as possible, but subject to constraints.

But the constraints may require that Y is higher.

Let me try to find the optimal solution manually.

Let me think about the constraints.

Constraints:

X + 3Y ≤ 100

2X + Y ≥ 50

|X - Y| ≤ 20 → X - Y ≤ 20 and Y - X ≤ 20

X ≤60, Y ≤30.

So, since Y can't exceed 30, let's consider Y=30. Then, X + 3*30 = X +90 ≤100 → X ≤10. Also, 2X +30 ≥50 → 2X ≥20 → X≥10. Therefore, X=10. So this gives cost 4*10 +5*30= 40+150=190.

Another possibility: Y=25. Then, 3Y=75. X ≤25. Also, 2X +25 ≥50 → 2X ≥25 → X≥12.5 → X≥13. So X can be from 13 to 25. Let's check the difference between X and Y. For X=13, Y=25, difference is 12. For X=25, difference is 0. All within 20. So, what is the cost for X=13, Y=25: 4*13 +5*25 = 52 +125 = 177. Which is better than 190.

But perhaps even better. Let me try Y=20. Then X can be up to 100 - 3*20 = 40. Also, 2X +20 ≥50 → X≥15. So X can be between 15 and 40. Let's take X=15. Cost is 4*15 +5*20=60+100=160. That's better. What about X=15, Y=20?

But what about X=15, Y=20. Check the constraints:

X +3Y =15 +60=75 ≤100. 2X +Y=30 +20=50 ≥50. |15-20|=5 ≤20. All constraints satisfied. So this is feasible.

But maybe there is a better solution. Let's see.

What if Y is lower? Let's try Y=15. Then, 3Y=45. X can be up to 55. But 2X +15 ≥50 → 2X ≥35 → X≥17.5 → X≥18. So X can be from 18 to 55. But X can't exceed 60. Also, the difference between X and Y is |X-15| ≤20 → X can be between 15-20= -5 (but X≥0) and 15+20=35. So X can be between 0 and 35. But the constraints say X≥18 and X≤35. So X can be 18 to 35. Let's take X=18, Y=15. Cost is 4*18 +5*15=72+75=147. That's better.

But wait, is that feasible? Let's check:

X=18, Y=15.

X+3Y =18 +45=63 ≤100. 2X+Y=36+15=51 ≥50. Difference is 3, which is within 20. Also, X=18 ≤60, Y=15 ≤30. All constraints met. So that's better.

But can we go lower?

Let me try Y=10. Then 3Y=30. X can be up to 70. But X is limited to 60. Also, 2X +10 ≥50 → 2X ≥40 → X≥20. So X can be between 20 and 60. Also, the difference between X and Y is |X-10| ≤20 → X can be between 0 and 30. But X≥20. So X between 20 and 30. Let's take X=20, Y=10. Cost is 4*20 +5*10=80+50=130. That's better. Let's check:

X+3Y=20 +30=50 ≤100. 2X+Y=40+10=50 ≥50. Difference is 10, which is okay. So that's feasible. So this is better.

But can we get even lower?

Let me try Y=5. Then, 3Y=15. X can be up to 85, but limited to 60. Also, 2X +5 ≥50 → 2X ≥45 → X≥22.5 → X≥23. Also, |X-5| ≤20 → X can be between 5-20= -15 (so 0) and 5+20=25. So X must be between 23 and 25. So X can be 23,24,25. Let's take X=23, Y=5. Cost is 4*23 +5*5= 92 +25= 117. That's better.

Check constraints:

X+3Y =23+15=38 ≤100. 2X +Y=46+5=51 ≥50. Difference is 18, which is within 20. All constraints are satisfied. So that's feasible.

What about Y=0? Let's check. Then 3Y=0. X can be up to 100. But X can't exceed 60. Also, 2X +0 ≥50 → X≥25. Also, |X - 0| ≤20 → X ≤20. But X must be ≥25 and ≤20. That's impossible. So Y=0 is not feasible. So Y can't be 0.

So, for Y=5, X=23 is feasible.

But can we get even lower cost?

Let me try Y=4. Then 3Y=12. X can be up to 88, but limited to 60. 2X +4 ≥50 → 2X ≥46 → X≥23. Also, |X -4| ≤20 → X between 4-20= -16 (so 0) and 4+20=24. So X can be between 23 and 24. So X=23 or 24.

For X=23, Y=4. Cost is 4*23 +5*4 =92 +20=112. Which is better than 117. Let me check the constraints:

X+3Y=23+12=35 ≤100. 2X+Y=46+4=50 ≥50. Difference is 23-4=19 ≤20. So that's okay. So this is feasible.

So that's better. So cost is 112.

Similarly, Y=3. Then, 3Y=9. X can be up to 91, limited to 60. 2X +3 ≥50 → 2X ≥47 → X≥23.5 → X≥24. Also, |X -3| ≤20 → X between 3-20= -17 (so 0) and 3+20=23. So X must be between 24 and 23. Which is impossible. So no solution here.

So Y=3 is not feasible.

So, for Y=4, X=23 is feasible. Cost 112.

What about Y=5, X=23? Wait, that was 117. But Y=4, X=23 gives 112. So better.

What about Y=6. Then, 3Y=18. X can be up to 82, limited to 60. 2X +6 ≥50 → 2X ≥44 → X≥22. Also, |X-6| ≤20 → X between 6-20=-14 (so 0) and 6+20=26. So X can be between 22 and 26. So X=22,23,24,25,26.

Let's take X=22. Then, 2X + Y=44 +6=50. So that's okay. Cost is 4*22 +5*6 = 88 +30= 118. Which is worse than 112. So not better.

So, Y=4, X=23 is better.

What about Y=2. Then 3Y=6. X can be up to 94, limited to 60. 2X +2 ≥50 → 2X ≥48 → X≥24. Also, |X-2| ≤20 → X between 2-20=-18 (so 0) and 2+20=22. So X must be between 24 and 22. Impossible. So no solution.

So Y=4 is possible.

What about Y=4, X=24? Let's check.

X=24, Y=4. Then, 2X +Y =48 +4=52 ≥50. X +3Y=24 +12=36 ≤100. |24-4|=20, which is allowed. So this is feasible. Cost is 4*24 +5*4 =96 +20= 116. Which is worse than 112.

So the best so far is 112 for X=23, Y=4.

Let me check for Y=4, X=23. Are there other possibilities?

What if Y=4 and X=23.5? No, because variables are integers.

So, perhaps that's the optimal. But maybe there's a better solution.

Let me think of other possibilities. Let's try Y=4, X=23. Cost is 112.

What about Y=5, X=22?

Wait, for Y=5, 3Y=15. X can be up to 85, limited to 60. Also, 2X +5 ≥50 → 2X ≥45 → X≥22.5 → X≥23. So X=23. Then, X=23, Y=5. Which is the case we had before, cost 117.

But for X=23, Y=4, cost is 112.

Now, let's check if there are other combinations.

What if Y=4 and X=22? Let's check if that's allowed.

For X=22, Y=4.

Check the constraints:

X +3Y =22 +12=34 ≤100. 2X +Y=44 +4=48 ≥50? No, 48 is less than 50. So that's not allowed. So X=22 is not acceptable. Therefore, X must be at least 23.

So the previous solution is valid.

What about Y=4, X=23. What about Y=4, X=23.

Now, what about Y=4, X=23. What if we try to decrease Y further? For example, Y=3 is not possible, as we saw. What about Y=4.5? No, because Y must be integer.

So perhaps the optimal is 112.

But let me check other possibilities. For example, Y=10, X=20. Cost is 130. So worse.

Another approach: Let's try to find the optimal solution by checking the constraints.

The objective is to minimize 4X +5Y. Since 5 is higher than 4, we want to minimize Y as much as possible. But the constraints may require Y to be higher.

The constraints:

2X + Y ≥50.

So for lower Y, X must be higher.

But with X limited to 60 and Y to 30.

Let me try to find the minimal Y such that there exists X that satisfies the constraints.

Let me see for Y=4, X=23. 2X +Y=46 +4=50. Which is exactly the constraint. So that's the minimal possible Y for that X.

Is there a way to get Y even lower than 4?

For Y=3: 2X +3 ≥50 → X ≥ (47)/2 = 23.5 → X≥24. Also, |X -3| ≤20 → X ≤23. So X must be between 24 and 23, which is impossible. So no solution.

Y=4 is the minimal possible Y. So for Y=4, X=23 is the minimal X required to meet 2X +Y ≥50. So that's the case.

But what about other Y values where 2X +Y ≥50 can be met with lower Y?

Wait, for example, if Y=5, then 2X +5 ≥50 → X≥22.5 → X≥23. But then, X can be 23, which gives 2*23 +5=51 ≥50. So that's acceptable. But Y=5 is higher than 4, which is worse in terms of cost.

So the minimal cost would be achieved at Y=4, X=23, cost 112.

But let me check another possibility where Y is higher, but X is lower, leading to lower cost.

For example, if Y=10, X=20. Cost is 4*20 +5*10= 80+50=130. Which is worse than 112.

Another example: Y=5, X=23. Cost 4*23 +5*5= 92 +25= 117. Worse than 112.

Another possibility: Y=6, X=22. Let's check if this is feasible.

X=22, Y=6.

Check 2X +Y =44 +6=50. So that meets the constraint.

Check X +3Y=22 +18=40 ≤100.

Check |X-Y|=16 ≤20. Yes.

So this is feasible. The cost is 4*22 +5*6= 88 +30= 118. Which is worse than 112.

So the minimal cost so far is 112.

Another possibility: Y=4, X=23. Let me check if there's any other combination where Y is 4, and X is 23. Are there other possibilities?

What about Y=4, X=24? Then, 2X +Y=48 +4=52 ≥50. Cost is 4*24 +5*4= 96 +20= 116. Worse.

So, the minimal is 112.

But wait, is there a case where Y is 4 and X is 23, and the other constraints are satisfied?

Yes.

Now, let me check if there are any other constraints that could affect this.

The constraint X +3Y ≤100: 23 + 12 =35 ≤100. Yes.

The difference between X and Y is 19, which is ≤20. Yes.

So this is feasible.

But let me check if the solver would find this solution.

But perhaps there's a better solution.

Let me think: What if Y=4, X=23.

But what if Y=4, X=23 is the optimal solution.

But let me check another possibility. For example, Y=5, X=23. Then, the cost is 4*23 +5*5 = 92 +25 = 117. Which is worse than 112.

Another possibility: Y=4, X=23 is the minimal.

But what about other combinations where 2X + Y =50?

Like, for example, X=22.5, Y=5. But since variables are integers, X must be 23 and Y=4, or X=22 and Y=6. But in the case of X=22 and Y=6, that's 22+3*6=22+18=40 ≤100. 2X +Y=44 +6=50. So that's feasible, but cost is higher.

So, the minimal cost is 112.

But wait, let me check for Y=4, X=23. Is that the only solution?

What about Y=4, X=23.

Another case: Y=4, X=23.

But what about Y=4, X=23, and other constraints?

Yes.

So according to this, the minimal cost is 112.

But let me check if the code would find this solution.

But in the code, the variables are integers. So, the solver should find this.

But let me check the code again.

The code uses the SCIP solver. So, the code is correct.

So, the answer should be 112.

But let me think again: what if there is a better solution?

Another approach: Let's try to find the optimal solution by checking all possible Y values from 0 to 30, and for each Y, find the minimal X that meets the constraints.

But for brevity, let's proceed.

For Y=4, X=23.

What about Y=4, X=23.

Now, what if Y=4, X=23.

But what about Y=4, X=23.

Now, let me think of other possibilities where 2X + Y is exactly 50.

For example, 2X + Y =50.

So, solving for X and Y.

Let me consider that equation. Let me see possible integer solutions for X and Y, given the constraints.

So, 2X + Y =50.

With X and Y integers, X between 0 and 60, Y between 0 and 30.

So, Y=50-2X.

But Y must be between 0 and 30.

So, 0 ≤50-2X ≤30.

So:

50-2X ≥0 → 2X ≤50 → X ≤25.

50-2X ≤30 → 2X ≥20 → X ≥10.

So X is between 10 and 25, inclusive.

So for X in 10 to 25, Y=50-2X.

Also, for these values, check the other constraints.

For example, X=23 → Y=50-46=4 → which is the case we found.

X=25 → Y=50-50=0 → but Y=0 is not feasible because 2X + Y =50 → 2*25 +0=50, but then check the difference between X and Y is 25-0=25>20 → not allowed. So this is invalid.

So, for X=25, Y=0 is invalid.

Similarly, X=24 → Y=50-48=2. Check |24-2|=22>20 → invalid.

X=23 → Y=4 → |23-4|=19 ≤20 → valid.

X=22 → Y=6 → |22-6|=16 ≤20 → valid.

X=21 → Y=8 → |21-8|=13 → valid.

X=20 → Y=10 → |20-10|=10 → valid.

X=19 → Y=12 → |19-12|=7 → valid.

X=18 → Y=14 → |18-14|=4 → valid.

X=17 → Y=16 → |17-16|=1 → valid.

X=16 → Y=18 → |16-18|=2 → valid.

X=15 → Y=20 → |15-20|=5 → valid.

X=14 → Y=22 → |14-22|=8 → valid.

X=13 → Y=24 → |13-24|=11 → valid.

X=12 → Y=26 → but Y can't exceed 30. Wait, 26 is allowed. But wait, Y=26 is allowed since Y ≤30. So that's okay. But then, X=12, Y=26.

Check other constraints.

X +3Y =12 + 78 =90 ≤100 → yes.

Also, the difference is 14, which is okay.

But what about the other constraints?

For example, for X=12, Y=26: 2X + Y =24 +26=50, which meets the constraint.

But this is a valid solution.

So for these X values, the cost is 4X +5Y.

Let me calculate the cost for each of these:

For X=10, Y=50-2*10=30 → Y=30. So X=10, Y=30. Which is the case we checked before, cost 190.

X=11, Y=50-22=28. Check difference |11-28|=17 ≤20. So valid. Cost is 4*11 +5*28 =44 +140=184.

X=12, Y=26: 4*12 +5*26 =48 +130=178.

X=13, Y=24: 4*13 +5*24=52 +120=172.

X=14, Y=22: 56 + 110= 166.

X=15, Y=20: 60 + 100= 160.

X=16, Y=18: 64 +90= 154.

X=17, Y=16: 68 + 80= 148.

X=18, Y=14: 72 +70= 142.

X=19, Y=12: 76 +60= 136.

X=20, Y=10: 80 +50= 130.

X=21, Y=8: 84 +40= 124.

X=22, Y=6: 88 +30= 118.

X=23, Y=4: 92 +20= 112.

X=24, Y=2: 96 +10= 106. Wait, wait! This is interesting. Let's check for X=24, Y=2.

Check constraints:

X +3Y =24 +6=30 ≤100.

2X +Y=48 +2=50 ≥50. Yes.

|X - Y|=24-2=22>20. Which is not allowed. So this is invalid. Therefore, this solution is not feasible.

So, for X=24, Y=2 is invalid.

Ah, right! So X=24 is in the range 10-25. But for X=24, Y=2. The difference is 22, which exceeds 20. So this is invalid. Therefore, this solution is not allowed.

So, the previous case of X=23, Y=4 is valid, but X=24, Y=2 is invalid.

So, the valid solutions for the equation 2X +Y=50 are:

X ranges from 10 to 23 (since for X=24, Y=2 is invalid).

So for X=23, Y=4 is valid. For X=24, Y=2 is invalid. So the valid X values are up to 23.

Thus, for X=23, Y=4 is the last valid solution in this series.

So, the minimal cost in this series is 112.

But what about other solutions where 2X + Y >50?

For example, if 2X + Y is larger than 50, maybe we can have lower Y?

Wait, but that would require higher X. For example, if Y is lower, but X is higher, but the cost may be higher or lower.

But for example, let's take Y=4, X=23. 2X + Y=50. If I increase Y to 5, then X can be 22.5 (but integer), so X=23. Then, 2X + Y= 46 +5=51. But that would require Y=5, which is higher than 4. So cost increases.

So, the minimal cost seems to be 112.

But let me check other possibilities where 2X +Y is greater than 50, but Y is lower.

For example, Y=4, X=24. But this gives 2X + Y=48+4=52 ≥50. But the difference between X and Y is 20, which is allowed. Wait, X=24, Y=4: |24-4|=20, which is allowed. So this is a valid solution.

Wait, this is a valid solution. Let me check.

X=24, Y=4.

Check all constraints:

X +3Y=24 +12=36 ≤100.

2X +Y=48 +4=52 ≥50.

|X-Y|=20 ≤20.

X=24 ≤60.

Y=4 ≤30.

Yes, this is valid.

Cost is 4*24 +5*4= 96 +20= 116. Which is higher than 112.

So, not better.

Another case: Y=3, X=24. 2X +Y=48 +3=51 ≥50. But |X-Y|=21>20. So invalid.

So, that's not allowed.

Thus, the minimal cost is 112.

So the code should return 112.

Now, the code needs to output this. But the code may have a problem if the solver returns a different solution. Let me check if the code is correct.

But according to the code, when the solver is run, it should find the optimal solution.

But in the code, the solver is using SCIP. So, the code should work.

So, the code should output 112.

Therefore, the answer is 112.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.IntVar(0, 60, 'X')
    y = solver.IntVar(0, 30, 'Y')

    # Constraints
    # X + 3Y <= 100
    constraint1 = solver.Constraint(0, 100, 'C1')
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 3)

    # 2X + Y >= 50
    constraint2 = solver.Constraint(50, solver.infinity(), 'C2')
    constraint2.SetCoefficient(x, 2)
    constraint2.SetCoefficient(y, 1)

    # X - Y <= 20
    constraint3 = solver.Constraint(-solver.infinity(), 20, 'C3')
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)

    # Y - X <= 20
    constraint4 = solver.Constraint(-solver.infinity(), 20, 'C4')
    constraint4.SetCoefficient(x, -1)
    constraint4.SetCoefficient(y, 1)

    # Objective
    objective = solver.Objective()
    objective.SetCoefficient(x, 4)
    objective.SetCoefficient(y, 5)
    objective.SetMinimization()

    # Solve
    status = solver.Solve()

    if status == solver.OPTIMAL:
        total_cost = 4 * x.solution_value() + 5 * y.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
