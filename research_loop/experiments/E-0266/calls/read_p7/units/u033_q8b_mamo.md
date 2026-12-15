# q8b mamo_easy-261 seed 1 (mamo) group FIXED
gold 230000 | CHEAP answer NBS | THINK answer 230000.0

## Problem
A human resources manager is planning to hire new employees for three different departments: $X$, $Y$, and $Z$. The cost of hiring an employee for department $X$ is $\$5000$, for department $Y$ it's $\$4000$, and for department $Z$ it's $\$6000$. The company has a policy to hire exactly 50 new employees this year. To meet the diversity objectives, the total experience score, calculated as 5 times the number of hires in department X plus 3 times the number of hires in department Y plus 7 times the number of hires in department Z, must be at least 200. Moreover, there must be at least 10 employees hired for department X due to its strategic importance and no more than 20 employees can be hired for department Y due to budget constraints. If all hires are whole numbers because you cannot hire fractional people, what is the minimum total cost in dollars that the HR manager needs to spend on hiring new employees this year? Please round your answer to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(0, solver.infinity(), 'x')  # Hires for department X
    y = solver.IntVar(0, solver.infinity(), 'y')  # Hires for department Y
    z = solver.IntVar(0, solver.infinity(), 'z')  # Hires for department Z

    # Constraints
    # 1. Total hires must be exactly 50
    solver.Constraint(50, 50).SetCoefficient(x, 1)
    solver.Constraint(50, 50).SetCoefficient(y, 1)
    solver.Constraint(50, 50).SetCoefficient(z, 1)

    # 2. Experience score must be at least 200
    solver.Constraint(200, solver.infinity()).SetCoefficient(x, 5)
    solver.Constraint(200, solver.infinity()).SetCoefficient(y, 3)
    solver.Constraint(200, solver.infinity()).SetCoefficient(z, 7)

    # 3. At least 10 hires for department X
    solver.Constraint(10, solver.infinity()).SetCoefficient(x, 1)

    # 4. No more than 20 hires for department Y
    solver.Constraint(0, 20).SetCoefficient(y, 1)

    # Objective: Minimize total cost (5000x + 4000y + 6000z)
    cost = 5000 * x + 4000 * y + 6000 * z
    solver.Minimize(cost)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_cost = cost.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## THINK reasoning (5444 tokens)
Okay, I need to solve this optimization problem using Python and OR-Tools. Let me start by understanding the problem thoroughly.

So, the HR manager wants to hire exactly 50 employees across three departments: X, Y, Z. Each has different hiring costs: $5000 for X, $4000 for Y, and $6000 for Z. There are constraints:

