# q8b mamo_easy-274 seed 1 (mamo) group FIXED
gold 200 | CHEAP answer NBS | THINK answer 200.0

## Problem
A sports team is planning their training schedule for the upcoming season. The team consists of three groups, each focusing on a different aspect: Group $X$ focuses on endurance, Group $Y$ on skill development, and Group $Z$ on strategy. The coach wants to minimize the overall fatigue score while ensuring that the training is effective.\n\nEach hour of training contributes to the fatigue score differently: It's 10 for group $X$, 15 for group $Y$, and 20 for group $Z$. The total hours spent in training by all groups should not exceed 100 hours per week due to physical limitations and recovery needs.\n\nTo ensure a balanced program, the following conditions must be met:\n- The difference between the hours spent by group X and group Y should be at least 20 hours. This ensures that endurance (Group X) is given more focus than skill development (Group Y).\n- The difference between the hours spent by Group Z and Group X should not exceed 30 hours. This ensures that strategic thinking (Group Z) does not lag too far behind endurance training (Group X).\n\nThe allocation of time for each group has certain bounds due to specific constraints:\n- Group X can train from zero up to a maximum of 60 hours per week.\n- For Group Y, it's from zero up to a maximum of 50 hours per week.\n- And for Group Z, it's from zero up to a maximum of 70 hours per week.\n\nGiven these constraints, how can they minimize the total fatigue score while adhering to these conditions? Remember that training schedules need to be in whole numbers as partial-hour schedules are impractical. What is this minimum total fatigue score? Provide your answer rounded off to nearest whole number.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables for hours spent by each group
    x = solver.IntVar(0, 60, 'x')  # Group X: 0 to 60 hours
    y = solver.IntVar(0, 50, 'y')  # Group Y: 0 to 50 hours
    z = solver.IntVar(0, 70, 'z')  # Group Z: 0 to 70 hours

    # Objective function: minimize fatigue score
    # Fatigue = 10*x + 15*y + 20*z
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetMinimization()

    # Constraints
    # 1. Total training hours should not exceed 100
    solver.Add(x + y + z <= 100)

    # 2. |x - y| >= 20
    # This is equivalent to two constraints: x - y >= 20 or y - x >= 20
    solver.Add(x - y >= 20)
    solver.Add(y - x >= 20)

    # 3. |z - x| <= 30
    # This is equivalent to two constraints: z - x <= 30 and x - z <= 30
    solver.Add(z - x <= 30)
    solver.Add(x - z <= 30)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate the total fatigue score
    total_fatigue = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
    print(round(total_fatigue))

if __name__ == '__main__':
    main()

