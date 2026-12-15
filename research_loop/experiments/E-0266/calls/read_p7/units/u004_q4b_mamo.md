# q4b mamo_easy-110 seed 2 (mamo) group FIXED
gold 60 | CHEAP answer 245.0 | THINK answer 60.0

## Problem
A sports coach is planning the training hours for two groups within the team: group X focuses on stamina building and group Y on skill development. The objective is to optimize the team's performance by minimizing the total fatigue score, which is affected by the training intensity and duration for each group. The fatigue scores associated with each hour of training are 2 for group X and 3 for group Y.\n\nThe team has the following constraints for their weekly training schedule: - The combined hours of stamina building (group X) and skill development (group Y) cannot exceed 100 hours, considering the available facilities and trainers.- To ensure a balanced training program, the number of stamina building (group X) hours must be at least 10 more than that of skill development (group Y).\n- Additionally, twice the number of stamina building (group X) hours plus that of skill development (group Y) must be at least 60 to meet minimum fitness standards.\n\nGiven these conditions and aiming for whole numbers of training hours due to scheduling practicalities, what is the minimum total fatigue score for the team given an optimal allocation between stamina building (X) and skill development(Y)? Provide your answer rounded to nearest whole number.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.NumVar(0, solver.infinity(), "X")
    y = solver.NumVar(0, solver.infinity(), "Y")

    # Objective: minimize total fatigue score
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)
    objective.SetMaximization()  # Need to set to max for SCIP, but we are minimizing

    # Constraints
    # 1. Total hours <= 100
    solver.Add(x + y <= 100)

    # 2. X >= Y + 10
    solver.Add(x - y >= 10)

    # 3. 2X + Y >= 60
    solver.Add(2 * x + y >= 60)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_fatigue = 2 * x.solution_value() + 3 * y.solution_value()
        print(int(round(total_fatigue)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (8205 tokens)
Okay, I need to solve this optimization problem using Google OR-Tools. Let me start by understanding the problem thoroughly.

The problem is about minimizing the total fatigue score for two training groups, X and Y. The fatigue per hour is 2 for X and 3 for Y. The constraints are:

1. X + Y ≤ 100 (total hours can't exceed 100)
2. X ≥ Y + 10 (stamina hours must be at least 10 more than skill)
3. 2X + Y ≥ 60 (twice stamina plus skill must be at least 60)
And all variables must be integers since we can't have fractions of hours.

The goal is to find the minimum total fatigue, which is 2X + 3Y. Then, output the minimum value rounded to the nearest whole number. If no solution exists, output "No Best Solution".

First, I need to model this as a linear programming problem. Since the variables are integers, it's an integer linear program (ILP). However, OR-Tools can handle this with the SCIP solver, which is a mixed-integer solver.

Let me outline the steps:

1. Import the necessary modules from OR-Tools.
2. Create a solver instance, probably using SCIP.
3. Define the variables X and Y as integers, with appropriate bounds.
4. Add the constraints:
   - X + Y ≤ 100
   - X - Y ≥ 10
   - 2X + Y ≥ 60
   Also, X and Y must be ≥ 0 (since negative hours don't make sense).
5. Set the objective function to minimize 2X + 3Y.
6. Solve the problem.
7. Check if a solution exists. If yes, output the objective value rounded to nearest integer. If not, output "No Best Solution".

Wait, but the problem says to use whole numbers, so variables are integers. So the solver should handle that.

But wait, OR-Tools' SCIP solver can handle integer variables. So I need to set the variables as integers.

Now, let me think about the constraints again. Let me check if all constraints are correctly modeled.

Constraints:

- X + Y ≤ 100: total hours can't exceed 100.
- X ≥ Y + 10: stamina is at least 10 more than skill.
- 2X + Y ≥ 60: twice stamina plus skill is at least 60.

Also, X and Y must be ≥ 0. But since X is at least Y + 10, and Y can't be negative, maybe X is at least 10. But perhaps we need to set lower bounds for X and Y.

But in the problem statement, the constraints are:

The second constraint is X ≥ Y + 10. So Y can be 0, then X must be ≥ 10. But if Y is negative, but that's not possible. So the variables must be non-negative integers.

So the variables X and Y are integers ≥ 0.

Now, how to model this in OR-Tools.

In code:

Import solver.

Create a solver instance. For SCIP, maybe the solver is created with the appropriate parameters.

But in OR-Tools, the solver is created using the pywraplp module. Let me check the code structure.

The standard approach is:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        return

    # variables
    x = solver.NumVar(0, 100, 'X')
    y = solver.NumVar(0, 100, 'Y')

    # but wait, since variables are integers, we need to set them as integers.

Wait, the NumVar function can take a type. Wait, in the OR-Tools API, the variables are created with a lower bound, upper bound, and a name. But for integers, we need to set the type.

Wait, perhaps I should use the IntVar method. Let me check the documentation.

Ah, right. The correct way is to use solver.IntVar() for integer variables.

So:

x = solver.IntVar(0, 100, 'X')
y = solver.IntVar(0, 100, 'Y')

But wait, the upper bounds for X and Y can't be more than 100, since X + Y ≤ 100. However, if X is 100, Y must be 0. But perhaps the upper bound for X is 100, and same for Y. But maybe that's not necessary. However, for the solver, setting the upper bound as 100 is okay, but maybe we can set it to a higher value, but since the constraints will limit them, it's okay.

But for the first constraint, X + Y ≤ 100. So the maximum possible value for X is 100 (if Y is 0). Similarly for Y. So setting the upper bound as 100 is acceptable.

Now, the constraints:

Constraint 1: X + Y <= 100.

In code:

solver.Add(x + y <= 100)

Constraint 2: X >= Y + 10.

Which is X - Y >= 10.

solver.Add(x - y >= 10)

Constraint 3: 2X + Y >= 60.

solver.Add(2 * x + y >= 60)

Then, the objective is to minimize 2x + 3y.

solver.Minimize(solver.Sum([2 * x, 3 * y]))

Then, solve the problem.

But wait, the solver in OR-Tools has a solve() method. So after setting up the problem, call solver.Solve().

Then, check if the problem is feasible. If the solver returns a solution, then get the objective value.

But how to check if there is a solution? Well, if the solver returns a feasible solution, then we can proceed.

But in some cases, the problem might be infeasible. For example, if the constraints are conflicting.

But in this problem, let's see if there is a feasible solution.

Let me think of possible values.

For example, let's take Y=0. Then X must be ≥ 10, and 2X + 0 ≥ 60 → X ≥ 30. Also, X + 0 ≤ 100 → X ≤ 100. So X can be between 30 and 100. So that's feasible.

Another example: Y=10. Then X ≥ 20. 2X + 10 ≥ 60 → 2X ≥ 50 → X ≥ 25. So X must be ≥ 25. And X + 10 ≤ 100 → X ≤ 90. So possible.

So there are feasible solutions.

So the problem is feasible.

Now, the code.

But in the code, after solving, we need to check if the solution is feasible. But how?

In OR-Tools, after solving, the solver returns a status. For example, if the problem is infeasible, the solver will return an infeasible status.

So, in the code, after solving, we can check the status. If it's OK, then get the objective value. Else, print "No Best Solution".

But how to check that? For example:

if solver.Solve() == pywraplp.Solver.OPTIMAL:

But in OR-Tools, the solver.Solve() returns a status. So, in code:

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL or status == pywraplp.Solver.FEASIBLE:

But wait, in some cases, the solver might not find a solution. But in our problem, it's possible that the problem is feasible. However, the code should check for that.

But the problem says that if there is no optimal solution (infeasible or unbounded), print "No Best Solution".

But given the constraints, the problem is feasible. But perhaps the code should check for that.

So, in code:

After solving, check the status.

But how?

In OR-Tools, the solver.Solve() returns a status. The possible statuses are:

pywraplp.Solver.OPTIMAL: the solution is optimal.

pywraplp.Solver.FEASIBLE: the problem is feasible but not optimal (but that's not possible in a minimization problem if the solver is called. Or maybe the solver can't find an optimal solution, but that's unlikely here.)

But in our case, the problem is bounded. Because the variables are integers, and the constraints are linear. So the problem is bounded and feasible, so the solver should find an optimal solution.

But to be safe, the code should check if the problem is feasible. For example, if the solver returns a status that is not OPTIMAL or FEASIBLE, then it's an error.

But perhaps in practice, the code should check if the solution is feasible.

So, in code:

if status != pywraplp.Solver.OPTIMAL:

    print("No Best Solution")

else:

    # compute the objective value

But wait, what if the solver returns a status of FEASIBLE? That's not possible in a minimization problem if the problem is feasible and bounded. Because the solver should find the optimal solution.

But perhaps in some cases, the solver might not find the optimal solution, but that's unlikely with the SCIP solver.

But for the purpose of the problem, perhaps the code should check if the solution is feasible. So, in code:

if status == pywraplp.Solver.OPTIMAL:

    # get the objective value

else:

    print("No Best Solution")

But in our problem, the constraints are such that there's a feasible solution, so the code should find an optimal solution.

Now, the code.

But also, the variables are integers, so the solver should handle that. Let me think about the code.

Now, the code:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, 100, 'X')
    y = solver.IntVar(0, 100, 'Y')

    # Constraints
    solver.Add(x + y <= 100)
    solver.Add(x - y >= 10)
    solver.Add(2 * x + y >= 60)

    # Objective
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_fatigue = 2 * x.solution_value() + 3 * y.solution_value()
        print(round(total_fatigue))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

Wait, but the code uses the SCIP solver. However, the CreateSolver function with 'scip' is correct? Let me check.

In OR-Tools, the available solvers are 'glop', 'cbc', 'scip', etc. So yes, 'scip' is a valid solver.

But I need to make sure that the SCIP solver is available. However, the problem says to use SCIP.

But in some environments, the SCIP solver may not be available. But according to the problem statement, the user is supposed to use the SCIP solver, so the code should be written accordingly.

But in the code, the solver is created with 'scip' as the solver name.

Now, the code defines x and y as integers. The constraints are added as per the problem.

But wait, the variables x and y have upper bounds of 100. However, the first constraint is x + y <= 100. So if x is 100, then y must be 0, which is allowed. Similarly, if y is 100, x must be 0, but then x - y would be -100, which violates the second constraint. So the upper bound of 100 is okay.

But perhaps, for the variables, the upper bound can be set to 100, but maybe even higher. However, the code is correct as is.

Now, testing the code.

But what is the optimal solution?

Let me try to find it manually.

We need to minimize 2x + 3y.

Subject to:

x + y ≤ 100

x ≥ y + 10

2x + y ≥ 60

x, y ≥ 0, integers.

Let me try to find the minimal value.

Let me think of possible values.

The objective is 2x + 3y. Since 3y is more expensive per unit than 2x, we want to minimize y as much as possible.

But subject to constraints.

Let me try to find the feasible region.

Constraints:

x ≥ y + 10 → x - y ≥ 10.

2x + y ≥ 60.

x + y ≤ 100.

Let me try to find the vertices of the feasible region.

But since variables are integers, perhaps the optimal solution is at a vertex.

But let's find the feasible region.

Let me consider the constraints:

From x ≥ y + 10 → x = y + 10.

Substitute into other constraints.

First, 2x + y ≥ 60 → 2(y + 10) + y ≥ 60 → 2y + 20 + y ≥ 60 → 3y ≥ 40 → y ≥ 14 (since y is integer, 14).

So y ≥ 14.

Then, x = y + 10.

Substituting into x + y ≤ 100 → (y +10) + y ≤ 100 → 2y +10 ≤ 100 → 2y ≤ 90 → y ≤ 45.

So y can be between 14 and 45, inclusive.

So x would be between 24 and 55.

So in this case, the objective is 2x + 3y = 2(y + 10) + 3y = 2y + 20 + 3y = 5y + 20.

To minimize this, since y is as small as possible, so y=14.

Then, x=24.

Check if that satisfies all constraints:

x + y = 24 +14 = 38 ≤ 100 → yes.

2x + y = 48 +14 = 62 ≥60 → yes.

x - y = 10 → yes.

So this is feasible.

The objective value is 5*14 + 20 = 70 +20 = 90.

But wait, is this the minimal?

But maybe there are other points where the objective is lower.

But perhaps there are other constraints. For example, if the constraints are not along x = y +10.

Another possibility is when 2x + y = 60.

Let me try to find other points.

Let me consider the case where 2x + y = 60 and x = y +10.

Substituting x = y +10 into 2x + y =60:

2(y +10) + y = 60 → 2y + 20 + y = 60 → 3y =40 → y=13.333. Since y must be integer, y=13.33 is not allowed. So the minimal y is 14 as before.

So in that case, the minimal y is 14, leading to x=24.

But perhaps there's a solution where 2x + y is more than 60, but with lower y.

Wait, but if y is less than 14, then 2x + y would be less than 60. So that's not allowed.

So the minimal y is 14.

But maybe there's a point where the constraints are not along x = y +10. For example, if x + y is 100.

Let me try to see.

Suppose x + y = 100.

Then, x = 100 - y.

But also, x ≥ y +10 → 100 - y ≥ y +10 → 100 -10 ≥ 2y → 90 ≥ 2y → y ≤ 45.

Also, 2x + y ≥ 60 → 2(100 - y) + y ≥ 60 → 200 -2y + y ≥ 60 → 200 - y ≥ 60 → y ≤ 140. Which is always true since y ≤ 45.

So in this case, the constraints are x + y = 100, and x ≥ y +10.

So the objective is 2x + 3y = 2(100 - y) + 3y = 200 + y.

To minimize this, we need to minimize y. So y is as small as possible.

But what is the minimal y in this scenario?

Since x = 100 - y ≥ y +10 → 100 - y ≥ y +10 → 90 ≥ 2y → y ≤ 45. But also, since x and y are non-negative.

But in this case, since x = 100 - y, and y can be as low as possible. However, the constraint 2x + y ≥ 60 is automatically satisfied here because 2x + y = 2(100 - y) + y = 200 - y. Since y can be as low as 0, but with x ≥ y +10.

Wait, for example, if y is 0, then x = 100. But x must be ≥ y +10 → 100 ≥ 0 +10 → yes. 2x + y = 200 + 0 = 200 ≥60. So that's okay.

But in this case, the objective is 200 + y. So for y=0, it's 200. Which is higher than 90. So this is worse.

So the minimal in this case is when y is as small as possible. But in this scenario, the minimal y is when x = y +10. Which would be y=14, as before.

So the minimal in this case is 90.

So the minimal is 90?

But maybe there's another point where the objective is lower.

Let me think of other possibilities.

For example, suppose that x is as small as possible.

But x must be at least y +10.

So for example, take y=14, x=24: objective 2*24 + 3*14 = 48 +42=90.

Is there a better solution?

What if y=13? Then x must be ≥ 23. Also, 2x + y ≥60 → 2x +13 ≥60 → 2x ≥47 → x ≥23.5 → x ≥24.

So x=24, y=13.

Check constraints:

x + y = 24 +13 = 37 ≤ 100 → yes.

x - y = 11 ≥10 → yes.

2x + y = 48 +13 =61 ≥60 → yes.

So this is feasible. What is the objective?

2*24 + 3*13 = 48 + 39 = 87. Which is better than 90. Oh, so this is better. Wait, why didn't I think of this before?

So here, y=13, x=24.

But earlier, I thought that y must be at least 14. But why?

Because when I substituted x = y +10 into 2x + y ≥60, I found that y ≥ 14. But here, x is not exactly y +10. It is 24, and y=13, so x - y = 11, which is ≥10. So the second constraint is satisfied.

So in this case, the constraints are not along x = y +10. So my previous approach was incorrect.

So this suggests that there are other points that are feasible where y is lower than 14.

So how to find the minimal?

So the problem is that my earlier analysis assumed that x = y +10, but that's not the only possibility. So the minimal may be found elsewhere.

So let me re-analyze.

The constraints are:

x ≥ y +10 → x - y ≥ 10.

2x + y ≥60.

x + y ≤ 100.

So, to find the minimal of 2x +3y.

Let me think of possible points.

For example, when y=13, x=24.

But what is the minimal possible y?

Let me try to find the minimal y.

Let me consider the constraints.

We have:

x ≥ y +10.

2x + y ≥60.

So substituting x = y +10 into 2x + y ≥60 gives 2(y+10) + y ≥60 → 3y +20 ≥60 → 3y ≥40 → y ≥ 13.333. So since y is integer, y ≥14. But in the case of y=13, x can be 24 (which is 24 ≥ 13 +10 → 23, which is 24 ≥23, so yes). So in this case, x is larger than y +10. So that's allowed.

So for y=13, x can be 24, which is 24 ≥ 13 +10 → 23. So yes.

So in this case, the constraint 2x + y is 2*24 +13 = 61 ≥60.

So that's feasible. So the minimal y can be 13.

So the objective is 2*24 +3*13 = 48 +39 = 87.

But maybe even lower?

Let's try y=12.

Then, x must be ≥ 12 +10 = 22.

Also, 2x +12 ≥60 → 2x ≥48 → x ≥24.

So x ≥24.

So x=24, y=12.

Check x + y = 24 +12 = 36 ≤100 → yes.

x - y = 12 ≥10 → yes.

2x + y = 48 +12 =60 ≥60 → yes.

So this is feasible. Objective is 2*24 +3*12 = 48 +36 = 84. That's better.

So even lower.

Now, try y=11.

x ≥ 11 +10 =21.

Also, 2x + 11 ≥60 → 2x ≥49 → x ≥24.5 → x ≥25.

So x=25, y=11.

Check constraints:

x + y = 25 +11 =36 ≤100 → yes.

x - y =14 ≥10 → yes.

2x + y =50 +11 =61 ≥60 → yes.

Objective: 2*25 +3*11 =50 +33 =83. Better.

Now, y=10.

x ≥ 20.

2x +10 ≥60 → 2x ≥50 → x ≥25.

So x=25, y=10.

Check x + y =35 ≤100 → yes.

x - y =15 ≥10 → yes.

2x + y =50 +10 =60 → yes.

Objective: 2*25 +3*10 =50 +30 =80. Better.

y=9:

x ≥ 19.

2x +9 ≥60 → 2x ≥51 → x ≥25.5 → x=26.

x=26, y=9.

Check x + y =35 ≤100 → yes.

x - y =17 ≥10 → yes.

Objective: 2*26 +3*9 =52 +27 =79. Better.

y=8:

x ≥ 18.

2x +8 ≥60 → 2x ≥52 → x ≥26.

x=26, y=8.

Check x + y =34 ≤100 → yes.

Objective: 2*26 +3*8 =52 +24 =76.

Better.

y=7:

x ≥ 17.

2x +7 ≥60 → 2x ≥53 → x ≥26.5 → x=27.

x=27, y=7.

Check x + y =34 ≤100 → yes.

Objective: 2*27 +3*7 =54 +21 =75.

Better.

y=6:

x ≥ 16.

2x +6 ≥60 → 2x ≥54 → x ≥27.

x=27, y=6.

Check x + y =33 ≤100 → yes.

Objective: 54 + 18 =72.

y=5:

x ≥15.

2x +5 ≥60 → 2x ≥55 → x ≥27.5 → x=28.

x=28, y=5.

Check x + y =33 ≤100 → yes.

Objective: 56 + 15 =71.

y=4:

x ≥14.

2x +4 ≥60 → 2x ≥56 → x ≥28.

x=28, y=4.

Check x + y =32 ≤100 → yes.

Objective: 56 + 12 =68.

y=3:

x ≥13.

2x +3 ≥60 → 2x ≥57 → x ≥28.5 → x=29.

x=29, y=3.

Check x + y =32 ≤100 → yes.

Objective: 58 + 9 =67.

y=2:

x ≥12.

2x +2 ≥60 → 2x ≥58 → x ≥29.

x=29, y=2.

Check x + y =31 ≤100 → yes.

Objective: 58 + 6 =64.

y=1:

x ≥11.

2x +1 ≥60 → 2x ≥59 → x ≥29.5 → x=30.

x=30, y=1.

Check x + y =31 ≤100 → yes.

Objective: 60 +3 =63.

y=0:

x ≥10.

2x +0 ≥60 → 2x ≥60 → x ≥30.

x=30, y=0.

Check x + y =30 ≤100 → yes.

Objective: 60 + 0 =60.

Wait, that's even better. But wait, is this feasible?

Yes. x=30, y=0.

Check constraints:

x + y =30 ≤100 → yes.

x - y =30 -0 =30 ≥10 → yes.

2x + y =60 +0 =60 ≥60 → yes.

So this is feasible.

So the objective is 60. But that's even better than the previous 63.

But can we go lower?

Let me try y=0, x=30. What if we can reduce y further? But y can't be negative.

So y=0 is the minimum possible.

But wait, can we have y=0 and x=30?

Yes. So the objective is 2*30 +3*0 =60.

But wait, can we go even lower?

Let me think. What if y is 0 and x is 30, which gives 60.

But what if we can have x=30, y=0. What about other values?

For example, if y is 0, then x must be ≥ 10, and 2x ≥60 → x ≥30. So x can be 30, 31, etc. But the minimal x is 30.

So the minimal objective is 2*30 +3*0 =60.

But is that the minimal?

Wait, what if y=0, x=30. That's feasible.

But what if we can have x=30, y=0. But what about other combinations where y is higher but x is lower? Like, for example, if y is 1 and x is 29. Let's check.

x=29, y=1.

Check constraints:

x - y =28 ≥10 → yes.

2x + y =58 +1 =59 <60 → not feasible. So that's not allowed.

So no. So the minimal is 60.

But wait, let's check if x=30, y=0 is the minimal.

But what if we try x=30, y=0.

But is there a way to have lower than 60?

For example, if x=29, y=?

But for x=29, y must satisfy:

x ≥ y +10 → 29 ≥ y +10 → y ≤19.

Also, 2x + y ≥60 → 58 + y ≥60 → y ≥2.

So for x=29, y must be ≥2 and ≤19.

So the objective is 2*29 +3y =58 +3y.

To minimize this, y must be as small as possible, which is 2.

So for x=29, y=2, the objective is 58 + 6 =64, which is higher than 60.

So worse.

So the minimal is 60.

But wait, what about x=30, y=0. That's 60.

But maybe there is a better solution with y=0 and x=30.

So the minimal total fatigue is 60.

But wait, the problem says to round to the nearest whole number. But 60 is already an integer.

But according to the code, the code will compute the solution. However, in the code, the variables are integers, so the solution should be found.

But why in the earlier steps when I tried y=0, x=30, which gives 60, but according to the code, that would be the optimal solution.

But according to the code, the code would find this solution.

So why did the code in the earlier steps find 60 as the minimal?

So the code should output 60.

But according to the code I wrote, when the solver is called, it would find this solution.

But why did the code in the earlier example have x=30, y=0?

But then, the code would output 60.

But why when I tried earlier steps with y=0, x=30, that's feasible.

So the code should find that solution.

But why in the initial analysis when I tried to find the minimal, I thought that the minimal is 60.

But according to the code, when we run the code, it should find this solution.

So the code should output 60.

But why in the initial analysis when I thought of x=24, y=13, the objective was 87, which is worse than 60.

So the code should find 60 as the minimal.

But then why in the code, when I wrote the code, the variables are set to 0-100, and the constraints are added correctly.

So the code should find the minimal.

But why didn't the code in the previous manual analysis find that solution?

Because I didn't think of y=0 and x=30. So that's the minimal.

So the code should return 60.

But why is that? Because in that case, the total fatigue is 2*30 +3*0 =60.

But why didn't I think of that earlier?

Because I thought that the second constraint (x ≥ y +10) would require x to be at least 10 more than y. So for y=0, x must be ≥10. But also, the third constraint 2x + y ≥60. For y=0, 2x ≥60 → x ≥30. So x is 30, which is ≥10.

So that's feasible.

So the minimal is 60.

But then why in the code, the solver would find that?

So the code would output 60.

But wait, what if there is a better solution?

For example, what if x=30 and y=0, or x=31 and y=0. But the latter would have higher fatigue.

So the minimal is 60.

Thus, the code should output 60.

But the code I wrote earlier would return that.

But let me check the code again.

In the code, the variables are x and y, with upper bounds of 100. The code adds the constraints correctly.

So when the code runs, it would find that solution.

But why in the code, the variables are set to 0-100. But the code is correct.

Thus, the answer should be 60.

But why did I think earlier that the code would return 90? Because I made a mistake in the manual analysis. So the code would find the correct solution.

So the code should output 60.

But then, why when I tried to find the minimal, I thought of x=24 and y=13, but that was a mistake.

So the correct minimal is 60.

Thus, the code should output 60.

But then, the code is correct.

But wait, let me check the code again.

The code uses the SCIP solver, which is a mixed-integer solver. So the code should find the optimal solution.

But let's think: when the code is run, the variables x and y are integers. The constraints are correctly added.

So the code should find the solution x=30, y=0, with total fatigue 60.

But why in the earlier steps, when I tried to find the minimal, I thought that x=30, y=0 is feasible.

Yes.

So the code should output 60.

But then, why the code would return that?

But then, the code is correct.

Thus, the answer is 60.

But let me think again. Are there any other constraints that I might have missed?

The constraints are:

1. X + Y ≤ 100 → 30 + 0 =30 ≤100 → yes.

2. X ≥ Y +10 → 30 ≥0 +10 → yes.

3. 2X + Y ≥60 → 60 +0 =60 ≥60 → yes.

So all constraints are satisfied.

Thus, the minimal is 60.

So the code should return 60.

Therefore, the code should print 60.

But in the code, when the solver is run, it would find that.

So the code is correct.

But why did the code I wrote earlier not have any issues?

But the code seems correct.

Now, the code is written as follows:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, 100, 'X')
    y = solver.IntVar(0, 100, 'Y')

    # Constraints
    solver.Add(x + y <= 100)
    solver.Add(x - y >= 10)
    solver.Add(2 * x + y >= 60)

    # Objective
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_fatigue = 2 * x.solution_value() + 3 * y.solution_value()
        print(round(total_fatigue))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

But wait, the code uses x.solution_value() and y.solution_value(), which are floats, but in the case of integers, they should be integers. But the code rounds to the nearest whole number, which is redundant, but safe.

But in this case, the solution is 30 and 0, which gives 60. So the code would output 60.

But the code is correct.

But what if there are multiple optimal solutions?

But the code would return the correct value.

Thus, the answer is 60.

But according to the problem statement, the answer should be rounded to the nearest whole number, which is 60.

Thus, the code is correct.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, 100, 'X')
    y = solver.IntVar(0, 100, 'Y')

    # Constraints
    solver.Add(x + y <= 100)
    solver.Add(x - y >= 10)
    solver.Add(2 * x + y >= 60)

    # Objective
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_fatigue = 2 * x.solution_value() + 3 * y.solution_value()
        print(round(total_fatigue))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