1. Total hires must be exactly 50.
2. The experience score is calculated as 5*X + 3*Y +7*Z ≥ 200.
3. X must be at least 10.
4. Y can't exceed 20.
5. All variables are integers (since you can't hire fractions).

The goal is to minimize the total cost, which is 5000*X + 4000*Y + 6000*Z.

First, I need to model this as a linear programming problem. Since all variables are integers, it's an integer linear program (ILP). OR-Tools can handle that with the MIP solver.

Let me outline the steps:

1. Import the necessary modules from OR-Tools.
2. Create the solver instance, specifying SCIP as the solver.
3. Define the decision variables: X, Y, Z, all integers ≥0.
4. Add constraints:
   - X + Y + Z = 50
   - 5X +3Y +7Z ≥ 200
   - X ≥10
   - Y ≤20
5. Set the objective function to minimize the total cost.
6. Solve the problem.
7. Check if a solution exists. If yes, print the minimum cost; else, print "No Best Solution".

Wait, but OR-Tools might return infeasible or unbounded. But given the constraints, I think it's feasible. Let me check.

For example, if X is 10, Y is 20, then Z is 20. Let's check the experience score: 5*10 +3*20 +7*20 = 50 +60 +140 = 250 ≥200. So that's okay. So there's at least one feasible solution. So the problem is feasible. So the answer is not "No Best Solution".

Now, coding this in Python with OR-Tools.

Let me think about how to set up the variables. The variables are X, Y, Z. All integers. So:

Create the solver. Then, variables:

solver = pywraplp.Solver.CreateSolver('SCIP')

Then, variables:

x = solver.IntVar(10, solver.infinity(), 'x')  # since X ≥10
y = solver.IntVar(0, 20, 'y')  # Y ≤20, but also ≥0? Well, the problem says "hires", so they can't be negative. So Y ≥0.
z = solver.IntVar(0, solver.infinity(), 'z')

Wait, but the total hires must be exactly 50. So x + y + z =50.

So add the constraint: solver.Constraint(50, 50).SetCoefficient(x, 1).SetCoefficient(y, 1).SetCoefficient(z, 1).

Then the experience score constraint: 5x +3y +7z ≥200. So a constraint with lower bound 200, upper bound infinity. So solver.Constraint(200, solver.infinity()).SetCoefficient(x, 5).SetCoefficient(y, 3).SetCoefficient(z,7).

Wait, but for the experience score, it's a ≥ constraint. So the lower bound is 200. So that's correct.

Then the objective is to minimize 5000x +4000y +6000z. So the objective function is:

objective = solver.Objective()
objective.SetCoefficient(x, 5000)
objective.SetCoefficient(y, 4000)
objective.SetCoefficient(z, 6000)
objective.SetMinimization()

Then solve. Then check if a solution exists.

Once solved, get the solution values for x, y, z. Then compute the total cost.

But wait, the problem says that all hires are whole numbers, so the variables are integers. So the solver should handle that.

Now, code-wise, I need to make sure that all variables are correctly set.

Wait, for X, the minimum is 10, but what about the upper bound? The problem says that X can be up to... Well, since total hires are 50, and Y and Z can't be negative. So X can be up to 50 (if Y and Z are zero). But since Y has an upper bound of 20, but that's for Y. So for X, the upper bound is not specified. So in the code, for X, we can set the lower bound as 10 and upper bound as 50 (since if Y and Z are zero, X can be 50). But maybe the solver can handle it without upper bounds, but setting it might help in some cases. However, since the problem doesn't specify an upper bound for X, perhaps we should set it to a high value, like 50. But in the code, the initial upper bound for X is infinity, which is okay. Let me check.

Wait, the variables are defined as:

x = solver.IntVar(10, solver.infinity(), 'x') 

So x is at least 10, but can be any higher value. But since the total is 50, x can't be more than 50. So the solver will take care of that because of the constraint x + y + z =50. So even if x is allowed to be up to infinity, the constraint will limit it. So perhaps that's okay.

But for the code, maybe setting the upper bound for x to 50 would be better. However, since the code may not require it, perhaps it's better to leave it as is. Let me proceed.

Now, code steps:

Import the necessary modules.

Then create the solver. Then variables, constraints, objective.

Now, code:

But in Python, the code would be:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x = solver.IntVar(10, solver.infinity(), 'x')
    y = solver.IntVar(0, 20, 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    # Total hires = 50
    total_hires = solver.Constraint(50, 50)
    total_hires.SetCoefficient(x, 1)
    total_hires.SetCoefficient(y, 1)
    total_hires.SetCoefficient(z, 1)

    # Experience score >= 200
    experience = solver.Constraint(200, solver.infinity())
    experience.SetCoefficient(x, 5)
    experience.SetCoefficient(y, 3)
    experience.SetCoefficient(z, 7)

    # Objective: minimize cost
    cost = solver.Objective()
    cost.SetCoefficient(x, 5000)
    cost.SetCoefficient(y, 4000)
    cost.SetCoefficient(z, 6000)
    cost.SetMinimization()

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        # Get solution
        x_val = x.solution_value()
        y_val = y.solution_value()
        z_val = z.solution_value()
        total_cost = cost.Value()
        print(int(total_cost))

if __name__ == '__main__':
    main()

Wait, but the problem says to round to the nearest dollar. However, the cost is calculated as an integer (since all variables are integers multiplied by their costs, which are integers). So the total cost is an integer. So the code can print it as an integer.

But in the code, when we print, we can cast to int. However, the problem says to round to the nearest dollar. But since the total cost is exact, perhaps it's redundant. However, perhaps the code should print the value as an integer.

But in the code, the cost is computed as cost.Value(), which is a float. For example, if the solution is 5000*10 + 4000*20 + 6000*20 = 50000 + 80000 + 120000 = 250000. So the code would print that as an integer.

But in some cases, perhaps due to floating point precision, it might have decimal points. So converting to int would be safe. But maybe the code should use round(total_cost). But since the problem says to round to the nearest dollar, perhaps the code should do that. However, in the problem, all variables are integers and the cost is an integer. So the code can safely cast to int. But maybe the solver returns a float, so perhaps using int() is better.

But in the code, the problem says to print the optimal objective value, rounded to the nearest dollar. So even if it's an integer, it's okay. For example, if the actual value is 12345.0, then printing it as 12345 is correct.

So the code would print int(total_cost) or round(total_cost). But in Python, converting to int would truncate, but since the value is exact, it's okay.

But wait, what if the cost is something like 12345.0, then int(12345.0) is 12345. So that's correct.

Now, testing the code. Let me think about possible solutions.

For example, the minimal cost would be achieved by hiring as many as possible of the cheapest department. Y is $4000, which is cheaper than X ($5000) and Z ($6000). However, there are constraints.

But Y can't exceed 20. So maybe the optimal solution is to hire as many Y as possible, but also meet the experience score.

But let's think. Let me try to find an example.

Suppose X is 10 (minimum), Y is 20 (max), then Z is 20. Then experience score is 5*10 +3*20 +7*20 = 50 + 60 + 140 = 250 ≥200. That's okay. The cost is 10*5000 +20*4000 +20*6000 = 50000 + 80000 + 120000 = 250000.

But maybe there's a cheaper solution. Let's see.

What if we hire more Y and less Z? Let's see.

Suppose X is 10, Y is 20, Z is 20 → cost 250000.

If we can reduce Z, but increase Y? But Y is already at max 20. So no. What if we reduce Y and increase X or Z?

Wait, but Y can't be more than 20. So maybe the minimal cost is achieved by hiring as many Y as possible.

But perhaps there's a better combination. Let me think.

Another approach: since Y is the cheapest, but the experience score constraint may require more expensive hires. Let's think about the experience score.

The experience score is 5X +3Y +7Z ≥200. Since X is at least 10, and Y is at most 20.

Let me think of variables. Let me try to find the minimal cost.

Let me think of variables X, Y, Z with X ≥10, Y ≤20, X + Y + Z =50.

So Z = 50 -X -Y.

Substitute into the experience score:

5X +3Y +7*(50 -X -Y) ≥200

Simplify:

5X +3Y + 350 -7X -7Y ≥200

Combine terms:

-2X -4Y +350 ≥200 → -2X -4Y ≥ -150 → 2X +4Y ≤150 → X + 2Y ≤75.

So the constraint becomes X + 2Y ≤75.

But X ≥10, Y ≤20, and X + Y ≤50 (since Z ≥0 → X + Y ≤50).

So combining these constraints:

X + Y ≤50

X ≥10

Y ≤20

X + 2Y ≤75.

So the problem becomes to minimize 5000X +4000Y +6000*(50 -X -Y) = 5000X +4000Y + 300000 -6000X -6000Y = -1000X -2000Y + 300000.

So the objective is to minimize -1000X -2000Y + 300000. Which is equivalent to maximizing 1000X + 2000Y.

So the problem reduces to maximizing 1000X + 2000Y, given the constraints:

X ≥10

Y ≤20

X + Y ≤50

X + 2Y ≤75

X, Y integers ≥0.

So the maximum of 1000X + 2000Y would be achieved by maximizing Y, since the coefficient for Y is higher.

But Y is constrained by Y ≤20 and X + Y ≤50. Let's see.

If Y is 20, then X can be up to 30 (since X + Y ≤50 → X ≤30). But X also has to be ≥10. So X can be between 10 and 30.

But with X + 2Y ≤75 → X + 40 ≤75 → X ≤35. Which is already satisfied since X ≤30.

So for Y=20, the maximum X is 30. So 1000*30 + 2000*20 = 30000 +40000 = 70000. Which would give total cost as 300000 -70000 = 230000.

Wait, that's better than the previous 250000. So this suggests that the optimal solution is to have Y=20, X=30, Z=0. Let me check if that meets the experience score.

Original experience score: 5*30 +3*20 +7*0 = 150 +60 = 210 ≥200. Yes. So that's valid.

So the total cost would be 30*5000 +20*4000 +0*6000 = 150000 + 80000 = 230000.

But wait, why didn't I think of that earlier? Because when I considered X=10, Y=20, Z=20, but that's not the optimal. So the code should find this solution.

So the minimal cost is $230,000. But let me check if there's a better solution.

What if Y is 20, X is 30, Z is 0. That's valid.

Alternatively, what if Y is 20, X is 30, Z is 0. Then the cost is 230,000.

Is there a way to get higher 1000X + 2000Y?

Suppose Y is 20, X is 30 → 1000*30 + 2000*20 = 70,000.

If Y is 20, X is 30, then 70,000. What if Y is 20 and X is higher? But X can't be higher than 30 because X + Y = 50 → X=30 when Y=20. So no.

What if Y is 20 and X is 25, then Z=5. Then the experience score is 5*25 +3*20 +7*5 = 125 +60 +35 = 220 ≥200. So valid. But the cost would be 25*5000 + 20*4000 +5*6000 = 125000 + 80000 + 30000 = 235000, which is higher than 230000. So worse.

So the maximum 1000X + 2000Y is achieved when X is as high as possible, given Y=20. So X=30.

So the minimal cost is 230,000.

But wait, what if Y is less than 20, but X is higher? Let's see.

For example, suppose Y is 19. Then X can be up to 50 -19 = 31, but also X + 2Y ≤75 → X + 38 ≤75 → X ≤37. So X can be up to 31 (since X + Y = 50 - Z, but Z is 0 here? Wait, no. Let me think again.

Wait, the constraints are X + Y ≤50 (since Z ≥0) and X + 2Y ≤75. So for Y=19, X + Y ≤50 → X ≤31. And X + 2Y ≤75 → X ≤75 - 38 = 37. So X can be up to 31. So 1000X +2000Y = 1000*31 +2000*19 = 31000 +38000 = 69000. Which is less than 70000 (from Y=20, X=30). So worse.

So Y=20 is better.

What about Y=20 and X=30? That's the best.

But let me check another possibility. Suppose Y is 20, X is 30, Z=0. That's valid. What if Y is 20, X is 30, Z=0. Then the total cost is 230,000.

Another case: X=25, Y=20, Z=5. But that gives higher cost. So no.

Another case: What if Y is 20, X=30, Z=0. That's the best. So the code should find this solution.

So the code should output 230000.

But let me check if there are other constraints. For example, the experience score. When X=30, Y=20, Z=0, the experience is 5*30 +3*20 +7*0 = 150 +60 = 210 ≥200. So valid.

Thus, the code should return 230000.

Now, I need to make sure that the code can find this solution.

But when I write the code, the variables are x, y, z. Let me think about the code again.

In the code, the constraints are:

total_hires is x + y + z = 50.

experience is 5x +3y +7z ≥200.

x ≥10, y ≤20.

So the code should find x=30, y=20, z=0.

So the code should return that. Let me test the code.

But when I run the code, the solver would find the optimal solution.

So the code should output 230000.

But I need to write the code correctly.

Now, in the code, the variables are defined with x's lower bound as 10, and y's upper bound as 20.

The code should correctly find that.

Another possible case: What if the solver finds another solution with lower cost?

For example, what if X=30, Y=20, Z=0, cost 230000.

Is there a cheaper solution?

Let me think. Suppose we can reduce Y and increase X and Z in a way that the cost is lower. But since Y is the cheapest, perhaps not.

Wait, for example, if Y is 19, and X is 31, Z=0. Then total cost is 31*5000 +19*4000 = 155000 +76000 = 231000, which is higher than 230000.

Another case: X=30, Y=20, Z=0 → cost 230000.

If X=30, Y=20, Z=0, then that's the best.

So the code should return that.

Thus, the code should work.

Now, the code uses the SCIP solver. The code should be correct.

But what about the possibility that the code returns an infeasible solution? Well, earlier analysis shows that there's at least one feasible solution, so the code should return a solution.

Thus, the code should output 230000.

But let me think again about the code.

In the code, the variables are x, y, z. The constraints are:

x + y + z = 50.

5x +3y +7z ≥200.

x ≥10, y ≤20.

So, the code should find the optimal solution.

Thus, the code should be correct.

Now, the code as written will print the total cost as an integer. So the answer should be 230000.

So, the final code is as written above. Now, I need to write that code in a Python code block, with the necessary imports, etc.

But I also need to make sure that the code handles the case where the solver returns a non-optimal status. However, in this case, there is a feasible solution, so it's not needed. But the code includes that check.

So, the code should be:

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("SCIP solver not available.")
        return

    x = solver.IntVar(10, solver.infinity(), 'x')
    y = solver.IntVar(0, 20, 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    total_hires = solver.Constraint(50, 50)
    total_hires.SetCoefficient(x, 1)
    total_hires.SetCoefficient(y, 1)
    total_hires.SetCoefficient(z, 1)

    experience = solver.Constraint(200, solver.infinity())
    experience.SetCoefficient(x, 5)
    experience.SetCoefficient(y, 3)
    experience.SetCoefficient(z, 7)

    cost = solver.Objective()
    cost.SetCoefficient(x, 5000)
    cost.SetCoefficient(y, 4000)
    cost.SetCoefficient(z, 6000)
    cost.SetMinimization()

    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(int(cost.Value()))

if __name__ == '__main__':
    main()

Wait, but the problem says to round the answer to the nearest dollar. However, since the cost is an integer, the code can print it as an integer. So the code is correct.

But what if the code returns a float with decimal points? For example, due to floating point errors. But in this case, since all variables are integers and the coefficients are integers, the cost should be an integer. So the code can safely cast to int.

But in practice, the cost.Value() returns a float. For example, 230000.0. So converting to int would give 230000.

Thus, the code is correct.

So the final code is as written above. Now, I need to make sure that the code is written correctly, with proper syntax.

Yes.

Now, the problem says that the answer should be printed as the optimal objective value, and if no solution, print 'No Best Solution'.

So the code should be correct.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x = solver.IntVar(10, solver.infinity(), 'x')
    y = solver.IntVar(0, 20, 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    # Total hires must be exactly 50
    total_hires = solver.Constraint(50, 50)
    total_hires.SetCoefficient(x, 1)
    total_hires.SetCoefficient(y, 1)
    total_hires.SetCoefficient(z, 1)

    # Experience score must be at least 200
    experience = solver.Constraint(200, solver.infinity())
    experience.SetCoefficient(x, 5)
    experience.SetCoefficient(y, 3)
    experience.SetCoefficient(z, 7)

    # Objective: minimize total cost
    cost = solver.Objective()
    cost.SetCoefficient(x, 5000)
    cost.SetCoefficient(y, 4000)
    cost.SetCoefficient(z, 6000)
    cost.SetMinimization()

    # Solve the problem
    result_status = solver.Solve()

    # Check if a solution was found
    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(int(cost.Value()))

if __name__ == '__main__':
    main()

```