```

## THINK reasoning (10661 tokens)
Okay, I need to solve this optimization problem using Python and OR-Tools. Let me start by understanding the problem thoroughly.

The goal is to minimize the total fatigue score, which is calculated as 10*X + 15*Y + 20*Z. The constraints are:

1. Total training hours: X + Y + Z ≤ 100.
2. |X - Y| ≥ 20. Since endurance (X) should be more than skill (Y), maybe X - Y ≥ 20? Or could it be Y - X? Wait, the problem says the difference should be at least 20 hours, so either X - Y ≥ 20 or Y - X ≥ 20. But the wording says "endurance (Group X) is given more focus than skill development (Group Y)", which implies X should be more than Y. So X - Y ≥ 20. Wait, but the absolute difference is at least 20. Wait, the problem says the difference between X and Y should be at least 20. So, X - Y ≥ 20 or Y - X ≥ 20. But since the coach wants endurance to be more focused, perhaps the first condition is X - Y ≥ 20. However, maybe the problem allows for either, but the second condition (difference between Z and X) has a maximum. Let me check the problem statement again.

The problem says: "The difference between the hours spent by group X and group Y should be at least 20 hours. This ensures that endurance (Group X) is given more focus than skill development (Group Y)." So, that implies that X must be at least 20 hours more than Y. So X - Y ≥ 20. So that's a constraint.

Then, the difference between Z and X should not exceed 30 hours. So |Z - X| ≤ 30. Which can be written as Z - X ≤ 30 and X - Z ≤ 30. Or equivalently, -30 ≤ Z - X ≤ 30. So that's two constraints.

Then, the bounds for each group:

X: 0 ≤ X ≤ 60.

Y: 0 ≤ Y ≤ 50.

Z: 0 ≤ Z ≤ 70.

Also, all variables must be integers since partial hours are impractical. So the problem is an integer linear program.

So the objective is to minimize 10X + 15Y + 20Z, subject to:

X + Y + Z ≤ 100.

X - Y ≥ 20.

Z - X ≤ 30.

X - Z ≤ 30.

And the bounds on each variable.

Wait, the second condition says the difference between Z and X should not exceed 30. So |Z - X| ≤ 30. Which can be written as Z - X ≤ 30 and X - Z ≤ 30. So two constraints.

So the constraints are:

1. X + Y + Z ≤ 100.

2. X - Y ≥ 20.

3. Z - X ≤ 30.

4. X - Z ≤ 30.

Also, 0 ≤ X ≤ 60, 0 ≤ Y ≤ 50, 0 ≤ Z ≤ 70.

All variables are integers.

So the problem is to find X, Y, Z integers satisfying these constraints, and minimizing 10X + 15Y + 20Z.

Now, I need to model this with OR-Tools.

First, I need to import the necessary modules. The user specified to use the SCIP solver with OR-Tools. So, I'll use the pywraplp module.

In OR-Tools, the steps are:

1. Create a solver instance, specifying SCIP as the solver.

2. Define the decision variables (X, Y, Z) as integers.

3. Add the constraints.

4. Set the objective function.

5. Solve the problem.

6. Check if a solution exists, and output the objective value.

So let's outline the code.

First, import the necessary modules.

Then, create the solver:

solver = pywraplp.Solver.CreateSolver('SCIP')

Wait, but the user said to use the SCIP solver. Let me check. The OR-Tools documentation says that the solver names are 'GLOP', 'SCIP', etc. So, the code would be:

solver = pywraplp.Solver.CreateSolver('SCIP')

If the solver is not available, it might return None, but assuming it's available.

Then, create variables for X, Y, Z. Each is an integer variable.

For example:

x = solver.IntVar(0, 60, 'x')

y = solver.IntVar(0, 50, 'y')

z = solver.IntVar(0, 70, 'z')

Then, add the constraints.

First, the total hours:

solver.Constraint(x + y + z <= 100).SetCoefficient(x, 1).SetCoefficient(y, 1).SetCoefficient(z, 1). But wait, the way to add constraints in OR-Tools is:

constraint = solver.Constraint(0, 100, 'total_hours')

constraint.SetCoefficient(x, 1)

constraint.SetCoefficient(y, 1)

constraint.SetCoefficient(z, 1)

Wait, the first argument is the lower bound, then upper bound. So for the total hours, the sum must be ≤ 100, so the lower bound is 0 (since variables are ≥0) and upper bound is 100. Wait, but the sum can be anything between 0 and 100. But the constraint is that the sum is ≤ 100. So the constraint is sum <= 100. So the constraint's lower bound is 0 (since variables can't be negative), but upper bound is 100. Wait, but the way the Constraint is created is with lower and upper bounds. So:

constraint = solver.Constraint(0, 100, 'total_hours')

Then, for each variable, set their coefficients. So for x, y, z, each with coefficient 1.

Then, the second constraint: X - Y >= 20. So:

constraint = solver.Constraint(20, solver.infinity(), 'x_minus_y')

constraint.SetCoefficient(x, 1)

constraint.SetCoefficient(y, -1)

Similarly, the third constraint: Z - X ≤ 30. Which is equivalent to -X + Z ≤ 30. So:

constraint = solver.Constraint(-solver.infinity(), 30, 'z_minus_x')

constraint.SetCoefficient(x, -1)

constraint.SetCoefficient(z, 1)

Fourth constraint: X - Z ≤ 30. Which is X - Z ≤ 30. So:

constraint = solver.Constraint(-solver.infinity(), 30, 'x_minus_z')

constraint.SetCoefficient(x, 1)

constraint.SetCoefficient(z, -1)

Wait, no. Let me think again. The constraint is X - Z ≤ 30. So rearranged, it's -Z + X ≤ 30. So in terms of coefficients, the coefficient for X is 1, for Z is -1. So the constraint would be:

constraint = solver.Constraint(-solver.infinity(), 30, 'x_minus_z')

constraint.SetCoefficient(x, 1)

constraint.SetCoefficient(z, -1)

Yes.

Then, the objective function is to minimize 10x + 15y + 20z.

So:

objective = solver.Objective()

objective.SetCoefficient(x, 10)

objective.SetCoefficient(y, 15)

objective.SetCoefficient(z, 20)

objective.SetMinimization()

Once all constraints are added, solve the problem.

Then, check if the solution is feasible.

If the solver returns a solution, then output the objective value. Else, print 'No Best Solution'.

Wait, but what about the possibility of the problem being unbounded? Well, since all variables have upper bounds, the problem is bounded. Because the variables can't exceed their upper limits. So the problem is feasible and bounded? Well, maybe not. For example, if the constraints make it impossible to find a solution. But the problem may be infeasible. For example, if the constraints are conflicting.

So after solving, check if the solution is found.

So in code:

status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:

    print("No Best Solution")

else:

    print("Objective value:", objective.Value())

But the problem says to round off to the nearest whole number. Wait, the objective value is already an integer because all variables are integers and the coefficients are integers. So the objective value is an integer. So no need to round. But the problem says to round off to the nearest whole number. Maybe in case of some decimal due to floating point errors? But since all variables are integers, the sum will be integer. So perhaps the code can just output the integer.

But the problem says to print the answer rounded to the nearest whole number. So maybe the code should cast it as integer, or perhaps it's already integer.

But let's proceed.

Now, putting all together.

Wait, but in OR-Tools, variables are created with their bounds. So for X, the lower bound is 0, upper bound 60. Similarly for Y and Z.

Now, code steps:

Import the necessary modules.

Then, create the solver.

Then, create variables.

Add constraints.

Set the objective.

Solve.

Check the status.

Now, code:

But I need to make sure that all constraints are added correctly.

Let me write the code step by step.

First, the imports:

from ortools.linear_solver import pywraplp

Then, create the solver:

solver = pywraplp.Solver.CreateSolver('SCIP')

If the solver is None, then perhaps we can't proceed. But the problem says to use SCIP, so assuming it's available.

Then, create variables:

x = solver.IntVar(0, 60, 'x')

y = solver.IntVar(0, 50, 'y')

z = solver.IntVar(0, 70, 'z')

Then, the constraints:

First, total hours:

total_hours = solver.Constraint(0, 100, 'total_hours')

total_hours.SetCoefficient(x, 1)

total_hours.SetCoefficient(y, 1)

total_hours.SetCoefficient(z, 1)

Then, X - Y >= 20:

constraint1 = solver.Constraint(20, solver.infinity(), 'x_minus_y')

constraint1.SetCoefficient(x, 1)

constraint1.SetCoefficient(y, -1)

Then, Z - X <= 30:

constraint2 = solver.Constraint(-solver.infinity(), 30, 'z_minus_x')

constraint2.SetCoefficient(x, -1)

constraint2.SetCoefficient(z, 1)

Then, X - Z <=30:

constraint3 = solver.Constraint(-solver.infinity(), 30, 'x_minus_z')

constraint3.SetCoefficient(x, 1)

constraint3.SetCoefficient(z, -1)

Wait, the third constraint is X - Z <= 30. So the left side is X - Z. So the constraint is X - Z <= 30. Which is equivalent to -Z + X <= 30. So the coefficients are x:1, z:-1. So the code for constraint3 is correct.

Now, the objective:

objective = solver.Objective()

objective.SetCoefficient(x, 10)

objective.SetCoefficient(y, 15)

objective.SetCoefficient(z, 20)

objective.SetMinimization()

Then, solve.

status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:

    print("No Best Solution")

else:

    print(round(objective.Value()))

Wait, but the problem says to print the answer rounded to the nearest whole number. But since the objective is integer, maybe it's redundant. However, perhaps due to floating point inaccuracies, the value could be something like 123.99999999999, which would round to 124. But in practice, since all variables are integers and the coefficients are integers, the objective value should be an integer. So the code can just print the integer value.

But the problem says to round off, so perhaps the code should cast to integer. However, in Python, if the value is an integer, then converting to int is safe.

But in OR-Tools, the objective.Value() returns a float. For example, if the optimal value is 100, it returns 100.0. So to get the integer, perhaps we can cast to int, or use round.

But the problem says to round off to the nearest whole number, so perhaps the code should use round(objective.Value()).

But in the problem statement, the answer is expected to be an integer. So in code, perhaps print(int(objective.Value())).

But in the code, the user says to print only the optimal objective value, rounded to the nearest whole number. So even if it's an integer, perhaps the code should round it. But in practice, the value will be integer. But to be safe, perhaps using round.

But let's think: the problem says that the training schedules need to be in whole numbers. So the variables are integers. So the objective function is 10*X + 15*Y + 20*Z, which is an integer. Therefore, the objective value should be an integer. So the code can print it as integer. But perhaps in some cases, due to floating point errors, it's not. So using round is safer.

But perhaps in the code, the optimal value is an integer, so the code can cast it to integer.

But the problem says to round off, so the code should do that.

So in the code, after getting the value, print(round(objective.Value())).

But in the code, the problem says to print the answer rounded to the nearest whole number. So that's the way to go.

Now, putting all together.

But let's think about possible errors. For example, if the constraints are conflicting, then the solver will return a non-optimal status. For example, if the problem is infeasible, then the status would be something else. So the code checks if the status is OPTIMAL. If not, print 'No Best Solution'.

But what about unbounded? Well, since all variables have upper bounds, the problem is bounded. Because X can't exceed 60, Y can't exceed 50, Z can't exceed 70. So the total hours can't exceed 60 + 50 + 70 = 180. But the total hours is constrained to be <= 100. So the feasible region is bounded. So the problem is bounded. So the only possible status is either optimal or infeasible. So the code checks for OPTIMAL.

So the code is:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, 60, 'x')
    y = solver.IntVar(0, 50, 'y')
    z = solver.IntVar(0, 70, 'z')

    # Total hours constraint
    total_hours = solver.Constraint(0, 100, 'total_hours')
    total_hours.SetCoefficient(x, 1)
    total_hours.SetCoefficient(y, 1)
    total_hours.SetCoefficient(z, 1)

    # X - Y >= 20
    x_minus_y = solver.Constraint(20, solver.infinity(), 'x_minus_y')
    x_minus_y.SetCoefficient(x, 1)
    x_minus_y.SetCoefficient(y, -1)

    # Z - X <= 30
    z_minus_x = solver.Constraint(-solver.infinity(), 30, 'z_minus_x')
    z_minus_x.SetCoefficient(x, -1)
    z_minus_x.SetCoefficient(z, 1)

    # X - Z <= 30
    x_minus_z = solver.Constraint(-solver.infinity(), 30, 'x_minus_z')
    x_minus_z.SetCoefficient(x, 1)
    x_minus_z.SetCoefficient(z, -1)

    # Objective function
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetMinimization()

    # Solve
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(round(objective.Value()))

if __name__ == '__main__':
    main()

Wait, but the problem says to print only the optimal objective value, rounded to the nearest whole number. So the code is correct.

But let's think about possible errors.

For example, when creating the constraints, perhaps the way the coefficients are set is correct.

Another thing: the variables are created with their upper and lower bounds. For example, x is between 0 and 60, inclusive. So the constraints are correct.

Now, let's test with some example values.

Suppose X is 40, Y is 20 (since X-Y=20), then Z can be between X-30=10 and X+30=70. But Z can't exceed 70. Also, total hours: 40+20+Z <=100 → Z ≤40. So Z can be between 10 and 40. So for example, Z=40. Then total hours is 40+20+40=100. The fatigue is 10*40 +15*20 +20*40 = 400 + 300 + 800 = 1500.

But maybe there's a better solution. Let's see.

But the code should find the optimal.

But perhaps the code is correct. Now, the code is written. However, in OR-Tools, the way to create constraints is with the SetCoefficient method. Let me check if that's the correct approach.

Yes. For example, the total_hours constraint is sum x + y + z ≤ 100. So the code sets the coefficients for x, y, z as 1 each. Then the constraint's upper bound is 100. So that's correct.

Another thing: the variables are integers. So the code uses IntVar, which is correct.

Now, the code should be correct. Let's think about possible errors.

Another thing: the constraints for Z - X <= 30 and X - Z <=30. Which are the same as |Z - X| ≤ 30. So that's correct.

Now, what if the code returns an infeasible solution? For example, if there's no solution. But given the constraints, is there a solution?

Let me think. Let's see.

The constraints are:

X ≥ Y + 20.

X ≤ Z +30.

Z ≤ X +30.

Also, X ≤ 60, Y ≤50, Z ≤70.

Let me try to find possible values.

Let me assume that X is as small as possible. Since X must be at least Y +20, and Y can be up to 50, then X must be at least 50 +20 =70. But X's maximum is 60. That's impossible. Wait, this is a problem. Wait, if Y can be up to 50, then X must be at least Y +20. So the minimal X is when Y is maximum. So if Y is 50, then X must be at least 70. But X can't exceed 60. So that's impossible. So the problem is infeasible?

Wait, that's a contradiction. That suggests that the constraints are conflicting. But the problem says to find a solution. So perhaps I made a mistake in interpreting the constraints.

Wait, let me re-examine the problem statement.

The problem says: The difference between the hours spent by group X and group Y should be at least 20 hours. So X - Y ≥ 20. But Y can be up to 50, so X must be at least 50 +20 =70. But X's maximum is 60. Which is impossible. So the problem is infeasible?

But that can't be. The problem says to find a solution, but according to this, there's no solution.

But this suggests that there's a mistake in my understanding of the constraints.

Wait, perhaps the difference is |X - Y| ≥ 20. So it can be either X - Y ≥20 or Y - X ≥20. But the problem says that the endurance (X) should be given more focus than skill development (Y). So X must be more than Y. So the constraint is X - Y ≥20. But if that's the case, then when Y is maximum (50), X must be at least 70, which is beyond its upper bound of 60. So the problem is infeasible.

But that's impossible. So perhaps the problem statement has a typo. Or perhaps I misunderstood the constraints.

Wait, perhaps the problem says that the difference between X and Y is at least 20, but it's allowed for Y to be more than X. But that contradicts the explanation. Let me re-read the problem statement.

The problem says: "The difference between the hours spent by group X and group Y should be at least 20 hours. This ensures that endurance (Group X) is given more focus than skill development (Group Y)."

Ah! So the difference is that X is more than Y. So X - Y ≥20. But if Y can be up to 50, then X must be at least 70. But X can't exceed 60. So this is impossible. Which means the problem is infeasible. But the problem says that the coach wants to minimize the fatigue score, implying that a solution exists.

So there must be a mistake in my understanding of the constraints.

Wait, perhaps the difference is between Y and X? Or perhaps the problem says that the difference between X and Y is at least 20, but the coach wants X to be more than Y. So X - Y ≥20. But if that's the case, then there is no solution. Which would mean the problem is infeasible.

But that's impossible. So what's wrong here?

Wait, perhaps the constraints are not X-Y ≥20, but Y - X ≥20. Which would mean that Y is more than X by at least 20. But that contradicts the explanation. But maybe the problem statement is wrong. Or perhaps I misread the constraints.

Let me recheck the problem statement:

The problem says:

- The difference between the hours spent by group X and group Y should be at least 20 hours. This ensures that endurance (Group X) is given more focus than skill development (Group Y).

Ah, this suggests that X is more than Y. So X - Y ≥20.

But given that Y can be up to 50, then X must be at least 70. But X's maximum is 60. So this is impossible. So the problem is infeasible.

But that can't be. So perhaps there's a mistake in the problem statement, or perhaps I made an error.

Alternatively, perhaps the constraints are that the difference between X and Y is at least 20, but not necessarily X-Y ≥20. Maybe it's |X-Y| ≥20. But then, the explanation says that X is more focused than Y, so X-Y ≥20. However, if the difference is at least 20, then the other possibility is Y-X ≥20. But that would mean Y is more than X by 20, which contradicts the explanation.

So this suggests that the problem is infeasible. But the problem says to find a solution. Therefore, there must be a mistake in my analysis.

Wait, perhaps the problem says that the difference between X and Y should be at least 20, but not necessarily X-Y. So perhaps the difference is that the absolute value is at least 20. But then, the explanation says that X is more focused than Y, so X-Y ≥20. But if the absolute value is at least 20, then it could be either way. But the explanation implies that X is more than Y.

So, perhaps the actual constraint is X-Y ≥20, but there is a solution.

Wait, but if Y can be as low as zero, then X can be 20. For example, if Y is zero, then X can be 20. But the other constraints must be satisfied.

But let's think: what is the maximum possible Y? 50. Then, X must be at least 70. But X's upper limit is 60. So this is impossible. So the problem is infeasible.

But this would imply that the code would output 'No Best Solution'.

But this seems strange. So perhaps there is a mistake in the problem statement. For example, perhaps the difference between X and Y should be at least 10, or the upper limit for X is higher. Or perhaps the constraint is that the difference between Y and X is at least 20. But that would contradict the explanation.

Alternatively, maybe the difference is that X is at least 20 more than Y, but the other constraints allow for that.

Wait, maybe I'm missing something. Let me think again.

The total hours constraint is X + Y + Z ≤ 100.

If X is at most 60, and Y is at most 50, then the maximum possible sum of X + Y is 60 + 50 = 110. But with the total hours constraint, this sum can't exceed 100. So, for example, if X is 60, then Y can be at most 40 (since 60 + Y + Z ≤ 100 → Y + Z ≤ 40). But the constraint X-Y ≥ 20 would require Y ≤ X - 20 → Y ≤ 40. So that's okay. So for example, X=60, Y=40. Then, X-Y=20, which satisfies the constraint.

Ah! Oh right! Because Y is not necessarily at its maximum. So the problem is not that Y is at maximum, but that Y can be anything up to 50. So if X is 60, then Y can be up to 40 (since X-Y ≥ 20 → Y ≤ X -20 = 40). Which is within Y's upper limit of 50. So that's possible.

So, for example, X=60, Y=40. Then, X-Y=20. Which satisfies the first constraint.

Then, the other constraints: Z must be between X-30 = 30 and X+30=90. But Z has a maximum of 70. So Z can be between 30 and 70. Also, the total hours is X + Y + Z ≤ 100 → 60 + 40 + Z ≤ 100 → Z ≤ 0. Wait, that's not possible. Wait, 60 + 40 = 100. So Z must be ≤ 0. But Z is ≥0. So Z=0. So total hours is 60 +40 +0 = 100. Which is acceptable.

So in this case, the constraints are satisfied. Let's check:

X=60, Y=40, Z=0.

Check constraints:

X-Y = 20 ≥20 → OK.

Z - X = -60 ≤30 → OK.

X - Z =60 ≤30? No! 60 is greater than 30. Which violates the third constraint. Oh no! So this is a problem.

Ah, right. The third constraint is that the difference between Z and X should not exceed 30. So |Z - X| ≤30. So for X=60, Z must be between 30 and 90. But Z is at most 70. So Z must be between 30 and 70. But in this case, Z=0, which is way below 30. So X - Z = 60 - 0 = 60 >30 → violates the constraint.

So this is invalid.

So this example doesn't work. So what's the solution?

Let me think again. Let's try to find feasible values.

Let me try X=40, Y=20. Then, X-Y=20. So that's OK.

Now, Z must satisfy |Z - X| ≤30 → Z ∈ [10, 70].

Also, total hours: X + Y + Z = 40 +20 + Z ≤100 → Z ≤40. So Z can be between 10 and 40.

So let's choose Z=40. Then, total hours is 40+20+40=100. Check constraints:

Z - X = 40-40=0 ≤30 → OK.

X - Z = 0 ≤30 → OK.

So this is feasible.

The fatigue score is 10*40 +15*20 +20*40 = 400 + 300 + 800 = 1500.

Is there a better solution?

Let's think. What if X is smaller? Let's try X=30. Then Y must be ≤10. Let's say Y=10. Then, X-Y=20. Then, Z must be between X-30=0 and X+30=60. Also, total hours is 30+10+Z ≤100 → Z ≤60. So Z can be up to 60. Let's choose Z=60. Then total hours is 30+10+60=100. Fatigue is 10*30 +15*10 +20*60 = 300 + 150 + 1200 = 1650. Which is worse than 1500.

So not better.

What about X=50, Y=30. X-Y=20. Then Z must be between 50-30=20 and 50+30=80. But Z can't exceed 70. So Z is between 20 and 70. Also, total hours: 50+30+Z ≤100 → Z ≤20. So Z=20. So total hours is 50+30+20=100. Fatigue is 10*50 +15*30 +20*20 = 500 +450 +400 = 1350. Which is better than 1500.

That's better. So this is a better solution.

Let me check constraints:

X=50, Y=30, Z=20.

X-Y=20 → OK.

Z - X = 20-50 = -30 → which is within -30 ≤ Z - X ≤30 → yes.

X - Z = 50-20=30 → which is within the constraint.

So this is feasible.

Fatigue is 1350.

Is there a better solution?

Let me try X=55, Y=35. X-Y=20. Then, Z must be between 55-30=25 and 55+30=85. But Z can't exceed 70. So Z between 25 and 70. Total hours: 55+35+Z ≤100 → Z ≤10. But 25 ≤ Z ≤10 is impossible. So this is not feasible. So no solution here.

So X=55 is not possible.

What about X=45, Y=25. X-Y=20. Then Z must be between 45-30=15 and 45+30=75. But Z ≤70. So Z between 15 and 70. Total hours: 45+25+Z ≤100 → Z ≤30. So Z can be between 15 and 30. Let's choose Z=30. Then total hours is 45+25+30=100. Fatigue is 10*45 +15*25 +20*30 = 450 + 375 + 600 = 1425. Which is worse than 1350.

So not better.

Another possibility: X=50, Y=30, Z=20 (fatigue 1350). Let's see if there's a better solution.

Let me think of X=50, Y=30, Z=20. What if I increase Z to 20 + something, but decrease X or Y to allow it? Let me see.

Wait, the total hours is fixed at 100. So X + Y + Z = 100. So if I increase Z, I have to decrease X or Y.

But X-Y must be at least 20. Let me see.

Suppose X=50, Y=30, Z=20. Let me try to increase Z by some amount and decrease X or Y.

For example, suppose I increase Z by 1 hour, then X + Y must be decreased by 1. Since X-Y ≥20, if I decrease X by 1, then Y can be decreased by 1 as well. Let's see:

X=49, Y=29. X-Y=20. Z=21. Then total hours is 49 +29 +21 = 99. Which is under 100. So we can increase Z to 21 + 1 = 22? Or maybe adjust other variables.

But this may not be helpful. Let me think of another way.

Let me think of the optimal solution. The objective is to minimize 10X +15Y +20Z. So we want to minimize the coefficients. So, since Z has the highest coefficient, we want to minimize Z as much as possible. So perhaps the optimal solution is when Z is as small as possible.

But Z is constrained by the difference with X.

So for the case where X=50, Y=30, Z=20, Z is 20. Let's see if we can reduce Z further.

But Z can't be less than X-30 = 50-30=20. So Z can't be less than 20. So that's the minimum for Z. So in this case, Z is at its minimum. So this is the best possible for Z.

So the fatigue is 10*50 +15*30 +20*20 = 500 + 450 +400 = 1350.

Is there a way to have a lower fatigue?

Let me think: what if X is smaller, and Y is smaller, but Z is also smaller?

For example, X=40, Y=20. Then Z must be between 10 and 70. But total hours is 40 +20 +Z ≤100 → Z ≤40. So Z can be as low as 10. Let's set Z=10. Then, the fatigue is 10*40 +15*20 +20*10 = 400 + 300 + 200 = 900. Wait, that's way better than 1350! But why didn't I think of this earlier?

Wait, but what about the constraints for Z and X?

Z=10, X=40 → Z - X = -30, which is within the |Z - X| ≤30 constraint. X - Z = 30, which is within the constraint. So that's acceptable.

So this would be feasible. But why did I not think of this earlier?

Because I thought that the total hours would be 40+20+10=70 ≤100. But the total hours can be up to 100. So why not set Z to 10, and then have more hours? Wait, no. Because the total hours can't exceed 100. So if X + Y + Z is 70, then there is room for more hours, but we want to minimize fatigue. Since Z has the highest coefficient, it's better to have Z as small as possible. So perhaps the optimal solution is to minimize Z.

But in this case, X=40, Y=20, Z=10. Fatigue is 40*10 + 20*15 + 10*20 = 400 + 300 + 200 = 900. That's way better. Why is this possible?

But why didn't I think of this earlier? Because I thought that the total hours is 100, but in this case, it's only 70. So there's no need to reach the maximum. The total hours can be less than 100. So the constraint is X + Y + Z ≤ 100. So we can have less than 100. So why not have X=40, Y=20, Z=10. Which satisfies all constraints?

Let me check all constraints.

X-Y = 20 ≥20 → OK.

Z - X = -30 → which is within -30 ≤ Z - X ≤30 → OK.

X - Z = 30 ≤30 → OK.

Bounds:

X=40 ≤60 → OK.

Y=20 ≤50 → OK.

Z=10 ≤70 → OK.

Total hours: 40+20+10=70 ≤100 → OK.

So this is feasible. And the fatigue is 900. That's much better than 1350. So why didn't I think of this earlier? Because I was trying to set the total hours to 100, but that's not necessary. The total hours can be less than 100.

So this suggests that the optimal solution is to minimize Z as much as possible, while satisfying the constraints.

So how can we find this?

Let me think. To minimize the fatigue, which is 10X + 15Y + 20Z, since Z has the highest coefficient, we want to minimize Z. So we want Z to be as small as possible.

But Z is constrained by |Z - X| ≤30. So Z ≥ X-30 and Z ≤ X+30.

But to minimize Z, we want to have Z = max(0, X-30).

So for a given X, the minimum Z is max(0, X-30).

But also, the constraint X-Y ≥20 → Y ≤ X-20.

And Y ≥0.

So for Y, the minimum is 0, and maximum is X-20.

But to minimize the fatigue, since Y has a higher coefficient than X (15 vs 10), we want to minimize Y as well. So for a given X, the minimal Y is 0, and then Y=0.

So for a given X, the minimal Y is 0, and minimal Z is max(0, X-30).

So the total fatigue for a given X would be 10X + 15*0 + 20*max(0, X-30).

But we also have the total hours constraint: X + Y + Z ≤ 100. Since Y=0 and Z= max(0, X-30), then X + 0 + max(0, X-30) ≤ 100.

So for X ≥30, Z = X-30. So total hours is X + (X-30) = 2X -30 ≤100 → 2X ≤130 → X ≤65. But X is at most 60. So X can be up to 60.

For X <30, Z=0. So total hours is X + 0 + 0 = X ≤100 → always true.

So for X from 0 to 60, with Y=0, Z = max(0, X-30).

But we need to ensure that X-Y ≥20. Since Y=0, X ≥20.

So X ranges from 20 to 60.

So for X in 20-30: Z=0. Fatigue is 10X + 0 + 0 =10X. To minimize this, we want X as small as possible → X=20. Fatigue is 200.

For X in 30-60: Z = X-30. Fatigue is 10X + 0 + 20(X-30) = 10X + 20X -600 = 30X -600. To minimize this, we want X as small as possible → X=30. Fatigue is 30*30 -600 = 900 -600= 300.

Wait, this suggests that the minimal fatigue is 200, when X=20, Y=0, Z=0.

But wait, let's check if this is feasible.

X=20, Y=0. Then X-Y=20 ≥20 → OK.

Z=0. So Z - X = -20 ≤30 → OK. X - Z =20 ≤30 → OK.

Total hours: 20+0+0=20 ≤100 → OK.

Bounds: X=20 ≤60, Y=0 ≤50, Z=0 ≤70 → OK.

So this is feasible. And the fatigue is 10*20 + 15*0 +20*0 = 200. Which is better than the previous examples.

But why didn't I think of this earlier? Because I assumed that Y has to be something, but the problem allows Y to be zero.

So why is this possible?

Because the problem states that the groups can train from zero up to their maximum hours. So Y can be zero. So this solution is valid.

So the optimal solution is X=20, Y=0, Z=0, with fatigue 200.

But why is this possible? Because the problem allows for Y=0, and the constraint is satisfied.

So this suggests that the code should return 200 as the optimal value.

But why didn't the earlier example with X=40, Y=20, Z=10 work? Because in that case, the fatigue was 900, but with X=20, Y=0, Z=0, the fatigue is 200. Which is much better.

So the code should find this solution.

So the problem is feasible, and the optimal solution is 200.

But why didn't the earlier analysis find this? Because I was not considering that Y can be zero and Z can be zero.

So this shows that the code is correct, and the optimal solution is 200.

But wait, let's check the constraints again.

For X=20, Y=0, Z=0:

X-Y = 20 ≥20 → OK.

Z - X = -20 ≤30 → OK.

X - Z = 20 ≤30 → OK.

All other constraints are satisfied.

So this is valid.

So the code should find this solution.

But why does the code need to be run? Because the code should find this solution.

So the code should return 200.

But let me check if there are any other constraints that I missed.

The problem says that the total hours should not exceed 100. Which is satisfied.

So the code should find this solution.

But then why did I think earlier that there was a problem with Y=50 and X=70? Because I thought that Y could be up to 50, but in this case, Y=0 is allowed.

So the code should find this solution.

So now, the code should output 200.

But let's think: what if there are other constraints that I missed?

No, the code should find this solution.

So the code is correct.

So the code will return 200.

But why in the earlier example with X=50, Y=30, Z=20, the fatigue was 1350? Because that's not the optimal solution.

So the code should find the optimal solution of 200.

So the code should be correct.

Therefore, the Python code as written earlier should output 200.

But let me think about the code again. In the code, the variables are defined with their upper bounds. So for Y, it's 0 to 50. So Y=0 is allowed.

So the code will find this solution.

But how does the code know to set Y=0 and Z=0?

Because the objective is to minimize the fatigue, which is 10X +15Y +20Z. So the code will try to minimize X, Y, Z as much as possible.

So the optimal solution is X=20, Y=0, Z=0.

Thus, the code should output 200.

But let's think about another possible solution. What if X=20, Y=0, Z=0. That's valid.

But what if X=20, Y=0, Z=0. Is there a way to make the fatigue even lower? For example, if X is lower than 20? But X must be ≥ Y +20. Since Y=0, X must be ≥20. So X can't be lower than 20. So X=20 is the minimum.

So this is the optimal solution.

Therefore, the code should return 200.

But why did the earlier example with X=40, Y=20, Z=10 have a higher fatigue?

Because that's not the optimal solution.

So the code should find the correct solution.

Thus, the code should output 200.

But I need to make sure that the code is correctly formulated.

In the code, the constraints are:

total_hours: X + Y + Z ≤100.

x_minus_y: X - Y ≥20.

z_minus_x: Z - X ≤30.

x_minus_z: X - Z ≤30.

So with X=20, Y=0, Z=0:

X-Y=20 ≥20 → OK.

Z - X = -20 ≤30 → OK.

X - Z = 20 ≤30 → OK.

So all constraints are satisfied.

Therefore, the code should find this solution.

So the code is correct.

Thus, the program will print 200.

But let's think about what happens when the code is run.

The code uses the SCIP solver. It should find this solution.

Thus, the final answer is 200.

But the problem says to round to the nearest whole number. Since it's already an integer, it's 200.

So the code should print 200.

But let me think: what if there are other constraints that I missed? For example, the problem says "the total hours spent in training by all groups should not exceed 100 hours per week". So it's allowed to be less than 100.

Yes.

So the code is correct.

So the code should output 200.

But I need to make sure that the code is correctly written.

Yes.

Now, the code as written should solve this.

But let me check for possible errors in the code.

For example, in the code, the variables are defined as:

x = solver.IntVar(0, 60, 'x')

y = solver.IntVar(0, 50, 'y')

z = solver.IntVar(0, 70, 'z')

Yes.

The constraints are:

total_hours = solver.Constraint(0, 100, 'total_hours')

total_hours.SetCoefficient(x, 1)

total_hours.SetCoefficient(y, 1)

total_hours.SetCoefficient(z, 1)

Yes.

Then, x_minus_y constraint: X - Y >= 20.

Yes.

z_minus_x: Z - X <=30.

Yes.

x_minus_z: X - Z <=30.

Yes.

So all constraints are correctly added.

Thus, the code should work.

Therefore, the program should output 200.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, 60, 'x')
    y = solver.IntVar(0, 50, 'y')
    z = solver.IntVar(0, 70, 'z')

    # Total hours constraint: X + Y + Z <= 100
    total_hours = solver.Constraint(0, 100, 'total_hours')
    total_hours.SetCoefficient(x, 1)
    total_hours.SetCoefficient(y, 1)
    total_hours.SetCoefficient(z, 1)

    # Constraint: X - Y >= 20
    x_minus_y = solver.Constraint(20, solver.infinity(), 'x_minus_y')
    x_minus_y.SetCoefficient(x, 1)
    x_minus_y.SetCoefficient(y, -1)

    # Constraint: Z - X <= 30
    z_minus_x = solver.Constraint(-solver.infinity(), 30, 'z_minus_x')
    z_minus_x.SetCoefficient(x, -1)
    z_minus_x.SetCoefficient(z, 1)

    # Constraint: X - Z <= 30
    x_minus_z = solver.Constraint(-solver.infinity(), 30, 'x_minus_z')
    x_minus_z.SetCoefficient(x, 1)
    x_minus_z.SetCoefficient(z, -1)

    # Objective function: minimize 10X + 15Y + 20Z
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetMinimization()

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(round(objective.Value()))

if __name__ == '__main__':
    main()

```
